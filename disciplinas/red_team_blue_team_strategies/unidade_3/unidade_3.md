# Unidade 3 — Defesa, Monitoramento e Detecção

Disciplina: Red Team & Blue Team Strategies  
Professor-conteudista: Afonso Cesar Lelis Brandão  
Prazo de entrega: 20/12/2026  
Template de origem: `documentos/Unidade 3/TEMPLATE - Unidade 3_nome da disciplina.docx`

> Versão alinhada à **ementa oficial** enviada pela coordenação em 18/11/2026 (`EMENTA.md`).
> Recursos visuais indicados entre colchetes, como pede o template; a equipe de produção substitui pelas imagens finais.

## Aula 9 — Arquitetura de monitoramento: logs, SIEM e telemetria de endpoints

### O que você verá nesta unidade

Na Unidade 2, executamos em laboratório as técnicas do adversário: reconhecimento, exploração, escalada de privilégios, movimentação lateral e evasão. Em cada etapa, perguntamos que rastro ficava para trás. Agora vestimos a camisa azul e respondemos à pergunta inversa: **como a defesa enxerga esses rastros, detecta o ataque e diminui as chances de ele dar certo?** Nesta unidade, você vai montar a arquitetura de monitoramento que leva *logs* e telemetria de *endpoints* e de rede até o SIEM (Aula 9); comparar a detecção por assinatura, por comportamento e por regras de correlação, escrevendo e ajustando regras (Aula 10); conduzir uma caça a ameaças guiada por hipóteses, consultas e análise de anomalias (Aula 11); e aplicar *hardening* e redução da superfície de ataque com base nos CIS Benchmarks e nos CIS Controls (Aula 12). O objetivo é que você consiga projetar a cadeia que vai do dado bruto ao alerta investigado e ao controle reforçado. Essa competência é central para quem pretende atuar em SOC, engenharia de detecção ou administração segura de sistemas, e prepara a Unidade 4, em que a defesa responde a incidentes e valida suas detecções em exercícios *purple team*.

### Texto base

Imagine um condomínio com câmeras em todos os corredores, mas sem ninguém assistindo às gravações e com o equipamento configurado para apagar tudo depois de 24 horas. As câmeras existem, mas não protegem ninguém. Muitas organizações vivem situação parecida com seus registros: os sistemas geram eventos o tempo todo, mas eles não são coletados, não são analisados ou são descartados antes de alguém precisar deles. Nesta aula, vamos desenhar a arquitetura que transforma esse fluxo de dados em capacidade de detecção.

#### Evento, registro e telemetria

Um **evento** é qualquer ocorrência observável em um sistema: um *login*, a criação de um processo, uma consulta DNS. O **registro** (*log*) é a anotação desse evento, com data, hora, origem e detalhes. **Telemetria** é o termo mais amplo para o fluxo contínuo de dados que agentes e sensores enviam para análise. O guia NIST SP 800-92 trata a gestão de registros como um ciclo de gerar, transmitir, armazenar, analisar e descartar, e lembra que cada etapa precisa ser planejada antes do incidente, e não improvisada durante ele.

Na **defesa em profundidade**, a proteção é organizada em camadas sobrepostas (perímetro, rede, *endpoint*, aplicação, identidade e dados), porque qualquer controle pode falhar. Para o monitoramento, cada camada é também uma fonte de telemetria: um *firewall* que deixou passar uma conexão ainda registra que ela aconteceu. Quem consome esses dados é o **SOC** (*Security Operations Center*), em geral organizado em níveis: N1 faz a triagem dos alertas, N2 investiga e inicia a contenção, N3 caça ameaças e cria novas detecções.

#### Telemetria de *endpoints*

O *endpoint* (servidor, notebook, estação) é onde o adversário executa suas ações, por isso concentra as fontes mais ricas:

| Fonte | Exemplo de evento | O que revela |
|---|---|---|
| Windows (canal Security) | 4624 (*logon* bem-sucedido), 4625 (falha de *logon*), 4688 (criação de processo), 1102 (registro de auditoria apagado) | Uso de credenciais, força bruta, execução, tentativa de apagar rastros |
| Sysmon | ID 1 (processo, com linha de comando), ID 3 (conexão de rede), ID 22 (consulta DNS) | Comportamento detalhado do *endpoint* |
| Linux | `auth.log` ou `secure`, regras do `auditd` | Acessos SSH, uso de `sudo`, chamadas de sistema auditadas |

O **Sysmon** (*System Monitor*), ferramenta gratuita da Microsoft, acrescenta o que o registro nativo não traz por padrão, como o *hash* do executável e a linha de comando do processo pai. O próprio evento 4688 só registra a linha de comando se uma política específica estiver habilitada. Ter a fonte não basta: é preciso configurá-la e garantir que ela chegue ao SIEM.

[Imagem 1 — Captura de tela do Visualizador de Eventos do Windows exibindo um evento 4625, com os campos de conta, tipo de *logon* e endereço de origem destacados. Texto alternativo: "Visualizador de Eventos do Windows mostrando uma falha de logon com ID 4625". Captura própria em máquina virtual de laboratório.]

#### Telemetria de rede

Um sensor de rede recebe uma cópia do tráfego, por uma porta espelhada (SPAN) do *switch* ou por um TAP, e enxerga inclusive as máquinas sem agente. O **Zeek** resume cada conexão em uma linha de metadados (`conn.log`, `dns.log`, `rdp.log`), o **Suricata** compara o tráfego com assinaturas e a captura completa guarda os pacotes (PCAP), que o analista abre no **Wireshark**. No Wireshark, o filtro de exibição (`tcp.port == 3389`) escolhe o que mostrar de um arquivo já capturado, enquanto o filtro de captura (`port 3389`, na sintaxe BPF) decide o que gravar. Com TLS, o conteúdo segue cifrado, mas endereços, portas, horários e volumes continuam visíveis. Bejtlich (2013) resume o papel dessa camada: o *endpoint* diz qual conta e qual processo agiram; a rede diz de onde, para onde e quantas vezes.

[Imagem 2 — Captura de tela do Wireshark com o filtro `tcp.port == 3389` aplicado, mostrando a lista de pacotes e o painel de detalhes de uma conexão RDP. Texto alternativo: "Janela do Wireshark com a lista de pacotes de uma conexão de área de trabalho remota". Captura própria em laboratório; o Wireshark é *software* livre (licença GPL).]

#### Arquitetura de referência: Wazuh e Security Onion

Duas plataformas de código aberto servem de referência para esta unidade. No **Wazuh**, o **agente** instalado em cada *endpoint* lê os canais do Windows e os *logs* do Linux e envia os eventos, cifrados, ao **Wazuh server** (o *manager*) pela porta 1514/TCP. No *server*, *decoders* extraem os campos de cada evento e **regras** classificam o que foi visto com um nível de 0 a 15. Os alertas seguem para o **Wazuh indexer**, que os guarda e indexa, e aparecem no **Wazuh dashboard**, a interface do analista. No **Security Onion 2.4**, sensores (*forward nodes*) rodam Zeek, Suricata e a captura de pacotes; o *manager* e os *search nodes* indexam os dados, e o analista trabalha no SOC Console, com as telas Alerts, Hunt, Cases e PCAP.

[Imagem 3 — Diagrama da arquitetura de monitoramento: agentes Wazuh nos servidores e notebooks enviando eventos ao Wazuh server, indexer e dashboard; um sensor Security Onion recebendo a cópia do tráfego e enviando ao *manager*; as duas visões convergindo para o analista do SOC. Texto alternativo: "Diagrama com o fluxo de eventos dos endpoints e da rede até o analista do SOC". Recriado pela equipe a partir da documentação oficial do Wazuh e do Security Onion.]

#### O SIEM: normalizar, correlacionar e reter

O SIEM (*Security Information and Event Management*) centraliza os registros e executa funções-chave. A **normalização** converte formatos diferentes em um esquema comum: o `TargetUserName` do Windows e o endereço de origem do Zeek passam a ocupar campos como `user.name` e `source.ip`, o que permite pesquisar todas as fontes de uma vez. O **enriquecimento** acrescenta contexto, como a criticidade do ativo e o cargo do usuário. A **correlação** combina eventos que, isolados, parecem inofensivos: dez falhas de *logon* (4625) seguidas de um sucesso (4624) da mesma origem, em menos de cinco minutos, sugerem que uma senha foi descoberta.

A **retenção** define por quanto tempo os dados ficam disponíveis. O PCI DSS exige guardar o histórico de auditoria por pelo menos 12 meses, com os 3 meses mais recentes disponíveis para análise imediata. O Marco Civil da Internet (Lei nº 12.965/2014) fixa um ano para registros de conexão e seis meses para registros de acesso a aplicações, para os provedores a que se aplica. O PCAP ocupa muito espaço e costuma ser guardado por poucos dias.

[Imagem 4 — Linha do tempo com dez eventos 4625 em sequência e um 4624 ao final, destacados como uma regra de correlação. Texto alternativo: "Linha do tempo de várias falhas de logon seguidas de um logon bem-sucedido". Recriado pela equipe.]

#### Exemplo numérico: alertas *versus* capacidade

Coletar tudo e alertar sobre tudo produz **fadiga de alertas**: quando quase tudo é falso positivo, o analista fecha alertas no automático. Um SOC recebe 1.800 alertas por dia, e a triagem de cada um leva 10 minutos: 1.800 × 10 = 18.000 minutos, ou **300 horas de análise por dia**. A equipe N1 tem seis analistas, com 6 horas efetivas cada: 36 horas, ou 36 × 60 ÷ 10 = **216 alertas por dia, apenas 12% do volume**. Se 95% dos alertas vêm de cinco regras ruidosas e o ajuste corta 90% do ruído delas, o volume cai para 1.800 − (0,95 × 1.800 × 0,9) ≈ 261 alertas por dia. Ajustar regras costuma render mais do que contratar.

#### Pontos-chave

- Cada camada da defesa em profundidade é também uma fonte de telemetria.
- No Wazuh, o agente coleta, o *server* decodifica e aplica regras, o *indexer* guarda e o *dashboard* mostra.
- O Security Onion acrescenta a visão de rede, com Zeek, Suricata e PCAP.
- Eventos 4624, 4625 e 4688 e o Sysmon só ajudam se estiverem configurados e chegarem ao SIEM.
- Retenção e volume de alertas são decisões de projeto.

### Referências da aula

BEJTLICH, Richard. *The practice of network security monitoring*: understanding incident detection and response. San Francisco: No Starch Press, 2013.

BRASIL. Lei nº 12.965, de 23 de abril de 2014. Estabelece princípios, garantias, direitos e deveres para o uso da Internet no Brasil (Marco Civil da Internet). *Diário Oficial da União*, Brasília, DF, 24 abr. 2014.

KENT, Karen; SOUPPAYA, Murugiah. *SP 800-92*: guide to computer security log management. Gaithersburg: NIST, 2006. DOI: 10.6028/NIST.SP.800-92.

MICROSOFT. *Sysmon*. Sysinternals. Disponível em: <https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon>. Acesso em: 22 nov. 2026.

PCI SECURITY STANDARDS COUNCIL. *Payment card industry data security standard*: requirements and testing procedures. Versão 4.0.1. [*S. l.*]: PCI SSC, 2024.

SANDERS, Chris; SMITH, Jason. *Applied network security monitoring*: collection, detection, and analysis. Waltham: Syngress, 2013.

SECURITY ONION SOLUTIONS. *Security Onion 2.4 documentation*. Disponível em: <https://docs.securityonion.net/>. Acesso em: 22 nov. 2026.

WAZUH. *Wazuh documentation*: architecture. Disponível em: <https://documentation.wazuh.com/current/getting-started/architecture.html>. Acesso em: 22 nov. 2026.

### Roteiro da Videoaula 9 — "Um *login* às 2h da manhã: quem está olhando?"

Duração-alvo: 20 a 30 minutos. Deck: unidade_3/slides/aula9.html (23 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:30)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa disciplina, agora abrindo a Unidade 3, Defesa, Monitoramento e Detecção. Hoje a gente troca de lado e veste a camisa azul, a de quem defende. Olhando o sumário: a gente sai do problema, passa pelos conceitos e vai até o laboratório final, montando peça por peça a arquitetura de monitoramento da Rede Tatame, a nossa rede fictícia de academias de jiu-jítsu. E pode ficar tranquilo: cada palavra nova eu explico no caminho."

**Slide 3 — O problema de hoje na Rede Tatame (0:30–1:55)**
Fala: "A gente sempre começa pela pergunta da aula, que está no quadro amarelo: que arquitetura de monitoramento a Rede Tatame precisa para que o SOC perceba a tempo o *login* que você vai ver agora? Vamos à cena. Madrugada de sexta-feira, 13 de novembro. A Luiza Ferraz está no plantão do SOC. SOC é a sigla em inglês de Security Operations Center, centro de operações de segurança. É a central de monitoramento, a equipe que vigia os alertas da empresa, como a sala das câmeras de um prédio. Às 02:17, alguém entra no SRV-ERP-01 com a conta da Carla Dias, depois de errar a senha dez vezes. Esse nome comprido é só a etiqueta da máquina: SRV de servidor, e ERP do sistema que roda nele. ERP vem de Enterprise Resource Planning, planejamento de recursos da empresa. Na prática, é o sistema integrado de gestão, aquele que guarda o financeiro, o estoque e os cadastros. Só que a Carla está dormindo. E a fila da Luiza tem centenas de alertas. Olha o mapa à direita: o caminho em destaque sai do notebook NB-FIN-031 e chega ao ERP, em vermelho. O nome do notebook segue a mesma lógica: NB de notebook, FIN de financeiro, e o número da máquina. Então a pergunta se desdobra em três: o que coletar, por onde os dados passam e onde a Luiza vê tudo isso?"
[Take de apoio: sala de monitoramento à noite, analista diante de vários monitores — Envato]

**Slide 4 — O que você verá nesta unidade (1:55–2:25)**
Fala: "Na Unidade 2, a gente executou as técnicas do adversário. Agora a pergunta se inverte: que rastro cada técnica deixa? Hoje a gente monta a arquitetura que enxerga esses rastros. Na Aula 10, escreve as regras de detecção. Na 11, sai à caça do que as regras não viram. E na Aula 12 vem o *hardening*, que é configurar os sistemas com mais segurança, para reduzir os pontos por onde alguém pode entrar. Mas, antes de montar qualquer coisa, o que exatamente a gente está coletando?"

**Slide 5 — Evento, registro e telemetria, camada por camada (2:25–3:25)**
Fala: "Três palavras de base. Evento é qualquer coisa observável que acontece: alguém digitou uma senha, um programa abriu. Registro, o famoso *log*, é a anotação desse evento, como uma linha no livro de ocorrências da portaria. E telemetria é o fluxo contínuo dessas anotações, enviado à distância. Quem envia são os agentes, programas instalados nas máquinas, e os sensores, que escutam a rede. Junto vem outra ideia, a defesa em profundidade: várias camadas de proteção, uma atrás da outra. E cada camada é barreira e também fonte de dados. Um controle que falhou ainda deixa rastro. Quem consome tudo isso é o SOC, em três níveis de atendimento. N1, N2 e N3 querem dizer só isso: nível 1, nível 2 e nível 3. O N1 faz a triagem, que é a primeira olhada, para separar o que é urgente do que pode esperar, como no pronto-socorro. O N2 investiga a fundo o que o N1 separou. E o N3, o dos especialistas, caça ameaças e cria detecções."

**Slide 6 — Wazuh para o *endpoint*, Security Onion para a rede (3:25–4:35)**
Fala: "A gente vai usar duas plataformas gratuitas, de código aberto. Código aberto quer dizer que qualquer pessoa pode baixar o programa e ver como ele foi feito. A primeira é o Wazuh, que cuida do *endpoint*. *Endpoint* é a ponta da rede: o servidor, o notebook. Um agente roda em cada máquina e lê os canais do Windows, que são os livros de registro do sistema, e os *logs* do Linux. Depois envia tudo ao Wazuh server pela porta 1514. Porta é o número de um serviço na máquina, como um ramal de telefone. O server decodifica e aplica regras. O indexer guarda tudo de um jeito rápido de pesquisar. E o dashboard é o painel do analista. A segunda plataforma é o Security Onion, que cuida da rede. Aqui tem um sensor ligado a uma porta espelhada do *switch*, o aparelho que interliga os computadores, e por ela chega uma cópia de todo o tráfego. Dentro do sensor rodam três peças. O Zeek resume cada conexão numa linha. O Suricata compara o tráfego com assinaturas, que são padrões de ataques conhecidos. E a captura de pacotes grava o tráfego bruto."

**Slide 7 — Laboratório: o caminho de um evento na arquitetura da Rede Tatame (4:35–7:00)**
Objetivo: seguir o evento das 02:14 até a tela do SOC. Responde a "por onde os dados passam".
Na tela:
1. Ao abrir o slide, o passo "02:14:03 · Gerar" já está na tela (contador 1 / 8), com o nó SRV-ERP-01 aceso.
2. Clicar em "▶ Avançar": "Coletar no endpoint". Pontos azuis saem do ERP e do NB-FIN-031 para o Wazuh server.
3. Avançar por "Decodificar e aplicar regras" e "Indexar e mostrar".
4. Avançar por "A mesma sessão na rede" e "Indexar a rede", em que os pontos ficam amarelos na linha de baixo.
5. Avançar por "Duas visões, um caso" e "O ponto cego".
Fala: "Vamos seguir um único evento, passo a passo, da máquina até a tela da Luiza. Passo 1: o servidor grava o evento 4625 no canal Security. No Windows, cada tipo de acontecimento tem um número, e o 4625 é uma falha de *logon*, de entrada no sistema. A falha é da conta carla.dias, do tipo 10, que é área de trabalho remota, e veio do endereço 10.10.4.31. Esse número com pontos é o endereço IP. IP vem de Internet Protocol, protocolo da internet, e o endereço IP é o número que identifica cada máquina na rede, como o número de uma casa na rua. Avanço. O agente Wazuh lê o canal e manda o evento cifrado, ou seja, embaralhado, para o server, pela porta 1514. A 1515 só serve para cadastrar o agente. Chegando no server, entram os *decoders*, os decodificadores. Eles separam o texto em campos, como targetUserName, a conta, e ipAddress, a origem. Depois, as regras dão ao evento um nível de gravidade, de 0 a 15. Os alertas vão para o indexer e aparecem no dashboard da Luiza. Agora olha a linha de baixo, com os pontos amarelos. O *switch* da sede copia o tráfego para o sensor do Security Onion. O Zeek anota cada conexão do notebook para a porta 3389 do ERP. Essa é a porta do RDP. RDP quer dizer Remote Desktop Protocol, protocolo de área de trabalho remota. É o recurso do Windows que deixa a pessoa usar um computador à distância, como se estivesse sentada na frente dele. O Suricata compara com as assinaturas. E o PCAP guarda os pacotes, que são os pedacinhos em que os dados viajam pela rede. PCAP vem de packet capture, captura de pacotes. É o arquivo com a gravação bruta do tráfego, como a fita de uma câmera de segurança. No passo 'Duas visões, um caso', as duas linhas chegam à Luiza. O Wazuh diz qual conta entrou. O Security Onion diz de onde e quantas vezes. É como ter o porteiro e a câmera contando a mesma história. E o último passo mostra o ponto cego: as catracas das academias não têm agente nem sensor. Se alguém mexer numa catraca hoje, ninguém no SOC fica sabendo."
Atenção: o botão "⏯ Auto" avança sozinho; para gravar, prefira os cliques manuais. O botão "◀" volta um passo.
Conclusão: "Os dados percorrem dois caminhos, o do *endpoint* e o da rede, e só o que tem agente ou sensor chega ao SOC."
[Tela: gravação do laboratório do slide 7]

**Slide 8 — O que cada fonte revela, e o que precisa ser configurado (7:00–8:15)**
Fala: "Esta tabela mostra o que cada fonte conta, e vale guardar alguns números. No Windows, quatro: 4624 é *logon* com sucesso; 4625, falha; 4688, um programa iniciado; e 1102, registro de segurança apagado. Depois vem o Sysmon. Ele é um monitor gratuito da Microsoft, instalado à parte, que registra com mais detalhe. Cada tipo de evento dele tem um ID, que é só a abreviação de identificador, o número do evento. O ID 1 é a criação de processo, ou seja, um programa começando a rodar. O 3 é uma conexão de rede. E o 22 é uma consulta DNS. DNS quer dizer Domain Name System, sistema de nomes de domínio. É a lista telefônica da rede: você dá o nome de um *site* ou de uma máquina, e ele devolve o endereço IP. No Linux, o auth.log guarda as autenticações, e o auditd, a auditoria. Na rede, a gente tem o conn.log e o dns.log do Zeek e os alertas do Suricata. Agora o recado do quadro azul, que é o mais importante do slide. O 4688 só grava a linha de comando, o texto exato que foi digitado, se uma política estiver habilitada. E o agente Wazuh só lê o Sysmon se o canal dele estiver na configuração."

**Slide 9 — Laboratório: o que um *endpoint* Windows registra, e o que o agente envia (8:15–11:05)**
Objetivo: ver os eventos que um *login* deixa numa máquina Windows e conferir se o agente os coleta. Responde a "o que coletar".
Na tela (PowerShell da VM isolada LAB-WIN11; clicar em "▶ Próximo comando" sete vezes):
1. Get-WinEvent no canal Security, filtrando o Id 4625.
2. Get-WinEvent filtrando o Id 4624 da conta aluno.
3. Instalação do Sysmon com o arquivo sysmonconfig.xml.
4. Start-Process notepad.exe.
5. Leitura do evento ID 1 do Sysmon que menciona o notepad.
6. Get-Service WazuhSvc.
7. Select-String no ossec.conf, procurando as linhas location.
Fala: "A gente está no PowerShell, o terminal de comandos do Windows, e vai um comando por vez. O primeiro começa com `Get-WinEvent`, que lê eventos. O `-FilterHashtable` é o filtro: `LogName='Security'` escolhe o canal, e `Id=4625` pede só as falhas de *logon*. O `-MaxEvents 3` limita às três últimas. A barra vertical entrega o resultado ao `Select-Object`, que monta as colunas. Três delas são calculadas, porque o evento guarda os detalhes numa lista numerada. No 4625, a conta está na posição 5, o tipo na 10 e a origem na 19. Olha a saída: três falhas da conta aluno, do tipo 2, que é o teclado da própria máquina. O segundo comando troca o Id para 4624, o sucesso, e o `Where-Object` fica só com a conta aluno. Cuidado, que aqui as posições mudam: tipo na 8 e origem na 18. Apareceu um sucesso às 10:02:52. Ou seja, não era ataque: era só o aluno digitando a senha errada. Terceiro comando: instalar o Sysmon. O `-accepteula` aceita a licença, e o `-i` instala com o arquivo sysmonconfig.xml, que diz o que registrar. As linhas verdes confirmam o serviço e o *driver*, a parte que roda dentro do sistema. O `Start-Process notepad.exe` abre o Bloco de Notas, e o quinto comando lê, no canal do Sysmon, o evento de Id 1 que cita o notepad. Repara nas linhas destacadas. Image é o programa que rodou. CommandLine é a linha de comando. Hashes traz o SHA-256. *Hash* é o resultado de uma conta feita com o conteúdo do arquivo, e funciona como uma impressão digital: mudou uma vírgula no arquivo, muda o resultado. E SHA-256 é o nome dessa conta. Vem de Secure Hash Algorithm, algoritmo de *hash* seguro, na versão de 256 bits. E ParentImage é o processo pai, quem abriu o programa: no caso, o PowerShell. O `Get-Service WazuhSvc` mostra o agente Wazuh rodando, Running. Olha o último comando, que é a surpresa. O `Select-String` procura um texto num arquivo: a palavra location no ossec.conf, a configuração do agente. Aparecem só Application, Security e System. O Sysmon está gravando, mas o canal dele não está na lista. Então nada do Sysmon chega ao Wazuh. É um diário caprichado, trancado na gaveta. A linha cinza mostra a correção: um bloco localfile com o canal do Sysmon e o formato eventchannel. E por que isso pesa tanto? Porque o que não chega à central não vira alerta. Essa central tem nome: SIEM, de Security Information and Event Management, gerenciamento de informações e eventos de segurança. É o sistema que recebe os registros de todas as máquinas, deixa a gente pesquisar e dispara os alertas."
Atenção: a saída é simulada e representa uma VM isolada; os horários são da VM, não da madrugada do caso. "⏭ Executar tudo" roda o roteiro inteiro, e "⟲ Reiniciar" limpa o terminal.
Conclusão: "Ter a fonte não basta: ela precisa estar configurada e ligada ao SIEM."
[Tela: gravação do laboratório do slide 9]

**Slide 10 — Laboratório: que telemetria da Rede Tatame chega ao SOC (11:05–12:35)**
Objetivo: descobrir quais fontes da plataforma chegam ao SOC e quanto custa ligar mais uma. Responde a "o que coletar", com a restrição de custo.
Na tela (simulador da disciplina, aberto na aba Telemetria):
1. Rolar até o painel "Volume e custo" e ler os indicadores: "Fontes ligadas 7 de 10", "Ingestão por dia 32,8 GB" e "Custo por mês R$ 2.462".
2. Marcar as chaves "Heartbeat e firmware das catracas" e "Acesso a buckets e saída de rede". Os indicadores passam a 9 de 10, 34,5 GB por dia e R$ 2.586 por mês.
3. Abrir a aba "Filas e eventos" e clicar em "Iniciar", no topo.
4. Clicar em "Parar o encaminhador do SIEM" e observar as barras de atraso.
5. Clicar em "Religar o encaminhador do SIEM" para fechar.
Fala: "Agora o simulador da disciplina, na aba Telemetria. Cada linha é uma fonte, com a taxa em eventos por segundo e as regras que dependem dela. Olha o painel de volume e custo: 7 de 10 fontes ligadas, 32,8 GB por dia e R$ 2.462 por mês. GB é gigabyte, a medida do tamanho dos dados, a mesma do plano do seu celular. Ligo as catracas e a saída de rede: a gente passa a 9 de 10, e a conta sobe cerca de 1,6 GB por dia e R$ 124 por mês, valores fictícios do simulador. Na aba Filas e eventos aparece o Kafka. Ele funciona como uma esteira de mensagens: os serviços publicam ali, e três consumidores leem. O primeiro é o CEP, e aqui CEP não é o do correio. É Complex Event Processing, processamento de eventos complexos: o motor que lê os eventos em sequência e aplica as regras em tempo real. O segundo, o *data lake*, é o depósito de dados brutos. E o terceiro, o encaminhador, leva os eventos ao SIEM, a central do SOC que junta e cruza os registros. Agora eu paro o encaminhador. A barra dele fica vermelha, e o *lag* cresce sem parar. *Lag* é o atraso, medido em mensagens à espera. Os eventos continuam lá no Kafka, mas o SOC deixa de ver. É a mesma história do agente parado ou do canal esquecido no ossec.conf."
Atenção: o simulador roda em tempo acelerado; o *lag* leva uns 10 segundos para ficar visível. Se algo travar, use "Reiniciar", no topo.
Conclusão: "Cada fonte ligada custa dinheiro; cada fonte desligada ou parada é um ponto cego."
[Tela: gravação do laboratório do slide 10, no simulador]

**Slide 11 — O que o pacote mostra que o *log* do servidor não mostra (12:35–13:45)**
Fala: "Até aqui a gente olhou a máquina. E a rede? Na rede, os dados viajam em pedaços chamados pacotes. O sensor recebe uma cópia do tráfego e, por isso, enxerga também as máquinas que não têm agente. O Zeek resume cada conexão. Já o Wireshark, um analisador gratuito, abre os pacotes um a um, a partir do PCAP, aquele arquivo com a gravação do tráfego. Um cuidado aqui, porque existem dois filtros. O filtro de exibição só escolhe o que mostrar de um arquivo já gravado. O filtro de captura, escrito em outra sintaxe, a BPF, decide o que gravar, e o que fica de fora não volta mais. BPF vem de Berkeley Packet Filter, filtro de pacotes de Berkeley. É só o nome da linguagem em que esse filtro é escrito. E tem o TLS, de Transport Layer Security, segurança da camada de transporte. É a criptografia por trás do cadeado do navegador. Com ele, o conteúdo vai cifrado, mas endereço, porta, horário e volume continuam visíveis. É como uma carta lacrada: você não lê o que está dentro, mas vê remetente, destinatário e carimbo. Vamos abrir a captura daquela madrugada?"

**Slide 12 — Laboratório: o *login* das 02:17 visto na rede (13:45–16:10)**
Objetivo: confirmar nos pacotes de onde veio o acesso ao ERP. Responde a "o que coletar na rede".
Na tela (Wireshark simulado, arquivo sede-span_2026-11-13_0213.pcapng, aberto com o filtro ip.addr == 10.10.4.31):
1. Ler a lista de pacotes e a barra de status "Pacotes: 5.812 · Exibidos: 22".
2. Clicar no botão "dns".
3. Clicar no botão "tcp.port == 3389" e depois na linha 4113, de protocolo RDP.
4. Clicar no botão "tcp.flags.syn == 1 && tcp.flags.ack == 0".
5. Clicar no botão "tcp.flags.reset == 1".
Fala: "Este Wireshark simulado abre a captura do sensor na madrugada do caso. O filtro `ip.addr == 10.10.4.31` mostra só o que o notebook enviou ou recebeu: 22 pacotes, de 5.812. Cada linha é um pacote, nas cores do Wireshark: azul-claro para DNS, lilás para TCP, verde para TLS. Clico em `dns`, e a gente vê a lista telefônica funcionando. O notebook pergunta ao AD, no 10.10.1.10, qual é o endereço de srv-erp-01.corp.tatame.local, e recebe 10.10.1.30. AD é o Active Directory, o diretório ativo da Microsoft. É o cadastro central de usuários, máquinas e permissões da rede, e aqui ele também responde ao DNS interno. Agora `tcp.port == 3389`, a porta do RDP, a área de trabalho remota. TCP quer dizer Transmission Control Protocol, protocolo de controle de transmissão. É o jeito mais comum de dois computadores conversarem com entrega garantida, como uma carta registrada. E toda conexão dele começa com um aperto de mão em três passos. SYN, de synchronize, é o 'quero conversar'. SYN-ACK é o 'pode falar'. E ACK, de acknowledgment, que é confirmação, é o 'combinado'. Estão aí, nas três primeiras linhas. Clico na linha 4113, a primeira do RDP. O painel de detalhes destaca o *cookie* mstshash=carla.dias. É uma etiqueta com o nome da conta, que vai em claro, antes da criptografia. Depois vêm o Client Hello, que abre o TLS; o certificado do SRV-ERP-01, a identidade digital do servidor; e Application Data, já cifrado. A senha não aparece, como deve ser. O quarto filtro, `tcp.flags.syn == 1 && tcp.flags.ack == 0`, pede os pacotes com SYN ligado e ACK desligado. Traduzindo: só o primeiro passo de cada aperto de mão. Assim a gente conta os inícios de conexão. São 11 para o ERP em pouco mais de três minutos, um por tentativa de senha. E tem mais um, para a porta 445 do servidor de arquivos, que é a porta do compartilhamento de arquivos. O último filtro, `tcp.flags.reset == 1`, mostra os RST. RST vem de reset, e é o sinal de conexão recusada, como desligar o telefone na cara. Às 02:19:40, o SRV-ARQ-01, que é o servidor de arquivos, responde com um RST, em vermelho. Foi recusada, mas a rede registrou que alguém tentou ir além do ERP."
Atenção: o arquivo e os pacotes são simulados e os botões substituem a digitação do filtro; digitar um filtro diferente dos cinco deixa a barra vermelha. A barra verde indica filtro válido, como no Wireshark real.
Conclusão: "A rede confirma a origem, o NB-FIN-031, e mostra o passo seguinte, que o *log* do ERP não veria."
[Tela: gravação do laboratório do slide 12]

**Slide 13 — Normalizar, enriquecer, correlacionar e reter (16:10–16:55)**
Fala: "A gente já tem dados do *endpoint* e da rede. O problema é que cada fonte fala do seu jeito. O Windows chama a conta de targetUserName. O Zeek chama a origem de id.orig_h. O SIEM põe todo mundo falando o mesmo idioma, em quatro passos. Normalizar é dar o mesmo nome à mesma informação, venha de onde vier. Enriquecer é acrescentar contexto, como o setor da conta. Correlacionar é juntar eventos que sozinhos dizem pouco: dez falhas e um sucesso em cinco minutos, por exemplo. E reter é decidir por quanto tempo tudo fica pesquisável. No Wazuh, isso é trabalho dos *decoders* e das regras. No Security Onion, do Elastic Agent e dos *pipelines* de ingestão, que são as etapas de entrada do dado."

**Slide 14 — Antes do código: onde achar e como instalar (16:55–17:40)**
Fala: "O próximo laboratório tem código, e a gente faz junto. Vamos usar o VS Code, de Visual Studio Code, o editor de código gratuito da Microsoft, com a extensão Python, também da Microsoft, e o Python 3.12. Baixe os dois dos *sites* oficiais que estão na tabela. Os módulos json, datetime e collections são da biblioteca padrão: já vêm com o Python, não tem nada para instalar. As amostras imitam o que o agente Wazuh lê do Windows e o conn.log do Zeek. Elas estão em JSON, de JavaScript Object Notation, notação de objetos do JavaScript. Não se assuste com o nome: é só um formato de texto com pares de nome e valor, como 'conta, dois-pontos, carla.dias'."

**Slide 15 — Laboratório: *endpoint* e rede no mesmo esquema (17:40–20:00)**
Objetivo: juntar Windows e Zeek num formato comum e achar o padrão das 02:17. Responde a "correlacionar".
Na tela (VS Code em tela cheia, pasta normalizacao; o roteiro do laboratório abre com a tecla G ou com o botão "☰ Roteiro" da barra de status e fica fechado durante a gravação):
1. Clicar em "⬇ Preparar o ambiente", na barra do terminal, e esperar o botão mudar para "✓ Ambiente pronto".
2. Com normalizar.py aberto, mostrar as linhas destacadas 6 a 13 (MAPA_WINDOWS) e 29 a 31 (campos do Zeek).
3. No explorador, abrir amostras/windows_seguranca.jsonl e amostras/zeek_conn.log.
4. Clicar em "▶ Normalizar".
5. Abrir correlacao.py, mostrar as linhas destacadas 7, 8, 16, 17, 21 e 24 a 26 e clicar em "▶ Correlacionar".
Fala: "Primeiro, o ambiente; acompanha no terminal. O `python3 --version` confirma o Python 3.12.7. O `python3 -m venv .venv` cria um ambiente virtual: a pasta .venv, com um Python separado só para este projeto. O `source .venv/bin/activate` liga esse ambiente, e o *prompt*, o texto antes do cursor, passa a mostrar .venv. O `pip list` lista os pacotes instalados, e só aparece o próprio pip, o instalador, porque o nosso código usa apenas a biblioteca padrão. Agora o normalizar.py. Nas linhas 6 a 13, o dicionário MAPA_WINDOWS é uma tabela de 'de, para'. À esquerda, o nome que o Windows usa; à direita, o nome comum. TimeCreated vira @timestamp, o horário. TargetUserName vira user.name. IpAddress vira source.ip, a origem. Nas linhas 29 a 31, a função de_zeek faz o mesmo com a rede: id.orig_h, quem iniciou a conexão, vira source.ip; id.resp_h, quem respondeu, vira destination.ip; e id.resp_p vira destination.port. O horário do Zeek vem em segundos contados desde 1970 e é convertido para o fuso de Brasília, para as duas fontes ficarem na mesma linha do tempo. Nas amostras, cada linha é um evento do Windows ou uma conexão do Zeek. Clico em Normalizar. São 28 eventos: 13 do Zeek e 15 do Windows. O primeiro, às 02:14:01, é uma conexão para a porta 3389. O segundo, dois segundos depois, é a primeira falha da carla.dias. Agora o correlacao.py. A linha 7 define o limiar, o mínimo para disparar: 10 falhas. A linha 8 define a janela: 5 minutos. Para cada par de origem e conta, o programa guarda os horários das falhas, e as linhas 16 e 17 descartam as que ficaram mais antigas que a janela. A linha 21 é a que decide: veio um sucesso e há 10 ou mais falhas guardadas? Sai o alerta. As linhas 24 a 26 vão à rede e contam as conexões RDP da mesma origem perto do horário do sucesso. Clico em Correlacionar: carla.dias no SRV-ERP-01, 10 falhas e sucesso às 02:17:12, a partir de 10.10.4.31. A linha azul confirma: 11 conexões RDP para 10.10.1.30, entre 02:14:01 e 02:17:10. E as outras contas? A ana.lima errou duas vezes e entrou, abaixo do limiar. A caio.mendes entrou sem errar. Nenhum alerta para elas."
Atenção: o código é ilustrativo e roda apenas na simulação; a preparação do ambiente também é simulada (cerca de 5 segundos). Os nomes de campos imitam o ECS (*Elastic Common Schema*), o padrão de nomes de campos da Elastic.
Conclusão: "Com campos comuns, uma regra simples encontra o *login* das 02:17, e a rede confirma a origem."
[Tela: gravação do laboratório do slide 15]

**Slide 16 — Laboratório: os mesmos eventos no painel do Wazuh (20:00–22:10)**
Objetivo: confirmar no Wazuh o que houve às 02:17, o que veio depois e até quando dá para olhar para trás. Responde a "onde o analista vê" e a "guardar".
Na tela (console com a aparência do Wazuh; a busca 1 roda sozinha ao abrir o slide):
1. Ler o resultado de "1. Falhas de logon por agente".
2. Clicar em "2. Regra local: sucesso após falhas".
3. Clicar em "3. O que rodou depois no ERP?", no grupo Endpoint.
4. Clicar em "4. Até quando dá para olhar?", no grupo Retenção.
Fala: "A busca 1 está em DQL, de Dashboards Query Language, a linguagem de consulta do painel, no formato campo, dois-pontos, valor. O `rule.id:60122` pede os alertas da regra 60122, que o Wazuh usa para falha de *logon* do Windows, e o `and` exige o evento 4625. São 214 alertas no dia. O histograma, o gráfico de barras, tem uma barra por hora, e a das 02h está destacada. Só que olha quem lidera: a svc-backup, com 96 falhas, 4 por hora o dia inteiro. É uma conta de serviço, usada por um programa, com a senha vencida. Ruído conhecido. A busca 2 procura a regra 100100. Ela é uma regra local, escrita pela própria Rede Tatame no arquivo local_rules.xml, onde as regras próprias usam IDs a partir de 100000. Ela dispara uma vez só, às 02:17:12, para carla.dias, com nível 12 e a técnica T1110. Esse código vem do MITRE ATT&CK. MITRE é uma organização americana sem fins lucrativos. E ATT&CK é a sigla de Adversarial Tactics, Techniques, and Common Knowledge, táticas, técnicas e conhecimento comum do adversário. Na prática, é o catálogo público de como os atacantes agem, e cada técnica ganha um código que começa com T. T1110 é a força bruta: tentar várias senhas até acertar. A busca 3 mostra, pelos eventos 1 do Sysmon, o que rodou no ERP depois do *login*. Primeiro o rdpclip, normal numa sessão remota. Depois `whoami /groups`, que pergunta 'a que grupos eu pertenço?', e `net user carla.dias /domain`, que consulta a conta no domínio, a rede de contas da empresa. São comandos de descoberta, às 2h da manhã. É alguém que acabou de entrar numa casa e está abrindo as gavetas. E isso só aparece porque o canal do Sysmon foi incluído no ossec.conf. A busca 4 compara a retenção: alertas do Wazuh com 365 dias, eventos brutos e *logs* do Zeek com 90, e o PCAP, a gravação bruta dos pacotes, que ocupa muito espaço, com apenas 7."
Atenção: o texto da consulta é digitado aos poucos antes do resultado; espere a tabela completar antes de comentar. O botão "Pesquisar" repete a busca selecionada. Em cada busca, a nota abaixo da tabela resume a leitura.
Conclusão: "Volume alto não indica ataque. A regra de correlação e o contexto separam o ruído do svc-backup da ameaça na conta da carla.dias."
[Tela: gravação do laboratório do slide 16]

**Slide 17 — Laboratório: a catraca adulterada, sem e com a fonte certa (22:10–23:20)**
Objetivo: provar, na plataforma, que uma regra só dispara se a fonte estiver ligada e a regra ativa. Responde a "coletar" e "correlacionar" juntos.
Na tela (simulador na aba Cenários, com a fonte das catracas e a regra R10 desligadas):
1. No cartão "Catraca adulterada", clicar em "Iniciar cenário" e esperar os três passos, cerca de 20 segundos.
2. Na aba Telemetria, ligar "Heartbeat e firmware das catracas".
3. Na aba Regras do CEP, ligar "R10 · Catraca fora do padrão (volume ou firmware)".
4. Voltar a Cenários e clicar em "Repetir com as fontes e regras atuais".
5. Na aba SOC, clicar em "Investigar" no alerta da R10.
Fala: "De volta ao simulador, com a fonte das catracas e a regra R10 desligadas. R10 é só o número dela na lista de regras do CEP, o motor de regras do simulador. Lembra do ponto cego do slide 7? Inicio o cenário 'Catraca adulterada'. Os dois primeiros passos recebem a etiqueta 'não detectado', porque a fonte está desligada. O terceiro, os *check-ins* falsos, fica 'visto nos logs, sem alerta'. O API *gateway* registrou, mas nenhuma regra olha para isso. API é Application Programming Interface, interface de programação de aplicações: a porta por onde um programa conversa com outro. E o *gateway* é o portão de entrada, por onde passam todos os pedidos do aplicativo. Agora eu ligo duas coisas: a R10 e a fonte das catracas. Essa fonte traz o *heartbeat*, o sinal de vida que o aparelho envia, e o *firmware*, o programa gravado nele. Rodo de novo. Na segunda rodada, os dois primeiros passos aparecem como 'detectado', e no SOC o painel de investigação mostra a lógica da regra e a linha do tempo correlacionada."
Atenção: o alerta chega alguns segundos depois do passo, porque a regra precisa correlacionar. Na aba SOC pode aparecer também um alerta benigno de outra regra; ignore-o nesta gravação.
Conclusão: "Para avisar o SOC, a Rede Tatame precisa das duas coisas: a fonte ligada e a regra ativa."
[Tela: gravação do laboratório do slide 17, no simulador]

**Slide 18 — Guardar o bastante e alertar só o que cabe (23:20–24:10)**
Fala: "Duas decisões de projeto fecham a arquitetura. A primeira é a retenção. O PCI DSS pede 12 meses de registros, com 3 prontos para análise imediata. PCI DSS é a sigla de Payment Card Industry Data Security Standard, o padrão de segurança de dados da indústria de cartões de pagamento. É a regra de quem lida com cartão. E o Marco Civil da Internet fixa prazos para alguns provedores. A segunda é o volume, e aqui eu quero que você faça a conta comigo. São 1.800 alertas por dia. A 10 minutos cada, dá 300 horas de análise. Seis analistas, com 6 horas efetivas cada, triam 216 alertas, 12% do total. Ajustando as cinco regras mais ruidosas, a fila cai para cerca de 261. Será que ajustar regra rende mais do que contratar gente?"

**Slide 19 — Laboratório: calculadora de alertas e capacidade do SOC (24:10–24:40)**
Objetivo: verificar se o alerta das 02:17 cabe na fila. Responde a "a tempo, sem se afogar em alertas".
Na tela:
1. Ler os valores iniciais: demanda de 300 h por dia (1.800 alertas), capacidade de 36 h por dia (216 alertas), cobertura de 12%.
2. Subir "Analistas N1" de 6 para 8.
3. Voltar a 6 e subir "Ruído cortado nessas regras" para 90%.
4. Mantendo os 90% de ruído cortado, baixar "Minutos de triagem por alerta" de 10 para 6.
Fala: "Vamos testar na calculadora. Primeira ideia: contratar. Com oito analistas, a capacidade vai a 288 alertas, e a cobertura, só a 16%. Volto a seis e corto 90% do ruído: a demanda cai para 261 alertas, e a cobertura salta para 82,8%. Mantendo esse corte e baixando a triagem para 6 minutos, a equipe tria 360 alertas, e o indicador mostra 'cabe tudo'."
Atenção: a calculadora usa um tempo médio fixo de triagem por alerta; na prática ele varia com o tipo de alerta. Volte "Analistas N1" a 6 antes de mexer no ruído, para isolar o efeito de cada mudança; no passo 4, mantenha os 90% de ruído cortado, porque só a soma dos dois ajustes leva o indicador a "cabe tudo".
Conclusão: "Ajustar regras rende mais do que contratar, e é isso que garante que o alerta da carla.dias seja lido."
[Tela: gravação do laboratório do slide 19]

**Slide 20 — De volta ao problema (24:40–25:10)**
Fala: "Então, de volta à Luiza e à pergunta lá do começo. Os cartões resumem a resposta. Agentes Wazuh no ERP e nos notebooks, com o Sysmon configurado. Um sensor do Security Onion na porta espelhada, com Zeek e PCAP. Normalização e correlação, para a regra achar a carla.dias às 02:17:12. E retenção e volume de alertas dimensionados. Juntando tudo numa frase: agentes e sensor enviam telemetria a um SIEM que normaliza, correlaciona e guarda, e a Luiza vê o alerta com contexto, numa fila que cabe na equipe."

**Slides 21 a 23 — Pontos-chave, referências e encerramento (25:10–25:30)**
Fala: "Para levar desta aula: cada camada é uma fonte de telemetria; o Wazuh cuida do *endpoint*, e o Security Onion, da rede; e fonte sem configuração não detecta nada. Na próxima aula, a gente escreve as regras: assinatura, comportamento e correlação. Obrigado pela companhia, e até lá!"

[Envato: "security operations center night", "network switch cables", "server logs scrolling screen". Slides de apoio: mini-mapa do slide 3, fluxo do slide 7 e cartões do slide 20.]

## Aula 10 — Detecção baseada em assinaturas, comportamento e regras

### Texto base

Na aula anterior, montamos a arquitetura de monitoramento: agentes coletam registros e telemetria dos *endpoints*, sensores observam a rede e o SIEM centraliza tudo. Mas dados só viram alerta quando alguém diz **o que procurar**. Nesta aula, vamos comparar as três grandes famílias de detecção (assinatura, comportamento e regra de correlação), ver como cada uma é escrita em ferramentas abertas como YARA, Suricata, Sigma e Wazuh, e aprender a medir e ajustar uma regra para que ela dispare quando o ataque acontece sem afogar o SOC em falsos positivos.

#### Três famílias de detecção

| Família | Pergunta que faz | Exemplos | Força | Limite |
|---|---|---|---|---|
| Assinatura | "Já vi exatamente isto?" | *Hash*, regra YARA, assinatura do Suricata | Precisa e barata | Só reconhece o que já é conhecido |
| Comportamento | "Isto se parece com a técnica?" | Árvore de processos no EDR, desvio da linha de base | Resiste à troca de ferramenta | Exige conhecer o ambiente |
| Regra e correlação | "Estes eventos, juntos, formam um ataque?" | Regras do Wazuh, Sigma | Junta fontes e aumenta a confiança | Depende de dados normalizados e de ajuste |

As famílias não competem entre si. Uma boa estratégia usa a assinatura para o conhecido, o comportamento para a técnica e a correlação para transformar pistas fracas em um alerta forte.

#### Assinaturas: *hash*, YARA e Suricata

A assinatura mais simples é o ***hash*** criptográfico de um arquivo, como o SHA-256. Ele é exato: se um único *byte* mudar, o *hash* muda por inteiro. Isso torna a comparação precisa, mas também trivial de contornar, porque basta o adversário recompilar a ferramenta ou alterar um texto.

O **YARA**, mantido pelo VirusTotal, descreve famílias de arquivos por **trechos** (textos, sequências de *bytes* ou expressões regulares) e por uma **condição** que combina esses trechos. A regra abaixo, didática e aplicada a uma nota de resgate fictícia, exige o identificador da vítima e mais um dos dois textos típicos do grupo:

```
rule Cobalto_Nota_Resgate_v2
{
    strings:
        $grupo = "COBALTO AUSTRAL"
        $frase = "arquivos foram cifrados" nocase
        $id    = /CA-[0-9]{4}-[A-Z]{3,10}/
    condition:
        filesize < 10KB and $id and ($grupo or $frase)
}
```

Na rede, o mesmo princípio aparece no **Suricata**, o sensor de detecção de intrusão usado no Security Onion. Cada regra tem um cabeçalho (ação, protocolo, origem e destino) e opções entre parênteses, como `content`, a mensagem `msg` e o identificador `sid`.

[Imagem 1 — Duas colunas: à esquerda, um arquivo com três trechos destacados e a condição YARA; à direita, um pacote HTTP com o cabeçalho User-Agent destacado por uma regra do Suricata. Texto alternativo: "Comparação entre uma regra YARA aplicada a um arquivo e uma assinatura do Suricata aplicada ao tráfego de rede". Pode ser recriado pela equipe a partir da descrição.]

#### Comportamento: detectar a técnica

A detecção comportamental olha **o que o processo faz**: quem o iniciou, com que linha de comando, que arquivo alterou, que conexão abriu. O Sysmon (evento 1, criação de processo) e o EDR fornecem essa árvore de processos. Um exemplo clássico é a técnica T1490 do MITRE ATT&CK (*Inhibit System Recovery*): antes de cifrar, muitos grupos de *ransomware* tentam apagar as cópias de sombra do Windows. O nome do arquivo do invasor muda a cada campanha, mas o pedido ao sistema operacional continua o mesmo.

Uma variante é a detecção por **anomalia**, que compara o presente com a linha de base (*baseline*) do próprio ambiente: uma catraca que envia dez *heartbeats* por segundo, em vez de um a cada 30 segundos, é anômala, qualquer que seja a causa.

A **Pirâmide da Dor**, proposta por David Bianco em 2013, organiza essa ideia. Na base ficam *hashes*, endereços IP e domínios, que o adversário troca com facilidade; no topo ficam ferramentas e TTPs (táticas, técnicas e procedimentos), cuja detecção o obriga a mudar o modo de operar.

[Imagem 2 — Pirâmide de seis camadas, da base ao topo: valores de *hash*, endereços IP, nomes de domínio, artefatos de rede e de *host*, ferramentas e TTPs, com uma seta lateral indicando "custo para o adversário" crescente. Texto alternativo: "Pirâmide da Dor de David Bianco, com o custo imposto ao adversário aumentando da base ao topo". Pode ser recriada pela equipe a partir de BIANCO (2013).]

#### Regras e correlação: Wazuh e Sigma

No **Wazuh**, o **decodificador** extrai os campos de cada evento e as **regras**, escritas em XML, decidem o que vira alerta. Regras próprias usam identificadores de 100000 a 120000, e o nível (`level`) vai de 0 a 15; nível 0 não gera alerta. Os elementos `if_sid` e `if_group` encadeiam uma regra a outra, `field` compara um campo com uma expressão regular, `mitre` associa a técnica ATT&CK, e `frequency` com `timeframe` correlaciona repetições, como "20 falhas de *login* em 60 segundos". Uma regra-filha de nível 0 funciona como **exceção** da regra-mãe.

O **Sigma** é um formato aberto, em YAML, para escrever a lógica uma única vez, com fonte de dados, técnica ATT&CK e falsos positivos esperados, e convertê-la para a linguagem de diferentes SIEMs. Em ambos os casos, a regra vale como código: fica em repositório, passa por revisão e é **testada antes de ser publicada**, por exemplo com o utilitário `wazuh-logtest`, que mostra qual regra um evento aciona.

[Imagem 3 — Captura do painel do Wazuh (módulo *Threat Hunting*) com a lista de alertas filtrada por `rule.id`, mostrando colunas de nível, agente e técnica ATT&CK. Texto alternativo: "Painel do Wazuh exibindo alertas de uma regra personalizada com nível e técnica MITRE ATT&CK". Captura própria em máquina de laboratório.]

#### Falso positivo, falso negativo e ajuste

Um **falso positivo** é um alerta sem ataque; um **falso negativo** é um ataque sem alerta. Dois indicadores orientam o ajuste: a **precisão** (dos alertas gerados, quantos eram ataque) e a **sensibilidade** ou *recall* (dos ataques que aconteceram, quantos viraram alerta). Ajustar quase sempre é uma troca entre os dois, e a regra de ouro é fazer exceções **específicas**: por conta, processo pai e parâmetro, nunca por servidor inteiro.

#### Exemplo numérico

Em 30 dias, uma regra que detecta a exclusão de cópias de sombra gerou 252 alertas: 240 vieram da rotina noturna de *backup* de um servidor de arquivos (8 por dia), 2 de uma limpeza manual feita pelo administrador e 10 de emulações autorizadas do Red Team (4 no servidor de arquivos e 6 no ERP). A precisão era de 10 ÷ 252 ≈ **4,0%**, com sensibilidade de 10 ÷ 10 = 100%.

Com uma exceção específica (conta de *backup* e parâmetro que apaga só a cópia mais antiga), sobram 12 alertas, dos quais 10 verdadeiros: precisão de 10 ÷ 12 ≈ **83,3%** e sensibilidade mantida em 100%. Se, em vez disso, a equipe ignorasse o servidor de arquivos inteiro, restariam 8 alertas (6 verdadeiros): precisão de 6 ÷ 8 = 75%, mas sensibilidade de 6 ÷ 10 = **60%**. A fila fica limpa e o SOC fica cego em 4 dos 10 ataques.

[Imagem 4 — Gráfico de barras agrupadas com as três versões da regra (sem exceção, exceção específica, exceção ampla), mostrando precisão e sensibilidade em porcentagem. Texto alternativo: "Gráfico comparando precisão e sensibilidade de uma regra de detecção antes e depois de dois tipos de ajuste". Pode ser recriado pela equipe com os números do exemplo.]

#### Pontos-chave

- Assinaturas (*hash*, YARA, Suricata) reconhecem o conhecido com precisão, mas o adversário troca o artefato com facilidade.
- Detecções de comportamento miram a técnica e resistem à troca de ferramenta, como sugere a Pirâmide da Dor.
- Regras e correlação, no Wazuh ou em Sigma, juntam eventos em um alerta com contexto e técnica ATT&CK.
- Toda regra é testada antes de publicar e ajustada com exceções específicas.
- Precisão e sensibilidade medem o ajuste: cortar ruído não pode cegar o SOC.

### Referências da aula

BIANCO, David J. *The pyramid of pain*. Enterprise Detection & Response, 1 mar. 2013. Disponível em: <https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html>. Acesso em: 22 nov. 2026.

MITRE. *Inhibit system recovery (T1490)*. MITRE ATT&CK. Disponível em: <https://attack.mitre.org/techniques/T1490/>. Acesso em: 22 nov. 2026.

OPEN INFORMATION SECURITY FOUNDATION. *Suricata user guide*: rules. Disponível em: <https://docs.suricata.io/>. Acesso em: 22 nov. 2026.

SANDERS, Chris; SMITH, Jason. *Applied network security monitoring*: collection, detection, and analysis. Waltham: Syngress, 2013.

SIGMAHQ. *Sigma*: generic signature format for SIEM systems. Disponível em: <https://github.com/SigmaHQ/sigma>. Acesso em: 22 nov. 2026.

VIRUSTOTAL. *YARA documentation*: writing YARA rules. Disponível em: <https://yara.readthedocs.io/>. Acesso em: 22 nov. 2026.

WAZUH. *Wazuh documentation*: rules syntax. Disponível em: <https://documentation.wazuh.com/current/user-manual/ruleset/ruleset-xml-syntax/rules.html>. Acesso em: 22 nov. 2026.

### Roteiro da Videoaula 10 — "Uma lista de 5 mil *hashes* pega o *ransomware*?"

Duração-alvo: 20 a 30 minutos. Deck: unidade_3/slides/aula10.html (18 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:50)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa disciplina, agora com a aula de detecção baseada em assinaturas, comportamento e regras. Na aula passada, a gente montou a arquitetura de monitoramento da Rede Tatame: os dados já chegam ao SOC, de Security Operations Center, o centro de operações de segurança. É a central de monitoramento da empresa. Hoje a gente decide o que procurar nesses dados. Olhando o sumário: a gente sai do problema e vai até o laboratório final, passando por cinco laboratórios. No caminho, vamos comparar três famílias de detecção, a assinatura, o comportamento e a regra de correlação, escrever uma regra YARA e uma regra do Wazuh, testar as duas e medir se o ajuste ajudou ou atrapalhou. Não se preocupe com os nomes: eu explico cada um quando ele aparecer."

**Slide 3 — O problema de hoje na Rede Tatame (0:50–2:40)**
Fala: "A gente sempre começa pela pergunta da aula, que está no quadro amarelo: que combinação de assinaturas, comportamento e regras detecta o Cobalto Austral mesmo quando ele troca de ferramenta, sem afogar o SOC? Agora o cenário. Conheça o Rafael Tavares, engenheiro de detecção da Rede Tatame. É ele quem escreve as regras que geram os alertas. Um fornecedor oferece a ele uma lista com 5 mil *hashes* de arquivos do Grupo Cobalto Austral, o adversário fictício que a gente emula na disciplina. *Hash* é a impressão digital de um arquivo: uma conta matemática que transforma o conteúdo numa sequência única de letras e números. E o grupo pratica *ransomware*, o ataque que cifra, ou seja, embaralha, os arquivos da vítima e cobra resgate. Parece ótimo ter essa lista, né? Só que tem um problema acontecendo ao mesmo tempo. Existe uma regra que vigia a exclusão de cópias de sombra, as cópias de segurança automáticas que o Windows guarda. Ela gerou 252 alertas em 30 dias, e a Luiza Ferraz, no SOC, já fecha esses alertas sem ler. É o alarme de carro que toca todo dia: ninguém mais levanta para olhar. Repara no mapa à direita. O caminho em destaque vem da internet, passa pela VPN e pelo AD, e chega ao ERP, em vermelho. São três siglas de uma vez, então vamos com calma. VPN é Virtual Private Network, rede privada virtual: o túnel protegido por onde o funcionário, de casa, entra na rede da empresa. AD é o Active Directory, o diretório ativo da Microsoft, que é o cadastro central de usuários, computadores e permissões. Quem manda no AD manda na rede toda. E ERP vem de Enterprise Resource Planning, planejamento de recursos da empresa: é o sistema de gestão, que guarda o financeiro e os cadastros."
[Take de apoio: analista diante de uma fila longa de alertas em vários monitores — Envato]

**Slide 4 — Três famílias de detecção (2:40–3:30)**
Fala: "A tabela organiza a aula: são três jeitos de detectar, e eu vou usar a portaria de um prédio para explicar. A assinatura pergunta 'já vi exatamente isto?'. É a foto de um procurado colada na portaria: precisa e barata, mas só reconhece quem já está no álbum. O comportamento pergunta 'isto se parece com a técnica?'. Em vez da foto, o porteiro observa o que a pessoa faz, como forçar uma fechadura. Resiste à troca de ferramenta, mas exige conhecer o ambiente, para saber o que é normal ali. E a regra de correlação pergunta 'estes eventos, juntos, formam um ataque?'. Ela junta fontes diferentes, mas depende de ajuste e de dados normalizados, isto é, com os mesmos nomes de campo. Repara no quadro azul: as três se completam. Quer ver as três diante do mesmo ataque?"

**Slide 5 — Laboratório: o Cobalto Austral diante de três detectores (3:30–6:05)**
Objetivo: ver o que cada família enxerga no mesmo ataque emulado. Responde à parte "mesmo quando ele troca de ferramenta".
Na tela:
1. Ao abrir o slide, o passo "1 · A ferramenta conhecida" está na tela (contador 1 / 7).
2. Clicar em "▶ Avançar" para "2 · Um byte a mais": o nó "Passou" acende em amarelo.
3. Avançar para "3 · A assinatura por padrão" e "4 · O comportamento".
4. Avançar para "5 · A correlação", "6 · Um alerta com contexto" e "Conclusão · A Pirâmide da Dor".
Fala: "À esquerda está o Cobalto Austral, emulado pelo Bruno Sato, líder do Red Team, o time que simula o ataque com autorização. No passo 1, ele usa a nota de resgate já conhecida. O *hash* dela está na lista do fornecedor, e a assinatura exata funciona. Até aqui, tudo bem. Avanço para o passo 2. O grupo muda o identificador da vítima e o começo da frase dentro da nota. E aí aparece a propriedade mais importante do *hash*: mudou um caractere, a impressão digital muda por inteiro. A lista de 5 mil *hashes* não serve mais. Olha a linha tracejada indo para 'Passou'. No passo 3 entra a regra YARA. A YARA é uma ferramenta que procura trechos dentro dos arquivos. O nome é uma brincadeira dos criadores, então não tem significado técnico para decorar. Em vez da impressão digital inteira, ela busca pedaços que se repetem em toda a família, e assim reconhece a variante. No passo 4, o comportamento. Antes de cifrar, o grupo pede ao Windows para apagar as cópias de sombra. Isso tem nome e código no MITRE ATT&CK. MITRE é a organização americana, sem fins lucrativos, que mantém o catálogo. E ATT&CK é a sigla de Adversarial Tactics, Techniques, and Common Knowledge, táticas, técnicas e conhecimento comum do adversário. Na prática, é o catálogo público de como os atacantes agem. Lá, apagar as cópias de sombra é a técnica T1490, inibir a recuperação do sistema. O T é de técnica, e o número é só o código dela no catálogo. Quem anota o processo é o Sysmon, o monitor da Microsoft que registra os programas que rodam. Com isso, a regra 100210 do Wazuh, a plataforma que monitora as máquinas, gera um alerta de nível 12, qualquer que seja a ferramenta. No passo 5, a correlação. Um *login* na VPN sem MFA e uma consulta grande ao AD. MFA quer dizer Multi-Factor Authentication, autenticação multifator: além da senha, a pessoa confirma com um segundo fator, como um código no celular. Sozinhos, esses dois eventos parecem rotina. Do mesmo usuário, em dez minutos, viram um alerta mais forte. No passo 6, tudo chega à Luiza como um alerta só, com contexto. E a conclusão é a Pirâmide da Dor, um modelo que ordena as pistas pelo trabalho que dão ao adversário. O *hash* está na base, fácil de trocar. A técnica está no topo: para escapar dela, o adversário teria de mudar o jeito de trabalhar, e isso custa caro para ele."
Atenção: o botão "⏯ Auto" avança sozinho a cada 3,8 segundos; para gravar, prefira os cliques manuais. As bolinhas animadas são eventos em trânsito, não pacotes reais.
Conclusão: "Cada família pega um pedaço; juntas, elas acompanham o adversário quando ele troca de ferramenta."
[Tela: gravação do laboratório do slide 5]

**Slide 6 — Assinaturas: *hash*, YARA e Suricata (6:05–7:50)**
Fala: "Vamos ler dois códigos, linha por linha. À esquerda, a regra YARA que a gente roda daqui a pouco. Ela começa com a palavra `rule` e o nome da regra, e tem dois blocos. Em `strings` ficam os trechos a procurar, cada um com um apelido que começa com cifrão. O `$grupo` é o nome do grupo. O `$frase` é 'arquivos foram cifrados', e a palavra `nocase` manda ignorar a diferença entre maiúsculas e minúsculas. O `$id` vem entre barras porque é uma expressão regular, um molde de texto: as letras CA, hífen, quatro dígitos, hífen e de três a dez letras maiúsculas. É o formato do identificador da vítima. O bloco `condition` diz quando a regra dispara: arquivo menor que 10 KB, ou seja, 10 quilobytes, um arquivo de texto bem pequeno, com o identificador e mais um dos dois textos. À direita, o mesmo princípio aplicado à rede: uma assinatura do Suricata, o sensor do Security Onion, a plataforma que monitora a rede. A primeira linha é o cabeçalho. `alert` é a ação, gerar alerta. `http` é o protocolo, o da navegação na *web*. `any any` é qualquer origem, em qualquer porta. E, depois da seta, `$HOME_NET` é a nossa rede. Entre parênteses vêm as opções. O `msg` é a mensagem do alerta. O `flow` restringe a conexões já estabelecidas, no sentido do servidor. O `http.user_agent` manda olhar o cabeçalho User-Agent, onde o programa cliente se identifica. E o `content` é o texto procurado ali: 'Nmap Scripting Engine', a marca deixada pelo Nmap, uma ferramenta de varredura de rede. O `classtype` classifica como tentativa de reconhecimento. O `sid` identifica a regra, e o `rev`, a versão. Viu? Lido aos poucos, não assusta."

**Slide 7 — Antes do código: onde achar e como instalar (7:50–8:55)**
Fala: "O laboratório usa o VS Code, de Visual Studio Code, o editor de código gratuito da Microsoft, com a extensão Python; o Python 3.12; e um único pacote de terceiros, o yara-python 4.5.4, que permite usar a YARA de dentro do Python. Cuidado com o nome, que aqui tem pegadinha. No código a gente escreve `import yara`, mas o pacote oficial no PyPI chama-se yara-python e é mantido pelo VirusTotal. PyPI vem de Python Package Index, índice de pacotes do Python. É o repositório oficial, a prateleira de onde o instalador baixa os pacotes. Existem pacotes falsos com nomes parecidos. É o golpe do nome parecido: a pessoa digita errado e instala o pacote do golpista. Por isso, parta do repositório do projeto e siga o *link* para o PyPI, em vez de adivinhar o nome. O hashlib, que calcula *hashes*, e o pathlib, que lida com pastas e arquivos, já vêm com o Python. E pode ficar tranquilo com as amostras: são textos fictícios e inofensivos. Regra YARA se testa sem *malware*, sem programa malicioso de verdade."

**Slide 8 — Laboratório: lista de *hashes* contra regra YARA (8:55–11:45)**
Objetivo: comparar a assinatura exata com a assinatura por padrão nas mesmas quatro amostras. Responde a "a lista de *hashes* basta?".
Na tela (VS Code em tela inteira, pasta yara-cobalto; o roteiro do laboratório abre com a tecla G ou com o botão "☰ Roteiro" da barra de status e fica fechado durante a gravação):
1. Clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto".
2. No explorador, abrir varrer.py e mostrar as linhas destacadas 10, 17, 18 e 19.
3. Abrir iocs/hashes_conhecidos.txt e amostras/leia-me_v2.txt.
4. Abrir regras/cobalto_v1.yar (linhas 7 a 10 destacadas) e clicar em "▶ Varrer com a regra v1".
5. Clicar em "▶ Varrer com a regra v2"; o editor abre regras/cobalto_v2.yar (linhas 8 a 12 destacadas).
Fala: "Primeiro, a preparação; acompanha no terminal. O `python3 --version` confirma o Python 3.12.7. O `python3 -m venv .venv` cria um ambiente virtual: uma pasta com um Python separado só para este projeto. O `source .venv/bin/activate` liga esse ambiente, e o *prompt*, o texto antes do cursor, ganha o .venv. O `pip install -r requirements.txt` manda o pip, o instalador de pacotes, ler o arquivo de requisitos e baixar o yara-python 4.5.4. E o último comando confere: importa o pacote e imprime a versão, 4.5.4. Agora o código, o varrer.py. A linha 10 lê a lista de *hashes* publicada no relatório de inteligência. Depois, um laço, que é uma repetição, passa por cada arquivo da pasta amostras. A linha 17 calcula o SHA-256, o tipo de *hash* mais usado hoje. O nome vem de Secure Hash Algorithm, algoritmo de *hash* seguro, na versão de 256 bits. A 18 pergunta se ele está na lista. E a 19 aplica a regra YARA ao mesmo conteúdo. São dois testes para cada arquivo: a foto do procurado e o olhar do porteiro. Abro a lista: ela tem um único SHA-256, o da leia-me_v1. Esse tipo de pista se chama IOC, de Indicator of Compromise, indicador de comprometimento. É uma pista concreta de ataque, como um endereço, um nome de arquivo ou um *hash*. Abro a leia-me_v2 e comparo com a v1: mudaram o número do identificador da vítima e o começo da frase. Agora a regra v1. Nas linhas 7 e 8, dois trechos, o nome do grupo e a frase. Na linha 10, a condição `any of them`, qualquer um deles. Clico em 'Varrer com a regra v1' e a gente lê a tabela, coluna por coluna. Na coluna 'hash IOC', só a leia-me_v1 diz 'sim'; o *hash* dela começa por 7f11ac785aa0. A v2, com *hash* 86997d269c98, passa batida pela lista. Na coluna YARA, a regra v1 pegou as duas notas. Boa! Só que pegou também o briefing_cti.txt, em amarelo. Ele é o resumo de inteligência do próprio SOC, que cita o nome do grupo e a frase. Isso é um falso positivo, um alarme para algo que não é ataque, e a causa é o `any of them`. Clico em 'Varrer com a regra v2'. O editor abre a regra nova: na linha 10, o identificador como expressão regular; na 12, a condição que exige esse identificador. Agora o *briefing* fica com um traço, e as duas notas aparecem com os três trechos encontrados, `$grupo`, `$frase` e `$id`. E o relatório financeiro nunca dispara. Ele é um arquivo comum, que está ali justamente para mostrar que a regra não acusa qualquer coisa."
Atenção: o código é real e foi executado com yara-python 4.5.4; os *hashes* aparecem abreviados nos 12 primeiros caracteres. A preparação do ambiente é simulada e leva uns 6 segundos. As cores amarela e verde na saída são só destaque do laboratório.
Conclusão: "A assinatura por padrão pega a variante que a lista de *hashes* perdeu, e uma condição bem escrita evita o falso positivo."
[Tela: gravação do laboratório do slide 8]

**Slide 9 — Comportamento: detectar a técnica, e não a ferramenta (11:45–13:20)**
Fala: "E se o grupo reescrever a nota inteira? Aí até a YARA perde. Por isso a gente sobe na pirâmide. A detecção de comportamento não olha o arquivo. Ela olha o que o processo, o programa em execução, faz: quem o iniciou, com que linha de comando, isto é, com que texto exato, e que conexão abriu. Quem entrega isso é o Sysmon, no evento de número 1, criação de processo, e o EDR. EDR é Endpoint Detection and Response, detecção e resposta no *endpoint*. *Endpoint* é a ponta da rede: o notebook, o servidor. Então o EDR é um vigia instalado em cada máquina, que observa o que acontece nela e pode reagir. Antes de cifrar, o *ransomware* tenta apagar as cópias de sombra, a técnica T1490, para a vítima não conseguir restaurar os arquivos. O ladrão pode trocar de roupa quantas vezes quiser, mas continua precisando forçar a mesma fechadura. O nome do arquivo do invasor muda; o pedido ao Windows é o mesmo. Existe ainda a anomalia, que compara com a linha de base, o comportamento normal do ambiente. Uma catraca que manda dez *heartbeats*, dez sinais de vida, por segundo, fugiu do normal. E a Pirâmide da Dor, de David Bianco, resume a ideia: bloquear *hash*, IP ou domínio custa pouco ao adversário, que troca em minutos. IP, de Internet Protocol, é o número que identifica uma máquina na rede, e domínio é o nome de um *site*. Já detectar técnicas obriga o adversário a mudar o modo de operar. E como se escreve uma regra dessas?"

**Slide 10 — Uma regra do Wazuh, com exceção (13:20–15:35)**
Fala: "Agora uma regra do Wazuh, linha por linha. Ela é escrita em XML, de Extensible Markup Language, linguagem de marcação extensível. É um formato de texto com etiquetas que abrem e fecham, e fica no arquivo local_rules.xml do gerenciador Wazuh, o servidor central. A etiqueta `rule` traz o `id`, 100210, e o `level`, o nível de gravidade, 12. Logo abaixo, o `if_group` com sysmon_event1 diz: só avalie esta regra em eventos de criação de processo. Depois vêm dois `field`, duas condições sobre campos do evento, escritas como expressões regulares, aqueles moldes de texto. Na primeira, o campo image, o caminho do programa, tem de terminar em vssadmin.exe. O cifrão no fim significa 'termina aqui', e o `(?i)` no começo manda ignorar maiúsculas. O vssadmin é a ferramenta do próprio Windows que administra as cópias de sombra. Na segunda, a linha de comando tem de conter 'delete shadows'; o `\s+` aceita um ou mais espaços entre as palavras. A `description` é o texto do alerta, e o bloco `mitre` associa a técnica T1490. Agora a regra de baixo, a 100211, que é a parte esperta. O `if_sid` com 100210 faz dela uma filha da primeira: ela só é avaliada quando a 100210 já casou. As condições são a conta svc-backup, a conta de serviço do programa de *backup*, a cópia de segurança, e a opção `/oldest` no comando, que apaga só a cópia mais antiga. E o nível é 0, que no Wazuh não gera alerta. Então, quando é o *backup* trabalhando, a filha vence e nada sai. É assim que se escreve uma exceção. Do lado direito, o resumo. O decodificador extrai os campos e a regra decide. Regras próprias usam ids de 100000 a 120000 e níveis de 0 a 15. E `frequency` e `timeframe` fazem correlação por repetição, como 20 falhas em 60 segundos. Por fim, o Sigma: um formato aberto para escrever a mesma lógica uma vez só e converter para vários SIEMs. SIEM vem de Security Information and Event Management, gerenciamento de informações e eventos de segurança. É a central que junta e cruza os registros de todos os sistemas, e cada fabricante tem a sua linguagem de regras. Regra escrita. Será que ela funciona?"

**Slide 11 — Laboratório: teste no wazuh-logtest (15:35–18:10)**
Objetivo: provar, antes de publicar, que a regra dispara no ataque emulado e fica quieta no *backup*. Responde a "a regra dispara de verdade?".
Na tela (terminal do gerenciador Wazuh do laboratório; clicar em "▶ Próximo comando" cinco vezes):
1. O grep conta as regras de local_rules.xml: saída 2.
2. sudo /var/ossec/bin/wazuh-logtest: "Starting wazuh-logtest v4.14.10".
3. Evento 1: vssadmin.exe delete shadows /all /quiet no SRV-ERP-01.
4. Evento 2: vssadmin.exe delete shadows /for=D: /oldest /quiet no SRV-ARQ-01, conta svc-backup.
5. Evento 3: atualiza.exe delete shadows /all /quiet, com originalFileName VSSADMIN.EXE.
Fala: "Hora de testar, antes de publicar. A gente está no terminal do gerenciador Wazuh do laboratório, um Linux. No primeiro comando, o `sudo` executa como administrador; o `grep` procura um texto num arquivo; o `-c` pede só a contagem; e o texto procurado é a abertura de uma regra, no local_rules.xml. Resposta: 2, as nossas duas regras. O segundo comando abre o wazuh-logtest, que é um simulador. Ele passa um evento pelos decodificadores, que separam o texto em campos, e pelas regras, e mostra o resultado, sem gerar alerta de verdade. É o ensaio antes da estreia. Cada linha que a gente cola é um evento do Sysmon em JSON, de JavaScript Object Notation, notação de objetos do JavaScript. É só um formato de texto com pares de nome e valor. Leia comigo o evento 1: eventID 1, criação de processo; computer, SRV-ERP-01, que é o servidor do ERP; image, o vssadmin.exe; e commandLine com `delete shadows /all /quiet`, apagar todas as cópias, sem perguntar. É a emulação autorizada do Bruno no ERP. A resposta vem em três fases. A fase 1 é uma pré-leitura. Na fase 2, o decodificador windows_eventchannel extrai os campos, como a imagem. Na fase 3 entram as regras: id 100210, nível 12, a técnica T1490, a tática Impact e a frase 'Alert to be generated', ou seja, um alerta seria gerado. Tática, no ATT&CK, é o objetivo do atacante naquele momento; aqui, causar impacto. O evento 2 é a rotina de *backup*: no SRV-ARQ-01, o servidor de arquivos, conta svc-backup, com `/for=D:` e `/oldest`, só a cópia mais antiga do disco D. A fase 3 mostra a 100211, com nível 0, e nenhum alerta é gerado. Perfeito. Agora o evento 3, que é a surpresa. É a mesma técnica, só que com o vssadmin copiado e renomeado para atualiza.exe. A imagem não termina mais em vssadmin.exe, e o evento cai só na regra-base 61603 do Wazuh, 'Process creation', de nível 0. Isso é um falso negativo, um ataque que passou sem alerta. Ainda bem que a gente achou no teste, e não no incidente. Mas olha o campo originalFileName: ainda diz VSSADMIN.EXE. Ele vem dos metadados gravados dentro do executável, que não mudam quando o arquivo é renomeado. É como trocar o crachá e esquecer da digital. A linha amarela registra o ajuste: comparar esse campo, e não o caminho."
Atenção: o terminal é simulado. As linhas iniciadas por # são anotações do laboratório, não saída do Wazuh. No Wazuh real, eventos do Windows colados no logtest precisam estar no formato do EventChannel. "⏭ Executar tudo" roda o roteiro inteiro e "⟲ Reiniciar" limpa a tela.
Conclusão: "Uma regra só é confiável depois de testada com o ataque e com o legítimo, e o teste pode revelar o falso negativo antes do invasor."
[Tela: gravação do laboratório do slide 11]

**Slide 12 — Falso positivo, falso negativo e ajuste (18:10–19:10)**
Fala: "Agora os números do problema. Em 30 dias, a regra 100210 gerou 252 alertas. Vamos separar. 240 vieram do *backup* do SRV-ARQ-01, oito por dia. 2 vieram de limpeza manual do Caio Mendes, administrador da sede, no ERP. E 10 vieram das emulações do Bruno, 4 no servidor de arquivos e 6 no ERP. Duas medidas avaliam uma regra. A precisão responde: dos alertas, quantos eram ataque? 10 em 252, cerca de 4%. De cada 100 vezes que o alarme tocou, só 4 eram de verdade. Por isso a Luiza parou de ler. A sensibilidade responde: dos ataques, quantos viraram alerta? 10 em 10, 100%. Agora compara dois ajustes. Com a exceção específica, sobram 12 alertas, precisão de 83,3% e sensibilidade de 100%. Com a exceção ampla, ignorando o servidor inteiro, sobram 8 alertas, e a precisão é de 75%. Só que a sensibilidade cai para 60%, porque os 4 ataques naquele servidor deixam de alertar. Qual das duas você escolheria?"

**Slide 13 — Laboratório: ajustar o falso positivo sem cegar o SOC (19:10–20:40)**
Objetivo: escolher a exceção que corta o ruído sem perder ataques. Responde a "sem afogar o SOC".
Na tela (painel com a aparência do Wazuh, módulo Threat Hunting):
1. Ler a versão "Sem exceção", que abre selecionada.
2. Clicar em "Exceção específica (100211)".
3. Clicar em "Exceção ampla (SRV-ARQ-01)".
Fala: "Vamos ver essas três versões no painel, que imita o módulo Threat Hunting do Wazuh, a tela de pesquisa de alertas. Threat Hunting é caça a ameaças, em inglês. Na barra de busca está o filtro `rule.id:100210`, em DQL, de Dashboards Query Language, a linguagem de consulta do painel: campo, dois-pontos, valor. Os seis indicadores mostram alertas, verdadeiros, falsos positivos, ataques perdidos, precisão e sensibilidade. E a tabela agrupa os alertas por agente, que é a máquina, por usuário e por linha de comando, com a classificação que o SOC deu. Sem exceção: 252 alertas, 242 falsos positivos, precisão de 4,0%. É a fila que fez a Luiza desistir de ler. Clico na exceção específica. Lembra da regra filha, a 100211? É ela trabalhando. A linha dos 240 alertas do svc-backup fica riscada, suprimida, e os indicadores mostram 12 alertas, 10 verdadeiros, precisão de 83,3% e sensibilidade de 100%. Os 2 que sobram são as limpezas manuais do Caio. Esses pedem uma conversa com a TI, a área de tecnologia da informação, e não outra exceção. Agora a exceção ampla. A fila cai para 8 e parece ainda melhor, né? Mas olha a linha dos 4 ataques emulados no SRV-ARQ-01: riscada, com a classificação 'ataque perdido'. A sensibilidade cai para 60%. É desligar o alarme da casa inteira porque o gato dispara o sensor da sala."
Atenção: o painel imita o Wazuh, mas é uma simulação com os números do exemplo do texto base. Os comandos da tabela são registros do Sysmon vistos pelo defensor.
Conclusão: "A exceção específica leva a precisão de 4,0% a 83,3% e mantém todos os ataques; a ampla limpa a fila e cega o SOC."
[Tela: gravação do laboratório do slide 13]

**Slide 14 — Laboratório: uma regra desligada é um ataque que passa (20:40–23:00)**
Objetivo: ver, na plataforma, a diferença entre telemetria que chega e regra que dispara. Responde a "a regra precisa estar ativa e testada".
Na tela (simulador da disciplina, aberto na aba Cenários, já reiniciado, com a R3 desligada):
1. No cartão "Abuso da API do app", clicar em "Iniciar cenário" e esperar os quatro passos, cerca de 30 segundos.
2. Abrir a aba "Regras do CEP", marcar "R3 · Token lendo fichas de muitos alunos diferentes (BOLA)" e ler a lógica embaixo dela.
3. Voltar a "Cenários" e clicar em "Repetir com as fontes e regras atuais".
4. Abrir a aba "SOC" e clicar em "Investigar" no alerta da R3.
Fala: "Agora o simulador da disciplina, com a regra R3 desligada. R3 é só o número dela na lista de regras do simulador, assim como a R2, que aparece daqui a pouco. Inicio o cenário 'Abuso da API do app'. API é Application Programming Interface, interface de programação de aplicações. Na prática, é a porta pela qual o aplicativo do celular conversa com os servidores. São quatro passos: 2.000 tentativas de *login* com senhas vazadas, aquelas que já apareceram em vazamentos de outros *sites*; 14 contas que entram; e, em dois momentos, a leitura de fichas de outros alunos, trocando o id na URL. URL vem de Uniform Resource Locator, localizador uniforme de recursos, e é o endereço do pedido, como o que aparece na barra do navegador. Essa falha se chama BOLA, de Broken Object Level Authorization, uma autorização quebrada no nível do objeto. Traduzindo: o sistema confere se você está logado, mas não confere se aquela ficha é sua. É a academia que olha a sua carteirinha na entrada e depois deixa você abrir o armário de qualquer um. Embaixo de cada passo aparecem a técnica, a fonte e a regra. O primeiro fica 'detectado' pela R2, uma regra de correlação: muitas falhas seguidas de sucesso, da mesma origem. Os outros ficam amarelos, 'visto nos logs, sem alerta'. *Log* é o registro, a anotação do que aconteceu. E o *log* do API *gateway*, a porta de entrada de todos os pedidos, está ligado, mas a R3 está desligada. Vou na aba Regras do CEP. Aqui CEP não é o do correio: é Complex Event Processing, processamento de eventos complexos, o motor que lê os eventos em sequência e aplica as regras em tempo real. Marco a R3 e leio a lógica. Ela trabalha por *token*, o crachá digital que o aplicativo recebe depois do *login*. Conta quantos alunos diferentes aquele *token* leu em um minuto e alerta acima de 20, quando o aluno lido não é o dono do *token*. Isso é comportamento, e não assinatura. Repito o cenário, e os dois passos de leitura viram 'detectado'. No SOC, a investigação mostra a lógica da regra e a linha do tempo correlacionada."
Atenção: o simulador roda em tempo acelerado (1 s = 15 s), e o alerta chega alguns segundos depois do passo, porque a regra precisa correlacionar. O passo "14 contas entram" continua amarelo, porque nenhuma regra o cobre; é uma lacuna para a reunião *purple*, em que Red Team e Blue Team revisam juntos o exercício. Se algo travar, usar "Reiniciar", no topo, e repetir os passos.
Conclusão: "A fonte ligada não basta: a regra precisa existir, estar ativa e ter sido testada."
[Tela: gravação do laboratório do slide 14, no simulador]

**Slide 15 — De volta ao problema (23:00–23:45)**
Fala: "Então, de volta ao Rafael e à pergunta lá do começo. A lista de 5 mil *hashes* entra, mas não sozinha. A assinatura exata pega a cópia conhecida, e a YARA v2 pega a variante sem acusar o *briefing*. O comportamento, na regra 100210, vigia a técnica de apagar as cópias de sombra, e o teste mostrou que ela deve olhar o nome original do arquivo. O ajuste com a exceção 100211 corta 240 falsos positivos e mantém os 10 ataques. E, na plataforma, a R3 só alertou depois de ligada e retestada. Respondendo à pergunta da aula: a Rede Tatame combina assinaturas para o que já é conhecido, comportamento para as técnicas e correlação para juntar pistas fracas, e testa e ajusta cada regra medindo precisão e sensibilidade."

**Slides 16 a 18 — Pontos-chave, referências e encerramento (23:45–24:05)**
Fala: "Para levar: assinaturas reconhecem o conhecido; o comportamento mira a técnica; regras e correlação dão contexto; e toda regra é testada e ajustada sem cegar o SOC. Mas e o ataque que nenhuma regra previu? Na próxima aula, a gente sai à caça de ameaças, a partir de hipóteses, consultas e análise de anomalias. Obrigado pela companhia, e até lá!"

[Envato: "security analyst alerts screen", "code on screen dark", "server room blue light". Slides de apoio: tabela do slide 4, código do slide 10 e indicadores do slide 13.]

## Aula 11 — Caça a ameaças: hipóteses, consultas e análise de anomalias

### Texto base

As regras de detecção encontram o que alguém já previu. Um adversário que usa uma ferramenta legítima, instalada com uma conta válida, pode passar semanas sem disparar nenhum alerta. Segundo o relatório M-Trends 2024, da Mandiant, a mediana global de permanência de invasores antes da descoberta (*dwell time*) foi de 10 dias em 2023, e muitos casos ficam bem acima da mediana. A caça a ameaças existe para encurtar esse período: em vez de esperar o alerta, a equipe vai atrás do adversário.

#### Comprometimento presumido e tipos de caça

Caça a ameaças (*threat hunting*) é a busca proativa e iterativa por atividade maliciosa que escapou dos controles automatizados. Ela parte do **comprometimento presumido** (*assume breach*): o caçador supõe que o adversário já está no ambiente e procura evidências disso. A caça não substitui o SOC; ela cobre o que as regras ainda não veem e devolve regras novas para a engenharia de detecção estudada na Aula 10.

Costuma-se distinguir três abordagens, que se combinam na prática:

- **orientada por hipótese**: parte de uma técnica do MITRE ATT&CK que um adversário usaria no ambiente;
- **orientada por indicadores**: procura endereços IP, domínios ou *hashes* citados em um relatório recente;
- **situacional ou por anomalia**: parte dos ativos mais críticos ou do que foge do comportamento normal.

A inteligência de ameaças, estudada na Unidade 1, entra aqui como matéria-prima. Do relatório sobre um grupo como o fictício Cobalto Austral, o caçador aproveita principalmente o comportamento descrito, por exemplo, o uso de ferramentas de acesso remoto (T1219) e a cópia de dados para armazenamento externo (T1567.002). Pela Pirâmide da Dor, proposta por David Bianco em 2013, *hashes* e IPs são trocados pelo adversário em minutos, enquanto o comportamento é caro de mudar.

[Imagem 1 — Ciclo da caça orientada por hipótese: origens (inteligência, ATT&CK, Red Team, anomalias) → hipótese → consulta → investigação → incidente e detecção nova → próxima hipótese. Texto alternativo: "Diagrama circular do ciclo de caça a ameaças, da hipótese à detecção nova". Pode ser recriado pela equipe.]

#### A hipótese testável

Uma boa hipótese é **específica e testável**: diz o que se procura, onde procurar, o que conta como evidência e o que a descartaria. Na Rede Tatame, a hipótese H-11 ficou assim: "um adversário usa uma ferramenta de acesso remoto não aprovada para manter contato periódico com a internet e tirar dados da sede". Onde olhar: processos registrados pelo EDR e pelo Sysmon, conexões registradas pelo Zeek, volume de saída por máquina e a base de mudanças da TI. Evidência: programa raro, conexões em intervalos regulares e saída acima do normal, sem chamado de mudança. Uma hipótese que não pode ser provada nem descartada com os dados disponíveis ainda não está pronta para a caça, mas já revela uma lacuna de coleta.

#### Consultas: empilhar e pivotar

A caça acontece onde os dados estão. No Security Onion, a tela **Hunt** pesquisa alertas, eventos do Sysmon e os registros do Zeek (`conn`, `dns`, `http`) com uma linguagem que combina filtros e agrupamentos, como `event.dataset:conn | groupby destination.ip`. No Wazuh, o painel aceita consultas DQL ou Lucene sobre os eventos dos agentes.

Duas técnicas de consulta sustentam a maior parte das caças. O **empilhamento** (*stacking*) conta em quantas máquinas cada valor aparece e ordena do mais raro para o mais comum: o programa oficial de suporte aparece em quase todas as máquinas, e o que está na cauda longa merece atenção. O **pivô** transforma um achado no filtro da próxima consulta: do programa raro ao endereço que ele contata, do endereço à linha do tempo do servidor.

[Imagem 2 — Captura de tela da tela Hunt do Security Onion com uma consulta agrupada por `process.name` e a contagem de máquinas por programa. Texto alternativo: "Tela Hunt do Security Onion mostrando o empilhamento de processos por número de máquinas". Captura própria em laboratório; o Security Onion é software livre.]

#### *Baseline* e anomalia com estatística simples

O *baseline* é o comportamento normal de uma máquina, conta ou serviço em um período de referência. Com ele, é possível perguntar se o valor de hoje é estranho. A medida mais simples é o ***z-score***, que indica quantos desvios-padrão o valor observado está acima da média: z = (x − média) ÷ desvio-padrão. Um limiar comum é z maior que 3.

A média e o desvio-padrão, porém, são sensíveis a dias atípicos. Se um dia de *backup* entra no período de referência, o desvio cresce e a anomalia real some. Uma alternativa robusta usa a **mediana** e o **MAD** (desvio absoluto mediano): z robusto = 0,6745 × (x − mediana) ÷ MAD.

Para conexões, a pergunta muda: o programa fala com a internet em intervalos regulares demais? Esse padrão, chamado **batimento** (*beaconing*), é típico de ferramentas automáticas. O **coeficiente de variação** dos intervalos, cv = desvio-padrão ÷ média, fica perto de zero quando um programa conecta a cada cinco minutos e perto de um quando uma pessoa navega. Ferramentas abertas, como o RITA, aplicam essa ideia aos registros do Zeek.

[Imagem 3 — Gráfico de barras com 14 dias de volume de saída de um servidor, a faixa de média ± 3 desvios-padrão e o último dia muito acima da faixa. Texto alternativo: "Gráfico de baseline de tráfego de saída com um dia anômalo acima do limiar". Pode ser recriado pela equipe.]

Anomalia não é prova de ataque. Ela indica onde olhar; o contexto decide. Na caça H-11, um notebook da TI também passou do limiar, mas tinha uma mudança aprovada que explicava o tráfego.

#### Exemplo numérico

Um servidor enviou para a internet, em sete dias, 180, 200, 220, 190, 210, 200 e 200 MB. A média é 1.400 ÷ 7 = 200 MB. A soma dos quadrados dos desvios é 400 + 0 + 400 + 100 + 100 + 0 + 0 = 1.000, e o desvio-padrão amostral é √(1.000 ÷ 6) ≈ 12,91 MB. Se hoje saíram 260 MB, z = 60 ÷ 12,91 ≈ 4,65: anomalia pelo limiar 3. Agora inclua no *baseline* um dia de *backup* de 600 MB. A média sobe para 250 MB, o desvio para cerca de 141,9 MB e o z de 260 MB cai para 0,07: a anomalia desaparece. Com mediana 200 e MAD 10, o z robusto vale 0,6745 × 60 ÷ 10 ≈ 4,05, com ou sem o *backup*.

#### Da descoberta à detecção

Toda caça termina com entregas. Se a hipótese se confirma, abre-se um incidente, tema da Unidade 4. Em qualquer caso, a caça devolve detecções novas, consultas documentadas e lacunas de coleta. Na Rede Tatame, a caça H-11 levou a ligar a fonte de saída de rede, ativar as regras de acesso remoto não aprovado e de saída volumosa e propor uma regra de batimento.

[Imagem 4 — Pirâmide da Dor de David Bianco com seis camadas, de *hashes* (base) a TTPs (topo), em cores do verde ao vermelho. Texto alternativo: "Pirâmide da Dor com os tipos de indicador e o custo crescente para o adversário". Recriar a partir do texto original de Bianco (2013).]

#### Pausa para reflexão

> Uma caçadora testou durante uma semana a hipótese "contas válidas estão entrando na VPN de madrugada, fora do horário dos donos" (T1078). Ela consultou 30 dias de autenticação e não achou nenhum caso suspeito, e o gestor concluiu que a semana foi perdida.
>
> 1. A hipótese era específica e testável? Que dados a provariam ou a descartariam?
> 2. O que a caçadora pode entregar mesmo sem ter achado um invasor?
> 3. Que *baseline* e que limiar você usaria para transformar essa caça em uma regra?
>
> **Desafio prático:** escreva a hipótese no formato da H-11 (hipótese, onde olhar, evidência, o que a descarta) e uma consulta que a teste.

#### Pontos-chave

- A caça parte do comprometimento presumido e de uma hipótese específica e testável.
- Consultas empilham dados para achar o raro e pivotam de um achado ao próximo.
- *Baseline*, *z-score*, mediana/MAD e coeficiente de variação revelam muitas anomalias.
- Anomalia indica onde olhar; o contexto diz se é ataque.
- O melhor resultado de uma caça é uma detecção nova.

### Referências da aula

BEJTLICH, Richard. *The practice of network security monitoring*: understanding incident detection and response. San Francisco: No Starch Press, 2013.

BIANCO, David J. The pyramid of pain. *Enterprise Detection & Response*, mar. 2013. Disponível em: <https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html>. Acesso em: 22 nov. 2026.

MANDIANT. *M-Trends 2024*: special report. [*S. l.*]: Google Cloud, 2024.

MITRE. *T1219*: remote access tools. MITRE ATT&CK. Disponível em: <https://attack.mitre.org/techniques/T1219/>. Acesso em: 22 nov. 2026.

SANDERS, Chris; SMITH, Jason. *Applied network security monitoring*: collection, detection, and analysis. Waltham: Syngress, 2013.

SECURITY ONION SOLUTIONS. *Security Onion documentation*. Disponível em: <https://docs.securityonion.net/>. Acesso em: 22 nov. 2026.

### Roteiro da Videoaula 11 — "O servidor que liga para fora a cada cinco minutos"

Duração-alvo: 20 a 30 minutos. Deck: unidade_3/slides/aula11.html (22 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:25)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa unidade, agora com a aula de caça a ameaças. Até aqui, a defesa ficou esperando o alerta tocar. Hoje a gente inverte a postura: o analista sai procurando o invasor antes de qualquer alarme. Olhando o sumário, o caminho é este: a gente sai do problema, monta uma hipótese, faz consultas nos dados, usa um pouco de estatística simples e, no fim, chega a regras novas."

**Slide 3 — O problema de hoje na Rede Tatame (0:25–1:55)**
Fala: "A gente sempre começa pela pergunta da aula, que está no quadro amarelo: como encontrar um invasor que já está dentro e que nenhuma regra apontou? Agora o cenário. Terça-feira, 17 de novembro. A Luiza Ferraz é analista nível 2 do SOC e recebe um relatório do setor. SOC é a sigla de Security Operations Center, o centro de operações de segurança. É a central de monitoramento da empresa. Ele conta como age o Grupo Cobalto Austral, o adversário fictício da disciplina. Primeiro, o grupo instala ferramentas legítimas de acesso remoto, aqueles programas de suporte que controlam um computador à distância. Dias depois, copia dados para um armazenamento externo. E na Rede Tatame? As regras que veriam isso, a R8 e a R9, estão desligadas. R8 e R9 são só os números delas na lista de regras da plataforma. Pior: a saída de rede, que é o tráfego que vai de dentro para a internet, nem é coletada. Resultado: nenhum alerta tocou. Olha o mapa à direita. O SRV-ERP-01 está em vermelho, e o caminho em destaque vai dele para a internet. Esse nome é a etiqueta da máquina: SRV de servidor, e ERP do sistema que roda nele. ERP vem de Enterprise Resource Planning, planejamento de recursos da empresa. Na prática, é o sistema de gestão, onde ficam o financeiro e os cadastros. Silêncio no painel quer dizer que está tudo bem? Ou só que ninguém está olhando para o lugar certo?"
[Take de apoio: analista diante de gráficos em tela escura, à noite — Envato]

**Slide 4 — Caça a ameaças: procurar antes do alerta (1:55–3:20)**
Fala: "É para responder a isso que existe a caça a ameaças. Ela é a busca proativa e iterativa por atividade que escapou dos controles automáticos. Proativa, porque ninguém fica esperando o alerta. Iterativa, porque acontece em rodadas, e cada resposta puxa a próxima pergunta. O ponto de partida tem nome: comprometimento presumido. O caçador supõe que o adversário já entrou e vai atrás da prova. É como o segurança que, em vez de esperar o alarme, faz a ronda. Existem três jeitos de começar essa ronda. A caça orientada por hipótese parte de uma técnica do MITRE ATT&CK. MITRE é uma organização americana sem fins lucrativos. E ATT&CK é a sigla de Adversarial Tactics, Techniques, and Common Knowledge, táticas, técnicas e conhecimento comum do adversário. Na prática, é o catálogo público de como os atacantes agem. A orientada por indicadores procura pistas concretas tiradas de um relatório: endereços IP, domínios e *hashes*. IP vem de Internet Protocol, e o endereço IP é o número que identifica cada máquina na rede. Domínio é o nome de um *site*. E *hash* é a impressão digital de um arquivo. E a situacional parte do que é mais crítico na empresa, ou do que foge do normal. Só um aviso: a caça não substitui o SOC. Ela cobre o que as regras ainda não veem e devolve regras novas. Beleza. E por onde a Luiza começa?"

**Slide 5 — Uma boa hipótese é específica e testável (3:20–4:55)**
Fala: "Ela começa pelo relatório. Mas repara no que ela aproveita dele: o comportamento, e não os endereços. No ATT&CK, cada técnica tem um código que começa com T. A T1219 é o uso de ferramentas de acesso remoto. A T1567.002 é a cópia de dados para armazenamento na nuvem, isto é, em computadores de terceiros, acessados pela internet. E aquele número depois do ponto? Ele indica uma subtécnica, uma variação mais específica. Agora olha o cartão da H-11, a hipótese desta caça. Ele tem quatro partes. A hipótese diz o que a gente procura. 'Onde olhar' lista os dados, e são quatro. Os processos, isto é, os programas em execução, registrados pelo EDR e pelo Sysmon, as ferramentas que vigiam as máquinas. EDR quer dizer Endpoint Detection and Response, detecção e resposta no *endpoint*. *Endpoint* é a ponta da rede: o notebook, o servidor. Então o EDR é um vigia instalado em cada máquina, que observa o que acontece nela e pode reagir. E o Sysmon é um monitor gratuito da Microsoft, que anota cada programa que roda. As conexões registradas pelo Zeek, o sensor de rede. O volume de saída. E a base de mudanças, que é o cadastro do que a TI, a área de tecnologia da informação, aprovou instalar ou alterar. Depois vem 'Evidência', que diz o que confirma a hipótese. E 'Descarta se', que diz o que a derruba. Guarda esta regra: se não dá para provar nem descartar com dados, a hipótese ainda não está pronta. Com a hipótese na mão, vamos ver o caminho inteiro?"

**Slide 6 — Laboratório: o ciclo da caça orientada por hipótese (4:55–6:40)**
Objetivo: mostrar o caminho completo da caça H-11, da origem da hipótese às regras novas.
Na tela:
1. Ao abrir o slide, o passo "1 · Origens" já está na tela (contador 1 / 6), com as quatro fontes da esquerda acesas.
2. Clicar em "▶ Avançar" para "2 · Hipótese H-11" e "3 · Consultar".
3. Avançar para "4 · Investigar" e "5 · Incidente", em que o nó Incidente fica vermelho.
4. Avançar para "6 · Detecção nova", com as linhas verdes voltando para a hipótese.
Fala: "Vamos percorrer juntos o ciclo da caça. No passo 1, as origens. Uma hipótese nasce de quatro lugares. Da inteligência de ameaças, que são os relatórios sobre adversários. Das técnicas do ATT&CK que não têm cobertura de regra. Dos achados do Red Team, o time que simula ataques. E das anomalias. Hoje, a nossa vem do relatório e da T1219, com a R8 desligada. Avanço para a hipótese H-11 e depois para o passo 3, consultar. Repara nos pontos que correm pelas linhas: eles mostram o caminho de cada etapa. Na consulta, a Luiza empilha 30 dias de processos das 149 máquinas. Empilhar é contar em quantas máquinas cada programa aparece. Ela também analisa as conexões em Python. No passo 4, investigar, entra o contexto, e é ele que separa o legítimo do suspeito. As máquinas da TI têm uma mudança aprovada, a MUD-5521. Esse código é só o número do registro na base de mudanças. Já no SRV-ERP-01 a história é outra. O ConectaJá foi instalado como serviço, isto é, para rodar sozinho em segundo plano, às 02:22 de 13/11. E ele bate a cada 300 segundos em 198.51.100.77, um endereço lá fora, na internet. Bater, aqui, é fazer uma conexão curta só para avisar 'estou aqui'. O passo 5 abre o incidente, e o nó fica vermelho, porque 2,8 GB saíram em 16/11. GB é gigabyte, a medida do tamanho dos dados, a mesma do plano do seu celular. E o passo 6 fecha o ciclo: devolve ao SOC a fonte ligada, a R8, a R9 e uma regra de batimento. O que a Luiza achou na mão passa a ser vigiado por regra."
Atenção: prefira os cliques manuais; o botão "⏯ Auto" avança sozinho, e o "◀" volta um passo.
Conclusão: "Toda caça devolve alguma coisa à detecção, mesmo quando não acha nada."
[Tela: gravação do laboratório do slide 6]

**Slide 7 — Consultas no Security Onion e no Wazuh (6:40–8:05)**
Fala: "E onde a caça acontece, na prática? Onde os dados estão. No Security Onion, a plataforma que monitora a rede, existe uma tela chamada Hunt, que é caça, em inglês. Ela pesquisa alertas, eventos do Sysmon e registros do Zeek. Vamos ler o exemplo do slide em duas partes. Antes da barra vertical vem o filtro: 'event.dataset:conn' pede só os registros de conexão. Depois da barra vem o que fazer com o resultado: 'groupby destination.ip' agrupa por endereço de destino e conta. O resultado é uma lista: cada endereço e quantas vezes ele apareceu. No Wazuh, a plataforma que monitora as máquinas, o painel aceita duas linguagens de consulta, DQL ou Lucene. DQL vem de Dashboards Query Language, a linguagem de consulta do painel. E Lucene é só o nome de outra linguagem de busca. As duas seguem o mesmo formato: campo, dois-pontos, valor. Agora, duas técnicas que sustentam a maior parte das caças. A primeira é o empilhamento. Ele conta em quantas máquinas cada valor aparece. O comum vai para o topo, o raro fica lá embaixo, na cauda longa, e é ali que o caçador olha. A segunda é o pivô, que transforma um achado no filtro da próxima consulta. Achei um programa estranho? Agora eu pergunto para onde ele se conecta. É puxar o fio da meada. Vamos puxar esse fio?"

**Slide 8 — Laboratório: empilhar, pivotar e montar a linha do tempo (8:05–11:00)**
Objetivo: testar a H-11 com consultas, das 149 máquinas da sede até um único servidor.
Na tela (console "Security Onion · Hunt"; a busca 1 roda sozinha ao abrir o slide):
1. Ler o resultado de "1. Empilhar acesso remoto".
2. Clicar em "2. Para onde se conectam? (Zeek)".
3. Clicar em "3. Linha do tempo no SRV-ERP-01".
4. Clicar em "4. Saída diária do ERP (baseline)".
5. Clicar em "5. Máquinas da TI: há mudança aprovada?", no grupo Contexto.
Fala: "Este é o console Hunt, com cinco buscas prontas. A busca 1 já rodou, então lê a consulta comigo. O `event.category:process` pede eventos de processo. O `AND` exige também que o nome do programa seja um dos três entre parênteses, separados por `OR`, que é 'ou'. E, depois da barra, o `groupby` agrupa por programa e por máquina. Isso é o empilhamento. Olha o resultado. O suporte_ti.exe, que é o oficial, está em 145 máquinas, 97,3%. O remotodesk.exe, em 3. E o conectaja.exe, em uma só, 0,7%. Uma em 149. Pensa assim: se quase todo mundo usa o mesmo programa de suporte e um servidor sozinho usa outro, é ali que vale a pena olhar. Na busca 2, a gente pivota para a rede. A consulta filtra os registros de conexão do Zeek desses dois programas e agrupa por máquina, endereço de destino e nome consultado no DNS. DNS quer dizer Domain Name System, sistema de nomes de domínio. É a lista telefônica da rede: o programa dá o nome de um *site*, e o DNS devolve o endereço IP. As máquinas da TI falam com relay.remotodesk.example.com poucas vezes. Já o SRV-ERP-01 fala direto com 198.51.100.77, sem consulta DNS, 1.152 vezes em quatro dias. Ou seja, o programa já trazia o endereço anotado, sem perguntar o nome a ninguém. Faz a conta: 288 por dia, uma a cada cinco minutos. O gráfico de barras ali é o histograma, e as barras destacadas no fim são esses dias. A busca 3 monta a linha do tempo. O filtro pega só o SRV-ERP-01, entre 02:10 e 02:30 de 13/11, e o `sortby` ordena por horário. Vamos linha por linha. Às 02:17:12, o evento 4624, um *logon* com sucesso, do tipo 10, que é área de trabalho remota, da carla.dias. Depois, o Sysmon registra o PowerShell, o terminal de comandos do Windows. Em seguida, o evento 11, arquivo criado, com o ConectaJa.exe. Depois o evento 7045, serviço instalado, 'ConectaJa Update', com início automático. E a primeira conexão, às 02:22:33. Tudo isso em pouco mais de cinco minutos, de madrugada. A última coluna traz as técnicas do ATT&CK. A busca 4 é o *baseline*, o padrão normal. Ela pega as conexões do ERP, tira os destinos internos com o `NOT` e soma os *bytes* de saída por dia. *Byte* é a unidade de tamanho dos dados. MB é megabyte, e mil megabytes dão mais ou menos um gigabyte. A saída fica em torno de 200 MB até o dia 15. No dia 16, 3.010 MB, cerca de 2,8 GB acima. Para fechar, a busca 5. *Lookup* é consulta, em inglês. O `lookup` vai buscar em outra tabela e cruza as máquinas da TI com a base de mudanças: todas têm a MUD-5521 aprovada, pedida pelo Caio Mendes, o administrador da sede."
Atenção: o texto da consulta é digitado aos poucos antes do resultado; espere a tabela completar e a nota aparecer. A sintaxe imita a do Hunt; os dados são da Rede Tatame, fictícios.
Conclusão: "O raro só vira suspeito quando o contexto não explica. E no SRV-ERP-01, nada explica."
[Tela: gravação do laboratório do slide 8]

**Slide 9 — *Baseline*, anomalia e batimento com estatística simples (11:00–12:20)**
Fala: "Agora a estatística, e sem susto. O *baseline* é o comportamento normal num período de referência. Para saber se hoje fugiu do normal, a gente usa duas contas. A média, que é o valor típico. E o desvio-padrão, que mostra o quanto os dias costumam variar em torno dela. O *z-score* junta as duas: ele diz quantos desvios-padrão o valor de hoje está acima da média, e o limiar usual é 3. É como contar quantos passos o dia de hoje deu para longe do normal. Só que a média tem um defeito: ela é sensível a valores extremos. É como a média salarial de um bar quando entra um bilionário. Por isso existe a versão robusta. Ela usa a mediana, o valor do meio quando a gente ordena os dias, e o MAD, de median absolute deviation, desvio absoluto mediano, que mede a variação em torno da mediana. E para conexões? Aí a gente mede o batimento, aquela conexão que se repete em intervalos iguais. A medida é o coeficiente de variação dos intervalos, que a gente abrevia como cv: o desvio dividido pela média. Perto de zero, os intervalos são quase idênticos, o que sugere um programa. Perto de um, são irregulares, o que sugere uma pessoa. E lembra: a anomalia diz onde olhar, e o contexto diz o que ela é."

**Slide 10 — Antes do código: onde achar e como instalar (12:20–13:10)**
Fala: "O próximo laboratório tem código, e a gente vai fazer junto. O que você precisa? O VS Code, de Visual Studio Code, o editor de código gratuito da Microsoft. A extensão Python da Microsoft. O Python 3.12. E o pandas 3.1.1, uma biblioteca para trabalhar com tabelas de dados. Tudo das fontes oficiais que estão na tabela. Um cuidado no PyPI. PyPI vem de Python Package Index, índice de pacotes do Python. É o repositório oficial, a prateleira de onde o instalador baixa os pacotes. Confere o nome pandas letra por letra, porque existem pacotes falsos com nomes parecidos. Confere também o *link* para o repositório pandas-dev no GitHub, o *site* onde os projetos de código ficam publicados. E a versão fica fixa no arquivo requirements.txt, para a caça dar o mesmo resultado em qualquer máquina."

**Slide 11 — Laboratório: a caça em Python, batimento e *baseline* (13:10–16:05)**
Objetivo: provar com números o que as consultas sugeriram: conexões regulares demais e saída fora do normal.
Na tela (VS Code em tela cheia, pasta caca-h11; o roteiro do laboratório abre com a tecla G ou com o botão "☰ Roteiro" da barra de status e fica fechado durante a gravação):
1. Clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto".
2. Abrir dados/conexoes_saida.csv no explorador e voltar a beacon.py, mostrando as linhas destacadas 4, 5, 9, 12 e 13.
3. Clicar em "▶ Procurar batimento".
4. Abrir baseline.py (linhas destacadas 4, 7, 10, 11 e 19) e dados/saida_diaria_mb.csv.
5. Clicar em "▶ Comparar com o baseline".
Fala: "Primeiro, o ambiente. Acompanha no terminal. O `python3 --version` mostra o Python 3.12.10. O `python3 -m venv .venv` cria um ambiente virtual, uma pasta com um Python separado só para este projeto. O `source .venv/bin/activate` liga esse ambiente, e o *prompt*, o texto antes do cursor, ganha o .venv entre parênteses. O `pip install -r requirements.txt` manda o pip, o instalador de pacotes, ler o arquivo de requisitos. Ele baixa o pandas 3.1.1 e as dependências, que são os pacotes de que o pandas precisa: numpy, python-dateutil e tzdata. O `pip list` confirma as versões. Agora os dados, que estão num arquivo CSV. CSV vem de comma-separated values, valores separados por vírgula. É uma tabela em texto, e as colunas aqui são quatro: horário, máquina, destino e *bytes*. Ele cobre uma hora da noite de domingo, 15/11, exportada do Security Onion. Vamos ao beacon.py. *Beacon* é farol, em inglês, e é o nome que a área dá a esse batimento regular. As linhas 4 e 5 definem as regras do jogo: pelo menos 10 conexões e coeficiente de variação, o cv, de até 0,10. A linha 9 é o coração do programa. Para cada par de máquina e destino, o `diff` calcula a diferença entre uma conexão e a anterior, em segundos. Isso é o intervalo. A linha 11 resume cada par, com a quantidade, a média e o desvio. A 12 divide o desvio pela média e obtém o cv. E a 13 decide se é batimento. Clico em 'Procurar batimento' e a gente lê a tabela. O SRV-ERP-01, em vermelho, tem 14 conexões, intervalo médio de 300,3 segundos, desvio de 2,5 e cv de 0,008. É um relógio. Nenhuma pessoa clica com essa pontualidade a noite inteira. O NB-TI-003, um notebook da TI, tem cv de 0,761, e o NB-ATD-012, um notebook do atendimento, de 0,931. Esses são pessoas usando o computador. Agora o baseline.py. A linha 4 fixa o limiar em 3. A linha 7 separa os 14 dias de referência do dia 16/11. As linhas 10 e 11 calculam o desvio amostral, aquele que divide por n menos 1, e o z: hoje menos a média, dividido pelo desvio. A 19 aplica o limiar. Abro o CSV de saída diária, com uma coluna por máquina, em megabytes, e clico em 'Comparar com o baseline'. O SRV-ERP-01 tem média de 200,1 MB, desvio de 9,2 e 3.010 MB no dia 16. O z dá 306,3, cerca de 2.810 MB acima da média. Lembra que o limiar é 3? Esse passou de cem vezes o limiar. O NB-TI-003 também passa do limiar, com z de 8,6, em amarelo. E o SRV-ARQ-01, o servidor de arquivos, fica em 1,2, normal."
Atenção: a preparação do ambiente é simulada e leva alguns segundos; a saída mostrada é a que os *scripts* produzem ao rodar de verdade com esses CSV. O pandas imprime números com ponto decimal.
Conclusão: "A estatística aponta duas máquinas. O contexto da busca 5 explica o NB-TI-003. O SRV-ERP-01 continua sem explicação, e é ali que está o invasor."
[Tela: gravação do laboratório do slide 11]

**Slide 12 — O *z-score* feito à mão (16:05–17:15)**
Fala: "O Python fez a conta. Mas você saberia fazer no papel? Vamos fazer à mão, com números redondos. Sete dias de saída: 180, 200, 220, 190, 210, 200 e 200 MB. Primeiro, a média. A soma dá 1.400; dividida por 7, dá 200. Segundo, o desvio de cada dia em relação à média: menos 20, zero, mais 20, menos 10, mais 10, zero e zero. Elevo cada um ao quadrado e somo: 400, mais 400, mais 100, mais 100, dá 1.000. Divido por 6, que é o número de dias menos um, e tiro a raiz quadrada. O desvio-padrão é 12,91. Terceiro, o z. Se hoje saíram 260 MB, são 60 acima da média. E 60 dividido por 12,91 dá cerca de 4,65. Passou de 3: anomalia. Agora vem o perigo. Imagina que um dia de *backup*, de 600 MB, entre no *baseline*. A média vai a 250, o desvio a 141,9, e o z cai para 0,07. A anomalia some. É o bilionário entrando no bar. Já com mediana 200 e MAD 10, o z robusto fica em 4,05, com ou sem o *backup*. Quer ver isso acontecendo na tela?"

**Slide 13 — Laboratório: quando o *baseline* engana (17:15–18:10)**
Objetivo: ver o limiar de 3 desvios em ação e o efeito de um dia atípico no *baseline*.
Na tela:
1. Ler os valores iniciais: saída de hoje 260 MB, limiar 3,0, média e desvio "200,0 ± 12,91 MB", z de 4,65 e z robusto de 4,05, ambos "anomalia".
2. Marcar "Incluir o dia de backup (600 MB) no baseline".
3. Desmarcar e arrastar "Saída de hoje (MB)" até 230.
Fala: "Esta calculadora mostra a mesma conta que a gente acabou de fazer. As barras cinzentas são os sete dias. A linha tracejada é a média. E a faixa azul vai de três desvios abaixo a três acima: é a zona do normal. Com 260 MB, o z é 4,65 e o z robusto, 4,05. Os dois marcam 'anomalia', e a barra de hoje está vermelha, porque passou do limiar. Agora marco a caixa do dia de *backup*. Olha o que acontece. Aparece uma barra amarela, a média vira 250, o desvio, 141,93, e o z dos mesmos 260 MB cai para 0,07, 'normal'. A faixa azul engoliu a anomalia. E o z robusto? Continua em 4,05, firme. Desmarco e arrasto a saída de hoje para 230 MB. O z é 2,32 e o robusto, 2,02. Ficou abaixo do limiar, e a barra fica verde."
Atenção: o controle do limiar também muda a faixa; com limiar 2, os 230 MB passam a ser anomalia.
Conclusão: "*Baseline* limpo e medida robusta evitam que o ruído esconda a anomalia."
[Tela: gravação do laboratório do slide 13]

**Slide 14 — Laboratório: 149 máquinas, três medidas (18:10–19:05)**
Objetivo: enxergar a anomalia em várias dimensões ao mesmo tempo.
Na tela:
1. Deixar a cena girar alguns segundos e depois arrastar para girar.
2. Clicar nos botões "Normais", "NB-TI-003" e "SRV-ERP-01", um por vez.
Fala: "Até aqui a gente olhou uma medida de cada vez. E se olhar todas juntas, com as máquinas da sede todas de uma vez? Cada esfera é uma máquina, e os três eixos são três medidas. O z da saída. A quantidade de destinos novos. E a regularidade das conexões, que é um menos o cv: quanto mais perto de um, mais parecido com um relógio. Aquela nuvem azul são 147 máquinas normais, todas juntinhas. Clico em NB-TI-003, e o quadro explica: z de 8,6, mas conexões irregulares e destino conhecido, coberto pela MUD-5521. Agora clico em SRV-ERP-01, e a esfera vermelha pulsa. Z de 306,3, destino novo sem DNS e batimento com cv de 0,008. Ela está longe da nuvem nos três eixos. Uma medida sozinha podia ser coincidência. As três juntas, não."
Atenção: a cena precisa de internet para carregar o three.js; as posições das esferas são ilustrativas.
Conclusão: "Quanto mais medidas concordam, mais forte é o indício."
[Tela: gravação do laboratório do slide 14]

**Slide 15 — Laboratório: a caça H-11 na plataforma, antes e depois das regras (19:05–20:35)**
Objetivo: ver por que a caça foi necessária: o dado existia, faltavam a fonte e as regras.
Na tela (simulador na aba Cenários, reiniciado com as fontes e regras padrão):
1. No cartão "Acesso remoto não aprovado e saída de dados", clicar em "Iniciar cenário" e esperar os três passos, cerca de 30 segundos.
2. Na aba Telemetria, ligar "Acesso a buckets e saída de rede".
3. Na aba Regras do CEP, ligar "R8 · Ferramenta de acesso remoto não aprovada" e "R9 · Saída volumosa para destino novo".
4. Voltar a Cenários e clicar em "Repetir com as fontes e regras atuais".
5. Opcional: na aba SOC, clicar em "Investigar" no alerta da R8 e depois em "Conter".
Fala: "Agora vamos ao simulador da disciplina, para ver por que a caça foi necessária. Inicio o cenário 'Acesso remoto não aprovado e saída de dados'. Na primeira rodada, a instalação do ConectaJá no SRV-ERP-01 e as conexões periódicas para 198.51.100.77 ficam amarelas, 'visto nos logs, sem alerta'. O que isso quer dizer? *Log* é o registro, a anotação do que aconteceu no sistema. Então o EDR, aquele vigia instalado em cada máquina, e o DNS registraram, mas nenhuma regra olhava. Já o envio de 2,8 GB fica vermelho, 'não detectado', porque a fonte de saída de rede está desligada. É exatamente o ponto cego que a caça cobriu. Dá para consertar? Dá. Na aba Telemetria, ligo a fonte 'Acesso a buckets e saída de rede'. *Bucket* é o nome das pastas de armazenamento na nuvem. Depois vou à aba Regras do CEP. Aqui CEP não é o do correio: é Complex Event Processing, processamento de eventos complexos, o motor que lê os eventos em sequência e aplica as regras em tempo real. Ligo a R8 e a R9, e repito o cenário. Agora o primeiro e o terceiro passos viram 'detectado'. E o segundo, o batimento? Continua amarelo. Não há regra para ele, e é essa a regra nova que a caça propõe. E tem mais: se eu conter o alerta da R8 a tempo, o envio aparece como 'interrompido pela contenção'."
Atenção: na velocidade padrão, "1 s = 15 s", o envio acontece cerca de 27 segundos após o início; para dar tempo de conter, troque a velocidade, no topo, para "1 s = 5 s". Se algo travar, use "Reiniciar", no topo.
Conclusão: "A caça cobre o ponto cego e diz qual regra falta."
[Tela: gravação do laboratório do slide 15, no simulador]

**Slide 16 — O que a caça H-11 devolve ao SOC (20:35–21:25)**
Fala: "E o que a Luiza entrega no fim? A tabela mostra o destino de cada achado. O *hash* do ConectaJa.exe, a impressão digital do arquivo, e o IP 198.51.100.77 viram bloqueios. São úteis, mas frágeis. Por quê? Existe um modelo chamado Pirâmide da Dor, de David Bianco, que ordena as pistas pelo trabalho que elas dão ao adversário. *Hash* e IP ficam na base: o adversário troca os dois em minutos. Já os comportamentos são outra conversa. Acesso remoto fora da lista, batimento regular e saída acima do *baseline* viram regras: a R8 e a R9 ligadas, e uma regra de batimento proposta ao Rafael Tavares, o engenheiro de detecção. Trocar de endereço é fácil; mudar o jeito de agir dá trabalho. Por isso, o melhor produto de uma caça é a detecção que nasce dela."

**Slides 17 e 18 — Pausa para reflexão e um caminho para responder (21:25–22:25)**
Fala: "Agora é com você. Pausa o vídeo e pensa neste caso. Uma caçadora testou, por uma semana, a hipótese de contas válidas entrando de madrugada na VPN. VPN é Virtual Private Network, rede privada virtual: o túnel protegido por onde o funcionário, de fora, entra na rede da empresa. Não achou nada. O gestor diz que a semana foi perdida. Foi? [pausa] Vamos por partes. A hipótese era testável, desde que a VPN registre conta, horário e origem. E, mesmo sem achar invasor, ela entrega três coisas: o *baseline* de horário de cada conta, as lacunas de dados encontradas e a consulta documentada, pronta para ser repetida. Além disso, a caça pode virar regra. Por exemplo: alertar quando o horário fugir mais de 3 MAD da mediana da conta, aquela medida de variação que a gente viu, ou quando a origem for nova e não houver MFA. MFA quer dizer Multi-Factor Authentication, autenticação multifator: além da senha, um segundo fator, como um código no celular. Então não, a semana não foi perdida."

**Slide 19 — De volta ao problema (22:25–23:15)**
Fala: "Vamos voltar à Luiza e à pergunta lá do começo. Os quatro cartões resumem a caça. A hipótese H-11, tirada do comportamento do Cobalto Austral. As consultas, que acharam o conectaja.exe em uma das 149 máquinas e a linha do tempo de 13/11. A estatística, com batimento a cada 300 segundos e 3.010 MB de saída, enquanto o NB-TI-003 tinha mudança aprovada. E a detecção nova. Então, como encontrar um invasor que nenhuma regra apontou? Com uma hipótese testável, consultas que empilham e pivotam a telemetria, que são os registros enviados pelas máquinas e pela rede, e um *baseline* com estatística simples. Assim a caçadora encontra o invasor que as regras não viram, separa o legítimo pelo contexto e transforma o achado em incidente e em detecções novas."

**Slides 20 a 22 — Pontos-chave, referências e encerramento (23:15–23:40)**
Fala: "Para levar desta aula: a caça parte do comprometimento presumido e de uma hipótese testável; consultas empilham e pivotam; a estatística simples revela anomalias, e o contexto decide. Hoje a gente achou a porta escondida no ERP. Na próxima aula, vamos fechar as portas antes que alguém as use: *hardening* de sistemas e redução da superfície de ataque. *Hardening* é configurar os sistemas com mais segurança. Até lá!"

[Envato: "analyst night monitors", "network traffic visualization", "data scatter plot". Slides de apoio: cartão da hipótese (slide 5), tabela do slide 16 e cartões do slide 19.]

## Aula 12 — *Hardening* de sistemas e redução da superfície de ataque

### Texto base

Nas Aulas 9, 10 e 11, construímos a capacidade de enxergar o adversário: coletar registros, escrever regras e caçar o que as regras não viram. No exercício de emulação do Grupo Cobalto Austral na Rede Tatame, as regras dispararam, e o adversário chegou ao ERP mesmo assim, entrando pela VPN com uma senha vazada e sem MFA. Nesta aula, olhamos para o outro lado da defesa: diminuir os caminhos disponíveis antes que alguém os use.

#### Superfície de ataque e *hardening*

A **superfície de ataque** é a soma dos pontos por onde um adversário pode tentar entrar ou agir: portas abertas, serviços em execução, contas e privilégios, *software* instalado e sistemas expostos à internet. ***Hardening*** (endurecimento) é o conjunto de ações que configura cada sistema de forma segura e **remove o que não é necessário**: o serviço que ninguém usa, o protocolo antigo, a conta esquecida, o privilégio a mais.

O primeiro passo é o inventário. Não se endurece o que ninguém sabe que existe: o servidor de homologação `hml-gestao`, encontrado no reconhecimento da Unidade 2 fora do inventário e sem WAF, é o exemplo clássico. Por isso os CIS Controls começam por inventário de ativos (Controle 1) e de *software* (Controle 2), e o NIST CSF 2.0 coloca a gestão de ativos (ID.AM) na função Identificar, antes de Proteger.

[Imagem 1 — Diagrama com dois círculos lado a lado: à esquerda, um servidor com muitas "portas" abertas (FTP, NetBIOS, SMBv1, RDP aberto para toda a rede, seis administradores); à direita, o mesmo servidor depois do *hardening*, com três portas e dois administradores. Texto alternativo: "Comparação de um servidor antes e depois do hardening, com menos portas, serviços e contas". Pode ser recriado pela equipe a partir da descrição.]

#### CIS Benchmarks e CIS Controls v8

Duas referências do *Center for Internet Security* (CIS) orientam o trabalho. Os **CIS Benchmarks** são guias de configuração segura por tecnologia (Windows Server, distribuições Linux, bancos de dados, provedores de nuvem, navegadores). Cada recomendação traz o valor esperado, a justificativa e o modo de auditar. As recomendações são agrupadas em perfis: o **Nível 1** reúne o essencial, com pouco impacto no uso do sistema; o **Nível 2** acrescenta medidas de defesa em profundidade para ambientes mais sensíveis, que podem limitar funcionalidades. A conformidade pode ser medida pela ferramenta CIS-CAT ou por *scripts* que comparam a configuração exportada de cada máquina com o *baseline*.

O ***baseline*** é a configuração mínima aprovada para um tipo de sistema. Todo desvio vira correção ou **exceção documentada**, com justificativa, aprovador e prazo.

Os **CIS Controls v8** (atualizados para a versão 8.1 em 2024) olham para o programa inteiro: 18 controles e 153 salvaguardas, organizados em três grupos de implementação. O **IG1**, com 56 salvaguardas, é a "higiene cibernética essencial" que toda organização deveria cumprir; o IG2 e o IG3 acrescentam salvaguardas para ambientes maiores e mais visados. Várias salvaguardas são *hardening* puro: 4.1 (processo de configuração segura), 4.4 (*firewall* nos servidores), 4.7 (contas padrão), 4.8 (desabilitar serviços desnecessários) e 7.3 (atualização automatizada do sistema operacional).

[Imagem 2 — Infográfico com os 18 CIS Controls em três faixas coloridas, indicando quais salvaguardas pertencem ao IG1, IG2 e IG3. Texto alternativo: "Os 18 controles do CIS Controls v8 organizados nos grupos de implementação IG1, IG2 e IG3". Pode ser recriado pela equipe a partir do documento público do CIS.]

#### Portas, serviços e protocolos

No servidor, reduzir a superfície significa desligar o que não tem função: FTP instalado para uma migração antiga, *spooler* de impressão em servidor que não imprime, NetBIOS sobre TCP/IP, SMBv1 (o protocolo explorado pelo WannaCry em 2017). O que precisa continuar ligado é restringido: o RDP, por exemplo, passa a aceitar conexões apenas da sub-rede da equipe de TI e exige autenticação no nível da rede (NLA).

#### Contas, privilégios e MFA

O **princípio do menor privilégio** determina que cada pessoa, serviço e programa receba apenas o acesso necessário à sua função, pelo tempo necessário. Na prática: contas administrativas separadas das contas de uso diário (salvaguarda 5.4), senha única e aleatória para o administrador local de cada máquina, gerida pelo LAPS (5.2), contas de serviço sem *logon* interativo, desativação de contas inativas há 45 dias (5.3) e **MFA** nas aplicações expostas, no acesso remoto e em todo acesso administrativo (6.3, 6.4 e 6.5). O menor privilégio ataca diretamente a movimentação lateral vista na Unidade 2: uma senha descoberta abre menos portas.

#### *Patching* com prioridade

O NIST SP 800-40 Rev. 4 trata o *patching* como manutenção preventiva: um processo contínuo, com inventário, priorização, janela de mudança e verificação. Como nem tudo pode ser corrigido ao mesmo tempo, a prioridade combina o **CVSS** (gravidade técnica), o **EPSS** (probabilidade estimada de exploração em 30 dias) e o catálogo **KEV** da CISA (falhas já exploradas), como vimos na Unidade 2, além da criticidade e da exposição do ativo. Quando a correção não pode entrar logo, uma mitigação temporária, como uma regra no WAF ou o desligamento do serviço, reduz a exposição até o *patch*.

[Imagem 3 — Gráfico de barras com a quantidade média de falhas críticas abertas para prazos de correção de 45, 14 e 7 dias. Texto alternativo: "Gráfico mostrando que, quanto menor o prazo de correção, menos falhas ficam abertas ao mesmo tempo". Pode ser recriado pela equipe com os números do exemplo numérico.]

#### Exemplo numérico

Na auditoria dos dois servidores-membro da sede contra um *baseline* de 10 itens inspirado no CIS Benchmark, o SRV-ARQ-01 e o SRV-ERP-01 cumpriam 3 itens cada: 6 de 20, ou **30%** de conformidade. Depois do *hardening*, o SRV-ARQ-01 passou a 10 de 10 e o SRV-ERP-01 a 9 de 10, com uma exceção aprovada para o *spooler* de impressão: 19 de 20, ou **95%**. No SRV-ARQ-01, as portas escutando caíram de 5 para 3 (redução de 40%) e os administradores locais, de 6 para 2 (redução de 67%).

O prazo de correção também se mede. Se surgem 12 falhas críticas novas por mês (0,4 por dia) e cada uma leva 45 dias para ser corrigida, ficam abertas, em média, 0,4 × 45 = **18 falhas ao mesmo tempo**. Com prazo de 14 dias, a média cai para 0,4 × 14 = **5,6**, uma redução de 1 − 14/45 ≈ **69%** na exposição.

#### Defesa em profundidade e NIST CSF 2.0

O *hardening* não substitui a detecção; ele a complementa dentro da **defesa em profundidade**, que organiza a proteção em camadas (pessoas, perímetro, rede, *endpoint*, aplicação e dados) porque qualquer controle pode falhar. No NIST *Cybersecurity Framework* 2.0, publicado em 2024 com seis funções (Governar, Identificar, Proteger, Detectar, Responder e Recuperar), o *hardening* está sobretudo em Proteger, nas categorias de identidade e acesso (PR.AA) e de segurança das plataformas (PR.PS). Na emulação do Cobalto Austral, seis dos sete passos tinham um controle preventivo possível; a descoberta no AD só se resolve com detecção. Por isso a Unidade 3 junta as duas coisas.

[Imagem 4 — Ilustração de anéis concêntricos (pessoas, perímetro, rede, *endpoint*, aplicação, dados) em volta de um banco de dados, com setas de ataque sendo barradas em camadas diferentes. Texto alternativo: "Modelo de defesa em profundidade com seis camadas de proteção em volta dos dados". Pode ser recriado pela equipe a partir da descrição.]

#### O que você verá na próxima unidade

Monitoramos, detectamos, caçamos e fechamos caminhos, mas algum ataque ainda vai passar. A **Unidade 4 — Resposta a Incidentes e Purple Team** começa quando o alerta vira incidente: o ciclo de resposta, da preparação à recuperação (Aula 13); a coleta de evidências e a linha do tempo do incidente (Aula 14); os exercícios *purple team* que validam as detecções contra técnicas emuladas (Aula 15); e o relatório final, com achados, riscos, recomendações e métricas de melhoria (Aula 16).

#### Pontos-chave

- *Hardening* é configurar com segurança e remover o desnecessário, e começa pelo inventário.
- CIS Benchmarks dizem como configurar cada tecnologia (Níveis 1 e 2); CIS Controls v8 organizam o programa em 18 controles e nos grupos IG1, IG2 e IG3.
- Menor privilégio, contas administrativas separadas, LAPS e MFA reduzem a movimentação lateral.
- *Patching* prioriza KEV, EPSS e criticidade, e o prazo de correção define a exposição média.
- O *hardening* fica em Proteger, no NIST CSF 2.0, e se soma à detecção em camadas.

### Referências da aula

CENTER FOR INTERNET SECURITY. *CIS Benchmarks*. East Greenbush: CIS, [2026]. Disponível em: <https://www.cisecurity.org/cis-benchmarks>. Acesso em: 22 nov. 2026.

CENTER FOR INTERNET SECURITY. *CIS Critical Security Controls*: version 8.1. East Greenbush: CIS, 2024. Disponível em: <https://www.cisecurity.org/controls/v8-1>. Acesso em: 22 nov. 2026.

NAKAMURA, Emilio Tissato; GEUS, Paulo Lício de. *Segurança de redes em ambientes cooperativos*. São Paulo: Novatec, 2007.

NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY. *The NIST Cybersecurity Framework (CSF) 2.0*. Gaithersburg: NIST, 2024. (NIST CSWP 29). DOI: 10.6028/NIST.CSWP.29.

SOUPPAYA, Murugiah; SCARFONE, Karen. *SP 800-40 Rev. 4*: guide to enterprise patch management planning: preventive maintenance for technology. Gaithersburg: NIST, 2022. DOI: 10.6028/NIST.SP.800-40r4.

### Roteiro da Videoaula 12 — "Se o SOC viu tudo, por que o invasor chegou ao ERP?"

Duração-alvo: 20 a 30 minutos. Deck: unidade_3/slides/aula12.html (20 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:40)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa unidade, agora com a aula de *hardening* de sistemas e redução da superfície de ataque. É a última da Unidade 3. Até aqui, a gente aprendeu a enxergar o adversário, com registros, regras e caça. Hoje é o caminho inverso: diminuir os lugares por onde ele pode passar. Isso tem nome, *hardening*, o endurecimento dos sistemas. Olhando o sumário, a gente sai do problema e passa por superfície de ataque, pelos guias do CIS, o Center for Internet Security, uma organização que publica boas práticas de segurança, por menor privilégio, por *patching*, que é a aplicação de correções, e por defesa em profundidade, com cinco laboratórios no caminho."

**Slide 3 — O problema de hoje na Rede Tatame (0:40–3:15)**
Fala: "A gente sempre começa pela pergunta da aula, que está no quadro amarelo: que portas, serviços e contas precisamos fechar, e em que ordem, para que o próximo ataque encontre menos caminhos? Agora o cenário. Na emulação do Grupo Cobalto Austral, o nosso adversário fictício, o SOC da Rede Tatame viu quase tudo. SOC é Security Operations Center, o centro de operações de segurança, a central de monitoramento. Viu o *login* na VPN, feito sem MFA. VPN quer dizer Virtual Private Network, rede privada virtual: é o túnel protegido por onde o funcionário, de fora, entra na rede da empresa. E MFA é Multi-Factor Authentication, autenticação multifator: além da senha, um segundo fator, como um código no celular. Viu a consulta em massa ao AD, o Active Directory, ou diretório ativo, que é o cadastro central de usuários, computadores e permissões da rede. E viu o RDP aberto para o servidor de arquivos. RDP vem de Remote Desktop Protocol, protocolo de área de trabalho remota: é o recurso do Windows para usar um computador à distância, como se a pessoa estivesse sentada nele. As regras funcionaram. E mesmo assim o adversário chegou ao ERP. ERP é a sigla de Enterprise Resource Planning, planejamento de recursos da empresa: o sistema de gestão, com o financeiro e os cadastros. Como pode? Na reunião *purple*, aquela em que o time de ataque e o de defesa conversam, a Marina Prado faz a pergunta certa. Ela é a CISO, de Chief Information Security Officer. Em português, é a diretora de segurança da informação, a pessoa que responde pela segurança da empresa inteira. E ela quer saber: quantos desses passos nem deveriam ter sido possíveis? O Caio Mendes, administrador da sede, abre o inventário e encontra três problemas. O primeiro é o SMBv1 ligado. SMB vem de Server Message Block, e é o protocolo das pastas de rede do Windows, o compartilhamento de arquivos e impressoras. O v1 é a versão 1, antiga e insegura. O segundo são seis administradores locais, contas com poder total sobre a máquina, no SRV-ARQ-01, o servidor de arquivos. E o terceiro são os *patches*, as correções de segurança, com 74 dias de atraso. Olha o mapa: o caminho vermelho vai da internet à VPN, ao AD, ao SRV-ARQ-01 e ao ERP. E o `hml-gestao`, um sistema de homologação, isto é, de testes, aparece destacado porque está fora do inventário. O alarme tocou em todos os cômodos, mas as portas estavam destrancadas."
[Take de apoio: administrador de sistemas diante de um *rack* de servidores, revisando uma lista — Envato]

**Slide 4 — Superfície de ataque e *hardening* (3:15–4:10)**
Fala: "Dois conceitos de base. Superfície de ataque é a soma dos pontos por onde alguém pode tentar entrar. Pensa numa casa: cada porta, cada janela, cada chave emprestada. Num sistema, o que conta? As portas de rede, os números que identificam cada serviço numa máquina. Os serviços, programas que ficam rodando à espera de pedidos. As contas. O *software* instalado. E os sistemas expostos à internet. *Hardening* é configurar cada sistema com segurança e remover o que não é necessário. Na casa, é trancar o que precisa existir e fechar de vez a janela que ninguém usa. Repara na diferença. A detecção avisa quando algo acontece. O *hardening* impede que muitos passos aconteçam, e ainda tira ruído da fila do SOC. E tudo começa pelo inventário, a lista do que a empresa tem. O `hml-gestao` não podia ser endurecido porque ninguém sabia que ele existia. Vamos ver, passo a passo, o que faltou trancar?"

**Slide 5 — Laboratório: o caminho do Cobalto Austral e os controles que faltaram (4:10–6:50)**
Objetivo: ligar cada passo do adversário ao controle preventivo que o fecharia, respondendo ao "o que fechar" da pergunta.
Na tela:
1. Ao abrir o slide, o passo 1 já está na tela (contador 1 / 8): "Passo 1 · T1078 Contas válidas", com a VPN em vermelho e o nó verde "MFA na VPN" aceso.
2. Clicar em "▶ Avançar" até "Passo 2 · T1087.002 Descoberta no AD": o nó amarelo "Regra R13" acende.
3. Avançar por "Passo 3" (RDP só da TI), "Passo 4" (LSA protegida), "Passo 5" (Conta de serviço) e "Passo 6" (Saída restrita), um clique por vez.
4. Avançar até "Passo 7 · T1490 e T1486 Impacto" (Backup offline) e, por fim, "Resultado · Hardening e detecção juntos" (8 / 8).
Fala: "Neste fluxo, a linha de cima é o caminho do adversário. Cada passo traz um código do MITRE ATT&CK. MITRE é uma organização americana sem fins lucrativos. E ATT&CK é a sigla de Adversarial Tactics, Techniques, and Common Knowledge, táticas, técnicas e conhecimento comum do adversário. Na prática, é o catálogo público de como os atacantes agem, em que cada técnica tem um código começado por T. Embaixo, em verde, fica o controle que fecharia aquele passo. Passo 1, contas válidas, que é entrar com usuário e senha de verdade. A senha vazada do caio.mendes basta, porque a VPN não exige MFA. A regra R11, que é só o número dela na lista de regras da plataforma, detecta, mas o acesso acontece. O controle preventivo é o MFA no acesso remoto, a salvaguarda 6.4 do CIS, um guia de boas práticas que a gente conhece daqui a pouco. Avanço. O passo 2, a descoberta no AD, é diferente. Qualquer conta do domínio, a rede de contas da empresa, consegue ler o AD. Não dá para trancar. Por isso o nó aqui é amarelo, e quem resolve é a detecção, a regra R13. No passo 3, o RDP para o servidor de arquivos. O controle é o *firewall* do servidor, o filtro que decide quais conexões entram, aceitando RDP só da sub-rede da TI, ou seja, só da faixa de endereços da área de tecnologia da informação. No passo 4, o adversário tenta ler credenciais, que são senhas e seus equivalentes, da memória do LSASS. LSASS é a sigla de Local Security Authority Subsystem Service, o serviço do subsistema da autoridade de segurança local. É um nome comprido para uma ideia simples: é o processo do Windows que confere os *logins* e, por isso, guarda credenciais na memória. Duas coisas dificultam essa leitura: a proteção da LSA, a tal Local Security Authority, a autoridade de segurança local, que blinda esse processo, e a retirada de contas comuns do grupo de administradores. No passo 5, a conta de serviço, usada por programas e não por pessoas, deixa de aceitar *logon* interativo. Ou seja, não abre mais sessão de tela e teclado. No 6, os servidores só falam com destinos de uma lista permitida. O que está fora da lista é barrado na saída. No 7, o *backup* *offline* garante a recuperação. *Backup* é a cópia de segurança, e *offline* quer dizer guardada fora da rede, onde o invasor não alcança. E o último quadro resume: seis dos sete passos tinham um controle preventivo."
Atenção: os controles são exemplos de *hardening* ligados aos passos do cenário `ransomware` do simulador; prefira os cliques manuais ao botão "⏯ Auto", para dar tempo de ler cada quadro. O botão "◀" volta um passo.
Conclusão: "*Hardening* e detecção se completam: o que não dá para fechar, a gente vigia."
[Tela: gravação do laboratório do slide 5]

**Slide 6 — CIS Benchmarks e CIS Controls v8 (6:50–8:05)**
Fala: "E quem diz como trancar cada porta? Duas referências guiam esse trabalho, as duas do CIS, o *Center for Internet Security*, uma organização sem fins lucrativos que publica boas práticas de segurança. Os CIS Benchmarks são guias de configuração por tecnologia. Para o Windows Server, a versão do Windows para servidores, cada recomendação diz o valor esperado e como auditar, isto é, como conferir. Elas vêm em dois perfis. O Nível 1 é o essencial, com pouco impacto no uso. O Nível 2 acrescenta defesa em profundidade para ambientes mais sensíveis. Já os CIS Controls v8, atualizados para a 8.1 em 2024, olham para o programa inteiro. São 18 controles, os grandes temas, e 153 salvaguardas, as ações concretas. Quando eu digo 'salvaguarda 6.4', é a quarta ação do controle 6. Elas se dividem em três grupos de implementação, do básico ao completo, e o IG1, de Implementation Group 1, o grupo de implementação 1, com 56 salvaguardas, é a higiene básica. E o quadro azul traz a palavra-chave da aula: *baseline*, a configuração mínima aprovada, o padrão da casa. Todo desvio vira correção ou exceção documentada, com dono e prazo. Guarda essa palavra, porque é contra ela que a gente vai medir os servidores."

**Slide 7 — Antes do código: onde achar e como instalar (8:05–9:05)**
Fala: "O próximo laboratório tem código, e a gente vai fazer junto. O que você precisa? O VS Code, de Visual Studio Code, o editor de código gratuito da Microsoft, com a extensão Python, também da Microsoft. O Python 3.12. E um único pacote de terceiros, o PyYAML. Ele lê arquivos YAML. Essa sigla é uma brincadeira dos criadores: YAML Ain't Markup Language, algo como 'YAML não é linguagem de marcação'. O que importa é que ele é um formato de texto simples, organizado por recuo e muito usado para configuração; é nesse formato que está o nosso *baseline*. A gente confere o nome no PyPI, de Python Package Index, o índice de pacotes do Python, que é o repositório oficial de onde o instalador baixa os pacotes. Confere letra por letra, porque pacote com nome parecido é golpe conhecido, e instala num ambiente virtual. Os CIS Benchmarks originais estão no *site* do CIS, em PDF, o formato de documento portátil que você já conhece, gratuito para uso não comercial, depois de um cadastro."

**Slide 8 — Laboratório: auditoria dos servidores contra o *baseline* (9:05–12:10)**
Objetivo: medir quanto os servidores-membro da sede se afastam do *baseline*, respondendo ao "em que ordem" com números.
Na tela (VS Code em tela cheia, pasta hardening-sede; o roteiro do laboratório abre com a tecla G ou com o botão "☰ Roteiro" e fica fechado durante a gravação):
1. Esperar o `auditoria.py` terminar de ser digitado na abertura do slide.
2. Clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto".
3. No explorador, abrir `baseline_servidor.yaml` e mostrar as linhas destacadas (6, 12 a 15).
4. Abrir `export/antes/SRV-ARQ-01.json`.
5. Clicar em "▶ Auditar antes do hardening".
6. Clicar em "▶ Auditar depois do hardening".
Fala: "Primeiro, a preparação. Acompanha no terminal. O `python3 --version` confirma o Python 3.12.7. O `python3 -m venv .venv` cria a pasta `.venv`, com um Python isolado só para este projeto. O `source .venv/bin/activate` liga esse ambiente, e o *prompt*, o texto antes do cursor, ganha `.venv` entre parênteses. O `pip install -r requirements.txt` manda o pip, o instalador de pacotes, ler o arquivo de requisitos e baixar o PyYAML 6.0.4. E o `pip list` confirma que só ele e o pip estão instalados. Agora o *baseline*, que funciona como um gabarito. São 10 itens inspirados no perfil Nível 1 do CIS Benchmark para servidor-membro, um servidor comum do domínio. Cada linha é um item, com o `id`; o `titulo`; a `chave`, o nome do dado que a gente vai procurar no servidor; o valor `esperado`, ou então um `minimo` ou um `maximo`; e `cis`, a salvaguarda do CIS Controls que ele atende. Na linha 6, SMBv1 desabilitado. Na 12, no máximo dois administradores locais. Na 15, último *patch* há até 30 dias. No fim vem a seção de exceções. O *spooler* do ERP, o serviço que cuida da fila de impressão, fica ligado porque o ERP imprime boletos, com aprovação da Marina Prado na mudança MUD-0412, que é o número do registro dessa mudança, e validade até março de 2027. Exceção boa é assim: com motivo, dono e prazo. O JSON do SRV-ARQ-01 é a configuração que a TI exportou. JSON vem de JavaScript Object Notation, notação de objetos do JavaScript, e é só um formato de texto com pares de nome e valor: SMBv1 ligado, seis administradores, 74 dias sem *patch*. Vamos ao código. A função `conforme`, um bloco de código com nome, nas linhas 10 a 15, decide cada item com três perguntas. O item tem `esperado`? Compara igualdade. Tem `minimo`? Exige maior ou igual. Senão, exige menor ou igual ao `maximo`. Mais abaixo, um laço, que é uma repetição, passa por cada servidor e cada item: a linha 25 conta o acerto, e a 27 separa o que é exceção aprovada do que é falha. Clico em 'Auditar antes do hardening'. O SRV-ARQ-01 tem 3 de 10, 30%, com sete falhas em vermelho. Sete de cada dez itens do gabarito estão fora do padrão. Lê uma comigo: H07, que é o identificador do item no *baseline*, no máximo 2 administradores locais, CIS 5.4, encontrado 6. Cada linha traz o item, a salvaguarda e o valor encontrado. O SRV-ERP-01, o servidor do ERP, também fica em 3 de 10. A linha amarela é a exceção do *spooler*, que não conta como conforme, mas também não aparece como falha. O total é 6 de 20, 30%. E depois do *hardening*? O SRV-ARQ-01 vai a 10 de 10, o ERP a 9 de 10 por causa da exceção, e o total chega a 19 de 20, 95%. Só não é 100% por causa do *spooler*, e essa exceção está documentada."
Atenção: o código roda apenas na simulação, e a preparação do ambiente também é simulada (cerca de 5 segundos). O *baseline* é didático e inspirado no CIS Benchmark; os itens reais do *benchmark* têm numeração e texto próprios. Os arquivos de `export/depois` representam a configuração depois do laboratório do slide 10 e da mudança no ERP.
Conclusão: "O *hardening* vira um número, 30% para 95%, que a Rede Tatame pode acompanhar a cada mês."
[Tela: gravação do laboratório do slide 8]

**Slide 9 — Menor privilégio e MFA (12:10–13:25)**
Fala: "Agora as contas. O menor privilégio diz que cada pessoa, serviço e programa recebe só o acesso de que precisa, pelo tempo de que precisa. É dar a chave do quarto, e não o molho do prédio. O Caio passa a ter duas contas: caio.mendes para *e-mail* e navegação, e caio.mendes.adm só para administrar, como pede a salvaguarda 5.4. Assim, se a conta do dia a dia for roubada, o ladrão não leva junto o poder de administrador. Depois, o administrador local, a conta de administração que existe em cada máquina. Se a senha é a mesma em todas, descobrir uma abre todas. O LAPS, de Local Administrator Password Solution, solução de senha do administrador local, é uma ferramenta da Microsoft que troca essa senha automaticamente e deixa cada máquina com uma senha única e aleatória. Uma senha descoberta não abre os outros servidores. Contas de serviço perdem o *logon* interativo, contas paradas há 45 dias são desabilitadas, e o MFA vale para o acesso remoto, as aplicações expostas e todo acesso administrativo. Foi a falta dele na VPN que abriu o cenário do Cobalto Austral. Chega de teoria: vamos trancar o servidor de arquivos?"

**Slide 10 — Laboratório: fechando portas, serviços e contas no SRV-ARQ-01 (13:25–16:45)**
Objetivo: aplicar no servidor de arquivos as correções que a auditoria apontou, respondendo ao "fechar portas, serviços e contas".
Na tela (PowerShell como administrador no SRV-ARQ-01, sessão de caio.mendes.adm; clicar em "▶ Próximo comando" nove vezes):
1. `Get-NetTCPConnection` com `-State Listen`: lista as portas escutando.
2. `Get-SmbServerConfiguration`: mostra `EnableSMB1Protocol` igual a True.
3. `Set-SmbServerConfiguration -EnableSMB1Protocol $false -Force`.
4. `Get-LocalGroupMember -Group Administradores`: seis membros.
5. `Remove-LocalGroupMember`: remove quatro membros.
6. `Get-Service Spooler, ftpsvc`: os dois em execução, com início automático.
7. `Stop-Service` e `Set-Service -StartupType Disabled`.
8. `Set-NetFirewallRule -DisplayGroup 'Área de Trabalho Remota' -RemoteAddress 10.10.5.0/24`.
9. Desligar o NetBIOS com `SetTcpipNetbios` e repetir a lista de portas.
Fala: "Um comando por vez. A gente está no PowerShell, o terminal de comandos do Windows, aberto como administrador no SRV-ARQ-01. Um padrão ajuda a ler: os comandos têm a forma verbo, hífen, substantivo. `Get` consulta, `Set` altera, `Remove` retira, `Stop` para. O primeiro é o `Get-NetTCPConnection`, que lista conexões TCP. TCP é Transmission Control Protocol, protocolo de controle de transmissão, o jeito mais comum de dois computadores conversarem. O `-State Listen` pede só as portas em escuta, abertas à espera de alguém, e o `-LocalAddress 0.0.0.0` significa 'em todas as interfaces de rede', isto é, em todas as placas de rede da máquina. A barra vertical entrega o resultado ao `Sort-Object`, que ordena por porta, sem repetir, e ao `Select-Object`, que mostra a porta e o número do processo dono. São cinco portas. A 21, do FTP, de File Transfer Protocol, um protocolo antigo de transferência de arquivos, sem criptografia, instalado para uma migração antiga. A 135, do RPC, de Remote Procedure Call, chamada de procedimento remoto, que o Windows usa para um programa pedir a outro, em outra máquina, que execute algo. A 139, do NetBIOS, um serviço de nomes antigo. A 445, do SMB, o compartilhamento de arquivos. E a 3389, do RDP, a área de trabalho remota. O segundo comando, `Get-SmbServerConfiguration`, mostra `EnableSMB1Protocol` igual a True: o SMBv1 está ligado. É o protocolo antigo explorado pelo WannaCry, o *ransomware* que se espalhou pelo mundo em 2017. *Ransomware* é o ataque que cifra, ou seja, embaralha, os arquivos da vítima e cobra resgate. O terceiro troca o `Get` por `Set` e passa `$false`, falso; o `-Force` dispensa a confirmação. Isso não afeta o SMB 3, que atende os compartilhamentos. Depois, o `Get-LocalGroupMember` lista o grupo Administradores. Seis membros, e os quatro em vermelho não deveriam estar ali, inclusive a conta comum do Caio, a da Ana Lima, do financeiro, e a conta de serviço svc-backup. A senha de qualquer um deles dá controle total do servidor. O `Remove-LocalGroupMember` retira os quatro, listados no `-Member`. Ficam só o administrador local, com senha do LAPS, e o grupo TI-Admins-Servidores, onde está a conta caio.mendes.adm. A svc-backup vai para o grupo Operadores de Cópia, que tem só o direito de fazer *backup*. Em seguida, o `Get-Service` mostra o *spooler* de impressão e o FTP: Running, rodando, e Automatic, iniciando com o servidor. Isso numa máquina que não imprime nem precisa de FTP. O sétimo comando tem três partes, separadas por ponto e vírgula. O `Stop-Service` para os dois agora, e os dois `Set-Service` com `-StartupType Disabled` impedem que voltem no próximo reinício. O `Set-NetFirewallRule` altera as regras do *firewall*. O `-DisplayGroup` escolhe as regras da Área de Trabalho Remota, e o `-RemoteAddress` diz de onde se aceita conexão: 10.10.5.0/24, a sub-rede da TI. O barra 24 indica os endereços que começam por 10.10.5. O RDP continua, mas só para a TI. É o controle do passo 3 daquele fluxo, agora aplicado de verdade. Por fim, a primeira parte do último comando desliga o NetBIOS na placa de rede, e a segunda repete a consulta do início. Sobram três portas: 135, 445 e 3389. Saíram a 21, do FTP, e a 139, do NetBIOS."
Atenção: a saída é simulada; num servidor real, essas mudanças passam por janela de mudança (aqui, MUD-0409) e por teste, porque desligar um serviço usado quebra a operação. O texto embaixo do terminal explica cada comando. "⏭ Executar tudo" roda o roteiro inteiro e "⟲ Reiniciar" limpa o terminal.
Conclusão: "De 5 para 3 portas e de 6 para 2 administradores: o próximo exercício encontra menos caminhos no SRV-ARQ-01."
[Tela: gravação do laboratório do slide 10]

**Slide 11 — Corrigir primeiro o que já está sendo explorado (16:45–18:35)**
Fala: "*Patching* também é *hardening*. *Patch* é o remendo, a correção que o fabricante publica para uma falha. O NIST tem um guia sobre isso, o SP 800-40 Rev. 4. NIST é o National Institute of Standards and Technology, o instituto de padrões e tecnologia do governo americano. SP quer dizer Special Publication, publicação especial, que é como eles chamam os guias numerados. E Rev. 4 é a quarta revisão. Ele trata a correção como manutenção preventiva: um processo com inventário, prioridade, janela de mudança, que é o horário combinado para mexer no sistema, e verificação. Só que não dá para corrigir tudo de uma vez. Então, por onde começar? Aqui voltam três siglas da Unidade 2, e eu destrincho de novo. CVSS é Common Vulnerability Scoring System, sistema comum de pontuação de vulnerabilidades. Ele mede a gravidade da falha, numa nota de 0 a 10. EPSS vem de Exploit Prediction Scoring System, um sistema de pontuação que prevê exploração. Ele estima a chance de a falha ser explorada nos próximos 30 dias. Um diz o tamanho do estrago, o outro diz a chance de acontecer. E o KEV, de Known Exploited Vulnerabilities, vulnerabilidades exploradas conhecidas, é o catálogo da CISA com o que já está sendo explorado em ataques reais. CISA é a Cybersecurity and Infrastructure Security Agency, a agência de cibersegurança e de segurança de infraestrutura dos Estados Unidos. Então a ordem prática é KEV em ativo exposto, depois EPSS alto em ativo crítico, depois o resto. Ativo, aqui, é qualquer sistema ou equipamento da empresa. E se o *patch* não pode entrar já? Uma mitigação temporária, um contorno, segura a exposição. É como pôr um cadeado provisório enquanto a fechadura nova não chega. O quadro azul traz o exemplo numérico que a gente vai explorar agora."

**Slide 12 — Laboratório: quantas falhas ficam abertas ao mesmo tempo? (18:35–19:30)**
Objetivo: mostrar como o prazo de correção muda a exposição, respondendo ao "em que ordem e com que pressa".
Na tela:
1. Ler os valores iniciais: 12 falhas por mês, 45 dias hoje, prazo proposto de 14 dias.
2. Arrastar "Prazo de correção proposto (dias)" para 7.
3. Voltar o prazo a 14 e arrastar "Falhas críticas novas por mês" para 20.
Fala: "A conta é simples, faz comigo: falhas novas por dia, vezes os dias até corrigir, dá quantas ficam abertas, em média, ao mesmo tempo. Doze falhas críticas por mês são 0,4 por dia: doze dividido por 30 dias. Com 45 dias para corrigir, 0,4 vezes 45 dá 18 abertas, o cartão vermelho. Com o prazo proposto, de 14 dias, 0,4 vezes 14 dá 5,6, o cartão verde, e a redução é de 69%. As barras de baixo comparam as duas situações. Arrasto o prazo para 7 dias, e a média cai para 2,8. Volto a 14 e subo o volume para 20 por mês: ficam 9,3 abertas. É como louça na pia: quanto mais demora para lavar, maior a pilha. Mais falhas pedem prazo menor ou mais gente."
Atenção: a conta é a lei de Little (falhas abertas em média = falhas novas por dia × dias até corrigir) e vale para médias em regime estável, não para um mês específico. Volte o prazo a 14 dias antes de mudar o volume.
Conclusão: "Encurtar o prazo de correção reduz a exposição na mesma proporção, e esse é um argumento que a diretoria entende."
[Tela: gravação do laboratório do slide 12]

**Slide 13 — Laboratório: a superfície externa em ordem de risco (19:30–20:50)**
Objetivo: decidir por onde começar o *hardening* da borda, na plataforma da disciplina.
Na tela (simulador na aba Superfície, reiniciado ao abrir o slide):
1. Com "ordenar por risco" marcado, rolar a tabela para a direita até a coluna "Risco" e ler as duas primeiras linhas.
2. Abrir a aba Cenários e, no cartão "Emulação do Grupo Cobalto Austral", clicar em "Iniciar cenário".
3. Na linha do tempo, esperar o primeiro passo, "Login na VPN com a senha vazada de caio.mendes, sem MFA".
Fala: "Vamos ao simulador da disciplina, na aba Superfície. Ela lista o que um levantamento externo, feito de fora, pela internet, encontra da Rede Tatame. Rolo a tabela até a coluna Risco. Essa nota combina quatro coisas. O CVSS, a gravidade. O EPSS, a chance de exploração. O KEV, se a falha já é explorada. E a criticidade do ativo, o quanto ele importa para o negócio. Há um desconto para quem está atrás do WAF. WAF quer dizer Web Application Firewall, um *firewall* de aplicação *web*. Na prática, é um filtro que fica na frente do *site* e barra os pedidos maliciosos antes de eles chegarem ao sistema. Quem aparece em primeiro lugar? A VPN, com risco 43,8: uma falha crítica de *appliance* de borda, o equipamento que fica na fronteira entre a rede e a internet, e que está no KEV. Em segundo, o `hml-gestao`, aquele sistema de testes esquecido, com 32,4, marcado como 'não' na coluna de inventário e sem WAF. Agora inicio o cenário do Cobalto Austral. Qual é o primeiro passo? Justamente o *login* na VPN, sem MFA. A etiqueta mostra que a regra R11 detectou, mas o passo aconteceu e o cenário segue. Detecção não é bloqueio."
Atenção: a tabela é larga e precisa de rolagem horizontal. O cenário roda em tempo acelerado; se for preciso recomeçar, use "Reiniciar", no topo do simulador. As probabilidades EPSS da tabela são ilustrativas.
Conclusão: "A ordem está dada: corrigir a VPN e exigir MFA fecha o primeiro passo; tirar o `hml-gestao` do ar elimina um ativo inteiro da superfície."
[Tela: gravação do laboratório do slide 13, no simulador]

**Slide 14 — Defesa em profundidade e o NIST CSF 2.0 (20:50–21:40)**
Fala: "Nenhum desses controles é perfeito. Pensa num castelo: fosso, muralha, portão e guarda. Se um falha, o seguinte ainda segura. É por isso que eles se organizam em camadas, a defesa em profundidade: pessoas, perímetro, que é a fronteira com a internet, rede, *endpoint*, que é cada máquina, aplicação e dados. Para organizar o programa inteiro existe o NIST CSF 2.0, de 2024. CSF vem de Cybersecurity Framework, a estrutura de cibersegurança do NIST, aquele instituto de padrões americano. Ela divide o trabalho em seis funções. O *hardening* fica sobretudo em Proteger, nas categorias de identidade e acesso e de segurança das plataformas, e depende de Identificar, que cuida do inventário. As Aulas 9 a 11 ficaram em Detectar; a Unidade 4 entra em Responder e Recuperar."

**Slide 15 — Laboratório: as camadas em volta das fichas de alunos (21:40–22:15)**
Objetivo: ver por que uma camada sozinha não basta.
Na tela:
1. Deixar a cena girar alguns segundos com as seis camadas ligadas e ler a legenda.
2. Clicar no botão "Endpoint" para desligar essa camada.
3. Desligar também "Perímetro", "Rede" e "Aplicação".
Fala: "Esta cena mostra a ideia das camadas, como as de uma cebola. No centro está o `db-alunos`, o banco de dados com as fichas dos alunos. Os pontos vermelhos são tentativas de ataque vindo de fora. Quando uma camada barra, o ponto fica azul e some. Com as seis camadas ligadas, quase nada chega, e a legenda conta os barrados e os que chegaram. Desligar o Endpoint é como ter um servidor sem *hardening*: mais pontos passam, mas as outras camadas ainda seguram muitos. E com quase tudo desligado? O contador de 'chegaram ao ativo' dispara."
Atenção: a cena precisa de internet para carregar o three.js; as chances de bloqueio são ilustrativas.
Conclusão: "Nenhuma camada precisa ser perfeita, desde que existam várias."
[Tela: gravação do laboratório do slide 15]

**Slide 16 — O que você verá na próxima unidade (22:15–22:50)**
Fala: "A gente monitorou, detectou, caçou e fechou caminhos. Mas algum ataque ainda vai passar, e a Unidade 4, Resposta a Incidentes e Purple Team, começa exatamente aí. Na Aula 13, o ciclo de resposta a incidentes, o passo a passo do que fazer quando o ataque acontece. Na 14, a coleta de evidências e a linha do tempo. Na 15, os exercícios *purple team*, em que ataque e defesa trabalham juntos para validar as detecções. E na 16, o relatório final, com achados, riscos e métricas."

**Slide 17 — De volta ao problema (22:50–23:25)**
Fala: "Vamos voltar à pergunta da Marina. Os quatro cartões resumem: a gente ligou cada passo do Cobalto Austral a um controle; mediu os servidores contra o *baseline* e saiu de 30% para 95%; fechou portas, serviços e contas no SRV-ARQ-01; e definiu a ordem de correção, com prazo de 14 dias. Então, o que fechar, e em que ordem? A Rede Tatame fecha primeiro o que está exposto e já é explorado: a VPN, o MFA e o `hml-gestao`. Depois aplica o *baseline* nos servidores, reduz contas e privilégios ao mínimo e mantém o *patching* com prazo e prioridade, medindo a conformidade a cada ciclo."

**Slides 18 a 20 — Pontos-chave, referências e encerramento (23:25–23:50)**
Fala: "Para levar desta aula: *hardening* começa pelo inventário; os CIS Benchmarks dizem como configurar, e os CIS Controls organizam o programa; menor privilégio e MFA cortam a movimentação lateral, o salto do invasor de uma máquina para outra; e o prazo de correção define a exposição. Com isso, a gente fecha a Unidade 3. Na Unidade 4, vamos responder a um incidente de verdade, da preparação à recuperação. Até a próxima aula!"

[Envato: "server room technician", "padlock network security", "checklist on laptop screen". Slides de apoio: mini-mapa do slide 3, fluxo do slide 5 e cartões do slide 17.]

## Quiz não avaliativo

### Questão 1 (verdadeiro ou falso)

Uma regra YARA que procura o *hash* SHA-256 exato de um arquivo malicioso continua detectando uma variante desse arquivo em que o adversário alterou apenas um *byte*, porque a assinatura descreve o comportamento do programa.

( ) Verdadeiro  
(X) Falso

### Questão 2 (múltipla escolha)

Na caça a ameaças, o *baseline* de saída de dados de um servidor é de 200 MB por dia, com desvio-padrão de 50 MB. Em um dia, o servidor enviou 450 MB para a internet. O escore z dessa observação e a leitura mais adequada são:

a) 0,25; o volume está dentro do esperado.  
b) 2,5; o volume é alto, mas comum para esse servidor.  
*c) 5; o volume está muito acima do *baseline* e merece investigação.  
d) 9; o volume prova que houve exfiltração de dados.

### Feedback

**Questão 1 — Falso.** O *hash* é uma assinatura do arquivo inteiro: mudar um único *byte* produz um *hash* completamente diferente, e a regra deixa de casar. Por isso as assinaturas de *hash* ficam na base da Pirâmide da Dor. Para resistir a variantes, a detecção precisa olhar características mais estáveis (cadeias de texto e estruturas, em uma regra YARA mais elaborada) ou o comportamento do programa durante a execução.

**Questão 2 — Alternativa c.** O escore z mede quantos desvios-padrão a observação está acima da média: (450 − 200) ÷ 50 = 250 ÷ 50 = 5. Um valor tão distante do *baseline* é uma anomalia forte e justifica abrir uma investigação. A alternativa d exagera: a anomalia estatística indica onde olhar, mas não prova exfiltração. Ela pode vir de um *backup* novo ou de uma mudança legítima, e só a investigação confirma ou descarta a hipótese.

## Material complementar

### Direto da fonte (livro da Biblioteca Virtual)

- **Texto provocativo:** Um adversário paciente pode passar meses dentro de uma rede sem disparar nenhum alerta. O capítulo indicado discute por que os modelos tradicionais, que esperam o incidente acontecer para reagir, não bastam contra ameaças persistentes avançadas (APTs). Leia pensando na Aula 11: que hipótese de caça você formularia para encontrar um invasor que já está lá dentro e se esforça para parecer um usuário comum?
- **Nome do livro:** LEVI, Hiago Kin. *Confronto cibernético*: técnicas e táticas de enfrentamento e resposta a ameaças persistentes avançadas (APTs). Rio de Janeiro: Brasport, 2026. *E-book*.
- **Capítulo:** 3 — Por que o padrão de resposta do NIST é insuficiente contra APTs
- **Link de acesso:** <https://plataforma.bvirtual.com.br/Acervo/Publicacao/235882>
- **Aula em que entra:** Aula 11

### Para mergulhar no assunto (saiba mais)

- **Texto provocativo:** Quantas configurações separam um servidor recém-instalado de um servidor endurecido? Os CIS Benchmarks são guias gratuitos, escritos por consenso entre profissionais do mundo inteiro, com centenas de recomendações para sistemas operacionais, nuvem e aplicações. Baixe o *benchmark* do sistema que você mais usa, escolha cinco recomendações de nível 1 e confira quantas o seu computador já atende.
- **Link:** <https://www.cisecurity.org/cis-benchmarks> (download gratuito em PDF mediante cadastro; conteúdo em inglês)
- **Link complementar:** documentação oficial do Security Onion 2.4, a plataforma aberta de monitoramento de rede usada como referência na Aula 9 — <https://docs.securityonion.net/en/2.4/>
- **Aula em que entra:** Aula 12 (e Aula 9, no link complementar)

### Podcast (curadoria, até 45 min)

- **Texto provocativo:** Analistas de SOC começam o dia se atualizando sobre o que os adversários estão fazendo. Neste episódio de cerca de 10 minutos, o SANS Internet Stormcast comenta, entre outros assuntos, truques de ofuscação do *malware* Formbook. Ouça e reflita com o que vimos na Aula 10: que tipo de detecção sobrevive melhor à ofuscação, a assinatura do arquivo ou o comportamento do programa em execução?
- **Nome do podcast:** SANS Internet Stormcast
- **Nome do episódio:** SANS Stormcast Friday, November 14th, 2025: SmartApeSG and ClickFix; Formbook Obfuscation Tricks; Sudo-rs Vulnerabilities; SANS Holiday Hack Challenge (14 nov. 2025, em inglês, cerca de 10 min)
- **Link:** <https://www.youtube.com/watch?v=lkHDgFJUZv0> (página do episódio: <https://isc.sans.edu/podcastdetail/9700>)
- **Aula em que entra:** Aula 10

### Artigo científico

- **Texto provocativo:** E se o próprio sistema de monitoramento pudesse ordenar os alertas pela probabilidade de serem ataques reais, em vez de deixar o analista se afogar na fila? Este artigo, apresentado em um dos principais simpósios de segurança de redes, propõe usar o histórico de causalidade dos eventos (proveniência) para reduzir a fadiga de alertas. Leia e reflita: que limites essa automação ainda tem, e que fontes de telemetria ela exige?
- **Link:** <https://www.ndss-symposium.org/ndss-paper/nodoze-combatting-threat-alert-fatigue-with-automated-provenance-triage/>
- **Aula em que entra:** Aula 9
- **Referência ABNT:** HASSAN, Wajih Ul *et al*. NoDoze: combatting threat alert fatigue with automated provenance triage. *In*: NETWORK AND DISTRIBUTED SYSTEM SECURITY SYMPOSIUM (NDSS), 2019, San Diego. *Proceedings* [...]. Reston: Internet Society, 2019.
