# Unidade 4 — Resposta a Incidentes e Purple Team

Disciplina: Red Team & Blue Team Strategies  
Professor-conteudista: Afonso Cesar Lelis Brandão  
Prazo de entrega: 20/12/2026  
Template de origem: `documentos/Unidade 4/TEMPLATE - Unidade 4_nome da disciplina.docx`

> Versão alinhada à **ementa oficial** enviada pela coordenação em 18/11/2026 (`EMENTA.md`).
> Recursos visuais indicados entre colchetes, como pede o template; a equipe de produção substitui pelas imagens finais.

## Aula 13 — Ciclo de resposta a incidentes: preparação, detecção, contenção, erradicação e recuperação

### O que você verá nesta unidade

Nas Unidades 2 e 3, você estudou separadamente o lado que ataca e o lado que defende. Nesta última unidade, os dois lados passam a trabalhar sobre o mesmo caso. Na Aula 13, você vai conduzir o ciclo de resposta a incidentes, da preparação à recuperação; na Aula 14, coletar evidências e montar a linha do tempo do incidente; na Aula 15, validar as detecções em exercícios *purple team* contra técnicas emuladas; e, na Aula 16, escrever o relatório final, com achados, riscos, recomendações e métricas de melhoria. O objetivo é que você saiba responder a um incidente com método, preservar o que ele deixou de rastro, provar que a defesa melhorou e comunicar o resultado a quem decide. A justificativa é prática: toda organização acaba enfrentando um incidente, e o que diferencia as que se recuperam bem é a resposta organizada antes, durante e depois dele.

### Texto base

Às 23:14 de uma terça-feira, um alerta de severidade alta avisa que uma ferramenta de acesso remoto não aprovada foi instalada no servidor do ERP. O plantão só o abre às 03:20. Quem decide o que fazer? O servidor deve ser desligado ou isolado? É preciso avisar a diretoria, os alunos, a autoridade de proteção de dados? Organizações que só discutem essas perguntas durante o incidente perdem o recurso mais escasso da resposta: o tempo. Por isso, a resposta a incidentes começa muito antes do alerta, na **preparação**.

#### Evento, alerta e incidente

Nem todo evento é um incidente. Um **evento** é qualquer ocorrência observável, como um *login* ou uma conexão de rede. Um **alerta** é a sinalização, gerada por uma regra, de que um evento pode ser malicioso. Um **incidente** é uma ocorrência que compromete, ou ameaça de forma iminente, a confidencialidade, a integridade ou a disponibilidade de sistemas e dados. Declarar um incidente é uma decisão formal: ela mobiliza pessoas, abre um registro e, muitas vezes, dispara obrigações legais.

#### O ciclo do NIST: da Rev. 2 à Rev. 3

O guia NIST SP 800-61 Rev. 2 (CICHONSKI *et al*., 2012), referência da bibliografia desta disciplina, organiza a resposta em quatro fases: **preparação**; **detecção e análise**; **contenção, erradicação e recuperação**; e **atividade pós-incidente**, que devolve as lições à preparação. Em abril de 2025, o NIST publicou a **Rev. 3** (NELSON *et al*., 2025), que substitui a anterior e reorganiza as recomendações como um perfil do CSF 2.0. A resposta deixa de ser um processo isolado e passa a fazer parte da gestão de riscos cibernéticos.

| Fase da Rev. 2 | Funções do CSF 2.0 (Rev. 3) | Exemplos de atividades |
|---|---|---|
| Preparação | Governar, Identificar, Proteger | Políticas, papéis, inventário, *playbooks*, treinamentos |
| Detecção e análise | Detectar | Triagem de alertas, escopo e severidade |
| Contenção, erradicação e recuperação | Responder, Recuperar | Isolar máquinas, remover persistência, restaurar *backups* |
| Atividade pós-incidente | Identificar (melhoria) | Lições aprendidas, ajuste de detecções e controles |

[Imagem 1 — Diagrama do NIST SP 800-61 Rev. 3 que associa as atividades de preparação, resposta e recuperação às seis funções do CSF 2.0. Texto alternativo: "Diagrama circular com as funções Governar, Identificar, Proteger, Detectar, Responder e Recuperar e as atividades de resposta a incidentes ligadas a cada uma". Figura de domínio público do NIST (obra do governo dos Estados Unidos).]

#### Preparação: *playbooks* e papéis

Um ***playbook*** descreve, passo a passo, como responder a um tipo de incidente (*ransomware*, conta comprometida, ferramenta de acesso remoto não aprovada), com responsáveis, critérios de decisão, contatos e prazos. Parte dos passos pode ser automatizada por plataformas SOAR (orquestração, automação e resposta), como isolar uma máquina ou bloquear um endereço. Os papéis também são definidos antes: o **coordenador do incidente** decide e prioriza; os **analistas** investigam e executam; e as áreas **jurídica**, de **comunicação** e de **privacidade** (o encarregado de dados) participam desde as primeiras horas.

[Imagem 2 — Fluxograma de um *playbook* de acesso remoto não aprovado: alerta, triagem, isolar o servidor, bloquear conta e destino, preservar evidências, acionar jurídico e encarregado, erradicar, recuperar e lições aprendidas. Texto alternativo: "Fluxograma de playbook de resposta a incidente com responsáveis e pontos de decisão". Pode ser recriado pela equipe de produção.]

#### Detecção e análise: o console de resposta

Na detecção e análise, a equipe confirma o alerta, define o escopo (quais máquinas, contas e dados) e a severidade. O **Wazuh**, plataforma aberta de SIEM e XDR, é um exemplo de console de resposta: os agentes enviam eventos de sistema, as regras atribuem um nível de 0 a 15 a cada alerta e o módulo de *active response* executa ações configuradas, como bloquear um endereço no *firewall* do *host*. Ele também pode ser usado dentro do Security Onion, que soma a ele a análise de tráfego de rede.

[Imagem 3 — Tela do painel do Wazuh com a lista de alertas de segurança, níveis e agentes. Texto alternativo: "Painel do Wazuh mostrando alertas classificados por nível e por máquina monitorada". Captura de tela do projeto de código aberto Wazuh (licença GPLv2), ou sugestão de busca no Envato: "security operations dashboard".]

#### Contenção, erradicação e recuperação

A **contenção** impede que o dano aumente: isolar a máquina pelo EDR, desabilitar a conta usada e bloquear o destino das conexões. Há uma tensão com as evidências: desligar o servidor interrompe o ataque, mas apaga a memória volátil, onde estão processos e conexões. Por isso, o *playbook* manda isolar sem desligar, e a coleta segue regras próprias, assunto da Aula 14. A **erradicação** remove a ferramenta e as contas do invasor, redefine credenciais e corrige a porta de entrada. A **recuperação** restaura os sistemas a partir de *backups* íntegros, anteriores ao comprometimento, e monitora com atenção redobrada.

#### Comunicação à ANPD

O art. 48 da LGPD determina que o controlador comunique à ANPD e aos titulares o incidente de segurança que possa acarretar risco ou dano relevante. A **Resolução CD/ANPD nº 15/2024** fixou o prazo de **três dias úteis**, contados do conhecimento de que o incidente afetou dados pessoais, para a comunicação à ANPD (art. 6º) e aos titulares (art. 9º), e exige que o controlador mantenha o registro do incidente por no mínimo cinco anos (art. 10). Para agentes de tratamento de pequeno porte, os prazos contam em dobro. O prazo corre do conhecimento, e não do fim da investigação: o encarregado e o jurídico precisam entrar cedo.

[Imagem 4 — Linha do tempo de um incidente com os marcos primeiro evento, alerta, triagem, contenção, conhecimento de que dados pessoais foram afetados e prazo de três dias úteis para a comunicação. Texto alternativo: "Linha do tempo de resposta a incidente com o prazo de comunicação à ANPD destacado". Pode ser recriada pela equipe de produção.]

#### Exemplo numérico: tempos, prazo e prioridade

No caso da Rede Tatame, o primeiro evento malicioso ocorreu às 22:58:10 de 01/12, o alerta às 23:14:40, a triagem e a abertura do caso às 03:20 de 02/12 e a contenção às 03:41. O **MTTD** (*mean time to detect*, aqui medido até a abertura do caso) foi de **4 h 21 min 50 s**; o **MTTR** (*mean time to respond*, da abertura à contenção), de **21 min**. O alerta esperou **4 h 05 min 20 s** na fila: a regra funcionou, mas o alerta não foi tratado a tempo. A ciência de que dados pessoais foram afetados veio às 10:30 de quarta-feira, 02/12. Contando três dias úteis, quinta (03/12), sexta (04/12) e segunda (07/12), o prazo de comunicação termina em **07/12/2026**.

Com vários incidentes abertos, a equipe pode usar uma pontuação simples: **prioridade = criticidade do ativo (1 a 5) × confiança na detecção (1 a 3) × abrangência (1 a 3)**. O acesso remoto não aprovado no ERP soma 5 × 3 × 2 = **30**; um notebook que acessou domínio recém-registrado, 3 × 2 × 1 = **6**; uma varredura barrada pelo WAF, 2 × 2 × 1 = **4**. A fórmula não substitui o julgamento do coordenador, mas deixa a decisão explícita e auditável.

#### Atividade pós-incidente: lições aprendidas

A reunião de lições aprendidas é feita sem caça a culpados e responde a três perguntas: o que funcionou, onde a detecção ou a decisão demorou e o que precisa mudar. Cada resposta vira uma ação com dono e prazo, como escalonar alertas altos não triados em 30 minutos ou ligar a fonte que não viu a saída dos dados. Essas ações são testadas na Aula 15.

#### Pontos-chave

- Evento, alerta e incidente são conceitos diferentes, e declarar um incidente é uma decisão formal.
- O NIST SP 800-61 Rev. 2 descreve quatro fases; a Rev. 3 as distribui pelas seis funções do CSF 2.0.
- *Playbooks* e papéis definidos antes do incidente economizam o tempo mais valioso da resposta.
- Contenção isola sem destruir evidências; erradicação remove o invasor; recuperação usa *backup* íntegro.
- A Resolução CD/ANPD nº 15/2024 exige comunicação em três dias úteis, contados do conhecimento.

### Referências da aula

AGÊNCIA NACIONAL DE PROTEÇÃO DE DADOS (Brasil). Resolução CD/ANPD nº 15, de 24 de abril de 2024. Aprova o Regulamento de Comunicação de Incidente de Segurança. *Diário Oficial da União*, Brasília, DF, 26 abr. 2024.

BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). *Diário Oficial da União*, Brasília, DF, 15 ago. 2018.

CICHONSKI, Paul; MILLAR, Tom; GRANCE, Tim; SCARFONE, Karen. *Computer security incident handling guide*. Gaithersburg: NIST, 2012. (NIST SP 800-61 Rev. 2). DOI: 10.6028/NIST.SP.800-61r2.

NELSON, Alex; REKHI, Sanjay; SOUPPAYA, Murugiah; SCARFONE, Karen. *Incident response recommendations and considerations for cybersecurity risk management*: a CSF 2.0 community profile. Gaithersburg: NIST, 2025. (NIST SP 800-61 Rev. 3). DOI: 10.6028/NIST.SP.800-61r3.

WAZUH. *Wazuh documentation*: active response. Disponível em: <https://documentation.wazuh.com/current/user-manual/capabilities/active-response/index.html>. Acesso em: 22 nov. 2026.

### Roteiro da Videoaula 13 — "Quatro horas na fila: o que fazer quando o alerta finalmente é aberto?"

Duração-alvo: 20 a 30 minutos. Deck: unidade_4/slides/aula13.html (23 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:30)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa disciplina, agora abrindo a Unidade 4, a última, com a aula de resposta a incidentes. Nenhuma defesa segura tudo, e um dia alguém entra. A pergunta é: o que a equipe faz quando descobre uma invasão? Olhando o sumário, a gente sai do problema, um alerta que esperou quatro horas na fila, e passa pelos conceitos. Depois vêm os laboratórios e, no fim, as lições aprendidas. E pode ficar em paz: cada sigla eu explico quando aparecer."
[Tela: capa; parar 5 segundos no sumário]

**Slide 3 — O problema de hoje na Rede Tatame (0:30–3:05)**
Fala: "A gente sempre começa pela pergunta da aula: como a Rede Tatame conduz este incidente, contendo sem destruir evidências, recuperando o ERP e comunicando a ANPD no prazo? Tem duas siglas aí. ANPD é a Autoridade Nacional de Proteção de Dados, o órgão federal que fiscaliza como as empresas cuidam dos dados das pessoas. E ERP vem do inglês Enterprise Resource Planning, planejamento de recursos da empresa. Na prática, é o sistema de gestão da empresa, que aqui cuida do financeiro. Agora o caso, na Rede Tatame, a nossa rede fictícia de academias. Terça-feira, 1º de dezembro, 23h14. Toca um alerta da regra R8. Regra é uma instrução escrita no sistema de monitoramento, do tipo 'se acontecer tal coisa, me avise'. O R é de regra, e o 8 é o número dela. A R8 avisa quando alguém instala uma ferramenta de acesso remoto não aprovada, ou seja, um programa que permite controlar o computador a distância. O programa se chama ConectaJá, e foi instalado no SRV-ERP-01, o servidor do ERP. Esse nome comprido é só a etiqueta da máquina: SRV de servidor, ERP do sistema que roda nele e 01 porque é o primeiro. O alerta é de severidade alta. Só que a Luiza Ferraz, de plantão no SOC, só o abre às 3h20 da madrugada. SOC vem de Security Operations Center, centro de operações de segurança. É a central de monitoramento, a equipe que vigia os alertas dia e noite. E tem mais. A conta usada é a do Caio Mendes, da TI, a área de tecnologia da informação. E o servidor está conversando com um endereço de fora da empresa, o 198.51.100.77. Esse número é um endereço IP, de Internet Protocol, protocolo da internet. Ele identifica cada máquina na rede, como o número de uma casa na rua. E o ERP guarda nome, CPF e situação de pagamento de alunos e responsáveis, inclusive de menores. Olha o mapa à direita. O caminho em destaque sai da internet e entra pela VPN. VPN quer dizer Virtual Private Network, rede privada virtual. É o túnel protegido por onde o funcionário, de casa, acessa a rede da empresa. Depois o caminho passa pelo AD, de Active Directory, diretório ativo. É o cadastro central da Microsoft com as contas, as senhas e as permissões de todo mundo. E o caminho chega ao SRV-ERP-01, em vermelho. Guarda os papéis: a Marina Prado, a diretora de segurança, coordena; a Luiza está no SOC; o Caio é da TI; e o Rafael Tavares cuida das regras de detecção."
[Take de apoio: sala de monitoramento à noite, analista diante de alertas na tela — Envato]

**Slide 4 — O que você verá nesta unidade (3:05–3:40)**
Fala: "Nesta unidade, um mesmo caso atravessa as quatro aulas: o INC-2026-1202-01. INC é de incidente, e o resto é o número do registro, como um protocolo de atendimento. Hoje, a gente conduz a resposta. Na Aula 14, coleta as evidências e monta a linha do tempo. Na Aula 15, faz um exercício *purple team*, em que ataque e defesa trabalham lado a lado para testar se os alertas funcionam. E na Aula 16, escreve o relatório final. Mas, antes de responder a um incidente, a gente precisa combinar o que é um incidente."

**Slide 5 — Evento, alerta e incidente (3:40–4:35)**
Fala: "São três palavras parecidas, e a diferença importa. Evento é qualquer ocorrência observável: um *login*, que é a entrada de alguém num sistema com usuário e senha, uma conexão, um programa instalado. Alerta é a sinalização, gerada por uma regra, de que um evento pode ser malicioso. E incidente é o que compromete, ou ameaça de forma iminente, uma destas três coisas. A confidencialidade: só vê o dado quem tem permissão. A integridade: o dado não é alterado indevidamente. Ou a disponibilidade: o sistema está no ar quando se precisa dele. Pensa num prédio. Alguém passar pela portaria é evento. O sensor da porta apitar é alerta. Confirmar que entrou um estranho, isso é incidente. Então, quando a Luiza declara o incidente às 3h20, ela toma uma decisão formal: abre um registro, chama pessoas e pode disparar obrigações legais. E existe um manual para o que vem depois?"

**Slide 6 — NIST SP 800-61: da Rev. 2 à Rev. 3 (4:35–5:30)**
Fala: "Existe. NIST é a sigla de National Institute of Standards and Technology, o instituto de padrões e tecnologia do governo americano. Os guias dele levam as letras SP, de Special Publication, publicação especial, e um número. O de resposta a incidentes é o SP 800-61. A Revisão 2, de 2012, que está na bibliografia da disciplina, tem quatro fases: preparação; detecção e análise; contenção, erradicação e recuperação; e atividade pós-incidente. Trocando em miúdos: se preparar antes; perceber e entender o ataque; segurar o estrago, tirar o invasor e voltar ao normal; e, por fim, aprender com o que aconteceu. Em abril de 2025 saiu a Revisão 3, que substitui a anterior. Ela encaixa a resposta no CSF 2.0. CSF é Cybersecurity Framework, a estrutura de cibersegurança do próprio NIST: um modelo que organiza toda a segurança de uma empresa em seis funções. A tabela mostra como cada fase antiga se encaixa nessas funções. Vamos ver isso animado no laboratório."

**Slide 7 — Laboratório: as quatro fases dentro das seis funções (5:30–7:05)**
Objetivo: situar o ciclo clássico dentro do CSF 2.0 e ver o nosso incidente nesse mapa.
Na tela:
1. O diagrama abre no passo "Rev. 2 (2012) · o ciclo clássico" (contador "1 / 7"). Apontar as quatro caixas da esquerda.
2. Clicar em "▶ Avançar": "Rev. 3 (2025) · seis funções do CSF 2.0"; apontar as seis caixas da direita.
3. Clicar em "▶ Avançar" três vezes, parando em cada ligação: Preparação; Detecção e análise; Contenção, erradicação e recuperação.
4. Clicar em "▶ Avançar": "Pós-incidente: Identificar (melhoria)", com a seta tracejada.
5. Clicar em "▶ Avançar" uma última vez: "O INC-2026-1202-01 no mapa" (contador "7 / 7").
Fala: "À esquerda estão as quatro fases da Revisão 2, na ordem em que acontecem. À direita, as seis funções do CSF 2.0. Repara: a preparação acende três funções de uma vez. Políticas, inventário, treinamento e *playbooks*, que são os roteiros de resposta do próximo slide, passam a ser assunto da gestão, e não só da equipe de resposta. Detecção e análise vão para Detectar. Aqui entram as ferramentas da Unidade 3. O SIEM, de Security Information and Event Management, gerenciamento de informações e eventos de segurança. É a central que recebe os registros de todos os equipamentos, deixa a gente pesquisar e gera os alertas. O EDR, de Endpoint Detection and Response, detecção e resposta no *endpoint*. *Endpoint* é a ponta da rede: o notebook, o computador, o servidor. Então o EDR é um vigia instalado em cada máquina, que observa o que acontece nela e consegue reagir. E a caça a ameaças, a busca ativa por um invasor que nenhum alerta apontou. Contenção, erradicação e recuperação se dividem entre Responder e Recuperar. E o pós-incidente volta, pela seta tracejada, para Identificar. No último passo aparece o nosso caso no mapa: o *playbook* aprovado pela Marina em Governar, o alerta das 23h14 em Detectar, o isolamento das 3h41 em Responder, o *backup*, a cópia de segurança, em Recuperar, e a reunião de 9 de dezembro em Identificar."
Atenção: use "▶ Avançar"; o botão "⏯ Auto" troca de passo sozinho e atrapalha a narração. Espere os pacotes animados percorrerem as ligações antes de clicar de novo.
Conclusão: "A Rev. 3 mantém as atividades das quatro fases, mas as coloca dentro da gestão de riscos da organização inteira."
[Tela: gravação do laboratório do slide 7]

**Slide 8 — *Playbooks* e papéis (7:05–7:55)**
Fala: "A preparação entrega dois produtos concretos. O primeiro é o *playbook*. O nome vem do esporte: é o caderno de jogadas ensaiadas do time. Aqui, é um roteiro, passo a passo, para um tipo de incidente, com responsáveis, critérios de decisão, contatos e prazos. Parte dele pode ser automatizada por uma plataforma SOAR. A sigla vem de Security Orchestration, Automation and Response: orquestração, automação e resposta de segurança. É uma ferramenta que executa sozinha passos do roteiro, como isolar uma máquina. O segundo produto são os papéis, quer dizer, quem faz o quê. O coordenador decide e prioriza. Os analistas investigam e executam. E o jurídico, a comunicação e o encarregado de dados entram desde as primeiras horas. O encarregado é a pessoa que responde, na empresa, pela proteção de dados pessoais. Afinal, às 3h20 da madrugada, ninguém deveria estar perguntando quem decide."

**Slide 9 — Antes do código: onde achar e como instalar o que o laboratório usa (7:55–9:05)**
Fala: "O próximo laboratório tem código, então vamos ver antes o que ele usa. O VS Code, abreviação de Visual Studio Code, é o editor de código da Microsoft, o programa onde a gente abre e escreve os arquivos. O Python 3.12 é a linguagem de programação. Os dois saem dos sites oficiais. O *playbook* é escrito em YAML. A sigla é uma brincadeira dos criadores, sem significado técnico para decorar. YAML é um formato de texto simples para configurações, organizado por recuo, que gente e programa conseguem ler. Só que, para o Python ler YAML, falta um pacote, isto é, um código pronto feito por terceiros. É o PyYAML, que vem do PyPI. PyPI quer dizer Python Package Index, índice de pacotes do Python. É o repositório oficial, uma espécie de loja de aplicativos da linguagem. E aqui tem uma armadilha. O código escreve `import yaml`, mas o pacote se chama PyYAML, e existe outro projeto de nome parecido, o `pyaml`. Então confere letra por letra e fixa a versão, isto é, escreve exatamente qual versão instalar. Por quê? Porque a ferramenta usada no incidente tem de ser a mesma que foi testada antes dele."

**Slide 10 — Laboratório: o *playbook* de acesso remoto não aprovado (9:05–13:05)**
Objetivo: mostrar que um *playbook* revisado e conferido por código diz quem faz o quê, em que ordem e com que prazo.
Na tela (o VS Code ocupa o slide inteiro; o roteiro do laboratório abre e fecha com a tecla G ou com o botão "☰ Roteiro" da barra de status e deve ficar fechado durante a gravação):
1. No painel do terminal, clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto". Durante a instalação, o editor mostra o `requirements.txt`.
2. No explorador, abrir `acesso-remoto-v1.yaml`, na pasta `playbooks`, e rolar devagar.
3. Abrir `acesso-remoto-v2.yaml` e parar nas linhas destacadas.
4. Abrir `validar_playbook.py`, na pasta `ferramentas`.
5. Clicar em "▶ Validar v1".
6. Clicar em "▶ Validar v2".
7. Clicar em "▶ Prazo ANPD (02/12)", que abre o `prazo_anpd.py`.
Fala (preparação): "A tela tem três partes: arquivos à esquerda, editor no meio e, embaixo, o terminal, onde a gente digita comandos. Vamos um de cada vez. O `python3 --version` só pergunta qual Python está instalado: 3.12.7. No segundo, `python3 -m venv .venv`, o `-m venv` manda o Python criar um ambiente virtual, e `.venv` é a pasta onde ele vai morar. Ambiente virtual é uma instalação separada só para este projeto, que não se mistura com o resto do computador. O `source .venv/bin/activate` liga esse ambiente; repara no `(.venv)` no início da linha. Agora o `pip install -r requirements.txt`. O `pip` é o instalador de pacotes do Python, e o `-r` diz: instale o que está listado neste arquivo. O arquivo, aberto no editor, tem uma linha só, `PyYAML==6.0.3`. Os dois sinais de igual fixam exatamente essa versão. Na saída, 'Downloading' mostra o arquivo que veio do PyPI, e 'Successfully installed' confirma. Por fim, o `pip list` mostra o que ficou instalado: só o pip e o PyYAML."
Fala (arquivos e execuções): "Agora os *playbooks*. Para ler YAML, bastam três coisas. Cada linha é um nome, dois-pontos e um valor. O traço começa um item de lista. E depois da cerquilha vem comentário. A v1 é um rascunho de 2025 que ninguém revisou. Lê comigo os `id` das etapas: triagem, que é o primeiro atendimento do alerta, como no pronto-socorro, isolar, erradicar e só depois preservar. Percebeu o problema? Ela apaga o rastro antes de guardar a prova. É como lavar a cena antes de a perícia chegar. E a etapa 'acionar' avisa só o coordenador e o jurídico, sem dizer quem é o responsável. Já a v2 foi revisada em 25 de novembro pela Marina e pela Luiza. No gatilho tem uma linha nova, `triagem_maxima_min: 30`: alerta alto sem triagem em 30 minutos sobe para alguém acima. Ela isola com um comentário bem claro, 'isolar, não desligar: a memória é evidência'. Preserva antes de erradicar, aciona o encarregado e a comunicação e termina com as lições aprendidas. E como garantir que um *playbook* não tem furo? Com um programa que confere. Abro o validador. Os `import` carregam o `sys`, que lê o que foi digitado na linha de comando, e o `yaml`. `OBRIGATORIOS` guarda os quatro papéis que têm de ser avisados. Na linha destacada, `sys.argv[1]` é o nome do arquivo que eu passo ao rodar, e o `yaml.safe_load` transforma o texto em dados que o Python entende. Depois vêm quatro perguntas. O `for` passa por cada etapa e pergunta: ela tem `responsavel` ou é automática? Em seguida, o programa junta todo mundo que aparece em algum `notificar` e subtrai dos obrigatórios; o que sobrar é papel esquecido. A linha com `ids.index` compara posições: se 'preservar' vem depois de 'erradicar', é problema. E a última pergunta: existe a etapa de lições aprendidas? Clico em Validar v1. Olha o comando: `python`, o nome do programa e o arquivo a conferir. A saída traz quatro problemas em vermelho, exatamente os que a gente leu: 'acionar' sem responsável, comunicação e encarregado nunca acionados, preservação depois da erradicação e a falta das lições aprendidas. Agora a v2: nove etapas, nenhum problema. Falta o prazo legal para avisar a ANPD: três dias úteis. A função `dia_util` responde sim ou não para uma data. O dia da semana tem de ser menor que 5, porque o Python conta segunda como zero e sexta como 4, e a data não pode estar nos feriados. A função `dias_contados` anda um dia de cada vez e só guarda os dias úteis, até juntar três. Rodo com a data 2 de dezembro e leio a saída: conhecimento na quarta; sábado e domingo não contam; os dias úteis são quinta, sexta e segunda. Prazo final: 7 de dezembro."
Atenção: a preparação é simulada e leva cerca de 10 segundos; espere "✓ Ambiente pronto" antes das execuções. As saídas mostradas são as que o código produz de verdade. O script de prazo também aceita `--pequeno-porte`, que conta seis dias úteis (prazo em dobro, até 10/12); comente sem rodar. A regra de contagem e os feriados locais devem ser confirmados com o jurídico.
Conclusão: "Com o *playbook* v2, a madrugada de 2 de dezembro tem roteiro, ordem e prazo. Essa é a parte da preparação na resposta à pergunta da aula."
[Tela: gravação do laboratório do slide 10]

**Slide 11 — O Wazuh como console de resposta (13:05–14:15)**
Fala: "Com o roteiro na mão, vem a detecção e análise. Nessa fase, a equipe confirma o alerta e define a severidade e o escopo, ou seja, quais máquinas, contas e dados estão envolvidos. Severidade é o tamanho do estrago possível. O console que a gente vai usar é o Wazuh, uma plataforma aberta. Ele faz dois papéis. O de SIEM, aquela central que junta os registros e gera os alertas. E o de XDR, de Extended Detection and Response, detecção e resposta estendida. É a ideia do EDR, o vigia de cada máquina, ampliada: além das máquinas, ele acompanha também a rede e a nuvem. Em cada computador roda um agente, um programinha que envia os eventos para a central, e as regras dão a cada alerta um nível de 0 a 15. Quanto maior o número, mais grave. Tem ainda o módulo de *active response*, resposta ativa, que executa ações já configuradas. Um exemplo é bloquear um endereço no *firewall* da máquina, o porteiro que decide que conexão entra e que conexão sai. E o Security Onion, citado na ementa? Ele pode usar o Wazuh e acrescenta a análise do tráfego de rede. Vamos abrir o alerta da Luiza?"

**Slide 12 — Laboratório: a triagem do alerta no Wazuh (14:15–17:50)**
Objetivo: confirmar o alerta da R8, definir o escopo e medir os tempos do caso.
Na tela (o console abre com a busca "1. O alerta da R8" já executada):
1. Ler a linha da busca 1 e a nota amarela abaixo da tabela.
2. Clicar em "2. Quem abriu a sessão?".
3. Clicar em "3. De onde veio a conta?".
4. Clicar em "4. Para onde o ERP fala?" e apontar o histograma.
5. Clicar em "5. Active response: conter".
6. Clicar em "6. Tempos do caso".
Fala: "Esta tela imita o Wazuh, com as buscas salvas do caso à esquerda. Toda consulta tem o mesmo jeito: nome do campo, dois-pontos e o valor procurado. A primeira, `rule.id:100208 and agent.name:SRV-ERP-01`, pede os alertas da regra 100208 vindos do agente SRV-ERP-01. O `and` no meio é 'e': as duas condições têm de valer juntas. E 100208 é o número da R8 dentro do Wazuh. No resultado, uma linha só. Lê comigo as colunas: o horário, 23h14min40s, 35 segundos depois da instalação; o nível 12, de alta importância numa escala que vai até 15; a descrição da R8; e o estado, sem triagem até as 3h20. A segunda busca pergunta quem entrou no servidor. No Windows, cada tipo de evento tem um número. O 4624 é '*logon* feito com sucesso', e o tipo 10 quer dizer que foi por RDP. RDP é Remote Desktop Protocol, protocolo de área de trabalho remota: a pessoa vê e controla a tela do servidor a distância, como se estivesse sentada na frente dele. Às 23h06, a conta caio.mendes entrou assim. Olha a última coluna: o endereço de origem é da VPN, aquele túnel de acesso remoto. A regra que alertaria isso, a R5, estava desligada. A terceira busca vai aos registros da VPN, e aqui entra o MFA, de Multi-Factor Authentication, autenticação multifator. Além da senha, entra uma segunda confirmação: aqui, o celular recebe um pedido para aprovar o acesso. Na tabela, esse pedido aparece como *push*, o nome da notificação que salta na tela do celular. Olha a tabela: seis pedidos seguidos, até um 'aprovado' às 22h58. E repara na origem: 198.51.100.77, o mesmo endereço de fora com que o servidor está conversando. O invasor já tinha a senha e insistiu até a pessoa, cansada, aprovar. É como a campainha tocando sem parar de madrugada, até alguém abrir só para ter sossego. Isso tem nome: fadiga de MFA. E, como houve MFA, a R11, que alerta *login* sem MFA, não disparou. O primeiro evento malicioso do caso é esse *login*, às 22h58min10s. A quarta busca mostra para onde o servidor fala: 19 conexões do ConectaJá para 198.51.100.77, na porta 443, a mesma dos sites seguros, uma a cada cinco minutos, das 2h10 às 3h40. No histograma, o gráfico de barras, fica regular como um relógio. O *proxy*, o intermediário por onde passa a navegação, registra a conexão, mas não o volume: o envio de 2,8 GB só aparece na análise. GB é gigabyte, a unidade que mede o tamanho dos arquivos. A quinta mostra a contenção às 3h41, em três ações, uma por linha. O EDR, o vigia instalado na máquina, isola o servidor sem desligá-lo. A conta é desabilitada no AD, o cadastro central, o que gera o evento 4725, o número do Windows para 'conta desabilitada'. E o `firewall-drop`, um script que já vem com o Wazuh, bloqueia o destino. Script é um pequeno programa, uma lista de comandos que roda sozinha. A sexta resume o caso em duas siglas. MTTD vem de mean time to detect, tempo médio para detectar. Aqui ele vai do primeiro evento à abertura do caso: 4 horas, 21 minutos e 50 segundos. MTTR é mean time to respond, tempo médio para responder. Aqui, da abertura à contenção: 21 minutos. É 'médio' porque, no dia a dia, a equipe tira a média de vários incidentes."
Atenção: os dados e o ID 100208 são fictícios; os campos `rule.id`, `rule.level`, `agent.name` e `data.win.system.eventID` e o script `firewall-drop` existem no Wazuh. Espere a tabela terminar de aparecer antes de clicar na busca seguinte.
Conclusão: "A regra funcionou em 35 segundos. O atraso de 4 horas e 5 minutos está entre o alerta e a triagem, e isso vai para as lições aprendidas."
[Tela: gravação do laboratório do slide 12]

**Slide 13 — Contenção, erradicação e recuperação (17:50–18:55)**
Fala: "Confirmado o incidente, é hora de responder, em três movimentos. Pensa num cano estourado em casa. Primeiro você fecha o registro, depois conserta o cano, e só então seca tudo e religa a água. Aqui é igual. Contenção é fechar o registro, impedir que o dano aumente: isolar o servidor, desabilitar a conta, bloquear o destino. Erradicação é consertar o cano, tirar o invasor de dentro: remover a ferramenta, trocar as senhas e corrigir a porta de entrada, que aqui foi a fadiga de MFA. Recuperação é voltar ao normal: restaurar de um *backup* íntegro, isto é, uma cópia de segurança sem alteração, anterior ao comprometimento, e monitorar com atenção redobrada. E repara no destaque, no quadro azul: isolar, e não desligar. Por quê? Desligar interrompe o ataque, mas apaga a memória, a área de trabalho do computador. Ela só existe enquanto a máquina está ligada e guarda os programas em execução e as conexões abertas. Como coletar essa memória é o assunto da próxima aula. Agora, faz diferença conter cedo ou tarde? Vamos testar."

**Slide 14 — Laboratório: plataforma Rede Tatame, conter a tempo (18:55–20:10)**
Objetivo: ver na plataforma o efeito de conter cedo e de não conter.
Na tela:
1. No seletor de velocidade, ao lado do relógio, escolher "1 s = 5 s".
2. Na aba "Cenários", clicar em "Iniciar cenário" no cartão "Acesso remoto não aprovado e saída de dados".
3. Quando o contador da aba "SOC" acender, abrir o "SOC", clicar em "Investigar" no alerta da R8 (host SRV-ERP-01) e, em seguida, em "Conter".
4. Voltar a "Cenários" e ler a linha do tempo: o passo "Envio de 2,8 GB para armazenamento externo" aparece como "interrompido pela contenção".
5. Trocar a velocidade para "1 s = 1 min" e clicar em "Repetir com as fontes e regras atuais". Não conter nada e esperar os três passos.
Fala: "Agora o mesmo caso no simulador da disciplina, uma plataforma que imita a Rede Tatame inteira. A R8 já vem ligada. Antes de começar, acelero o relógio do simulador. Na aba Cenários, inicio o cenário do acesso remoto não aprovado. O primeiro passo é a instalação do ConectaJá, e em alguns segundos o alerta da R8 chega ao SOC, a central de monitoramento. Clico em Investigar, que mostra a regra e o tempo até o alerta, e em Conter: o servidor fica isolado e o cenário é interrompido. De volta aos Cenários, olha o terceiro passo: o envio dos 2,8 GB está 'interrompido pela contenção'. Agora troco a velocidade, repito o cenário e faço o que o plantão fez naquela madrugada: nada. As conexões periódicas aparecem como 'visto nos logs, sem alerta'. Quer dizer, ficou registrado, mas nenhuma regra olhou. E o envio dos 2,8 GB passa como 'não detectado', porque a fonte de saída de rede, o registro de quanto dado saiu, está desligada. Nos indicadores abaixo da linha do tempo: um detectado, um visto sem alerta e um não detectado."
Atenção: conter antes do terceiro passo, que acontece cerca de 80 segundos depois do início na velocidade "1 s = 5 s". Se as conexões periódicas já tiverem ocorrido, elas aparecem como "visto nos logs, sem alerta"; os passos ainda pendentes ficam como "interrompido pela contenção". "Repetir com as fontes e regras atuais" mantém a R8 ligada; "Reiniciar" volta ao padrão, com a R8 desligada. A plataforma é simulada.
Conclusão: "Conter cedo salva os dados. Com 4 horas de fila, a contenção chega depois da saída."
[Tela: gravação do laboratório do slide 14]

**Slide 15 — Laboratório: o ERP pode voltar à produção? (20:10–22:10)**
Objetivo: conferir a erradicação e a recuperação antes de liberar o SRV-ERP-01.
Na tela:
1. Clicar em "▶ Próximo comando": `Get-WBBackupSet`.
2. "▶ Próximo comando": a busca do serviço ConectaJá.
3. "▶ Próximo comando": `Get-ADUser caio.mendes`.
4. "▶ Próximo comando": `Get-NetFirewallRule`.
5. "▶ Próximo comando": `Test-NetConnection` e a linha final do *checklist*.
Fala: "Contido e erradicado, o ERP já pode voltar? Vamos conferir. Estamos no PowerShell, o terminal de comandos do Windows, dentro do SRV-ERP-01, ainda numa rede de quarentena. É uma rede separada, onde o servidor fica em observação, sem contato com o resto da empresa. Duas dicas antes. Os comandos têm a forma verbo, hífen, substantivo: `Get` alguma coisa quer dizer 'me mostre'. E a barra vertical entrega o resultado de um comando para o seguinte. Primeiro comando: `Get-WBBackupSet` lista os *backups*, e o `Select-Object -Last 3` fica só com os três últimos. O escolhido, em verde, é o de 1º de dezembro às 20h, anterior à invasão, que foi às 22h58. Um posterior poderia trazer o invasor junto. Segundo: `Get-Service` lista os serviços, os programas que rodam em segundo plano, e o `Where-Object` filtra os de nome começado por ConectaJa; o asterisco vale por 'qualquer coisa depois'. Nenhum resultado: a ferramenta foi erradicada. Terceiro: `Get-ADUser caio.mendes` busca a conta no AD, e o `-Properties` pede dois dados a mais. `PasswordLastSet`, a última troca de senha: 3 de dezembro, 9h12. E `Enabled`, que quer dizer habilitada, está em falso: a conta continua desabilitada, e só volta depois de um novo cadastro de MFA com correspondência de número. Nesse modelo, a tela de *login* mostra um número que a pessoa digita no celular; aprovar no automático não funciona mais. Quarto: `Get-NetFirewallRule` procura a regra de *firewall* criada para o incidente. Lê as colunas: direção `Outbound`, de saída, e ação `Block`, bloquear. O último, `Test-NetConnection`, faz a prova real: tenta abrir uma conexão com o 198.51.100.77 na porta 443. `TcpTestSucceeded` falso: não passou, e é isso mesmo que a gente quer. Repara que, nesta conferência, 'falso' é a boa notícia. O *checklist*, a lista de conferência, fecha em cinco de cinco, e o ERP volta à produção às 14h de 3 de dezembro, com monitoração reforçada por 30 dias."
Atenção: o terminal é simulado; os *cmdlets* existem no Windows Server, mas as saídas são ilustrativas. Nenhum comando altera o servidor: são só conferências.
Conclusão: "Recuperar exige provar que o invasor saiu e que o caminho dele está fechado, antes de religar o serviço."
[Tela: gravação do laboratório do slide 15]

**Slide 16 — LGPD e a Resolução CD/ANPD nº 15/2024 (22:10–23:30)**
Fala: "Falta uma parte da pergunta da aula: comunicar no prazo. A LGPD é a Lei Geral de Proteção de Dados Pessoais, a lei brasileira que diz como as empresas podem coletar, guardar e usar os dados das pessoas. E a ANPD, lembra, é a Autoridade Nacional de Proteção de Dados, o órgão que fiscaliza o cumprimento dessa lei. O artigo 48 da lei exige comunicar à ANPD e aos titulares o incidente que possa acarretar risco ou dano relevante. Titulares são as pessoas a quem os dados se referem; aqui, os alunos e os responsáveis. A Resolução número 15 da ANPD, de 2024, fixou o prazo: três dias úteis, contados do conhecimento de que dados pessoais foram afetados. Dia útil é dia de expediente: sábado, domingo e feriado ficam de fora. Vale para a ANPD, no artigo 6º, e para os titulares, no artigo 9º. O registro fica guardado por no mínimo cinco anos, e para agentes de pequeno porte, as organizações menores, os prazos contam em dobro. No nosso caso, a análise confirmou às 10h30 de 2 de dezembro que os 2,8 GB eram planilhas de cobrança de 9.400 alunos e responsáveis. E o prazo corre daí, e não do fim da investigação. Vai até 7 de dezembro, como o script calculou."

**Slide 17 — Exemplo numérico: tempos do incidente e prioridade (23:30–24:40)**
Fala: "Os números do caso estão juntos no slide, em quatro quadros. O MTTD, o tempo para detectar, de 4 horas, 21 minutos e 50 segundos. O MTTR, o tempo para responder, de 21 minutos. As 4 horas, 5 minutos e 20 segundos de alerta na fila. E o prazo da ANPD, em 7 de dezembro. Embaixo tem uma fórmula para quando vários incidentes chegam juntos, como na triagem de um pronto-socorro. Você multiplica três notas. A criticidade do ativo, de 1 a 5: o quanto aquela máquina importa. A confiança, de 1 a 3: o quanto a gente tem certeza de que é ataque. E a abrangência, de 1 a 3: quanta coisa foi atingida. O ERP dá 5 vezes 3 vezes 2, ou 30. Um notebook que acessou um site de endereço recém-registrado dá 3 vezes 2 vezes 1, ou 6. E uma varredura barrada pelo WAF dá 2 vezes 2 vezes 1, ou 4. WAF quer dizer Web Application Firewall, um *firewall* de aplicação *web*. É o filtro que fica na frente do *site* e barra os pedidos maliciosos. E varredura é alguém de fora testando portas e páginas para ver o que responde."

**Slide 18 — Laboratório: qual incidente atender primeiro? (24:40–25:25)**
Objetivo: usar a pontuação para ordenar a fila do plantão.
Na tela:
1. Conferir os valores iniciais e a frase "Ordem de atendimento: A (30), B (6), C (4)."
2. Na linha (B), mudar "Abrangência" para 3.
3. Na linha (B), mudar "Confiança" para 3.
Fala: "Cada linha é um incidente, com as três notas e o resultado no fim. A cor ajuda: verde para nota baixa, amarelo a partir de 10 e vermelho a partir de 20. Agora olha o incidente B, o NB-FIN-031. Esse nome é a etiqueta da máquina: NB de notebook e FIN de financeiro. Imagina que ele também abriu conexão para 198.51.100.77, o endereço do nosso caso. Subo a abrangência para 3: a nota vai de 6 para 18 e fica amarela. Agora a confiança também sobe para 3: 27, em vermelho. Mesmo assim, B continua atrás de A, com 30."
Atenção: a fila se reordena sozinha a cada mudança. Os casos B e C são ilustrativos.
Conclusão: "A pontuação deixa a decisão explícita e auditável, mas quem decide é o coordenador do incidente."
[Tela: gravação do laboratório do slide 18]

**Slide 19 — Lições aprendidas sem caça a culpados (25:25–26:15)**
Fala: "Em 9 de dezembro acontece a reunião de lições aprendidas, sem caça a culpados: a gente procura a falha do processo, não um culpado. O que funcionou? A R8 e a contenção em 21 minutos. Onde demorou? Nas 4 horas e 5 minutos de fila. E o que muda? Alerta alto sem triagem em 30 minutos é escalonado, ou seja, sobe para alguém acima. A VPN adota o MFA com correspondência de número. E a equipe liga a R5, a regra do RDP, e a fonte de saída de rede com a R9, a regra que alerta saída volumosa de dados. Fonte, aqui, é o registro que passa a ser enviado para a central. Sem a fonte, a regra não tem o que olhar. Cada item vira ação com dono e prazo, e as regras novas serão testadas na Aula 15."

**Slide 20 — De volta ao problema (26:15–26:50)**
Fala: "Os quatro quadros resumem o caminho da aula. Preparar, com o *playbook* v2. Detectar e analisar, no Wazuh. Conter e recuperar, isolando sem desligar e restaurando o *backup*. Comunicar e aprender, com o prazo da ANPD e as ações com dono. Então, de volta à pergunta: como a Rede Tatame conduz o incidente? Com o *playbook* pronto, isola o SRV-ERP-01 sem apagar a memória, erradica o ConectaJá e a credencial usada, recupera de um *backup* íntegro, comunica a ANPD em três dias úteis e transforma a demora da triagem em melhoria."

**Slides 21 a 23 — Pontos-chave, referências e encerramento (26:50–27:10)**
Fala: "Para levar desta aula: evento, alerta e incidente são coisas diferentes; *playbooks* e papéis economizam tempo; a contenção isola sem destruir evidências; e a comunicação à ANPD tem três dias úteis. Na próxima aula, a gente volta ao SRV-ERP-01 com a perita M. Teixeira para coletar as evidências e montar a linha do tempo. Até lá!"
[Tela: slide de encerramento por 5 segundos]

## Aula 14 — Coleta de evidências e linha do tempo do incidente

### Texto base

Às 03h41 de 2 de dezembro, a analista de SOC Luiza Ferraz isolou o SRV-ERP-01, o servidor do ERP da sede da Rede Tatame, e conteve o incidente INC-2026-1202-01: uma ferramenta de acesso remoto não aprovada, o ConectaJá, e uma saída de dados para o endereço 198.51.100.77. Conter, porém, não encerra o trabalho. A CISO precisa explicar à diretoria e talvez à ANPD por onde o invasor entrou, o que levou e quando. A resposta depende de **evidências** coletadas do jeito certo e organizadas em uma **linha do tempo** confiável.

#### O que é evidência digital

Evidência digital é qualquer informação armazenada ou transmitida em forma digital que ajude a provar ou refutar um fato: a memória de um servidor, uma imagem de disco, um registro de *login* da VPN, uma captura de tráfego. A ABNT NBR ISO/IEC 27037:2013 organiza o tratamento dessa evidência em quatro processos: **identificação** (reconhecer o que pode ser relevante), **coleta** (retirar o item do local), **aquisição** (produzir uma cópia fiel) e **preservação** (manter a evidência íntegra até o fim do caso). Três exigências atravessam todos eles: o método precisa ser repetível, a evidência precisa ser íntegra e cada ação precisa ficar documentada.

#### A ordem de volatilidade

Nem toda evidência dura o mesmo tempo. A RFC 3227 (Brezinski; Killalea, 2002) recomenda coletar **da mais volátil para a menos volátil**:

1. registradores e cache;
2. tabela de rotas, cache ARP, tabela de processos, estatísticas do núcleo e memória;
3. sistemas de arquivos temporários;
4. disco;
5. dados de registro e monitoramento remotos;
6. configuração física e topologia da rede;
7. mídias de arquivamento.

A consequência prática aparece já na contenção. Desligar o servidor da tomada interrompe o ataque, mas apaga a memória, onde estão o processo da ferramenta maliciosa, as conexões abertas e, às vezes, chaves de sessão. Por isso o SRV-ERP-01 foi **isolado pela rede pelo EDR e mantido ligado**. Luiza coletou primeiro processos, conexões, rotas e cache ARP (03h46), depois os 32 GB de memória (03h58), a imagem do disco de 512 GB (05h30) e, por fim, os registros remotos e a captura do sensor de rede (06h12).

[Imagem 1 — Escada com sete degraus, do mais volátil (registradores e cache, no topo) ao menos volátil (mídias de arquivamento, na base), com um exemplo do incidente em cada degrau. Texto alternativo: "Ordem de volatilidade da RFC 3227 em sete níveis, da memória às mídias de arquivamento". Pode ser recriada pela equipe a partir da RFC 3227, de domínio público.]

#### Cadeia de custódia e integridade

Uma evidência só tem valor se for possível demonstrar o caminho que ela percorreu. A **cadeia de custódia** é esse registro: para cada item, o que é, quem coletou, quando, como (método e ferramenta), onde ficou guardado e cada transferência de mãos. No Brasil, o Código de Processo Penal a define nos arts. 158-A a 158-F, incluídos pela Lei nº 13.964/2019. Mídias físicas seguem em embalagem com **lacre numerado**, cujo número vai para o formulário.

A integridade é comprovada pelo ***hash*** **SHA-256**, uma função que gera uma impressão digital de 256 bits do arquivo. Qualquer alteração, mesmo de um único caractere, produz outro valor. O *hash* é calculado no momento da coleta, registrado no formulário e conferido de novo em cada entrega e antes da análise, que trabalha sempre sobre **cópias**. No incidente, os cinco arquivos foram entregues à perita externa M. Teixeira às 09h10, com o lacre 0457 intacto e os cinco *hashes* conferidos.

[Imagem 2 — Embalagem de evidência com lacre numerado ao lado de um formulário de cadeia de custódia preenchido. Texto alternativo: "Saco de evidência lacrado e formulário de cadeia de custódia sobre uma mesa". Sugestão de busca no Envato: "evidence bag chain of custody".]

#### Linha do tempo e *super timeline*

A linha do tempo reúne, em uma única sequência, os registros de fontes diferentes: VPN, Active Directory (evento 4624, *logon* bem-sucedido), EDR, DNS e *proxy*, sensor de rede e o próprio sistema de casos do SOC. A ***super timeline*** leva a ideia ao limite e ordena juntos todos os carimbos de tempo de um disco e dos registros; a ferramenta livre mais conhecida para isso é o **plaso**, acionado pelo comando `log2timeline`.

O cuidado central é **normalizar os horários para UTC**. A VPN NetGuard da Rede Tatame registra em UTC, enquanto o AD e o SOC usam o horário de Brasília (UTC−3). Lido sem conversão, o *login* das 01h58min10s em UTC parece ter ocorrido depois do RDP das 23h06min42s, uma ordem impossível. Convertido, ele ocorreu às 22h58min10s de 1º de dezembro, oito minutos antes do RDP. Também é preciso conferir se os relógios das máquinas estavam sincronizados e marcar cada linha com a fonte, para que seja possível voltar ao registro original.

[Imagem 3 — Diagrama com seis faixas horizontais (VPN, AD, EDR, *proxy*, sensor de rede e SOC) cujos eventos convergem para uma única linha do tempo em UTC. Texto alternativo: "Eventos de seis fontes de registro reunidos em uma linha do tempo única em UTC". Pode ser recriado pela equipe.]

#### O tráfego de rede como evidência

O sensor de rede grava a captura completa de pacotes (*pcap*) e registros de conexão no estilo do Zeek. Abertos no **Wireshark**, os pacotes podem ser filtrados, por exemplo, com `ip.addr == 198.51.100.77`. Mesmo com o conteúdo cifrado por TLS, os **metadados** contam muito: quem falou com quem, quando, com que regularidade e quanto foi enviado. Conexões em intervalo fixo, como a cada 300 segundos, são a assinatura de um *beacon*, a chamada periódica de uma ferramenta ao seu servidor de controle. Bejtlich (2013) chama essa prática de monitoramento de segurança de rede. No INC-2026-1202-01, a fonte de saída de rede estava desligada no SIEM, e só o sensor registrou os 2,8 GB enviados.

[Imagem 4 — Captura de tela do Wireshark com a lista de pacotes, os detalhes do pacote selecionado e o filtro de exibição aplicado. Texto alternativo: "Janela do Wireshark exibindo pacotes filtrados por endereço IP". Wireshark é software livre (GPL); há capturas de tela no Wikimedia Commons, ou a equipe pode produzir uma.]

#### Exemplo numérico: o que a linha do tempo mede

Com as fontes normalizadas, a linha do tempo do incidente mostra:

| Intervalo | De | Até | Duração |
|---|---|---|---|
| *Login* na VPN até o RDP no SRV-ERP-01 | 22:58:10 | 23:06:42 | 8 min 32 s |
| Alerta da regra R8 até a triagem | 23:14:40 | 03:20:00 | 4 h 05 min 20 s |
| MTTD: primeiro evento até o caso aberto | 22:58:10 | 03:20:00 | 4 h 21 min 50 s |
| MTTR: caso aberto até a contenção | 03:20:00 | 03:41:00 | 21 min |

A saída de dados durou 28 minutos (02h37 às 03h05). Como 28 min = 1.680 s, a taxa média foi de 2.800 MB ÷ 1.680 s ≈ **1,67 MB/s**. O *beacon* fez 19 conexões, das 02h10 às 03h40: são 90 minutos ÷ 5 minutos = 18 intervalos, mais a conexão inicial. A leitura mais importante é outra: das 4 h 21 min até a abertura do caso, **4 h 05 min** foram de alerta parado na fila, e toda a saída de dados aconteceu nesse período.

#### Pontos-chave

- A coleta segue a ordem de volatilidade da RFC 3227: memória antes do disco.
- Isolar o servidor pela rede preserva evidências que desligá-lo apagaria.
- Cadeia de custódia e *hash* SHA-256 tornam a evidência rastreável e verificável.
- A linha do tempo exige converter todos os carimbos de tempo para UTC.
- O tráfego de rede preenche lacunas do SIEM, mesmo com o conteúdo cifrado.

### Referências da aula

ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. *ABNT NBR ISO/IEC 27037*: tecnologia da informação: técnicas de segurança: diretrizes para identificação, coleta, aquisição e preservação de evidência digital. Rio de Janeiro: ABNT, 2013.

BEJTLICH, Richard. *The practice of network security monitoring*: understanding incident detection and response. San Francisco: No Starch Press, 2013.

BRASIL. Lei nº 13.964, de 24 de dezembro de 2019. Aperfeiçoa a legislação penal e processual penal. *Diário Oficial da União*, Brasília, DF, 24 dez. 2019.

BREZINSKI, Dominique; KILLALEA, Tom. *RFC 3227*: guidelines for evidence collection and archiving. [*S. l.*]: IETF, 2002. Disponível em: <https://www.rfc-editor.org/rfc/rfc3227>. Acesso em: 22 nov. 2026.

KENT, Karen *et al*. *SP 800-86*: guide to integrating forensic techniques into incident response. Gaithersburg: NIST, 2006. DOI: 10.6028/NIST.SP.800-86.

SANDERS, Chris; SMITH, Jason. *Applied network security monitoring*: collection, detection, and analysis. Waltham: Syngress, 2013.

### Roteiro da Videoaula 14 — "Desligar ou não desligar? O que as evidências contam sobre a madrugada do incidente"

Duração-alvo: 20 a 30 minutos. Deck: unidade_4/slides/aula14.html (19 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:45)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa unidade, agora com a aula de coleta de evidências e linha do tempo do incidente. Na aula passada, a Rede Tatame, a nossa rede fictícia de academias, respondeu a um incidente e conteve o servidor do ERP. ERP vem de Enterprise Resource Planning, planejamento de recursos da empresa. Na prática, é o sistema de gestão, que aqui cuida do financeiro. E conter, lembra, é segurar o estrago. Hoje a pergunta muda: como provar o que aconteceu? Olhando o sumário, a gente sai do problema e vai até o laboratório final. No caminho: o que é evidência digital, a ordem da coleta, a cadeia de custódia, a linha do tempo e quatro laboratórios."
[Tela: capa; parar 5 segundos no sumário]

**Slide 3 — O problema de hoje na Rede Tatame (0:45–3:00)**
Fala: "A gente sempre começa pela pergunta da aula: como reconstruir o que aconteceu no SRV-ERP-01, em ordem e com provas que resistam a uma contestação? SRV-ERP-01 é só a etiqueta da máquina: SRV de servidor, ERP do sistema que roda nele e 01 porque é o primeiro. Agora a cena. São três e quarenta e um da manhã de 2 de dezembro. A Luiza Ferraz, analista do SOC, acaba de isolar o SRV-ERP-01 pelo EDR. SOC é Security Operations Center, o centro de operações de segurança, a central que vigia os alertas. E EDR é Endpoint Detection and Response, detecção e resposta no *endpoint*. *Endpoint* é a ponta da rede: o notebook, o computador, o servidor. Então o EDR é um vigia instalado em cada máquina, que observa o que acontece nela e consegue reagir, por exemplo cortando a rede. O incidente tem um número de registro, o INC-2026-1202-01, como um protocolo de atendimento. Alguém instalou o ConectaJá, uma ferramenta de acesso remoto não aprovada, e mandou dados para o endereço 198.51.100.77. O dano parou. Só que parar o dano não encerra a história. E quem tem de contar essa história é a Marina Prado, a CISO. CISO é uma sigla em inglês, de Chief Information Security Officer. Em português, é a diretora de segurança da informação, a pessoa que responde pela segurança da empresa inteira. Ela precisa explicar à diretoria, ao jurídico e talvez à ANPD, a Autoridade Nacional de Proteção de Dados, o órgão federal que fiscaliza o uso de dados pessoais, três coisas: por onde o invasor entrou, o que levou e quando. E a perita externa, M. Teixeira, já avisa: evidência sem registro de custódia pode ser contestada. Custódia é a guarda: quem ficou com a prova em cada momento. Repara no mapa. O caminho vai da internet à VPN, de Virtual Private Network, rede privada virtual, o túnel protegido por onde os funcionários acessam a rede da sede estando fora dela. Passa pelo AD, de Active Directory, diretório ativo, o cadastro central da Microsoft com as contas e as permissões. E chega ao SRV-ERP-01, em vermelho. A partir de agora, a gente trabalha como detetive. E detetive começa por onde? Pela prova."
[Take de apoio: sala de SOC de madrugada, analista diante de vários monitores — Envato]

**Slide 4 — O que conta como evidência digital (3:00–4:15)**
Fala: "Evidência digital é qualquer informação em forma digital que ajude a provar ou refutar um fato. Pode ser a memória de um servidor, uma cópia do disco, um *login* na VPN, uma gravação do tráfego de rede. Existe uma norma internacional só para isso, adotada no Brasil pela ABNT, a Associação Brasileira de Normas Técnicas: a ISO/IEC 27037. ISO é a Organização Internacional de Normalização, e IEC é a International Electrotechnical Commission, a Comissão Eletrotécnica Internacional. Ela divide o trabalho em quatro etapas: identificar o que é relevante; coletar, que é recolher o equipamento que guarda os dados; adquirir, que é fazer uma cópia fiel; e preservar até o fim do caso. Em todas valem três exigências. Método que outra pessoa consiga repetir. Evidência íntegra, ou seja, sem alteração. E cada ação documentada. Aqui no Brasil, o Código de Processo Penal define a cadeia de custódia nos artigos 158-A a 158-F, desde a Lei 13.964, de 2019. Cadeia de custódia é o registro de todo o caminho da prova, de mão em mão; a gente volta a ela daqui a pouco. E guarda a frase do quadro azul: a coleta começa na contenção. Mas, com tanta coisa para coletar, o que a gente pega primeiro?"

**Slide 5 — Do mais volátil para o menos volátil (4:15–5:40)**
Fala: "Pega primeiro o que evapora. É isso que volátil quer dizer. É como chegar a um lugar e fotografar as pegadas na areia antes de a maré subir; o cofre de aço pode esperar. Quem dá essa ordem é a RFC 3227, de 2002. RFC quer dizer Request for Comments, pedido de comentários. É assim que se chamam os documentos que definem os padrões da internet. Lê a tabela comigo, de cima para baixo. Os registradores e o cache ficam dentro do processador e somem em nanossegundos; na prática, ficam de fora. Depois vem o que só existe com a máquina ligada. A tabela de rotas, que diz por onde o tráfego sai. O cache ARP. ARP é Address Resolution Protocol, protocolo de resolução de endereços, e esse cache é a lista dos vizinhos de rede com quem a máquina falou há pouco. Os processos, que são os programas em execução. E a memória, que funciona como a mesa de trabalho do computador: tudo o que está aberto fica ali, e some quando a máquina desliga. No SRV-ERP-01, é ali que estão o processo do ConectaJá e as conexões com 198.51.100.77. Em seguida, os arquivos temporários, o disco, que não se apaga ao desligar, os registros guardados em outros sistemas e, por último, as mídias de arquivamento, como o *backup*, a cópia de segurança, da noite de 1º de dezembro. Foi nessa ordem que a Luiza trabalhou. Vamos acompanhar a madrugada dela?"

**Slide 6 — Laboratório: do alerta ao lacre (5:40–7:50)**
Objetivo: seguir, no SRV-ERP-01, a ordem certa da coleta e ver o que se perde com o atalho errado.
Na tela (passo a passo do que clicar, na ordem):
1. O diagrama abre no passo "03:20 · O caso é aberto" (contador "1 / 10"). Apontar o nó "Caso aberto".
2. Clicar em "▶ Avançar": "O atalho errado · Desligar da tomada". O nó "Desligar" fica em destaque de alerta e o resto escurece.
3. Clicar em "▶ Avançar": "03:41 · Isolar pela rede".
4. Clicar em "▶ Avançar" três vezes: "03:46 · Primeiro o mais volátil", "03:58 · Memória RAM" e "05:30 · Imagem do disco".
5. Clicar em "▶ Avançar": "06:12 · Registros remotos".
6. Clicar em "▶ Avançar" três vezes: "Hash de cada arquivo", "Cadeia de custódia" e "09:10 · Entrega à perita" (contador "10 / 10").
Fala: "O caso abre às 03h20, quando a Luiza confirma o alerta da R8, a regra do sistema de monitoramento que avisa sobre ferramenta de acesso remoto não aprovada. E qual é a primeira tentação? Desligar o servidor da tomada. Isso para a saída de dados, mas apaga a memória: o processo do ConectaJá, as conexões abertas e as chaves de sessão, os segredos que cifram cada conexão, somem. Repara como o resto do diagrama escurece. Por isso o *playbook*, o roteiro de resposta da Aula 13, manda isolar. Às 03h41 o EDR, o vigia instalado na máquina, corta a rede do servidor, menos o canal com o próprio console, e a máquina continua ligada. Às 03h46 saem os voláteis: processos, conexões, rotas, ARP. Às 03h58 termina a cópia dos 32 GB de memória. GB é gigabyte, a medida de tamanho de arquivo. Só às 05h30 fica pronta a imagem do disco. E imagem, aqui, não é foto: é uma cópia exata do disco inteiro, bit a bit, guardada num arquivo. Ela vem no formato E01, criado para uma ferramenta de perícia chamada EnCase; o E vem daí. Esse formato guarda o conteúdo e também os dados da aquisição, como quem fez e quando. Os registros remotos vêm por último. Por quê? Porque estão fora do servidor e não se perdem com ele. São os do SIEM, da VPN, do AD, do EDR e o *pcap*. SIEM é Security Information and Event Management, gerenciamento de informações e eventos de segurança: a central que recebe os registros de todos os sistemas, deixa a gente pesquisar e dispara os alertas. E *pcap* vem de packet capture, captura de pacotes: é o arquivo com a gravação do tráfego, feita pelo sensor de rede. Cada arquivo recebe o seu *hash*, uma espécie de impressão digital que eu explico já, já. O formulário registra tudo, o disco externo vai com o lacre 0457 e, às 09h10, a perita M. Teixeira recebe o material."
Atenção: o botão "⏯ Auto" avança sozinho; para gravar, use "▶ Avançar" e leia o texto de cada passo na barra abaixo do diagrama. Os horários seguem a linha do tempo do incidente.
Conclusão: "Isolar, não desligar, e ir do mais volátil para o menos volátil. Essa é a primeira parte da resposta."
[Tela: gravação do laboratório do slide 6]

**Slide 7 — Cadeia de custódia e *hash* SHA-256 (7:50–8:55)**
Fala: "Coletar bem é metade do trabalho. A outra metade é provar que ninguém mexeu. A cadeia de custódia é a biografia da evidência. Para cada item, o formulário diz o que é, quem coletou, quando, como e onde ficou guardado, e registra cada vez que ele muda de mãos. É como a encomenda rastreada: a cada parada, alguém assina que recebeu. Mídia física, como um disco externo, vai em embalagem com lacre numerado, e o número entra no formulário. E como provar que o arquivo não foi alterado? Com o *hash*. É uma conta matemática feita sobre o arquivo inteiro, que devolve um código de tamanho fixo. O SHA-256 é um dos algoritmos mais usados. SHA quer dizer Secure Hash Algorithm, algoritmo de *hash* seguro, e o 256 é o tamanho do código que ele gera: 256 bits, escritos com 64 caracteres. Bit é a menor unidade de informação, um zero ou um. Se um único bit do arquivo mudar, o código muda inteiro. Calcula-se na coleta, confere-se em cada entrega, e a análise trabalha sempre em cópias. Parece mágica? Então vamos ver funcionando."

**Slide 8 — Laboratório: cinco evidências, cinco *hashes* e uma entrega (8:55–11:15)**
Objetivo: comprovar que as evidências entregues à perita são as mesmas que foram coletadas.
Na tela (passo a passo do que clicar, na ordem):
1. Clicar em "▶ Próximo comando": `ls -l evidencias/`.
2. "▶ Próximo comando": `sha256sum evidencias/* | tee evidencias.sha256`.
3. "▶ Próximo comando": `column -s, -t cadeia_custodia.csv`.
4. "▶ Próximo comando" duas vezes: os dois `printf ... | sha256sum`.
5. "▶ Próximo comando": o `echo ... >> cadeia_custodia.csv`.
6. "▶ Próximo comando": `sha256sum -c evidencias.sha256`.
Fala: "Estamos no terminal do Linux, a tela em que a gente digita um comando e lê a resposta logo abaixo. É a estação da Luiza, a NB-SOC-004: NB de notebook, SOC da equipe dela. Vamos comando por comando. O `ls` lista os arquivos de uma pasta, e o `-l` pede o formato longo, com detalhes. Olha a coluna de horário: 03h46 os voláteis, 03h58 a memória, 05h30 o disco, depois o *pcap* e os registros. É a ordem de volatilidade, registrada pelo próprio sistema. No começo de cada linha estão as permissões, `-r--r-----`: só tem a letra r, de leitura. Ninguém consegue gravar nesses arquivos. O segundo comando tem duas partes ligadas por uma barra vertical, que entrega a saída de um programa para o outro. O `sha256sum` calcula o *hash* de cada arquivo da pasta; o asterisco quer dizer 'todos'. E o `tee` mostra o resultado na tela e, ao mesmo tempo, grava no arquivo `evidencias.sha256`, que acompanha o formulário. Na saída, cada linha tem o código de 64 caracteres e o nome do arquivo. O terceiro, `column`, só arruma a tela. O arquivo `cadeia_custodia.csv` é uma tabela em texto, e CSV quer dizer isso mesmo: comma-separated values, valores separados por vírgula. O `-s,` diz que o separador é a vírgula, e o `-t` alinha em tabela. O que aparece é o formulário de custódia: item, descrição, quem, quando, método e o *hash* abreviado, só com o começo e o fim do código. Agora um teste para você ver o *hash* trabalhando. O `printf` escreve o texto INC-2026-1202-01 e o entrega ao `sha256sum`. Repito com o texto terminando em 02. Olha só: mudou apenas o último caractere, e o código é completamente outro. A entrega à perita vira uma linha nova no formulário. O `echo` escreve a linha, e os dois sinais de maior acrescentam no fim do arquivo, sem apagar nada. No formulário de custódia é sempre assim: a gente nunca apaga nem corrige por cima, só acrescenta. Por fim, a perita roda `sha256sum -c`. O `-c` é de conferir: ele recalcula cada *hash* e compara com o que foi gravado na coleta. Cinco vezes OK. Se um arquivo tivesse mudado no caminho, apareceria uma falha no lugar do OK."
Atenção: os *hashes* das evidências são fictícios; os dois do teste com `printf` são os valores reais desses textos. Nenhum comando altera as evidências.
Conclusão: "O formulário conta a história; o *hash* prova que nada mudou."
[Tela: gravação do laboratório do slide 8]

**Slide 9 — Linha do tempo e *super timeline* (11:15–12:35)**
Fala: "Com as evidências guardadas, a pergunta passa a ser outra: em que ordem as coisas aconteceram? A linha do tempo junta os registros de várias fontes numa lista só, ordenada pelo horário. Fonte é cada sistema que guardou um pedaço da história. A *super timeline*, a superlinha do tempo, vai além: ordena todos os carimbos de tempo do disco e dos registros, e dá milhões de linhas. Carimbo de tempo é a data e a hora que o sistema anota em cada arquivo e em cada registro. A ferramenta livre mais usada para isso é o plaso, com o comando `log2timeline`. O grande cuidado é o fuso horário. O UTC, de Coordinated Universal Time, Tempo Universal Coordenado, é o horário de referência mundial, sem fuso. Brasília está três horas atrás dele: meia-noite em UTC é nove da noite aqui. Pensa em testemunhas que olharam relógios de cidades diferentes: antes de comparar os depoimentos, a gente acerta todo mundo pelo mesmo relógio. Então são quatro cuidados: converter tudo para UTC, conferir se os relógios estavam certos, desconfiar de ordem impossível e marcar cada linha com a fonte. Na Rede Tatame, a bagunça é esta: a VPN grava em UTC, o AD e o SOC em horário de Brasília e o *proxy*, o intermediário por onde passa a navegação da sede, sem fuso nenhum."

**Slide 10 — Antes do código: onde achar e como instalar o que o laboratório usa (12:35–13:30)**
Fala: "O próximo laboratório tem código, então vamos ver antes o que ele usa. O VS Code, abreviação de Visual Studio Code, é o editor de código da Microsoft, onde a gente abre e roda os arquivos. O Python 3.12 é a linguagem de programação. Os dois vêm dos sites oficiais. Os módulos `csv`, `json`, `datetime` e `zoneinfo` já fazem parte do Python; módulo é um pedaço de código pronto para uma tarefa. O único pacote de terceiros é o `tzdata`, a tabela de fusos horários do mundo. Quem mantém essa tabela é a IANA, a Internet Assigned Numbers Authority, a autoridade que distribui os números da internet. Ela é necessária no Windows. O Linux e o macOS já trazem essa tabela, mas com o pacote o resultado é o mesmo em qualquer máquina. E, como sempre, confere o nome letra por letra antes de instalar."

**Slide 11 — Laboratório: seis fontes, uma linha do tempo (13:30–17:45)**
Objetivo: juntar seis fontes em uma linha do tempo em UTC e medir os intervalos do incidente.
Na tela (o VS Code ocupa o slide inteiro; o roteiro do laboratório abre e fecha com a tecla G ou com o botão "☰ Roteiro" da barra de status e deve ficar fechado durante a gravação):
1. No terminal, clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto". Durante a instalação, o editor mostra o `requirements.txt`.
2. No explorador, abrir, na pasta `fontes`, `vpn_netguard.csv`, `ad_4624.json`, `edr_srv-erp-01.jsonl`, `proxy_dns.csv`, `sensor_conn.log` e `soc_casos.csv`, nessa ordem.
3. Abrir `linha_do_tempo.py` e parar na função `utc` (linhas destacadas 11 a 16).
4. Clicar em "▶ Montar a linha do tempo" (`python linha_do_tempo.py`).
5. Clicar em "▶ Sem o fuso (erro comum)" (`python linha_do_tempo.py --sem-fuso`).
6. Clicar em "▶ Calcular intervalos" (`python linha_do_tempo.py --intervalos`).
Fala (preparação): "Vamos preparar o ambiente juntos, um comando de cada vez. O `python3 --version` confirma o Python 3.12. O `python3 -m venv .venv` cria um ambiente virtual, uma instalação separada só para este caso, na pasta `.venv`. O `source .venv/bin/activate` liga esse ambiente: repara no `(.venv)` no começo da linha. O `pip` é o instalador de pacotes do Python; com `install -r requirements.txt` ele instala o que o arquivo aberto lista, o `tzdata` na versão 2026.6. 'Successfully installed' confirma, e o `pip list` mostra só o pip e o `tzdata`."
Fala (fontes): "Agora as seis testemunhas. Cada fonte tem o seu formato e o seu fuso. A VPN é um CSV, texto com os campos separados por vírgula. Olha o horário: 01:58:10 com um Z no fim. O Z quer dizer UTC. Ela registra o *login* de `caio.mendes` vindo de 198.51.100.77, com o MFA aprovado na sexta solicitação. MFA vem de Multi-Factor Authentication, autenticação multifator: além da senha, uma segunda confirmação, aqui uma aprovação no celular. O invasor insistiu até alguém aprovar, a chamada fadiga de MFA. O AD vem em JSON, de JavaScript Object Notation, notação de objetos do JavaScript. É um formato de texto com pares de nome e valor entre chaves, e aqui o fuso vem escrito no horário, -03:00. É o evento 4624, que no Windows significa *logon* com sucesso, do tipo 10, por RDP, no SRV-ERP-01. RDP é Remote Desktop Protocol, protocolo de área de trabalho remota, que deixa usar o servidor a distância como se a pessoa estivesse sentada nele. O EDR grava uma linha JSON por evento, também em UTC: a instalação do ConectaJá, o alerta da R8 e o isolamento. O *proxy* grava a hora local sem fuso: 19 conexões, de cinco em cinco minutos. O sensor de rede segue o formato do Zeek, um programa que resume cada conexão em uma linha. O horário é aquele número grande: segundos contados desde 1970, em UTC. Depois vêm a duração, 1.680 segundos, e os bytes enviados, 2,8 bilhões. E o sistema de casos do SOC registra a abertura às 03h20."
Fala (código e execuções): "Agora o programa. A função `utc` decide tudo, e são só quatro linhas. A primeira lê o texto do horário, trocando o Z por +00:00, que é outro jeito de escrever UTC. A segunda pergunta: esse horário veio sem fuso? Se veio, a terceira aplica o fuso padrão da fonte, America/Sao_Paulo. A última converte para UTC. Cada bloco `for` seguinte lê uma fonte e põe na lista `eventos` três coisas: o instante em UTC, o nome da fonte e a descrição. As 19 conexões do *proxy* viram uma linha só, com o intervalo calculado. Depois, `eventos.sort()` ordena tudo pelo instante. Rodo a primeira execução e leio com você, de cima para baixo. São duas colunas de horário, Brasília e UTC. *Login* na VPN às 22h58min10s; RDP às 23h06min42s; ConectaJá às 23h14min05s; alerta, em amarelo, às 23h14min40s; conexões a partir das 02h10; em vermelho, a saída de 2,80 GB às 02h37; o caso às 03h20; e, em verde, o isolamento às 03h41. Agora o erro comum. A opção `--sem-fuso` faz o programa ler o horário da VPN como se fosse local. Olha a linha vermelha: o *login* pulou para 01h58 do dia 2, depois do RDP e da instalação. Faz sentido? Não faz. É impossível acessar o servidor pela VPN antes de entrar na VPN. O teste no fim do código compara o primeiro evento da VPN com o primeiro do AD e acusa: confira o fuso das fontes. Por fim, `--intervalos`, que subtrai um horário do outro. Do *login* ao RDP, 8 minutos e 32 segundos; até a instalação, 15 minutos e 55 segundos; alerta parado até a triagem, 4 horas, 5 minutos e 20 segundos. Aí vêm duas siglas. MTTD vem de mean time to detect, tempo médio para detectar. Aqui, do primeiro evento até o caso aberto: 4 horas, 21 minutos e 50 segundos. MTTR é mean time to respond, tempo médio para responder. Aqui, do caso até a contenção: 21 minutos. E a saída de 2,8 GB levou 28 minutos, 1,67 megabyte por segundo."
Atenção: a preparação do ambiente é simulada e leva cerca de 10 segundos; espere o "✓ Ambiente pronto" antes das execuções. A saída mostrada é a que o código produz de verdade com esses arquivos. Na terceira execução, a primeira linha cinza resume as nove linhas da linha do tempo, que se repetem.
Conclusão: "A linha do tempo só vira prova quando todas as fontes falam o mesmo fuso."
[Tela: gravação do laboratório do slide 11]

**Slide 12 — Exemplo numérico: o que a linha do tempo mede (17:45–18:35)**
Fala: "Vamos ler esses números com calma, porque cada um conta uma parte da história. Do *login* na VPN ao RDP, o acesso à área de trabalho remota do servidor, 8 minutos e 32 segundos: o invasor sabia aonde ir. O alerta da R8 tocou às 23h14min40s, mas a triagem, o primeiro atendimento do alerta, só aconteceu às 03h20: 4 horas e 5 minutos de fila. O MTTD, o tempo para detectar, foi de 4 horas, 21 minutos e 50 segundos, e o MTTR, o tempo para responder, de 21 minutos. A saída de dados, 2,8 GB em 1.680 segundos, que são 28 minutos, dá cerca de 1,67 megabyte por segundo. A leitura que importa está no quadro azul: a saída inteira, das 2h37 às 3h05, aconteceu enquanto o alerta esperava na fila. A resposta foi rápida; a triagem, não."

**Slide 13 — O tráfego também é evidência (18:35–20:10)**
Fala: "Falta ouvir uma fonte: a rede. O sensor da sede é um equipamento que fica escutando o que passa pela rede. Ele grava a captura completa do tráfego, o *pcap*, por alguns dias, e os resumos de conexão no estilo do Zeek, por mais tempo. É a diferença entre guardar a gravação inteira de uma ligação e guardar só a conta do telefone, com quem ligou, quando e por quanto tempo. O Wireshark é o programa gratuito que abre o *pcap* e mostra pacote por pacote. Pacote é cada pedacinho em que a rede divide uma conversa para transportar. Para não se perder, a gente usa filtros de exibição, que escondem o que não interessa. Hoje quase tudo trafega com TLS. A sigla vem de Transport Layer Security, segurança da camada de transporte. É a criptografia por trás do cadeado do navegador, que embaralha o conteúdo para só as duas pontas conseguirem ler. O conteúdo vem cifrado, mas os metadados, os dados sobre a conversa, contam quem falou com quem, quando, com que ritmo e quanto. É como uma carta lacrada: você não lê o que está dentro, mas vê remetente, destinatário, data e peso. Um *beacon* é a chamada periódica de um programa ao servidor que o controla, como quem bate o ponto: o intervalo fixo é a assinatura dele. E atenção ao quadro azul: a fonte de saída de rede estava desligada no SIEM, a central de registros e alertas. Só o sensor viu os 2,8 GB. Vamos abrir esse *pcap*?"

**Slide 14 — Laboratório: o *beacon* e os 2,8 GB no *pcap* do sensor (20:10–23:10)**
Objetivo: confirmar no tráfego o *beacon* e a saída de dados que o SIEM não viu.
Na tela (passo a passo do que clicar, na ordem):
1. Clicar em "1. Conversa com 198.51.100.77" e depois na linha 18230 para abrir os detalhes do pacote.
2. Clicar em "2. Só os Client Hello" e apontar a coluna "Delta" e a linha em vermelho, às 05:37:00.207.
3. Clicar em "3. tcp.stream eq 6" e clicar em uma linha "Application Data".
4. Clicar em "4. Statistics › Conversations" e apontar a linha em vermelho das duas tabelas.
Fala: "Este é o *pcap* do sensor aberto no Wireshark, com a hora em UTC, o horário de referência; para Brasília, é só tirar três horas. Cada linha é um pacote, um pedacinho da conversa. O primeiro filtro, `ip.addr == 198.51.100.77`, diz: mostre só os pacotes em que esse endereço aparece. O `ip` do filtro é de Internet Protocol, protocolo da internet, e o endereço IP é o número que identifica cada máquina na rede. Sobram 2.900.829 dos 4.812.337 da captura, como mostra a barra de baixo. As primeiras linhas são um ciclo completo do *beacon*. O TCP, de Transmission Control Protocol, protocolo de controle de transmissão, é a forma mais comum de dois computadores conversarem com entrega garantida. Ele abre a conexão com um aperto de mão em três pacotes, cada um com a sua marca. SYN, de synchronize, sincronizar: 'quero conversar'. SYN-ACK: 'pode falar'. E ACK, de acknowledgment, confirmação: 'combinado'. Em seguida vem o Client Hello, o 'olá' do cliente, que é o primeiro pacote do TLS, aquela criptografia do cadeado, em que o programa propõe como cifrar a conversa. Depois, poucos pacotes de dados, e o FIN, de finish, terminar, encerra com educação. Clicando em um pacote, o painel de baixo mostra endereços e portas, que continuam legíveis. A porta diz qual serviço atende dentro da máquina; a 443 é a dos sites seguros. O segundo filtro acrescenta `tls.handshake.type == 1`, que é o código do Client Hello: fica um pacote por conexão, 20 ao todo. Acrescentei a coluna Delta, o tempo desde o pacote anterior da lista. Olha os valores: 300 segundos, 300, 300. Cinco minutos cravados: é o *beacon* do ConectaJá batendo o ponto. Gente não navega com intervalo exato; programa, sim. Só que a linha vermelha quebra o ritmo: às 05h37 em UTC, 02h37 em Brasília, abre-se o fluxo 6. O Wireshark numera cada conexão TCP como um fluxo, e o terceiro filtro, `tcp.stream eq 6`, isola essa conexão. Repara na coluna de tamanho: quase só pacotes de 1.514 bytes, o tamanho máximo nessa rede, saindo do 10.10.1.30, que é o endereço do SRV-ERP-01 dentro da sede, até as 06h05 UTC, 1.680 segundos depois. Pacote cheio, um atrás do outro, é sinal de arquivo grande sendo enviado. Clico em um Application Data: o conteúdo é cifrado, não dá para ler, mas dá para saber quem mandou, para onde, quando e quanto. Por fim, o menu Statistics, Conversations, que soma tudo por par de endereços. Na aba IPv4, a versão 4 do protocolo IP, a conta é por par de máquinas: 2,93 GB de 10.10.1.30 para 198.51.100.77. Na aba TCP, a conta é por conexão: o fluxo 6 sozinho tem 2,93 GB, e os fluxos do *beacon* têm 2,3 kB cada, ou seja, quilobytes. Mas por que 2,93 e não 2,80? O Wireshark conta os pacotes inteiros, com os cabeçalhos, que são as etiquetas de endereçamento; o registro do Zeek conta só os dados da aplicação."
Atenção: a lista de pacotes é ilustrativa e foi resumida com linhas de reticências. Os números de pacote seguem a ordem da captura, por isso saltam durante o fluxo 6. Nenhum conteúdo foi decifrado.
Conclusão: "O conteúdo é secreto, mas volume, destino e horário confirmam a linha do tempo."
[Tela: gravação do laboratório do slide 14]

**Slide 15 — Laboratório: plataforma Rede Tatame, o que o SIEM viu e o que só o sensor viu (23:10–25:00)**
Objetivo: ver, no simulador, quais passos do incidente deixaram registro no SIEM.
Na tela (passo a passo do que clicar, na ordem):
1. No seletor de velocidade, ao lado do relógio, escolher "1 s = 1 min".
2. Na aba "Cenários", clicar em "Iniciar cenário" no cartão "Acesso remoto não aprovado e saída de dados" e esperar os três passos da "Linha do tempo" (cerca de 10 segundos).
3. Ir à aba "SOC". Na linha da regra R8, host SRV-ERP-01, clicar em "Investigar" e ler o painel "Investigação"; depois clicar em "Conter".
4. Ir à aba "Arquitetura" e clicar na caixa "SRV-ERP-01".
Fala: "Agora o mesmo incidente no simulador da disciplina. Ele já abre com a R8 ligada, como no dia do incidente. Acelero o relógio e inicio o cenário na aba Cenários. Na linha do tempo aparecem três passos com três desfechos. A instalação do ConectaJá: detectado, pela R8, com os dados do EDR. As conexões periódicas: visto nos logs, sem alerta. A fonte de DNS e *proxy* está ligada, então o registro existe, mas nenhuma regra olha para esse padrão. DNS é Domain Name System, sistema de nomes de domínio: a lista telefônica da internet, que troca o nome de um site pelo endereço numérico dele. E o envio de 2,8 GB: não detectado, porque a fonte de *buckets* e saída de rede está desligada. *Bucket*, que em inglês é balde, é o nome das pastas de armazenamento em nuvem. Esse é o passo que só o sensor de rede viu. Na aba SOC, a central de monitoramento, o alerta da R8 está na fila. Pode aparecer também um alerta da R11, a regra que avisa de *login* sem MFA, para o svc-backup, uma conta de serviço, usada por um programa e não por uma pessoa. Não se assusta: é uma exceção documentada que a gente já conhece, não faz parte do incidente. Em Investigar, o painel mostra a regra, o tempo até o alerta e a linha do tempo correlacionada, só com o passo que gerou sinal. Clico em Conter. Na aba Arquitetura, o mapa da rede, clico na caixa do servidor. O SRV-ERP-01 aparece como isolado pelo SOC, e a telemetria dele, os dados que o EDR envia, continua chegando ao SIEM, exatamente como no isolamento sem desligar."
Atenção: os tempos de alerta, de MTTD e de MTTR do simulador variam a cada execução e correm no relógio simulado, que não é o do incidente. Não clique em "Conter" antes de os três passos aparecerem, porque a contenção interrompe o cenário. Para repetir do zero, use "Reiniciar".
Conclusão: "O SIEM viu um passo, viu outro sem alerta e não viu o terceiro. A lacuna foi preenchida pelo *pcap*."
[Tela: gravação do laboratório do slide 15]

**Slide 16 — De volta ao problema (25:00–25:55)**
Fala: "Então, de volta à pergunta lá do começo: como reconstruir o que aconteceu no SRV-ERP-01, em ordem e com provas que resistam a uma contestação? Primeiro, coletando na ordem certa: servidor isolado e ligado, voláteis e memória antes do disco. Segundo, provando a integridade, ou seja, que nada foi alterado: cinco *hashes* no formulário, lacre 0457 e cinco OK na entrega à perita. Terceiro, montando a linha do tempo com seis fontes em UTC, o mesmo relógio para todas, que mostra o *login* às 22h58 e o MTTD, o tempo para detectar, de 4 horas e 21 minutos. E quarto, fechando a lacuna do SIEM com o tráfego: 2,93 GB em 28 minutos para 198.51.100.77. E essa linha do tempo não fica na gaveta. Ela é a matéria-prima da Aula 15, em que as técnicas do incidente serão emuladas, imitadas de forma controlada, para testar a detecção."

**Slide 17 — Pontos-chave (25:55–26:15)**
Fala: "Para levar desta aula, cinco ideias. Memória antes do disco, como manda a RFC 3227. Isolar em vez de desligar, porque desligar apaga a memória. Cadeia de custódia e *hash* SHA-256, para a prova ser confiável e conferível. Tudo em UTC na linha do tempo. E o tráfego de rede preenchendo as lacunas do SIEM, mesmo com o conteúdo cifrado."

**Slides 18 e 19 — Referências e encerramento (26:15–26:35)**
Fala: "As referências estão no slide, com destaque para a RFC 3227 e para o livro de Richard Bejtlich, da bibliografia da disciplina. Na Aula 15, ataque e defesa vão sentar juntos para emular as técnicas deste incidente e provar que a detecção agora funciona. Obrigado pela companhia, e até lá!"
[Tela: slide de encerramento por 5 segundos]

## Aula 15 — Exercícios *purple team*: validação de detecções contra técnicas emuladas

### Texto base

No incidente INC-2026-1202-01, estudado nas Aulas 13 e 14, dois passos do invasor passaram sem alerta: o RDP da VPN para o SRV-ERP-01, porque a regra R5 estava desligada, e a saída de 2,8 GB, porque a fonte de saída de rede nem chegava ao SIEM. Na reunião de lições aprendidas de 9 de dezembro, a CISO Marina Prado fez a pergunta que ninguém soube responder com números: das regras que a Rede Tatame diz ter, quantas disparariam de verdade contra o mesmo adversário? Responder a essa pergunta é o objetivo de um exercício *purple team*.

#### Exercício *purple* e operação de Red Team

Em uma operação de Red Team tradicional, o Blue Team normalmente não sabe do teste, porque o que se avalia é a reação a um ataque realista. No exercício *purple*, ao contrário, os defensores sabem o que será executado e quando, acompanham cada passo e ajustam a defesa na própria sessão. O objetivo deixa de ser "vencer" e passa a ser **aprender rápido e comprovar a melhoria**.

O *Purple Team Exercise Framework* (PTEF), publicado pela SCYTHE como material gratuito e aberto, descreve esse exercício como uma sessão colaborativa, presencial ou remota, em que as equipes percorrem uma lista de técnicas, conferem a telemetria e os alertas gerados e registram ações de melhoria. O **facilitador** conduz a sessão, controla o tempo e garante que cada discussão termine em uma tarefa com dono e prazo.

[Imagem 1 — Duas pessoas, uma com crachá vermelho e outra com crachá azul, analisando juntas um painel de alertas em uma sala de reunião. Texto alternativo: "Profissionais de ataque e de defesa trabalhando lado a lado diante de um monitor durante um exercício purple". Sugestão de busca no Envato: "cybersecurity team collaboration meeting".]

#### O ciclo emular, observar, ajustar e retestar

Cada técnica do plano percorre um ciclo curto, que pode se repetir várias vezes na mesma tarde:

1. **Emular:** o Red Team executa um caso de teste da técnica, dentro da autorização, e avisa no canal da sessão.
2. **Observar:** o Blue Team confere o **critério de sucesso** combinado antes do exercício: houve **telemetria** (o evento chegou ao tópico esperado)? Houve **alerta** (a regra disparou)? O alerta chegou **a tempo** (por exemplo, em até 5 minutos)? A **resposta** foi adequada (o analista abriu o caso e seguiu o *playbook*)?
3. **Ajustar:** ligar a fonte de dados, criar ou corrigir a regra, documentar uma exceção ou rever o *playbook*.
4. **Retestar:** repetir o mesmo caso de teste para comprovar que o ajuste funciona.

[Imagem 2 — Diagrama circular com quatro etapas, emular, observar, ajustar e retestar, e uma técnica ATT&CK no centro mudando de "hipótese" para "detecção comprovada". Texto alternativo: "Ciclo do exercício purple em quatro etapas, com seta de retorno ao início". Pode ser recriado pela equipe.]

Uma regra ligada e nunca retestada continua sendo uma **hipótese**: pode ter erro de lógica, depender de um registro que não é coletado ou disparar tarde demais.

#### Plano de emulação e casos de teste inofensivos

A **emulação** reproduz o comportamento de um adversário específico, conhecido por inteligência de ameaças; a **simulação** executa técnicas genéricas, sem fidelidade a um ator. O plano da Rede Tatame reúne as técnicas do incidente e as do Grupo Cobalto Austral, com a regra esperada para cada uma. Recursos públicos ajudam a montar esse plano: a *Adversary Emulation Library*, do MITRE Center for Threat-Informed Defense, traz planos baseados em grupos documentados; o Atomic Red Team, da Red Canary, oferece testes pequenos, cada um mapeado a uma técnica ATT&CK; e o Apache Caldera, criado pela MITRE e hoje em incubação na Apache Software Foundation, automatiza a execução dos planos.

Cada caso de teste precisa ser **inofensivo**: usa uma conta de teste (`svc-purple`), dados sintéticos e máquinas descartáveis, e gera o mesmo rastro que a técnica deixaria, sem causar o dano. Vale a regra da Unidade 1: a sessão de 10 de dezembro, das 14h às 18h, só acontece porque a autorização APR-3107, assinada por Marina Prado, define escopo, janela e o que fica de fora, como a rede de pagamentos.

#### Cobertura testada, visibilidade e o ATT&CK Navigator

A **cobertura testada** divide as técnicas que geraram alerta dentro do critério pelo total de técnicas do plano. A **visibilidade** divide as técnicas com telemetria pelo mesmo total. A diferença entre eles mostra onde falta regra e onde falta dado. O resultado é registrado em uma *layer* do ATT&CK Navigator, um arquivo JSON com o nome da camada, o domínio (`enterprise-attack`) e, para cada técnica, o identificador, uma pontuação, uma cor e um comentário. Gerar uma *layer* "antes" e outra "depois" do reteste mostra a evolução na própria matriz, e o denominador é sempre o conjunto de técnicas priorizadas, nunca a matriz inteira.

[Imagem 3 — Duas *layers* do ATT&CK Navigator lado a lado: "antes", com três técnicas verdes, duas amarelas e uma vermelha, e "depois", com cinco verdes e uma amarela. Texto alternativo: "Comparação de mapas de cobertura ATT&CK antes e depois do reteste". Conteúdo da MITRE com licença de uso livre mediante atribuição.]

#### Exemplo numérico: a sessão de 10 de dezembro

O plano tinha **6 técnicas**: T1078 (regra R11), T1087.002 (R13), T1021.001 (R5), T1219 (R8), T1567.002 (R9) e T1490 (R7), com critério de alerta em até 300 segundos. Na primeira execução, T1078, T1219 e T1490 alertaram em 41, 35 e 63 segundos; T1087.002 e T1021.001 tiveram telemetria sem alerta; a T1567.002 não gerou nenhum evento. Cobertura testada: 3 ÷ 6 = **50%**; visibilidade: 5 ÷ 6 ≈ **83%**.

A equipe ligou a R13, ligou a R5 com uma exceção para o servidor de salto da TI de Caio Mendes e ativou a fonte de saída de rede com a R9. No reteste, a R13 alertou em 52 segundos e a R5 em 38. A T1567.002 passou a ter telemetria, mas o alerta veio em 540 segundos, acima do limite, porque a R9 soma o volume em janela de uma hora. Resultado: cobertura testada de 5 ÷ 6 ≈ **83%** e visibilidade de 6 ÷ 6 = **100%**. A ação "reduzir a janela da R9" ficou pendente, com dono Rafael Tavares e prazo em 17/12/2026. Esses números alimentam o relatório final da Aula 16.

#### *Tabletop*, *cyber range* e CTF

O exercício *purple* valida a detecção, mas não testa tudo. O ***tabletop*** reúne técnicos, jurídico, comunicação e diretoria para discutir um cenário apresentado em etapas, com *injects* que forçam decisões; a CISA disponibiliza pacotes gratuitos, e o NIST SP 800-84 orienta o planejamento. O ***cyber range*** é uma rede virtual realista e isolada, usada para treinar a operação técnica sem tocar a produção, como no exercício Locked Shields, da OTAN. Os CTFs (*capture the flag*) desenvolvem habilidades técnicas em desafios com "bandeiras".

[Imagem 4 — Mesa de reunião com executivos e técnicos diante de uma tela com a mensagem "Inject 3: dados de alunos publicados". Texto alternativo: "Equipe multidisciplinar reunida em um exercício tabletop de crise cibernética". Sugestão de busca no Envato: "crisis meeting boardroom".]

#### Pausa para reflexão

> Uma rede de clínicas mostra à diretoria uma matriz ATT&CK com 92% das técnicas "cobertas", porque há uma regra para cada uma. Nenhuma foi retestada no último ano. Na semana passada, um *ransomware* usou RDP entre servidores sem gerar alerta, embora a regra existisse.
>
> 1. Que número a diretoria realmente está vendo?
> 2. Monte um plano de validação com 5 técnicas e o critério de sucesso de cada uma.
> 3. Que *inject* de *tabletop* testaria a decisão de isolar um servidor em produção?
>
> **Desafio prático:** escreva a *layer* "antes" desse plano em JSON, no formato do ATT&CK Navigator, com `techniqueID`, `score`, `color` e `comment` para cada técnica.

#### Pontos-chave

- O exercício *purple* é transparente: o Blue Team sabe o que será executado e mede, técnica a técnica, telemetria, alerta, tempo e resposta.
- O ciclo emular, observar, ajustar e retestar só se completa com o reteste.
- Casos de teste são inofensivos, autorizados por escrito e mapeados ao MITRE ATT&CK.
- Cobertura testada e visibilidade são números diferentes; as *layers* do Navigator mostram os dois antes e depois.
- *Tabletop*, *cyber range* e CTF complementam a validação técnica.

### Referências da aula

APACHE SOFTWARE FOUNDATION. *Apache Caldera*. Disponível em: <https://caldera.apache.org/>. Acesso em: 22 nov. 2026.

CYBERSECURITY AND INFRASTRUCTURE SECURITY AGENCY. *CISA tabletop exercise packages*. Disponível em: <https://www.cisa.gov/resources-tools/services/cisa-tabletop-exercise-packages>. Acesso em: 13 nov. 2026.

GRANCE, Tim *et al*. *SP 800-84*: guide to test, training, and exercise programs for IT plans and capabilities. Gaithersburg: NIST, 2006.

MITRE. *ATT&CK Navigator*. Disponível em: <https://mitre-attack.github.io/attack-navigator/>. Acesso em: 22 nov. 2026.

MITRE CENTER FOR THREAT-INFORMED DEFENSE. *Adversary emulation library*. Disponível em: <https://github.com/center-for-threat-informed-defense/adversary_emulation_library>. Acesso em: 13 nov. 2026.

RED CANARY. *Atomic Red Team*. Disponível em: <https://github.com/redcanaryco/atomic-red-team>. Acesso em: 13 nov. 2026.

SCYTHE. *Purple team exercise framework (PTEF)*. Disponível em: <https://github.com/scythe-io/purple-team-exercise-framework>. Acesso em: 13 nov. 2026.

### Roteiro da Videoaula 15 — "Temos a regra. Mas ela dispara?"

Duração-alvo: 20 a 30 minutos. Deck: unidade_4/slides/aula15.html (19 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:40)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa unidade, agora com a aula de exercício *purple team*. Lembra das cores? O Red Team é a equipe que ataca, com autorização. O Blue Team é a que defende. E *purple*, roxo, é a mistura das duas tintas: ataque e defesa na mesma sala, testando juntos se os alertas funcionam. A gente continua na Rede Tatame, logo depois do incidente das Aulas 13 e 14. Olhando o sumário: a gente sai do problema e vai até o fim passando por cinco laboratórios, um passo de cada vez. E vale o combinado de sempre: sigla nova, eu paro e explico."
[Tela: capa; parar 5 segundos no sumário]

**Slide 3 — O problema de hoje na Rede Tatame (0:40–3:15)**
Fala: "A gente sempre começa pela pergunta da aula: como provar, técnica por técnica, que as detecções da Rede Tatame funcionam contra o que o incidente e o Grupo Cobalto Austral fazem? O Cobalto Austral é o adversário fictício que acompanha a disciplina. E de onde veio essa pergunta? Lembra do incidente INC-2026-1202-01? Esse código é o número de registro do caso. Um invasor entrou no SRV-ERP-01, o servidor do sistema financeiro, e levou dados. Dois passos dele passaram sem alerta nenhum. O primeiro foi o acesso por RDP, de Remote Desktop Protocol, protocolo de área de trabalho remota. É o recurso do Windows que deixa usar um computador a distância, como se a pessoa estivesse sentada na frente dele. A regra R5 avisaria disso, só que estava desligada. Regra é uma instrução do sistema de monitoramento, do tipo 'se acontecer isso, me avise'; o R é de regra, e o número identifica cada uma. O segundo passo foi a saída de 2,8 GB, ou gigabytes, a medida de tamanho de arquivo. Aqui foi pior: os registros de saída de rede nem chegavam ao SIEM. SIEM é Security Information and Event Management, gerenciamento de informações e eventos de segurança: a central que recebe os registros de todos os sistemas e dispara os alertas. Aí, na reunião de lições aprendidas, em 9 de dezembro, a Marina Prado, a CISO, fez uma pergunta incômoda. CISO vem de Chief Information Security Officer: é a diretora de segurança da informação, que responde pela segurança da empresa inteira. A pergunta foi esta: das regras que a gente diz ter, quantas disparariam de verdade contra o mesmo adversário? Ninguém soube responder com números. É como ter alarme em casa e nunca ter testado se ele toca. Agora olha o mapa à direita. O caminho em destaque é o do incidente: internet, VPN, AD e o SRV-ERP-01, em vermelho. VPN é Virtual Private Network, rede privada virtual, o túnel protegido por onde os funcionários entram na rede estando fora dela. E AD é Active Directory, diretório ativo, o cadastro central da Microsoft com as contas e as permissões. Em destaque também estão o CEP e o SIEM. Aqui CEP não é o do correio: é Complex Event Processing, processamento de eventos complexos, o motor que lê os eventos em sequência e aplica as regras. São eles que precisam provar que veem cada passo. E guarda os papéis de hoje: Bruno Sato no Red Team, Luiza Ferraz no Blue Team, Rafael Tavares como facilitador, Caio Mendes pela TI, a área de tecnologia da informação, e Marina Prado, que autoriza."
[Take de apoio: reunião diante de um painel de alertas — Envato]

**Slide 4 — Exercício *purple* e operação de Red Team (3:15–4:35)**
Fala: "Mas o que muda de um teste de Red Team para um exercício *purple*? Olha a tabela. Na operação de Red Team tradicional, o Blue Team normalmente não sabe do teste. Faz sentido: o que se avalia ali é a reação a um ataque realista. Só que o resultado chega semanas depois, num relatório. No exercício *purple* é o contrário. O Blue Team sabe o que vai ser executado e quando, e cada técnica é avaliada na hora, em três pontos. Telemetria: o registro do que aconteceu chegou? Alerta: alguma regra avisou? E resposta: o analista agiu? O ritmo é de horas, e o ajuste acontece na própria sessão. E a última linha da tabela mostra que o objetivo também muda: lá, alcançar os objetivos da operação; aqui, aprender rápido e comprovar a melhoria. É treino com o técnico do lado, e não jogo valendo campeonato. Existe até um guia público e gratuito para organizar isso, o PTEF, sigla de Purple Team Exercise Framework. *Framework* é uma estrutura, um modelo pronto para seguir. Quem publicou foi a SCYTHE, que é só o nome de uma empresa, não uma sigla. E ele dá destaque a um papel, o facilitador. É quem controla o tempo e garante que cada discussão termine em tarefa com dono e prazo. E como é esse treino, na prática?"

**Slide 5 — Emular, observar, ajustar e retestar (4:35–5:40)**
Fala: "Cada técnica percorre quatro passos. Emular é imitar: o Red Team executa um caso de teste inofensivo, dentro da autorização, e avisa no canal da sessão. Observar: o Blue Team confere o critério de sucesso, que foi combinado antes. Critério de sucesso é a régua que diz se passou ou não passou. O evento chegou? A regra disparou? Chegou a tempo, por exemplo em até 5 minutos? E o analista abriu o caso e seguiu o *playbook*, o roteiro de resposta? Ajustar: ligar a fonte de dados, criar ou corrigir a regra, documentar uma exceção, que é um caso em que a regra, de propósito, não deve disparar. E retestar: repetir exatamente o mesmo caso de teste. É o mecânico que troca a peça e dá uma volta no quarteirão antes de devolver o carro. Repara no destaque em azul, porque ele é a frase da aula: regra ligada e nunca retestada é uma hipótese. Vamos ver esse ciclo girando com uma técnica de verdade?"

**Slide 6 — Laboratório: uma técnica do incidente percorre o ciclo (5:40–7:55)**
Objetivo: mostrar, com o RDP que passou sem alerta no incidente, como uma técnica sai de hipótese e vira detecção comprovada.
Na tela:
1. O diagrama abre no passo "Antes · O que o incidente mostrou" (contador "1 / 6"). Apontar o nó central "T1021.001", com o subtítulo "hipótese", e ler o texto na barra abaixo.
2. Clicar em "▶ Avançar" (passo "1 · Emular").
3. Clicar em "▶ Avançar" (passo "2 · Observar") e apontar o nó central, que muda para "parcial: sem alerta".
4. Clicar em "▶ Avançar" (passo "3 · Ajustar").
5. Clicar em "▶ Avançar" (passo "4 · Retestar") e apontar o nó central, que passa a "detecção comprovada".
6. Clicar em "▶ Avançar" uma última vez ("O ciclo recomeça"); o botão fica desativado.
Fala: "No centro do diagrama tem um código: T1021.001. Em volta dele estão os quatro passos do ciclo, e embaixo aparece a palavra 'hipótese'. Fica de olho nela, porque ela vai mudar. O código vem do MITRE ATT&CK. MITRE é uma organização americana sem fins lucrativos. E ATT&CK vem de Adversarial Tactics, Techniques, and Common Knowledge: táticas, técnicas e conhecimento comum do adversário. É o catálogo público que dá nome e número a cada técnica de ataque conhecida. Dá para ler em pedaços. O T é de técnica. O 1021 é a família 'serviços remotos'. E o ponto 001 é a variação, que aqui é o RDP. Vamos seguir essa técnica juntos. No incidente, às 23:06:42 de 1º de dezembro, o *logon* remoto ficou registrado no AD, mas nada alertou. Por isso ela entra no plano com um critério claro, em duas partes. Primeira: o evento 4624 tipo 10 tem de aparecer no tópico tatame.auditoria. No Windows, esse evento significa '*logon* com sucesso por RDP', e tópico é o canal por onde os eventos trafegam até a central. Segunda parte: o alerta da R5 em até 5 minutos. Avanço para a emulação. Às 14:32:40 do dia 10, Bruno Sato avisa no canal e abre uma sessão RDP do NB-TI-012, um notebook da TI, para o SRV-ERP-01, com a conta de teste svc-purple, criada só para o exercício. Nada é lido, nada é alterado. Avanço para a observação. A telemetria, que é o registro do evento chegando à central, aparece às 14:32:52. E o alerta? Não chega, porque a R5 continua desligada. Resultado: parcial. Olha o rótulo do centro, que agora diz 'parcial: sem alerta'. No ajuste, o Rafael liga a R5, com uma exceção documentada para o servidor de salto. Esse servidor é a máquina intermediária que a equipe do Caio Mendes usa para a manutenção; sem a exceção, a regra dispararia toda hora. Agora o reteste. Às 15:02:13, o mesmo caso é repetido, e o alerta chega à fila da Luiza às 15:02:51. São 38 segundos, dentro do critério. Ela abre o caso e segue o *playbook*. Só agora a gente pode dizer: detecção comprovada."
Atenção: o modo "⏯ Auto" avança sozinho; para gravar, prefira "▶ Avançar" e espere a animação dos pacotes antes do próximo clique. O texto de cada passo aparece na barra abaixo do diagrama.
Conclusão: "A técnica só conta como coberta depois do reteste. Esse é o primeiro pedaço da resposta à pergunta da aula."
[Tela: gravação do laboratório do slide 6]

**Slide 7 — Plano de emulação e casos de teste inofensivos (7:55–9:20)**
Fala: "E quais técnicas entram na sessão? Aqui vale separar duas palavras. Emulação reproduz o comportamento de um adversário específico, conhecido pela inteligência de ameaças, que é o estudo de quem ataca e como. Simulação executa técnicas genéricas. O nosso plano é de emulação: junta as técnicas do incidente e as do Grupo Cobalto Austral. E a gente não precisa inventar tudo do zero, porque três recursos públicos e gratuitos ajudam. A tabela mostra o recurso, quem mantém e como ele ajuda. A *Adversary Emulation Library*, a biblioteca de emulação de adversários, do MITRE Center for Threat-Informed Defense, traz planos prontos de grupos reais documentados. O Atomic Red Team, da empresa Red Canary, é uma coleção de testes pequenos, cada um ligado a uma técnica do ATT&CK, aquele catálogo de técnicas. E o Apache Caldera, criado pela MITRE e hoje em incubação na Apache Software Foundation, uma fundação que cuida de programas de código aberto, automatiza a execução. Um detalhe importante: cada caso de teste é inofensivo. Usa conta de teste, dados sintéticos, isto é, inventados, e máquina descartável, sempre dentro da autorização APR-3107. Esse código é o número do documento de aprovação da sessão. É como o simulado de incêndio do prédio: o alarme toca e todo mundo desce a escada, mas ninguém acende fogo. O caso deixa o mesmo rastro da técnica, sem causar o dano."
[Take de apoio: páginas públicas do Atomic Red Team e da Adversary Emulation Library]

**Slide 8 — Laboratório: o executor da sessão de 10/12 (9:20–12:55)**
Objetivo: ver a sessão rodar com segurança e registrar, caso a caso, o que o SOC observou.
Na tela:
1. Clicar em "▶ Próximo comando": `purple-runner verificar-roe --autorizacao APR-3107`.
2. "▶ Próximo comando": `purple-runner listar --plano plano/validacao-2026-12-10.yaml`.
3. "▶ Próximo comando": `purple-runner executar T1021.001-01`.
4. "▶ Próximo comando": `purple-runner retestar T1021.001-01`.
5. "▶ Próximo comando": `purple-runner executar T1567.002-01`.
6. "▶ Próximo comando": `purple-runner retestar T1567.002-01`.
7. "▶ Próximo comando": `purple-runner relatorio --sessao 2026-12-10`.
Fala: "Este terminal mostra o executor da sessão, um programa fictício chamado `purple-runner`. Todo comando tem o mesmo desenho: o nome do programa, a ação e os detalhes. No primeiro, a ação é `verificar-roe`. RoE vem de Rules of Engagement, regras de engajamento. É o documento que diz o que o teste pode e o que não pode fazer. Vamos ler a saída linha por linha. A autorização APR-3107 está válida, assinada por Marina Prado. O escopo é a sede, 10.10.0.0/16, que é o jeito de escrever 'todos os endereços começados por 10.10', com a conta svc-purple. A linha amarela lembra o que fica de fora: a rede de pagamentos e a API do parceiro de pagamentos. API é Application Programming Interface, interface de programação de aplicações: a porta por onde um sistema conversa com outro. E o PCI que aparece ali vem de Payment Card Industry, a indústria de cartões de pagamento, que tem um padrão de segurança próprio. Nessa rede ninguém encosta. A janela, o horário permitido, vai das 14h às 18h, e os observadores do SOC estão conectados. SOC é Security Operations Center, o centro de operações de segurança, a central de monitoramento. Sem isso, nada roda. O segundo comando, `listar`, recebe em `--plano` o arquivo do plano e mostra os seis casos. As colunas são o caso, a tática, a regra esperada e o teste inofensivo. Tática é o objetivo do atacante naquele passo, e os nomes estão em inglês, como no ATT&CK. Leia comigo, uma linha de cada vez. T1078, contas válidas, na tática de acesso inicial: o teste é um *login* na VPN sem MFA. MFA é Multi-Factor Authentication, autenticação multifator: além da senha, uma segunda confirmação, como um código no celular. T1087.002, descoberta de contas: uma consulta só de leitura ao AD pelo LDAP. LDAP é Lightweight Directory Access Protocol, protocolo leve de acesso a diretórios, a língua usada para consultar esse cadastro. T1021.001, o nosso RDP, na tática de movimento lateral, que é pular de uma máquina para outra. T1219, software de acesso remoto, em comando e controle: um pacote de teste numa máquina virtual descartável, um computador simulado que se apaga depois. T1567.002, exfiltração para armazenamento em nuvem. Exfiltração é a retirada de dados, e o teste manda 1,2 GB de dados inventados para um *bucket* de teste, uma pasta na nuvem. E T1490, impedir a recuperação do sistema, na tática de impacto. O rodapé lembra o critério: alerta em até 300 segundos. Agora o `executar`, com o código do caso da T1021.001. Você já conhece o resultado: telemetria às 14:32:52, nenhum alerta, status parcial. No `retestar`, com a R5 ligada, o alerta chega às 15:02:51, em 38 segundos: detectado. O caso seguinte, o da exfiltração, ensina mais. Na primeira execução, nenhum evento de saída de rede: sem visibilidade. O Rafael liga a fonte e a R9, a regra de saída volumosa, e o caso é repetido. A telemetria chega às 16:10:31. O alerta também vem, só que às 16:19:00. São 540 segundos, acima do limite. Por quê? Porque a R9 soma os bytes enviados numa janela de uma hora e só passa de 1 GB perto do fim do envio. Ela avisa quando a mudança já está quase toda no caminhão. Status: parcial, com a ação de reduzir a janela, dono Rafael Tavares e prazo 17 de dezembro. O último comando, `relatorio`, fecha a conta: seis técnicas, três detectadas na primeira execução, cinco depois do reteste e telemetria em todas as seis."
Atenção: o executor e as saídas são ilustrativos; nenhum comando executa ataque. Os casos de teste são catalogados e usam só dados sintéticos. Os comandos aparecem fora da ordem cronológica de propósito: primeiro o ciclo completo da T1021.001, depois o da T1567.002.
Conclusão: "Alerta fora do tempo combinado ainda não é detecção comprovada."
[Tela: gravação do laboratório do slide 8]

**Slide 9 — Antes do código: onde achar e como instalar o que o laboratório usa (12:55–14:15)**
Fala: "O próximo laboratório tem código, então a gente confere antes o que ele usa. O VS Code, abreviação de Visual Studio Code, é o editor de código da Microsoft, e o Python 3.12 é a linguagem. Os dois saem dos sites oficiais. O plano da sessão está em YAML, um formato de texto simples para configurações. A sigla é uma brincadeira dos criadores, sem significado técnico para decorar. Para o Python ler YAML, a gente usa um pacote de terceiros, um código pronto feito por outras pessoas, o PyYAML. Ele vem do PyPI, de Python Package Index, o índice de pacotes do Python, que é o repositório oficial. E aqui vai um cuidado: confira o nome letra por letra e veja se o *link* 'Source Code' leva ao repositório oficial. Os módulos `csv`, `json`, `statistics` e `sys` já vêm com o Python. Por fim, o ATT&CK Navigator. Ele é a ferramenta da MITRE que pinta a matriz de técnicas, no navegador, e cada pintura é uma camada, uma *layer*. A matriz é a grande tabela do ATT&CK, com os objetivos do atacante nas colunas e as técnicas embaixo de cada um. Use o endereço da própria MITRE. Por quê? Porque as nossas *layers* mostram exatamente o que a Rede Tatame ainda não detecta, e isso é um mapa que a gente não entrega para qualquer um."

**Slide 10 — Laboratório: do resultado da sessão às *layers* do Navigator (14:15–17:30)**
Objetivo: transformar o resultado da sessão em cobertura testada e visibilidade, antes e depois do reteste, e gravar as *layers* do Navigator.
Na tela (o VS Code ocupa o slide inteiro; o roteiro do laboratório abre e fecha com a tecla G ou com o botão "☰ Roteiro" da barra de status e deve ficar fechado durante a gravação):
1. Esperar o editor terminar de digitar o `validacao-2026-12-10.yaml`, que abre sozinho ao entrar no slide.
2. No terminal, clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto". Durante a instalação, o editor mostra o `requirements.txt`.
3. No explorador, clicar em `sessao-2026-12-10.csv`, na pasta `resultados`.
4. Clicar em `gerar_layer.py` e parar na função `status` (linhas destacadas).
5. No terminal, clicar em "▶ Layer antes do reteste" (`python gerar_layer.py`).
6. Clicar em "▶ Layer depois do reteste" (`python gerar_layer.py --reteste`); o editor abre `layers/validacao-depois.json`.
Fala (preparação): "Vamos preparar o ambiente juntos, um comando de cada vez. O `python3 --version` confirma o interpretador, Python 3.12.7. O `python3 -m venv .venv` cria um ambiente virtual, que é uma instalação separada só para este projeto, na pasta `.venv`. O `source .venv/bin/activate` liga esse ambiente: repara no `(.venv)` no início da linha. O `pip` é o instalador de pacotes. Com `install -r requirements.txt`, ele instala o que o arquivo aberto lista, o PyYAML 6.0.3. 'Downloading' mostra o arquivo que veio do PyPI, e 'Successfully installed' confirma. O `pip list` mostra o resultado: só o pip e o PyYAML."
Fala (arquivos e execuções): "Primeiro o plano, em YAML. A leitura é simples: nome, dois-pontos, valor; e o traço começa um item de lista. No topo, em comentário, estão a origem, que são as lições aprendidas do incidente e o Cobalto Austral, e a autorização APR-3107. A linha destacada é o critério: `alerta_em_ate_s: 300`, trezentos segundos, cinco minutos. Depois vêm as seis técnicas, cada uma com tática, regra esperada e teste inofensivo. O segundo arquivo é um CSV, de comma-separated values, valores separados por vírgula: uma tabela em texto. Ele guarda o que a sessão observou. A coluna `alerta_s` é o tempo até o alerta na primeira execução; vazia quer dizer sem alerta. A `reteste_s` é o tempo no reteste. Olha a linha da T1567.002: telemetria 'nao', sem alerta, e 540 no reteste. Agora o código. A função `status` decide tudo, e eu leio com você, linha por linha. A primeira escolhe o tempo: no modo `--reteste`, usa o do reteste quando ele existe; senão, o da primeira execução. O primeiro `if` pergunta: tem tempo, e ele é menor ou igual ao limite? Então a técnica é 'detectado'. O segundo pergunta: tem alerta fora do limite, ou pelo menos telemetria? Então é 'parcial'. Se nada disso valeu, 'sem_visibilidade'. Logo acima, cada estado ganha uma cor e uma pontuação: 100, 50 ou 0. Funciona como um semáforo. E no fim do arquivo saem dois números. A cobertura testada conta as técnicas com 100. A visibilidade conta as que têm 50 ou mais, ou seja, aquelas em que a gente pelo menos enxerga alguma coisa. Rodo a primeira. Em verde, três detectadas; em amarelo, duas parciais; em vermelho, a T1567.002, sem visibilidade. Cobertura testada de 3 em 6, 50%, e visibilidade de 5 em 6, 83%. O tempo médio até o alerta é 46 segundos, a média de 41, 35 e 63. Agora com `--reteste`. As duas parciais viram detectadas, e a T1567.002 sobe para parcial, porque 540 passa do limite. Cobertura testada de 5 em 6, 83%, e visibilidade de 6 em 6, 100%. O tempo médio continua em 46 segundos: agora são cinco alertas, 41, 52, 38, 35 e 63, que somam 229. E o arquivo que abriu é a *layer*, em JSON, de JavaScript Object Notation, notação de objetos do JavaScript. É um formato de texto com pares de nome e valor entre chaves, que o Navigator sabe ler. Para cada técnica há quatro campos: `techniqueID`, o código; `score`, a pontuação; `color`, a cor; e `comment`, o comentário."
Atenção: a preparação do ambiente é simulada e leva cerca de 10 segundos; espere o "✓ Ambiente pronto" antes de clicar nas execuções. A digitação automática do plano leva alguns segundos; espere terminar. A saída mostrada é a mesma que o script produz quando executado com esses arquivos.
Conclusão: "O plano diz o que testar; a *layer* mostra o que foi comprovado, com o critério de tempo aplicado."
[Tela: gravação do laboratório do slide 10]

**Slide 11 — Laboratório: a matriz antes e depois do reteste (17:30–18:50)**
Objetivo: ler as duas *layers* como a diretoria vai vê-las, na forma da matriz.
Na tela:
1. Com o botão "Antes" selecionado, apontar as cores e os três indicadores da base: 3/6 = 50%, 5/6 = 83% e 3 pendentes.
2. Clicar em "Depois do reteste" e apontar as três células que mudam de cor.
3. Clicar na célula T1567.002 e ler o comentário que aparece abaixo da matriz.
4. Clicar em uma célula cinza, por exemplo T1486, e ler o comentário.
Fala: "E como a diretoria vai ver isso? Assim: esta é a matriz no formato do Navigator. Cada coluna é uma tática, um objetivo do atacante, do acesso inicial até o impacto. E cada célula é uma técnica. São seis colunas, com duas células em cada: uma do nosso plano, colorida, e uma cinza. Embaixo ficam três indicadores: cobertura testada, visibilidade e pendentes. As cores são as do semáforo: verde é pontuação 100, detectado dentro do critério; amarelo é 50, parcial; vermelho é 0, sem visibilidade. Antes do reteste, a gente tem três verdes, dois amarelos e o vermelho da exfiltração, a retirada de dados. Nos indicadores: cobertura de 50%, visibilidade de 83% e três pendentes. Clico em 'Depois do reteste'. A descoberta de contas e o RDP ficam verdes, e a T1567.002 sai do vermelho para o amarelo. O comentário dela explica: alerta em 540 segundos, acima dos 300, com ação pendente para o Rafael até 17 de dezembro. E as células cinzas? Clico numa delas, a T1486, dados cifrados. São técnicas que ficaram fora deste plano. Elas não têm pontuação e não entram na conta. Por isso os indicadores são sempre sobre seis técnicas: cobertura de 83% e visibilidade de 100%, com uma pendência."
Atenção: os indicadores da base mudam junto com o botão; dê um segundo para a transição de cor.
Conclusão: "Cobertura vale para as técnicas priorizadas, e não para a matriz inteira."
[Tela: gravação do laboratório do slide 11]

**Slide 12 — Laboratório: plataforma Rede Tatame, o reteste do Cobalto Austral (18:50–20:55)**
Objetivo: repetir o ciclo no simulador da disciplina e ver a diferença entre técnica detectável e técnica comprovada.
Na tela:
1. Na aba "Cobertura ATT&CK", apontar os indicadores: "Comprovadas" 0, "Detectáveis sem teste" 7 e "Cobertura com regra" 44%.
2. No seletor de velocidade, ao lado do relógio, escolher "1 s = 1 min".
3. Ir à aba "Cenários" e clicar em "Iniciar cenário" no cartão "Emulação do Grupo Cobalto Austral". Esperar os 8 passos (cerca de 20 segundos): "Detectados" 3, "Não detectados" 2, "Vistos sem alerta" 3.
4. Voltar a "Cobertura ATT&CK": "Comprovadas" 3; a cobertura com regra continua em 44%.
5. Na aba "Regras do CEP", marcar R5, R13 e R9. Na aba "Telemetria", marcar "Acesso a buckets e saída de rede".
6. Voltar a "Cobertura ATT&CK": "Cobertura com regra" 63%, mas "Comprovadas" continua 3.
7. Em "Cenários", clicar em "Repetir com as fontes e regras atuais" e esperar os 8 passos: "Detectados" 7, "Não detectados" 1.
8. Abrir "Cobertura ATT&CK" mais uma vez: "Comprovadas" 6.
Fala: "Agora o mesmo raciocínio no simulador da disciplina. A aba Cobertura lista as 16 técnicas de todos os cenários, com quatro estados. Não confunde com as 6 técnicas da sessão de 10 de dezembro: aqui a conta é sobre 16, então as porcentagens são outras. Comprovada: tem regra ativa e já foi testada. Detectável: tem regra e fonte de dados, mas falta o teste. Parcial: tem telemetria, mas nenhuma regra. E cega: nem o dado chega. O simulador abre com a R8 ligada, como ficou depois do incidente. E repara nos indicadores: cobertura com regra de 44%, mas nenhuma técnica comprovada. Então eu vou à aba Cenários e rodo a emulação do Cobalto Austral, com o relógio acelerado. São oito passos. Na linha do tempo, três alertam. O *login* sem MFA, a segunda confirmação além da senha. O acesso ao LSASS, de Local Security Authority Subsystem Service, serviço do subsistema da autoridade de segurança local. Na prática, é o processo do Windows que confere os *logins* e guarda credenciais na memória. E a exclusão das cópias de sombra, que são as cópias de recuperação do Windows. Outros três são vistos sem alerta, e dois passam despercebidos. Volto à Cobertura: as comprovadas sobem para 3. Agora, na aba Regras do CEP, o motor de regras, ligo a R5, do RDP, a R13, da consulta em massa ao AD, e a R9, da saída volumosa. E, na aba Telemetria, ligo a fonte de saída de rede. Olha só o que acontece: a cobertura com regra salta de 44% para 63% na hora, sem nenhum teste. É o número que impressiona em reunião. Só que ainda é hipótese. Quando eu repito o cenário com as fontes e regras atuais, e os novos passos alertam de verdade, aí sim as comprovadas vão a 6. O único passo não detectado no reteste é o impacto, a criptografia dos arquivos, que não tem regra no simulador."
Atenção: não clique em "Conter" no SOC durante a gravação, porque conter interrompe o cenário. Se algo sair da ordem, use "Reiniciar" no topo e recomece do passo 1 (a R8 volta ao padrão; para religá-la, saia e volte a este slide). Os números do simulador (16 técnicas de todos os cenários) são diferentes dos da sessão de 10/12 (6 técnicas do plano); explique isso ao aluno. A plataforma é simulada e não toca sistema real.
Conclusão: "Ligar a regra muda a cobertura com regra; só o reteste muda o número de comprovadas."
[Tela: gravação do laboratório do slide 12]

**Slide 13 — Exemplo numérico: a sessão de 10/12 em números (20:55–21:45)**
Fala: "Vamos consolidar os números da sessão, numa tabela de antes e depois. Cobertura testada, que são as técnicas com alerta dentro dos 300 segundos: 3 de 6 antes do reteste, 50%; 5 de 6 depois, cerca de 83%. Visibilidade, as técnicas em que a telemetria, o registro, pelo menos chegou: 5 de 6, cerca de 83%, e depois 6 de 6, 100%. O tempo médio até o alerta ficou em 46 segundos nos dois casos. Foram três ações de melhoria: duas retestadas e concluídas, e uma pendente, a T1567.002, com dono e prazo. Repara no destaque. Ela já tem telemetria e já tem alerta, mas o alerta chegou depois do limite. Por isso conta na visibilidade e não conta na cobertura testada. Guarda esses números, porque eles vão para o relatório final da Aula 16."

**Slide 14 — *Tabletop*, *cyber range* e CTF (21:45–23:10)**
Fala: "O exercício *purple* valida a detecção, mas não testa tudo. Existem três formatos que completam o treino. O *tabletop*, tampo de mesa em inglês, é o exercício de mesa: técnicos, jurídico, comunicação e diretoria discutem um cenário em etapas, sem tocar em sistema nenhum. O condutor vai soltando *injects*, que são fatos novos que forçam decisões: quem isola o servidor? Quem fala com a ANPD, a Autoridade Nacional de Proteção de Dados? A CISA oferece pacotes gratuitos desses exercícios. CISA é Cybersecurity and Infrastructure Security Agency, a agência de cibersegurança e de segurança de infraestrutura dos Estados Unidos. E o guia SP 800-84, do NIST, orienta o planejamento. NIST é National Institute of Standards and Technology, o instituto de padrões e tecnologia do governo americano, e SP é Special Publication, publicação especial, o nome dos guias dele. O *cyber range* é um campo de treino: uma rede virtual realista e isolada, para praticar a operação técnica sem encostar na produção. É o caso do Locked Shields, da OTAN, a Organização do Tratado do Atlântico Norte, a aliança militar, e do Exercício Guardião Cibernético, no Brasil. E o CTF, sigla de *capture the flag*, capture a bandeira, é a competição em que cada desafio resolvido rende um código, a bandeira; um exemplo é o picoCTF, mantido pela Carnegie Mellon University. Pensa num time de futebol: tem a preleção, tem o treino no campo e tem o campeonato. Um programa maduro alterna os três."
[Take de apoio: sala de reunião em exercício de crise — Envato]

**Slide 15 — Pausa para reflexão (23:10–24:05)**
Fala: "Agora é com você. Uma rede de clínicas mostra à diretoria 92% da matriz 'coberta', porque existe uma regra para cada técnica. Só que nenhuma foi retestada no último ano. Na semana passada, um *ransomware*, o programa que cifra os arquivos e cobra resgate, usou RDP, a área de trabalho remota, entre servidores sem alerta, embora a regra existisse. Então eu te pergunto: que número a diretoria está vendo de verdade? Monte um plano de validação com cinco técnicas e o critério de cada uma, e pense em um *inject* de *tabletop*, um fato novo no exercício de mesa, sobre isolar um servidor em produção. O desafio é escrever a *layer* 'antes' em JSON, no formato que a gente usou hoje, com os quatro campos do quadro azul: o código da técnica, a pontuação, a cor e o comentário. Pausa o vídeo e tenta."

**Slide 16 — De volta ao problema (24:05–24:55)**
Fala: "Vamos voltar à pergunta da Marina Prado. O que a gente fez? Seis casos de teste inofensivos, com a conta svc-purple e dentro da APR-3107, a autorização da sessão. Para cada um, a gente olhou telemetria, alerta em até 300 segundos e a resposta do SOC. A R13, da consulta em massa ao AD, e a R5, do RDP, foram ligadas e retestadas, e a fonte de saída ganhou telemetria: a cobertura testada foi de 50% para 83%. A T1567.002 ficou registrada, em amarelo, com dono e prazo. Então, como provar que as detecções funcionam? Com um exercício *purple* que emula cada técnica, observa telemetria, alerta, tempo e resposta, ajusta o que falhou e retesta. Só o que passou no reteste, dentro do critério, conta como detecção comprovada. Agora a Marina tem a resposta em números."

**Slide 17 — Pontos-chave (24:55–25:15)**
Fala: "Para levar desta aula: o exercício *purple* é transparente e mede técnica a técnica. O ciclo só se completa com o reteste. Os casos de teste são inofensivos, autorizados e mapeados ao ATT&CK. Cobertura testada e visibilidade são números diferentes, e as *layers* mostram os dois. E *tabletop*, *cyber range* e CTF complementam a validação técnica."

**Slides 18 e 19 — Referências e encerramento (25:15–25:35)**
Fala: "As referências estão no slide, com destaque para o PTEF, o guia de exercícios *purple*, o Atomic Red Team e o ATT&CK Navigator. Na próxima aula, a última da disciplina, a gente transforma o incidente e este exercício em um relatório final: achados, riscos, recomendações e métricas de melhoria. Obrigado pela companhia, e até lá!"
[Tela: slide de encerramento por 5 segundos]

## Aula 16 — Relatório final: achados, riscos, recomendações e métricas de melhoria

### Texto base

Nas últimas três aulas, a Rede Tatame respondeu a um incidente real, reconstruiu a linha do tempo com evidências preservadas e retestou as detecções em um exercício *purple*. O **relatório final** é a peça que transforma investigação e teste em decisão: ele diz o que aconteceu, quanto risco ainda existe, o que fazer primeiro e como saber se melhorou.

#### Dois públicos, dois níveis de leitura

Um bom relatório serve a dois leitores. O **relatório técnico** é escrito para o SOC, a engenharia de detecção, a TI e a auditoria. Ele traz a narrativa do ataque com a linha do tempo, os achados com evidências, a análise do que foi detectado e do que passou despercebido e as recomendações detalhadas. O **sumário executivo**, de uma página, é escrito para a diretoria e o conselho. Ele responde em linguagem de negócio a quatro perguntas: o que aconteceu, onde estamos, o que pedimos e como vamos medir. Nenhum identificador de técnica aparece ali; aparecem risco, decisão, dono e prazo. Embora venha primeiro no documento, o sumário é escrito por último, depois que os achados estão fechados.

#### A anatomia de um achado

O achado é a unidade do relatório técnico. Cada um precisa permitir que outra pessoa entenda o problema, confira a evidência e saiba quando ele estará resolvido. Os campos mínimos são:

| Campo | O que registrar |
|---|---|
| Título e evidência | O que foi observado, com horário, *host*, registro ou *hash* que o comprova |
| Técnica ATT&CK | O identificador da técnica, que liga o achado à cobertura e ao próximo exercício |
| Impacto e risco | O dano possível e a pontuação de probabilidade e impacto |
| Recomendação | A ação concreta, com dono, prazo e critério de reteste |

No relatório **RPT-2026-12** da Rede Tatame, o achado A-03 diz: 2,8 GB saíram do SRV-ERP-01 para 198.51.100.77 entre 02h37 e 03h05 de 2 de dezembro sem nenhum alerta (T1567.002), porque a fonte de saída de rede e a regra R9 estavam desligadas. As duas foram ligadas antes do exercício *purple* de 10 de dezembro, mas o critério de reteste pedia alerta em até 300 segundos e a R9 alertou em 540. O achado segue aberto, com a recomendação de reduzir a janela da regra até 17 de dezembro.

[Imagem 1 — Página de um relatório técnico com uma ficha de achado destacada: título, evidência, técnica, risco, recomendação, dono e prazo. Texto alternativo: "Ficha de achado de um relatório de segurança com os campos preenchidos". Pode ser recriada pela equipe; sugestão de busca no Envato: "security audit report document".]

#### Matriz de risco

Para comparar achados de naturezas diferentes, usa-se uma **matriz de probabilidade e impacto**, recomendada em guias de avaliação de risco como o NIST SP 800-30 e compatível com a ABNT NBR ISO 31000. A probabilidade (de 1 a 5) considera exposição, facilidade de exploração e o que a inteligência de ameaças mostra; o impacto (de 1 a 5) considera o dano ao negócio, com peso maior para dados de menores, de saúde, biométricos e de pagamento. O risco é o produto das duas notas, de 1 a 25. A Rede Tatame classifica 15 ou mais como crítico, de 10 a 14 como alto, de 5 a 9 como médio e de 1 a 4 como baixo. A escala é ordinal e depende de julgamento, por isso o relatório registra quem pontuou e com qual critério. Vale lembrar que severidade técnica, como o CVSS, mede a falha; o risco mede a falha naquele ambiente, com aqueles dados.

[Imagem 2 — Matriz 5 × 5 com probabilidade no eixo vertical e impacto no horizontal, células em verde, amarelo, laranja e vermelho e oito achados posicionados. Texto alternativo: "Matriz de risco de probabilidade por impacto com achados distribuídos nas zonas de risco". Pode ser recriada pela equipe.]

#### Recomendações priorizadas

Risco alto indica onde olhar, mas não o que fazer primeiro. Uma regra simples combina o risco com o **esforço** de correção (1 para dias, 2 para semanas, 3 para meses): prioridade = risco ÷ esforço. Achados de risco 10 ou mais com esforço 1 são os **ganhos rápidos** (*quick wins*), que entram na semana seguinte. Correções que exigem projeto vão para o *roadmap*, e até lá a diretoria **aceita formalmente o risco residual** ou aprova uma medida provisória. Toda recomendação tem dono, prazo e critério de reteste; sem dono, ela é apenas uma opinião.

#### Métricas de melhoria

O relatório escolhe poucos indicadores, cada um com definição, meta e dono. O **MTTD** mede do primeiro evento malicioso até a detecção, aqui definida como a abertura do caso; o **MTTR**, da abertura do caso até a contenção. Com muitos incidentes, acompanha-se também a **mediana**, porque um caso extremo distorce a média. A **cobertura testada** divide as técnicas com detecção comprovada pelas técnicas priorizadas, e a **visibilidade**, as técnicas com telemetria pelas priorizadas. Por fim, mede-se a fração das ações concluídas no prazo e das concluídas que passaram no reteste. A Lei de Goodhart, na formulação de Strathern, lembra que uma medida transformada em meta deixa de ser boa medida: um SOC cobrado só pelo MTTR tende a fechar casos cedo demais.

[Imagem 3 — Painel com quatro indicadores e suas metas: MTTD, MTTR, cobertura testada e ações retestadas, com setas de tendência. Texto alternativo: "Painel de métricas de melhoria de segurança com valores atuais e metas". Sugestão de busca no Envato: "security dashboard KPI".]

#### Exemplo numérico: o RPT-2026-12

O relatório reúne oito achados. O A-01, a VPN aceitando MFA por *push* sem correspondência de número, tem probabilidade 4 e impacto 5: risco 4 × 5 = **20**, crítico. O A-06, o SRV-ERP-01 alcançável direto pela VPN, tem 3 × 4 = **12**, alto. Pela prioridade, o A-01 fica com 20 ÷ 1 = **20** e o A-06, que exige segmentar a rede, com 12 ÷ 3 = **4**: o primeiro é ganho rápido, o segundo vai para o *roadmap*. Nas métricas, o MTTD do incidente foi de 22h58min10s a 03h20min00s, ou **4 h 21 min 50 s**, contra a meta de 1 hora; o MTTR foi de **21 minutos**, dentro da meta de 30. No exercício *purple*, a cobertura testada das seis técnicas emuladas passou de 3 ÷ 6 = **50%** para 5 ÷ 6 ≈ **83%** depois do reteste.

#### Do relatório ao programa contínuo

O relatório não encerra o trabalho: ele abre o próximo ciclo, como pede a função Governar do NIST CSF 2.0. As decisões da diretoria entram no *roadmap*, o próximo exercício retesta o que foi corrigido e o próximo relatório compara seus números com os deste. Cada etapa desse ciclo corresponde a uma função profissional, como analista de SOC, resposta a incidentes, engenharia de detecção, *threat hunting*, *pentest* e Red Team, descritas no NICE Framework do NIST; laboratórios, CTFs e relatórios bem escritos são a forma de demonstrar essa prática.

[Imagem 4 — Ciclo com setas: incidente, lições aprendidas, exercício *purple*, relatório, decisão da diretoria, *roadmap*, próximo exercício e métricas. Texto alternativo: "Ciclo contínuo em que o relatório final alimenta o próximo exercício de segurança". Pode ser recriada pela equipe.]

#### O que você verá na próxima unidade

Esta é a última unidade, e esta aula fecha a disciplina. Na Unidade 1, você aprendeu a planejar: os papéis das quatro cores, as regras de engajamento, o ATT&CK e a inteligência de ameaças. Na Unidade 2, acompanhou técnicas ofensivas em laboratório, sempre perguntando que rastro cada uma deixa. Na Unidade 3, viu a defesa coletar telemetria, detectar, caçar ameaças e reduzir a superfície de ataque. Nesta unidade, respondeu a um incidente, preservou evidências, validou detecções e escreveu o relatório que leva à decisão. O próximo passo é seu: continue praticando em ambientes autorizados, porque nesta área autorização e ética vêm antes de qualquer técnica.

#### Pontos-chave

- O relatório final tem duas camadas: a técnica, com evidências, e a executiva, em uma página.
- Cada achado traz evidência, técnica ATT&CK, impacto, risco, recomendação, dono, prazo e critério de reteste.
- A matriz de probabilidade e impacto classifica o risco; risco ÷ esforço ordena as recomendações.
- Métricas de melhoria têm definição, meta e dono, e só o que foi retestado conta como corrigido.

### Referências da aula

ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. *ABNT NBR ISO 31000*: gestão de riscos: diretrizes. Rio de Janeiro: ABNT, 2018.

JOINT TASK FORCE TRANSFORMATION INITIATIVE. *SP 800-30 Rev. 1*: guide for conducting risk assessments. Gaithersburg: NIST, 2012. DOI: 10.6028/NIST.SP.800-30r1.

NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY. *Computer security incident handling guide*. Gaithersburg: NIST, 2012. (SP 800-61 Rev. 2).

NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY. *The NIST cybersecurity framework (CSF) 2.0*. Gaithersburg: NIST, 2024. DOI: 10.6028/NIST.CSWP.29.

PETERSEN, Rodney *et al*. *SP 800-181 Rev. 1*: workforce framework for cybersecurity (NICE framework). Gaithersburg: NIST, 2020. DOI: 10.6028/NIST.SP.800-181r1.

STRATHERN, Marilyn. 'Improving ratings': audit in the British university system. *European Review*, Cambridge, v. 5, n. 3, p. 305-321, 1997.

### Roteiro da Videoaula 16 — "Uma página para a diretoria: o que entra e o que fica de fora?"

Duração-alvo: 20 a 30 minutos. Deck: unidade_4/slides/aula16.html (19 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:30)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa unidade, agora com a aula do relatório final, que é também a última videoaula da disciplina. Hoje a gente escreve esse relatório: achados, riscos, recomendações e métricas de melhoria. Achado é o nome que se dá a cada problema encontrado e comprovado. Olhando o sumário: a gente sai do problema, passa por cinco laboratórios e, no fim, olha junto para o percurso das quatro unidades. E, mesmo sendo a última aula, eu continuo explicando cada sigla que aparecer."
[Tela: capa; parar 5 segundos no sumário]

**Slide 3 — O problema de hoje na Rede Tatame (0:30–2:20)**
Fala: "A gente sempre começa pela pergunta da aula, que está no quadro amarelo: como transformar o incidente e o exercício em um relatório que leve a diretoria a decidir e que permita medir a melhoria? Vamos situar. Foram quinze dias intensos na Rede Tatame, a nossa rede fictícia de academias. Em 1º de dezembro aconteceu o incidente INC-2026-1202-01, que a gente acompanhou nas Aulas 13 e 14. Esse código é o número de registro do caso. Foi um acesso remoto não aprovado no SRV-ERP-01, o servidor do sistema financeiro, e 2,8 GB, ou gigabytes, de planilhas de cobrança enviados para fora. Em 10 de dezembro veio o exercício *purple* da Aula 15, aquele em que ataque e defesa trabalham juntos, e ele retestou as detecções. Agora é 16 de dezembro, e a Marina Prado, a CISO, precisa levar tudo isso à diretoria. CISO vem de Chief Information Security Officer: é a diretora de segurança da informação, que responde pela segurança da empresa inteira. São oito achados, dois já corrigidos e retestados. E a diretoria pediu uma página. Uma só! Como é que quinze dias cabem numa página? Olha o mini-mapa à direita. O caminho em destaque é o do incidente: da internet à VPN, e daí ao SRV-ERP-01, em vermelho. VPN é Virtual Private Network, rede privada virtual, o túnel protegido por onde os funcionários entram na rede estando fora dela. A legenda do mapa cita ainda a homologação esquecida, um ambiente de testes que ficou no ar e que volta daqui a pouco como um dos achados. E guarda os papéis: a Marina apresenta, o Rafael Tavares consolida os achados, a Luiza Ferraz traz os números do SOC, de Security Operations Center, o centro de operações de segurança, e a diretoria decide."
[Take de apoio: executiva entrando em sala de reunião com um documento de uma página — Envato, "boardroom presentation"]

**Slide 4 — Um relatório, dois públicos (2:20–3:20)**
Fala: "O primeiro cuidado é lembrar que o relatório tem dois leitores, e eles querem coisas diferentes. Olha a tabela, que compara os dois em quatro linhas: leitor, pergunta, conteúdo e tamanho. O relatório técnico é para quem vai consertar: o SOC, a engenharia de detecção, que escreve as regras de alerta, a TI, a área de tecnologia da informação, e a auditoria. Ele responde 'o que aconteceu, com que evidência, e o que corrigir?'. Tem a linha do tempo, os achados e as recomendações, com o tamanho que for preciso. Já o sumário executivo, o resumo feito para quem decide, é para a diretoria e responde 'quanto risco a gente corre e o que a gente decide agora?', em uma página. É como no hospital: o prontuário completo fica com a equipe médica, e a família recebe a conversa de cinco minutos com o que importa. Repara na frase do quadro azul: o sumário vem primeiro no documento, mas é escrito por último, depois que os achados estão fechados. Então vamos começar pelo achado."

**Slide 5 — Anatomia de um achado: o A-03 (3:20–5:35)**
Fala: "O achado é a unidade do relatório técnico. Vamos ler um deles, o A-03, campo por campo. O A é de achado, e o 03 é a posição dele na lista. O título resume o problema: saída de dados sem alerta a tempo. A evidência diz o que, quando e onde: 2,8 GB do SRV-ERP-01 para o endereço 198.51.100.77, entre 2h37 e 3h05. Isso foi visto só no *pcap*, de packet capture, captura de pacotes: é a gravação do tráfego de rede que a gente analisou na Aula 14. E sem nenhum alerta. O campo seguinte é a técnica ATT&CK. MITRE é uma organização americana sem fins lucrativos, e ATT&CK vem de Adversarial Tactics, Techniques, and Common Knowledge: táticas, técnicas e conhecimento comum do adversário. O MITRE ATT&CK é o catálogo público que dá nome e código a cada técnica de ataque. Aqui é a T1567.002. Dá para ler em pedaços: T de técnica; 1567 para exfiltração por serviço web, e exfiltração é a retirada de dados; e o ponto 002 para armazenamento em nuvem. Para que serve esse código? É ele que liga o achado à cobertura e ao próximo exercício. O impacto são as planilhas de 9.400 alunos e responsáveis, com comunicação à ANPD, a Autoridade Nacional de Proteção de Dados, o órgão que fiscaliza o uso de dados pessoais. O risco é 3 vezes 5, 15, crítico; essa conta eu explico no próximo slide. A recomendação tem duas partes. A primeira era ligar a fonte de telemetria de saída de rede, isto é, os registros de quanto dado sai, e a regra R9, a de saída volumosa. Regra é uma instrução do sistema de monitoramento, do tipo 'se acontecer isso, me avise', e R9 é só o número dela. Essa parte foi feita em 10 de dezembro. A segunda é reduzir a janela de tempo da R9, e ela tem dono e prazo: Rafael Tavares, 17 de dezembro. E o último campo, que muita gente esquece, é o critério de reteste: como a gente vai saber que está resolvido? Aqui, alerta da R9 em até 300 segundos. No exercício de 10 de dezembro ela alertou, mas em 540 segundos. Por isso o achado continua aberto."

**Slide 6 — Matriz de risco: probabilidade × impacto (5:35–7:20)**
Fala: "Agora a conta que eu prometi. Como comparar achados tão diferentes quanto uma falha no *login* e um CPF, o número do Cadastro de Pessoas Físicas, numa planilha? Com duas perguntas: qual é a chance de acontecer, e quanto dói se acontecer? Essa é a matriz de probabilidade e impacto, a mesma ideia de dois guias de gestão de risco, o SP 800-30, do NIST, e a ISO 31000. NIST é National Institute of Standards and Technology, o instituto de padrões e tecnologia do governo americano, e SP é Special Publication, publicação especial, o nome dos guias dele. ISO é a Organização Internacional de Normalização, que publica normas usadas no mundo todo. A probabilidade vai de 1 a 5 e considera exposição, facilidade e o que a inteligência de ameaças, o estudo de quem ataca e como, mostra. O impacto também vai de 1 a 5 e pesa mais quando há dados de menores, saúde, biometria ou pagamento. O risco é o produto dos dois, de 1 a 25. Por exemplo, probabilidade 3 e impacto 5 dão 15. Na Rede Tatame, 15 ou mais é crítico; de 10 a 14, alto; de 5 a 9, médio; abaixo disso, baixo. Como essa escala depende de julgamento, o relatório registra quem pontuou e por quê. E repara no quadro azul. CVSS vem de Common Vulnerability Scoring System, sistema comum de pontuação de vulnerabilidades. É a nota de gravidade, de 0 a 10, que as falhas de software recebem. Ele mede a falha; o risco mede a falha naquele ambiente. Uma goteira é uma goteira, mas em cima do quadro de luz o risco é outro. Vamos colocar os oito achados nessa matriz?"

**Slide 7 — Laboratório: os oito achados do RPT-2026-12 na matriz (7:20–9:15)**
Objetivo: ver onde cada achado cai na matriz e quantos são críticos.
Na tela:
1. Apontar a grade: linhas de probabilidade (5 no alto) e colunas de impacto (1 a 5), com as zonas verde, amarela, laranja e vermelha.
2. Clicar em "A-01" e ler a caixa de detalhes.
3. Clicar em "A-03" e depois em "A-07".
4. Clicar em "Todos os achados" e apontar os quatro indicadores abaixo da caixa.
5. Clicar em "Só os abertos".
Fala: "Cada célula da grade é uma combinação de probabilidade e impacto, e a cor já mostra a classe. As linhas são a probabilidade, com o 5 no alto, e as colunas são o impacto. Verde é baixo, amarelo é médio, laranja é alto e vermelho é crítico. Clico no A-01: a VPN aceita MFA por *push* sem correspondência de número. Calma, vamos por partes. MFA vem de Multi-Factor Authentication, autenticação multifator: além da senha, uma segunda confirmação. No *push*, essa confirmação é uma notificação no celular, e basta tocar em 'aprovar'. O invasor, que já tinha a senha, insistiu até alguém aprovar. É como tocar o interfone de madrugada até alguém abrir o portão só para o barulho parar. Com a correspondência de número, a pessoa precisa digitar no celular o número que aparece na tela de *login*, e aprovar sem olhar deixa de funcionar. Probabilidade 4, impacto 5, risco 20, crítico. O número 01 aparece na linha 4, coluna 5. O A-03, que a gente acabou de ler, cai em 3 por 5, 15, ainda na zona vermelha. Já o A-07, CPF completo nas planilhas de cobrança, fica em 2 por 4, 8, médio. Agora clico em 'Todos os achados': quatro críticos, dois altos, dois médios. E esses números riscados? São o A-05 e o A-08. O A-05 é o RDP sem alerta; RDP é Remote Desktop Protocol, o protocolo de área de trabalho remota, que deixa usar um computador a distância. O A-08 é a consulta em massa ao AD, de Active Directory, diretório ativo, o cadastro central de contas e permissões. O exercício de 10 de dezembro corrigiu e retestou os dois; o indicador Retestados mostra 2. Em 'Só os abertos' ficam seis: quatro críticos, um alto e um médio. Esta é a lista que vai à decisão."
Atenção: a matriz é um registro estático do relatório; os valores de probabilidade e impacto foram atribuídos pela equipe e são fictícios. Clique em um achado de cada vez e espere a caixa de detalhes atualizar.
Conclusão: "A matriz mostra para onde olhar primeiro, mas ainda não diz o que fazer primeiro. Esse é o próximo passo."
[Tela: gravação do laboratório do slide 7]

**Slide 8 — Priorizar por risco e por esforço (9:15–10:20)**
Fala: "O risco alto diz onde está o perigo. O esforço diz quanto custa resolver. Então a gente dá a cada recomendação um esforço de 1 a 3: dias, semanas ou meses. E uma ordem simples é prioridade igual a risco dividido por esforço. Risco 20 com esforço 1 dá prioridade 20. Risco 12 com esforço 3 dá prioridade 4. Quanto maior, mais cedo entra na fila. Os ganhos rápidos, em inglês *quick wins*, são os de risco 10 ou mais com esforço 1, e entram já na semana seguinte. É trocar a fechadura antes de reformar o muro. O que exige projeto vai para o *roadmap*, o plano de médio prazo. É o caso de segmentar a rede da sede, isto é, dividi-la em partes que não se alcançam livremente. E aqui tem um ponto que separa relatório de lista de desejos. Até a correção sair, sobra um risco, o chamado risco residual. A diretoria ou aceita esse risco formalmente, por escrito, ou aprova uma medida provisória. Toda recomendação tem dono, prazo e critério de reteste. Sem dono, vira opinião."

**Slide 9 — Antes do código: onde achar e como instalar o que o laboratório usa (10:20–11:30)**
Fala: "O próximo laboratório tem código, então a gente confere antes o que ele usa. O Visual Studio Code, que é o editor, com a extensão Python da Microsoft, e o Python 3.12, a linguagem, vêm dos sites oficiais. As metas do relatório ficam num arquivo YAML, um formato de texto simples para configurações. A sigla é uma brincadeira dos criadores, sem significado técnico para decorar. Para o Python ler YAML, a gente usa um único pacote de terceiros, um código pronto feito por outras pessoas, o PyYAML. Ele vem do PyPI, de Python Package Index, o índice de pacotes do Python, que é o repositório oficial. Os módulos `csv` e `datetime`, pedaços de código para ler tabelas e lidar com datas, já vêm com o Python. Ao procurar o pacote, confira o nome letra por letra e o *link* para o repositório oficial. E fixe a versão no `requirements.txt`, o arquivo que lista os pacotes de que o projeto precisa. Por quê? Porque os números que vão à diretoria precisam sair iguais se alguém rodar o script daqui a um ano."

**Slide 10 — Laboratório: priorizar os achados e medir a melhoria (11:30–15:20)**
Objetivo: gerar a ordem das recomendações e os indicadores que vão ao sumário executivo.
Na tela (o VS Code ocupa o slide inteiro; o roteiro do laboratório abre e fecha com a tecla G ou com o botão "☰ Roteiro" da barra de status e deve ficar fechado durante a gravação):
1. No terminal, clicar em "Preparar o ambiente" e esperar o botão mudar para "Ambiente pronto". Durante a instalação, o editor mostra o `requirements.txt`.
2. No explorador, clicar em `achados.csv` e apontar as linhas destacadas do A-01 e do A-04.
3. Clicar em `metas.yaml` e apontar o bloco `marcos`, destacado.
4. Clicar em `priorizar.py` e parar nas linhas destacadas do cálculo de risco e de prioridade.
5. No terminal, clicar em "Priorizar achados" (o comando executado é `python priorizar.py`).
6. Clicar em "Indicadores de melhoria" (`python priorizar.py --metricas`).
Fala (preparação): "Vamos preparar o ambiente juntos, um comando de cada vez. O `python3 --version` confirma o interpretador, Python 3.12.7. O `python3 -m venv .venv` cria um ambiente virtual, que é uma instalação separada só para este projeto, na pasta `.venv`. O `source .venv/bin/activate` liga esse ambiente: repara no `(.venv)` no início da linha. O `pip` é o instalador de pacotes. Com `install -r requirements.txt`, ele instala o que o arquivo aberto lista, o PyYAML 6.0.3, e os dois sinais de igual fixam essa versão. 'Downloading' mostra o arquivo que veio do PyPI, e 'Successfully installed' confirma. O `pip list` mostra o resultado: só o pip e o PyYAML."
Fala (arquivos e execuções): "O `achados.csv` é o relatório técnico em forma de tabela. CSV vem de comma-separated values, valores separados por vírgula: uma linha por achado, com as colunas separadas por vírgula. A primeira linha dá os nomes: técnica, probabilidade, impacto, esforço, dono, prazo e estado. Os dois com estado 'retestado' foram corrigidos e passaram no reteste do exercício *purple*. O `metas.yaml` guarda as regras do relatório, no formato nome, dois-pontos, valor. Primeiro os limites das classes: crítico a partir de 15, alto a partir de 10. Depois, no bloco destacado, os marcos do incidente: o primeiro evento às 22h58min10s; o alerta da R8, a regra do acesso remoto não aprovado, às 23h14min40s; o caso aberto pela Luiza às 3h20; e a contenção, quando o servidor foi isolado e a conta bloqueada, às 3h41. Em seguida vêm as metas em minutos e o estado das seis técnicas do exercício, antes e depois do reteste. Agora o código, de cima para baixo. A função `achados` lê o CSV, e as duas linhas destacadas decidem tudo: `risco` é probabilidade vezes impacto, e `prioridade` é risco dividido por esforço. A função `priorizar` fica só com os abertos e ordena pela prioridade, da maior para a menor; em caso de empate, vence o risco maior. Rodo 'Priorizar achados' e leio a tabela com você. Em vermelho, A-01 com prioridade 20, A-02 com 16, e A-03 e A-04 com 15. Os quatro têm esforço 1: são os ganhos rápidos que a linha verde lista. Entre A-03 e A-04 há empate completo, e a ordem do arquivo se mantém. Já o A-06 tem risco 12, alto, mas esforço 3, e cai para prioridade 4. O A-07 também fica com 4, e o desempate pelo risco o põe por último. A última linha resume: oito achados, quatro críticos, dois altos, dois médios, dois já retestados. Agora 'Indicadores de melhoria', com a opção `--metricas`. A função `minutos` subtrai um marco do outro, e aqui entram duas siglas. MTTD vem de mean time to detect, tempo médio para detectar. Aqui, do primeiro evento até o caso aberto, dá 4 h 21 min 50 s, fora da meta de 60 minutos. A segunda linha é o tempo entre o alerta e a abertura do caso: 4 h 05 min 20 s. Olha só: o alerta existia, mas ficou esperando na fila do plantão. Isso é o achado A-02. MTTR é mean time to respond, tempo médio para responder. Da abertura até a contenção, dá 21 minutos, dentro da meta. Depois vêm os números do exercício *purple*. A cobertura testada, que são as técnicas com detecção comprovada, vai de 3 em 6, 50%, para 5 em 6, 83%. A visibilidade, as técnicas em que pelo menos há registro, vai de 83% para 100%. A T1567.002 agora tem telemetria e alerta, mas fora do critério, e por isso conta como parcial. Por fim, das seis ações da reunião de lições aprendidas, três foram concluídas no prazo, 50%, e duas dessas três passaram no reteste, 67%."
Atenção: a preparação do ambiente é simulada e leva cerca de 10 segundos; espere o botão mostrar "Ambiente pronto" antes de executar. Os dados são fictícios, mas o código é real e produz exatamente essa saída com o Python 3.12. As classes aparecem sem acento ("critico", "medio") porque são chaves do YAML.
Conclusão: "A conta fica no código e as premissas no YAML. Qualquer pessoa refaz os números, e é isso que dá credibilidade ao relatório."
[Tela: gravação do laboratório do slide 10]

**Slide 11 — Poucos números, cada um com meta e dono (15:20–16:20)**
Fala: "Vamos organizar as métricas que acabaram de sair. A tabela traz o indicador, a definição e o valor no relatório. O MTTD, o tempo para detectar, vai do primeiro evento malicioso até a abertura do caso, com meta de até 1 hora. O MTTR, o tempo para responder, vai da abertura até a contenção, com meta de até 30 minutos. Repara que a gente definiu os marcos por escrito. Sem isso, cada analista mediria de um jeito. A cobertura testada divide as técnicas com detecção comprovada pelas técnicas priorizadas; a visibilidade conta as que têm telemetria. E as ações no prazo e retestadas mostram se as correções saíram do papel. O quadro azul traz dois cuidados. Primeiro: com vários incidentes, acompanhe a mediana, o valor do meio da lista, porque um único caso extremo distorce a média. Segundo, a Lei de Goodhart: quando uma medida vira meta, ela deixa de ser boa medida. Quer um exemplo? Um SOC cobrado só por MTTR fecha casos cedo demais."

**Slide 12 — Laboratório: das lacunas do incidente às recomendações, na plataforma Rede Tatame (16:20–18:30)**
Objetivo: ver na plataforma as lacunas que viraram recomendações e o que custa fechá-las.
Na tela:
1. Na aba "Cobertura ATT&CK", apontar os indicadores: 16 técnicas, 0 comprovadas, 6 detectáveis, 6 parciais, 4 cegas e "Cobertura com regra" de 38%. Localizar na matriz T1219 (parcial, regra R8 off) e T1567.002 (cega, regra R9 off).
2. Ir à aba "Telemetria" e marcar "Acesso a buckets e saída de rede". Apontar "Custo por mês" mudando de R$ 2.462 para R$ 2.560.
3. Ir à aba "Regras do CEP" e ligar R8 e R9.
4. Voltar à "Cobertura ATT&CK": 8 detectáveis, 3 cegas, cobertura com regra de 50%, comprovadas ainda 0.
5. No seletor de velocidade, ao lado do relógio, escolher "1 s = 1 min". Ir à aba "Cenários" e clicar em "Iniciar cenário" no cartão "Acesso remoto não aprovado e saída de dados". Esperar os três passos (cerca de 10 segundos).
6. Voltar à "Cobertura ATT&CK": comprovadas passa para 2.
Fala: "Agora as mesmas lacunas no simulador da disciplina. Lacuna é o buraco, aquilo que a defesa não enxerga. Na aba Cobertura, os indicadores mostram 16 técnicas, nenhuma comprovada e cobertura com regra de 38%. E cada técnica tem um estado. Comprovada: tem regra e já foi testada. Detectável: tem regra e dados, mas falta o teste. Parcial: os dados chegam, mas não há regra ligada. E cega: nem os dados chegam. As duas técnicas do incidente que interessam para a gente estão aqui. A T1219, software de acesso remoto, está parcial: existe telemetria do EDR, mas a R8 está desligada no estado padrão. EDR é Endpoint Detection and Response, detecção e resposta no *endpoint*, a ponta da rede: é o vigia instalado em cada máquina. E a T1567.002, exfiltração para nuvem, está cega, porque nem a fonte existe. Na Telemetria, ligo a fonte de *buckets*, as pastas de armazenamento em nuvem, e saída de rede. Olha o custo por mês: de R$ 2.462 para R$ 2.560, cerca de R$ 100 a mais na amostra simulada. Guardar registro custa dinheiro, e esse é o tipo de número que entra na coluna de esforço e na decisão da diretoria. Na aba Regras do CEP, ligo a R8 e a R9. Aqui CEP não é o do correio: é Complex Event Processing, processamento de eventos complexos, o motor que aplica as regras aos eventos. De volta à Cobertura: as duas técnicas viram detectáveis, e a cobertura com regra sobe de 38% para 50%. Mas as comprovadas continuam em zero. Lembra da aula passada? Regra ligada sem teste é hipótese. Então eu rodo o cenário, com o relógio acelerado. Na linha do tempo, a instalação do ConectaJá é detectada pela R8, as conexões periódicas aparecem nos logs sem alerta e o envio de 2,8 GB é detectado pela R9. Volto à Cobertura: duas técnicas comprovadas."
Atenção: o simulador começa no estado padrão a cada gravação; se algo já estiver ligado, use "Reiniciar". Espere o cenário terminar antes de trocar de aba. A cobertura com regra soma detectáveis e comprovadas, por isso continua em 50% depois do cenário; o que muda é quantas estão comprovadas. Custos e volumes são da amostra fictícia.
Conclusão: "No relatório, só conta como corrigido o que passou no reteste. No simulador, o cenário comprovou a detecção; no exercício real de 10 de dezembro, a R9 alertou fora do critério de 300 segundos, e por isso o A-03 continua aberto."
[Tela: gravação do laboratório do slide 12]

**Slide 13 — Laboratório: o sumário executivo de uma página (18:30–20:15)**
Objetivo: ler o RPT-2026-12 como a diretoria vai ler.
Na tela:
1. Com a aba "Sumário executivo" aberta, ler os títulos dos quatro blocos: "1. O que aconteceu", "2. Onde estamos", "3. O que pedimos" e "4. Como vamos medir".
2. Clicar em "Anexo técnico" e percorrer a tabela dos oito achados.
3. Clicar em "Sumário executivo" de novo e depois em "Registrar decisões".
Fala: "Chegou a hora da página que a diretoria recebe. E repara no que não está nela: nenhum código de técnica, nenhum nome de regra, nenhuma sigla. Tudo o que eu precisei explicar para você nesta aula ficou de fora ou foi traduzido. No bloco 1, o incidente em três frases, terminando com a comunicação à ANPD no prazo. Olha a tradução já aqui: a fadiga de MFA virou 'insistiu no segundo fator até ele ser aprovado'. No bloco 2, onde estamos: oito falhas, quatro críticas, duas já corrigidas e testadas de novo; no teste de 10 de dezembro detectamos a tempo 5 das 6 técnicas, contra 3 antes da correção. No bloco 3, o que pedimos, e é aqui que o relatório vira decisão. São três pedidos: aprovar já os ganhos rápidos que dependem da diretoria, com o alerta de saída de dados acelerado até 17 de dezembro; incluir a separação da rede no primeiro trimestre de 2027; e aceitar o risco alto até lá. No bloco 4, como vamos medir. Olha a tradução: o MTTD virou 'tempo até perceber', de 4 h 21 min para até 1 hora, e o MTTR virou 'tempo até conter', abaixo de 30 minutos. Agora o Anexo técnico. Aí sim, cada linha é um achado com técnica, evidência, risco e estado, e remete à ficha completa. Volto e clico em 'Registrar decisões'. Ata é o registro escrito do que a reunião decidiu. A ata de 16 de dezembro registra cada decisão com dono e prazo, e a aceitação do risco do A-06 até 31 de março de 2027, assinada pela diretoria."
Atenção: o documento e a ata são fictícios. Dê alguns segundos para a leitura de cada bloco antes de comentar.
Conclusão: "Três decisões, cada uma com dono, prazo e indicador. Essa é a segunda metade da resposta à pergunta da aula."
[Tela: gravação do laboratório do slide 13]

**Slide 14 — Laboratório: o relatório alimenta o próximo exercício (20:15–21:45)**
Objetivo: ver que o relatório fecha um ciclo e abre o próximo.
Na tela:
1. O diagrama abre no passo "1 · O incidente" (contador "1 / 7"); ler o texto da barra inferior.
2. Clicar em "Avançar" (passo 2 · Lições aprendidas).
3. "Avançar" (passo 3 · Exercício purple) e apontar o rótulo "2 retestadas".
4. "Avançar" (passo 4 · O relatório).
5. "Avançar" (passo 5 · A decisão) e apontar o nó amarelo "Risco aceito".
6. "Avançar" (passo 6 · Roadmap e próximo exercício).
7. "Avançar" (passo 7 · O ciclo recomeça) e apontar a ligação tracejada "próximo relatório", de volta ao início.
Fala: "E o relatório é o fim da história? Não é. Vamos juntar a unidade inteira num diagrama. Na fila de cima está o que já aconteceu: incidente, lições aprendidas, exercício e relatório. Na de baixo, o que vem depois: diretoria, *roadmap*, próximo exercício e métricas. O incidente de 1º de dezembro mostrou o que faltava. Na reunião de lições aprendidas, em 9 de dezembro, sem caça a culpados, cada falha virou ação: seis ações. No exercício *purple* de 10 de dezembro, a R5, do RDP, e a R13, da consulta em massa ao AD, passaram no reteste. A R9 alertou em 540 segundos, acima do critério de 300, e voltou para ajuste. O relatório junta tudo, e a diretoria decide: aprova os ganhos rápidos, põe a segmentação da rede no orçamento e assina a aceitação do risco do A-06. É o nó amarelo, 'Risco aceito': a diretoria sabe do risco e registra que convive com ele até 31 de março. As decisões entram no *roadmap* com dono e prazo. E o exercício de março retesta o que foi corrigido, incluindo uma regra nova para a fadiga de MFA, aquela insistência de pedidos até alguém aprovar. As métricas de março serão comparadas com as de dezembro, e o próximo relatório responde se o MTTD, o tempo para detectar, caiu para até uma hora. Repara na linha tracejada voltando ao início: o ciclo recomeça."
Atenção: prefira "Avançar" a "Auto" na gravação e espere a animação dos pacotes antes do próximo clique.
Conclusão: "Um programa de segurança é esse ciclo repetido, com números que se comparam de um relatório para o outro."
[Tela: gravação do laboratório do slide 14]

**Slide 15 — O caminho percorrido nas quatro unidades (21:45–23:00)**
Fala: "Antes de responder à pergunta da aula, eu quero olhar com você para o caminho todo, porque foi bastante coisa. Na Unidade 1, você aprendeu a planejar: as quatro cores, as regras de engajamento, que dizem o que um teste pode fazer, o ATT&CK, o catálogo de técnicas de ataque, e a inteligência de ameaças. Na Unidade 2, viu técnicas ofensivas em laboratório, sempre perguntando que rastro cada uma deixa. Na Unidade 3, a defesa: telemetria, o SIEM, de Security Information and Event Management, que é a central de registros e alertas, regras, caça a ameaças e *hardening*, o endurecimento das configurações. E nesta unidade, você respondeu a um incidente, preservou evidências, validou detecções e escreveu o relatório. Sabe o que é mais legal? Cada etapa corresponde a uma função profissional: analista de SOC, resposta a incidentes, engenharia de detecção, *threat hunting*, que é a caça a ameaças, *pentest*, o teste de invasão autorizado, e Red Team. O NICE Framework, do NIST, é o catálogo que descreve essas funções. NICE vem de National Initiative for Cybersecurity Education, iniciativa nacional de educação em cibersegurança. E laboratórios, CTFs, as competições de segurança, e relatórios bem escritos mostram a sua prática. CTF vem de capture the flag, capture a bandeira."
[Take de apoio: profissionais em um SOC trocando informações diante de painéis — Envato]

**Slide 16 — De volta ao problema (23:00–23:55)**
Fala: "Vamos voltar à Marina Prado e à página que a diretoria pediu. Os oito achados ficaram comparáveis, com evidência, técnica, risco, dono e prazo. A divisão do risco pelo esforço pôs o A-01, o A-02, o A-03 e o A-04 na semana seguinte, e a segmentação no *roadmap*. Os números têm meta: o MTTD, o tempo para detectar, de 4 h 21 min contra uma meta de 1 hora, o MTTR, o tempo para responder, de 21 minutos dentro da meta, e a cobertura testada do exercício, de 50% para 83%. E o ciclo continua: o próximo exercício retesta o que está aberto. Então, como transformar o incidente e o exercício em um relatório que leve a decidir e permita medir? Separando o técnico do executivo, pontuando cada achado na matriz de risco, ordenando as recomendações por risco e esforço e escolhendo poucas métricas com meta. Quinze dias couberam numa página."

**Slide 17 — Pontos-chave (23:55–24:20)**
Fala: "Para levar desta aula: o relatório final tem uma camada técnica, com evidências, e uma executiva, em uma página. Cada achado traz evidência, técnica, impacto, risco, recomendação, dono, prazo e critério de reteste. A matriz de probabilidade e impacto classifica; risco dividido por esforço ordena. As métricas têm definição, meta e dono. E só o que foi retestado conta como corrigido."

**Slides 18 e 19 — Referências e encerramento da disciplina (24:20–24:50)**
Fala: "As referências estão no slide, com destaque para o NIST SP 800-30 e a ISO 31000, sobre avaliação de risco. E assim a gente encerra a disciplina. Olha quanta coisa você fez: planejou uma operação, atacou e defendeu a Rede Tatame em laboratório, respondeu a um incidente, validou detecções e escreveu o relatório que leva à decisão. Continue praticando, sempre em ambientes autorizados, porque nesta área autorização e ética vêm antes de qualquer técnica. Foi um prazer enorme fazer este percurso com você. Muito obrigado pela companhia, e até a próxima!"
[Tela: slide de encerramento por 5 segundos]

## Quiz não avaliativo

### Questão 1 (verdadeiro ou falso)

Durante a resposta a um incidente, o SOC confirma que um servidor está enviando dados para um endereço externo. Para interromper o ataque e, ao mesmo tempo, preservar as evidências mais voláteis, a conduta recomendada é desligar o servidor imediatamente da tomada e só depois copiar o disco.

( ) Verdadeiro  
(X) Falso

### Questão 2 (múltipla escolha)

Em um exercício *purple team*, o Red Team emulou uma técnica do MITRE ATT&CK, o Blue Team constatou que a telemetria chegou ao SIEM mas nenhum alerta foi gerado, e o engenheiro de detecção ligou a regra correspondente. Qual deve ser o passo seguinte para que a técnica possa ser registrada como coberta?

a) Marcar a técnica como coberta na *layer* do ATT&CK Navigator, já que a regra está ativa.  
b) Desligar a fonte de telemetria para reduzir o custo de armazenamento.  
*c) Emular a mesma técnica novamente e confirmar que a regra gera o alerta esperado dentro do critério combinado.  
d) Encerrar o exercício e registrar a técnica apenas no relatório executivo.

### Feedback

**Questão 1 — Falso.** Desligar o servidor interrompe a saída de dados, mas apaga a memória volátil, onde estão processos, conexões de rede ativas e outras informações que só existem enquanto a máquina está ligada. A ordem de volatilidade da RFC 3227 recomenda coletar primeiro o que é mais volátil (memória) e depois o que é menos volátil (disco). Por isso, a contenção preferida é isolar o servidor pela rede, por exemplo pelo EDR, mantendo-o ligado, e registrar cada coleta na cadeia de custódia, com o *hash* SHA-256 de cada evidência.

**Questão 2 — Alternativa c.** O ciclo do exercício *purple team* é emular, observar, ajustar e **retestar**. Uma regra recém-ligada, que nunca foi posta à prova contra o comportamento real, ainda é uma hipótese: ela pode ter erro de lógica, depender de um campo que a fonte não envia ou disparar só em condições diferentes. Só depois do reteste, com o alerta dentro do critério de sucesso, a técnica pode entrar como coberta na *layer* "depois" do ATT&CK Navigator e no relatório final.

## Material complementar

### Direto da fonte (livro da Biblioteca Virtual)

- **Texto provocativo:** Validar uma detecção começa antes da sessão *purple*: é preciso escolher o adversário, estudar as táticas, técnicas e procedimentos dele e transformá-los em um plano que a defesa possa testar e medir. O capítulo indicado, escrito por um contribuidor do MITRE ATT&CK, mostra como montar esse plano passo a passo, a mesma base dos casos de teste que o Red Team e o Blue Team executam juntos na Aula 15.
- **Nome do livro:** SANTOS, Joas Antonio dos. *Introdução ao Red Team Operations 2.0*: um guia básico para suas operações de Red Team. Rio de Janeiro: Brasport, 2024. *E-book*.
- **Capítulo:** 7 — Construindo seu plano de emulação de adversário
- **Link de acesso:** <https://plataforma.bvirtual.com.br/Acervo/Publicacao/220894>
- **Aula em que entra:** Aula 15

### Para mergulhar no assunto (saiba mais)

- **Texto provocativo:** Um *playbook* de resposta a incidentes só mostra se funciona quando alguém o põe à prova. A CISA disponibiliza gratuitamente pacotes de exercícios *tabletop*, com cenário, perguntas de discussão, roteiro para o facilitador e modelo de relatório, sobre temas como *ransomware*, ameaça interna e ataques à cadeia de suprimentos. Escolha um deles e conduza-o com colegas: você vai perceber que as decisões mais difíceis da preparação, da contenção e da comunicação não são técnicas.
- **Link:** <https://www.cisa.gov/resources-tools/services/cisa-tabletop-exercise-packages>
- **Aula em que entra:** Aula 13

### Podcast (curadoria, até 45 min)

- **Texto provocativo:** Ao fechar a disciplina, vale olhar para fora da sala: como é o dia a dia de quem trabalha com resposta a incidentes, detecção e testes ofensivos no Brasil? Que experiências e certificações os recrutadores observam? Ouvir profissionais da área falando de carreira e mercado ajuda a planejar os próximos passos depois do relatório final.
- **Nome do podcast:** Entre Chaves (dti digital)
- **Nome do episódio:** #255 Carreira em cibersegurança: vagas sobrando, profissionais travados (3 fev. 2026, 28 min)
- **Link:** <https://open.spotify.com/episode/2wFV0jUuqiyp1tbn0BC4Ea>
- **Aula em que entra:** Aula 16

### Artigo científico

- **Texto provocativo:** Uma linha do tempo forense junta milhões de registros de fontes diferentes, com formatos e fusos horários distintos. Como transformar essa massa de eventos em uma história que um perito consiga analisar e defender? O artigo, apresentado na conferência DFRWS e hoje de acesso aberto, propõe um modelo formal para representar eventos e reconstruir cenários a partir de uma *super timeline*, o mesmo problema que o laboratório da Aula 14 resolve em pequena escala.
- **Link:** <https://doi.org/10.1016/j.diin.2014.05.009>
- **Aula em que entra:** Aula 14
- **Referência ABNT:** CHABOT, Yoan; BERTAUX, Aurélie; NICOLLE, Christophe; KECHADI, M-Tahar. A complete formalized knowledge representation model for advanced digital forensics timeline analysis. *Digital Investigation*, [*s. l.*], v. 11, supl. 2, p. S95-S105, ago. 2014. DOI: 10.1016/j.diin.2014.05.009.
