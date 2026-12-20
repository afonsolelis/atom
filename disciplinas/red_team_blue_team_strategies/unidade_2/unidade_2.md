# Unidade 2 — Técnicas Ofensivas em Ambiente Controlado

Disciplina: Red Team & Blue Team Strategies  
Professor-conteudista: Afonso Cesar Lelis Brandão  
Prazo de entrega: 02/12/2026  
Template de origem: `documentos/Unidade 2/TEMPLATE - Unidade 2_nome da disciplina.docx`

> Versão alinhada à **ementa oficial** enviada pela coordenação em 18/11/2026 (`EMENTA.md`).
> Recursos visuais indicados entre colchetes, como pede o template; a equipe de produção substitui pelas imagens finais.
> Todos os laboratórios acontecem contra a plataforma fictícia Rede Tatame, dentro do escopo da carta de autorização do exercício. Nenhum trecho traz código de exploração, *payload* ou comando real de evasão.

## Aula 5 — Reconhecimento e enumeração de serviços e usuários

### O que você verá nesta unidade

Nesta unidade, você acompanha por dentro um exercício autorizado de Red Team contra a Rede Tatame, a plataforma fictícia da disciplina, sempre em laboratório e dentro do escopo assinado. Vamos percorrer as técnicas ofensivas na ordem em que um adversário as usaria: o reconhecimento e a enumeração de serviços e usuários; a exploração de vulnerabilidades e a obtenção de acesso inicial, com a priorização por CVSS, EPSS e KEV, a verificação controlada no Metasploit e o *phishing* como vetor; a escalada de privilégios, a movimentação lateral e a persistência; e, por fim, a evasão básica de defesas e a limpeza de rastros, estudadas pelo rastro que deixam para o defensor, junto com o relatório da operação. O objetivo é que você saiba planejar e executar cada etapa em ambiente controlado e, principalmente, reconhecer que evidência cada passo produz para o Blue Team. A justificativa é direta: só detecta bem quem entende como o adversário avança, e é o exercício ofensivo autorizado que transforma uma ameaça abstrata em evidência concreta para a defesa.

### Texto base

Antes de enviar um único pacote para a rede de uma empresa, um adversário competente já sabe muito sobre ela: quais domínios possui, quais tecnologias usa, quem trabalha na TI, qual é o formato dos endereços de *e-mail* e quais serviços estão expostos na internet. Essa fase é o **reconhecimento**, a tática TA0043 (*Reconnaissance*) da matriz MITRE ATT&CK estudada na Unidade 1. Na Rede Tatame, ela abre o exercício autorizado de novembro de 2026, conduzido pelo Red Team de Bruno Sato com carta assinada pela CISO, Marina Prado.

#### Reconhecimento passivo e ativo

No reconhecimento **passivo**, a equipe consulta apenas fontes de terceiros, sem interagir com os sistemas do alvo. É o território da OSINT (*Open Source Intelligence*), a inteligência de fontes abertas:

| Fonte | O que revela | Técnica ATT&CK |
|---|---|---|
| Transparência de certificados, DNS público, WHOIS | Subdomínios, servidores de *e-mail*, provedores | T1596 — *Search Open Technical Databases* |
| *Sites*, vagas e redes sociais | Organograma, cargos, tecnologias usadas | T1593 — *Search Open Websites/Domains*; T1591 — *Gather Victim Org Information* |
| Endereços de *e-mail* e nomes | Padrão de *e-mail*, pessoas-alvo | T1589 — *Gather Victim Identity Information* |

No reconhecimento **ativo**, há interação: consultas ao DNS da empresa, visitas ao *site* e varreduras de portas (T1595 — *Active Scanning*). A diferença pesa duas vezes. Juridicamente, o ativo toca ativos que precisam constar da autorização. Para a defesa, o passivo praticamente não deixa rastro no ambiente do alvo, enquanto o ativo pode ser registrado.

[Imagem 1 — Ilustração de uma lupa sobre um mapa de rede com ícones de domínios, pessoas e servidores. Texto alternativo: "Lupa sobre um mapa com domínios, pessoas e servidores de uma empresa, representando o reconhecimento". Sugestão de busca no Envato: "magnifying glass network map cyber".]

#### Kali Linux: a bancada do laboratório

O **Kali Linux**, mantido pela OffSec, é uma distribuição baseada no Debian que reúne centenas de ferramentas de teste de segurança. Em um exercício, ele roda em uma máquina dedicada da equipe, cujo endereço de origem consta da autorização; na Tatame, a máquina virtual `lab-tatame`. A ferramenta não legitima nada: o que torna a ação legítima é o documento que define redes, janela de horário e origem.

#### Varredura e descoberta de serviços

O **Nmap** é a ferramenta clássica de varredura. A opção `-sn` apenas descobre quais *hosts* estão ativos. A varredura **SYN** (`-sS`, padrão quando o Nmap roda com privilégio de administrador) envia um pacote SYN a cada porta e não completa o *handshake* TCP: se volta SYN/ACK, a porta está **aberta** (*open*); se volta RST, está **fechada** (*closed*); se nada volta, um *firewall* descartou o pacote e a porta aparece como **filtrada** (*filtered*). A varredura *connect* (`-sT`) completa a conexão e, por isso, aparece mais nos registros das aplicações. A opção `-sV` conversa com cada serviço aberto para identificar o programa e a versão.

Feita de fora, a varredura é T1595. Feita de dentro da rede, pertence à tática Descoberta (TA0007), como T1046 — *Network Service Discovery*.

[Imagem 2 — Diagrama comparando o *handshake* TCP completo (SYN, SYN/ACK, ACK) com a varredura de meia abertura (SYN, SYN/ACK, RST) e com a porta fechada (SYN, RST/ACK). Texto alternativo: "Três sequências de pacotes TCP mostrando porta aberta, porta fechada e a varredura SYN". Pode ser recriado pela equipe de produção.]

#### Enumeração de serviços e de usuários

A **enumeração** aprofunda a varredura e extrai dos serviços informações como versões, nomes de domínio, compartilhamentos e contas. Um servidor LDAP, por exemplo, informa a qualquer cliente o nome do domínio do Active Directory e seu nível funcional.

A enumeração de **usuários** costuma começar na OSINT: *e-mails* públicos revelam o formato dos logins, como nome.sobrenome (T1589.002 e T1589.003). Depois, ela pode explorar falhas de projeto. Se a página de login responde "senha incorreta" para contas que existem e "usuário não encontrado" para as que não existem, ou se o tempo de resposta muda, a página confirma quais contas são válidas. O guia de testes da OWASP (WSTG) trata o caso no teste WSTG-IDNT-04. Já dentro da rede, listar contas e grupos do diretório corresponde a T1087.002 (*Account Discovery: Domain Account*), tema da Aula 7. Nas regras de engajamento da Tatame, a enumeração no login fica limitada a uma tentativa por conta, sempre com senha sabidamente errada e sem nenhum teste de senha.

#### Que rastro isso deixa para o Blue Team?

Uma captura de pacotes no **Wireshark** torna a varredura evidente: centenas de SYN da mesma origem e da mesma porta de origem para portas diferentes, em fração de segundo, seguidos de RST. *Firewall*, WAF e sensores de rede (como o Zeek) registram o padrão. A enumeração de usuários aparece como falhas de login para muitas contas diferentes, várias inexistentes; a enumeração interna, como consultas volumosas ao diretório. A condição é coletar a fonte certa: um servidor fora do WAF e do inventário, como a homologação esquecida da Tatame, recebe a varredura sem que o SOC veja nada.

[Imagem 3 — Captura de tela do Wireshark com uma sequência de pacotes SYN destacados e respostas RST em vermelho. Texto alternativo: "Lista de pacotes no Wireshark mostrando uma varredura de portas". Sugestão: captura de tela do Wireshark disponível no Wikimedia Commons ("Wireshark screenshot"), licença GPL.]

#### Limites éticos, legais e de escopo

Informação pública também está sujeita a regras. Nomes, cargos e *e-mails* são dados pessoais sujeitos à LGPD, e as regras de engajamento devem dizer o que pode ser coletado, como será protegido e quando será descartado. Varreduras só alcançam redes e horários da carta; um subdomínio com o nome da empresa hospedado por uma agência de *marketing* entra no relatório, mas não é tocado, e acessar sistema de terceiro pode configurar o crime do art. 154-A do Código Penal. Se a equipe encontrar fichas de alunos menores em um servidor exposto, registra a evidência mínima e avisa a CISO, sem copiar os dados.

#### Exemplo numérico: quanto a empresa expõe sem saber

O Red Team identifica 180 subdomínios da Tatame na transparência de certificados. Destes, 120 respondem na internet e 15 não constam do inventário da TI: 15 ÷ 120 = **12,5%** da superfície ativa é desconhecida. A Tatame tem 400 pessoas com *e-mail* corporativo, e 260 endereços aparecem em fontes públicas: 260 ÷ 400 = **65%** do quadro exposto. Dos 260, 243 seguem o formato nome.sobrenome, ou 243 ÷ 260 ≈ **93,5%**, o que basta para prever o login da maioria. Na varredura das 100 portas mais comuns da homologação, a captura registrou 203 pacotes: 100 SYN, 3 SYN/ACK das portas abertas, 97 RST/ACK das fechadas e 3 RST enviados pelo próprio Kali.

#### Pontos-chave

- O reconhecimento (TA0043) pode ser passivo, quase sem rastro, ou ativo, que exige escopo e aparece nos registros.
- O Nmap descobre *hosts*, portas e versões: T1595 quando feito de fora, T1046 quando feito de dentro.
- A enumeração de usuários explora o padrão de *e-mail* e respostas de login diferentes para contas existentes e inexistentes.
- Cada passo ativo deixa rastro, mas o Blue Team só o vê se coletar a fonte daquele ativo.

### Referências da aula

LYON, Gordon Fyodor. *Nmap network scanning*: the official Nmap project guide to network discovery and security scanning. Sunnyvale: Insecure.Com, 2009.

MITRE. *Reconnaissance (TA0043)*. In: MITRE ATT&CK. Disponível em: <https://attack.mitre.org/tactics/TA0043/>. Acesso em: 22 nov. 2026.

NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY. *SP 800-115*: technical guide to information security testing and assessment. Gaithersburg: NIST, 2008.

OWASP FOUNDATION. *OWASP web security testing guide*. Versão 4.2. 2020. Disponível em: <https://owasp.org/www-project-web-security-testing-guide/>. Acesso em: 22 nov. 2026.

WEIDMAN, Georgia. *Testes de invasão*: uma introdução prática ao hacking. São Paulo: Novatec, 2014.

### Roteiro da Videoaula 5 — "Antes de entrar: o que a Rede Tatame entrega a quem procura?"

Duração-alvo: 20 a 25 minutos. Deck: unidade_2/slides/aula5.html (22 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:45)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa disciplina, agora abrindo a Unidade 2 com a aula de reconhecimento e enumeração de serviços e usuários. Daqui até o fim da unidade, a gente acompanha um exercício autorizado do Red Team, a equipe que simula o ataque, contra a Rede Tatame, a nossa rede fictícia de academias. Olhando o sumário: a gente sai do problema, passa pelos conceitos e vai até o laboratório final, um passo de cada vez. E a ideia de hoje é simples: descobrir tudo o que um adversário fica sabendo de uma empresa antes mesmo de tentar entrar."
[Câmera: professor em plano médio.]

**Slide 3 — O problema de hoje na Rede Tatame (0:45–2:25)**
Fala: "A gente sempre começa pela pergunta da aula, que está no quadro amarelo: o que a Tatame expõe, e quais serviços e usuários um adversário consegue enumerar antes de entrar? Agora o cenário. Começa o exercício de novembro: de 16 a 27, o Red Team do Bruno Sato vai emular o Grupo Cobalto Austral. Emular é imitar o jeito de agir de um grupo criminoso, só que com autorização. E autorização aqui é papel assinado: uma carta da Marina Prado, registrada no chamado APR-2291. A Marina é a CISO, a diretora de segurança da informação. Qual é o problema? O inventário da TI, que é a lista oficial do que a empresa tem, aponta 105 endereços na internet. Só que ninguém sabe se existem outros, o que responde em cada um, nem que contas um atacante conseguiria adivinhar. E onde essa aula acontece? Olha o mapa à direita. A gente está aqui fora, na internet, olhando a borda, que é a parte da Tatame que a internet enxerga. Repara no ponto vermelho: é a `hml-gestao`, um servidor de homologação. Homologação é uma cópia do sistema, usada para testes. Esse servidor ficou fora do inventário e fora do WAF, o filtro que fica na frente dos *sites* barrando pedido malicioso. E, para piorar, ele ainda guarda uma cópia do banco de alunos. É por aí que o adversário começa: olhando de fora tudo o que dá para atacar."
[Take de apoio: pessoa digitando em notebook com mapa de rede ao fundo — Envato, "network map laptop".]

**Slide 4 — O que você verá nesta unidade (2:25–3:05)**
Fala: "Esta tabela é o mapa da unidade, na ordem em que um adversário agiria. Hoje, reconhecimento e enumeração: o que dá para descobrir antes de entrar. Na Aula 6, exploração de vulnerabilidades: o que abre a porta. Na 7, escalada de privilégios e movimentação: até onde o adversário chega. E na 8, evasão: como o defensor percebe quem está se escondendo. Em todas elas a gente vai repetir a mesma pergunta: que rastro esse passo deixa para o Blue Team, a equipe de defesa? Beleza. Então, como funciona esse tal reconhecimento?"

**Slide 5 — Reconhecimento passivo e reconhecimento ativo (3:05–4:40)**
Fala: "Antes, uma base que vai acompanhar a gente pela unidade toda. Existe um catálogo público de como os atacantes agem, chamado MITRE ATT&CK. Pensa nele como uma enciclopédia de golpes, organizada em táticas e técnicas. A tática é o objetivo do atacante naquele momento, e o código dela começa com TA. A técnica é o jeito de chegar lá, e o código começa só com T. O reconhecimento é a tática TA0043: juntar informação sobre o alvo. Quando essa informação vem de fontes abertas, como *sites*, redes sociais e cadastros públicos, o nome é OSINT, inteligência de fontes abertas. Agora olha a tabela, porque tem dois jeitos de reconhecer. No passivo, a equipe só consulta o que está na mão de terceiros, e o alvo não recebe absolutamente nada. No ativo, a equipe conversa com o alvo. Pode perguntar ao DNS da empresa, que é a agenda de contatos da internet: você dá o nome do *site*, ele devolve o endereço numérico. Ou pode varrer portas, a técnica T1595, varredura ativa. Quer uma imagem para guardar? Olhar a casa da calçada é passivo. Tocar a campainha é ativo, e quem toca a campainha pode ser visto. Por isso o ativo precisa estar escrito na autorização, e por isso ele aparece nos registros do alvo. Vamos ver primeiro o que dá para descobrir só da calçada?"

**Slide 6 — Laboratório: o que a própria empresa publica (4:40–6:30)**
Objetivo: mostrar o que a própria Tatame publica, incluindo o formato de usuário, sem tocar a rede dela.
Na tela:
1. Na aba "Vaga de emprego", clicar em "migração da VPN NetGuard 9.1 para a versão 10", "Active Directory em Windows Server 2012 R2", "ERP financeiro em servidor próprio da sede", "ambiente de homologação do portal das academias, criado em 2024" e "caio.mendes@tatame.com.br".
2. Clicar na aba "Perfil profissional" e nos trechos "Administrador de TI na Rede Tatame", "troca dos 120 notebooks da sede", "vpn.tatame.com.br", "O segundo fator ainda não chegou às contas da TI" e "foto da recepção com a tela da catraca facial".
3. Clicar na aba "Buscador de dispositivos" e nos três resultados: VPN em 203.0.113.30, `hml-gestao` em 203.0.113.45 e `promo-hml` em 198.51.100.23.
4. Conferir o contador no canto superior direito: "13 de 13 pistas".
Fala: "Vamos fazer juntos. Esta tela simula três páginas públicas. Cada trecho amarelo, quando eu clico, mostra na faixa escura aqui embaixo o que ele revela para quem está de fora. Começo pela vaga de emprego. Fala da VPN, que é o túnel protegido por onde o funcionário entra na rede da empresa estando fora dela. E não diz só que tem VPN: entrega o fabricante e a versão, NetGuard 9.1. Depois cita o Active Directory. Ele é o cadastro central do Windows, onde ficam contas, senhas e permissões, e aqui roda numa versão antiga do sistema. Cita também o ERP, o sistema de gestão financeira, e o ambiente de homologação. E termina com o endereço do Caio Mendes. Olha só o padrão: nome, ponto, sobrenome. Esse padrão de *e-mail* costuma ser também o formato do login. Agora a segunda aba, o perfil profissional. Ele confirma o endereço da VPN e, de quebra, admite que as contas da TI ainda entram sem segundo fator, aquele código extra que a gente digita além da senha. Para mim, é a frase mais grave da página. Por fim, o buscador de dispositivos. É um serviço público que vasculha a internet e cataloga tudo o que encontra ligado nela. Ele confirma a versão da VPN e mostra a `hml-gestao` sem WAF na frente. Confere o contador lá em cima: treze de treze pistas. E a gente não encostou na rede da Tatame nenhuma vez."
Atenção: as páginas são fictícias e usam domínios example.com. O terceiro resultado do buscador pertence à agência de *marketing*: entra no relatório e não pode ser acessado.
Conclusão: "Sem enviar um pacote, o Red Team já tem alvo, versão e formato de usuário."
[Tela: gravação do laboratório do slide 6.]

**Slide 7 — Laboratório: da calçada à campainha (6:30–8:25)**
Objetivo: ver quais consultas deixam rastro e quais chegam ao SOC.
Na tela:
1. Ler o passo "Passivo · Transparência de certificados", que abre o laboratório.
2. Clicar em "▶ Avançar" até "Passivo · Buscadores, vagas e WHOIS" e "Passivo · O que o SIEM viu até aqui".
3. Avançar para "Ativo · Consultas ao DNS da empresa" e "Ativo · Varredura da borda".
4. Avançar para "Ativo · Varredura da hml-gestao" e "Escopo · O servidor da agência".
Fala: "Agora a gente vê a mesma história em movimento. À esquerda está o Kali da equipe, a máquina `lab-tatame`, com o endereço 192.0.2.66. À direita está o SIEM. Ele é o sistema que recebe os registros de vários equipamentos e avisa o SOC, a central de monitoramento de segurança da Tatame. Dá para pensar no SIEM como a sala das câmeras do prédio. Primeiro passo: transparência de certificados. Certificado é o documento digital que prova que um *site* é quem diz ser; é o cadeado do navegador. Toda vez que um certificado é emitido, ele vai para uma lista pública, e essa lista acaba entregando os nomes dos *sites* da empresa. Segundo passo: buscadores, vagas e o WHOIS, que é o cadastro público de quem registrou um domínio. Repara nas setas vermelhas: elas vão só para terceiros. Aí vem o terceiro passo, e o SIEM aparece sozinho na tela. Sabe o que ele viu até aqui? Nada. Agora a gente toca a campainha. Nos passos ativos, a seta chega ao DNS da Tatame, depois ao WAF, e uma seta azul leva os registros até o SIEM. Só que observa o sexto passo: é a mesma varredura, agora contra a `hml-gestao`. Ela não passa pelo WAF, e o nó fica em âmbar. O rastro existe, está lá no servidor, mas não chega ao SOC. É uma câmera gravando numa sala onde ninguém assiste. E no último passo, o servidor da agência ganha um contorno vermelho. Tocar nele seria agir sobre um terceiro, sem autorização. Ali a gente para."
Atenção: o botão "⏯ Auto" toca a sequência sozinho; para gravar, prefira "▶ Avançar" e espere cerca de dois segundos por passo.
Conclusão: "O passivo se combate publicando menos; o ativo deixa rastro, desde que alguém colete a fonte."
[Tela: gravação do laboratório do slide 7.]

**Slide 8 — Kali Linux e Nmap: quem responde e o quê (8:25–10:40)**
Fala: "Para tocar a campainha do jeito certo, a gente precisa de duas ferramentas da ementa. A primeira é o Kali Linux. Ele é um sistema operacional, como o Windows, só que gratuito e já com centenas de ferramentas de teste de segurança instaladas; quem mantém é a OffSec. No exercício, ele roda numa máquina virtual, que é um computador simulado dentro de outro. É a nossa `lab-tatame`. A segunda é o Nmap, um programa que descobre quais máquinas estão ligadas numa rede e o que cada uma oferece. Para entender o Nmap, eu preciso de três ideias. Primeira: *host* é qualquer máquina ligada à rede. Segunda: porta. Imagina um prédio comercial com salas numeradas, e cada serviço atendendo numa sala. O *site* seguro, por exemplo, atende na sala 443. Terceira: o TCP, o protocolo que organiza a conversa entre as máquinas. Ele começa com um aperto de mão, o *handshake*, em três passos. Quem quer conversar manda um SYN, que é um 'posso entrar?'. Se a porta está aberta, o servidor responde SYN/ACK, 'pode'. E quem pediu confirma com um ACK. Com isso na cabeça, as opções do slide ficam simples. O `-sn` só pergunta quem está ligado. O `-sS`, a varredura SYN, bate na porta com o 'posso entrar?', anota a resposta e vai embora sem completar o aperto de mão. O `-sT` completa a conexão. O `-sV` vai além e pergunta ao serviço que programa e que versão ele roda. E a resposta vem em três estados de porta. *Open*, aberta: respondeu SYN/ACK. *Closed*, fechada: respondeu RST, um 'aqui não tem ninguém'. E *filtered*, filtrada: não voltou nada, porque um *firewall* descartou o pedido no caminho. *Firewall* é a barreira que decide o que entra e o que sai da rede. Ah, e o quadro azul lembra o mais importante: quem autoriza tudo isso é a carta, com as redes, o horário e a origem 192.0.2.66."
[Take de apoio: tela de terminal com texto verde rolando — Envato, "terminal code green".]

**Slide 9 — Laboratório: do certificado ao serviço (10:40–14:05)**
Objetivo: descobrir que serviços e versões a Tatame expõe, dentro da carta.
Na tela:
1. Clicar em "▶ Próximo comando": consulta à base de certificados, que grava `ct.txt` e conta 180 linhas.
2. "▶ Próximo comando": `dig` de `hml-gestao` e `promo-hml`.
3. "▶ Próximo comando": `nmap -sn` na borda 203.0.113.0/24.
4. "▶ Próximo comando": `nmap -sS -sV --top-ports 100` na VPN e na `hml-gestao`.
5. "▶ Próximo comando": `nmap -sV` com o script `ldap-rootdse` no SRV-AD-01.
Fala: "Agora é mão na massa, um comando de cada vez. O primeiro assusta pelo tamanho, mas são só quatro programas em fila, um passando o resultado para o outro. O `curl` busca uma página pela linha de comando, e o `-s` pede que ele faça isso em silêncio. O endereço é o crt.sh, uma base pública de certificados. Aquele `%25` é um coringa: vale qualquer nome que termine em tatame.com.br. A barra vertical funciona como uma esteira: entrega o resultado ao programa seguinte. O `jq` separa só o campo com os nomes. O `sort -u` ordena e tira os repetidos. O sinal de maior grava tudo no arquivo `ct.txt`, e o `wc -l` conta as linhas. Resultado: 180 nomes. E isso ainda é passivo, porque nada foi para a Tatame. O segundo comando é o `dig`, que faz perguntas ao DNS. O `+short` pede só a resposta. Vamos ler a saída juntos. A `hml-gestao` resolve para 203.0.113.45, um endereço da casa. Já a `promo-hml` aponta para um nome da agência de *marketing*, e a linha vermelha avisa: fora do escopo. Terceiro comando, e aqui a gente toca a campainha pela primeira vez. O `sudo` executa como administrador. O `-sn` só descobre quem está ligado. A barra 24 no fim do endereço indica a faixa inteira, 256 endereços. E o `-oA` salva o resultado em arquivos com o nome `borda_hosts`. Na saída, cada 'Host is up' é uma máquina que respondeu. A última linha resume: 18 *hosts* no ar, 6 do inventário e 12 que a TI não lista. O quarto comando é a varredura de serviços, e você já conhece as peças: `-sS`, a varredura SYN; `-sV`, a versão; `--top-ports 100`, as cem portas mais usadas; e os dois alvos, o final 30 e o final 45. Leia um *host* por vez. Na VPN, 99 portas aparecem como *filtered*, porque tem um *firewall* na frente, e só a 443 responde, com o NetGuard 9.1. Na homologação é outra história: 97 aparecem como *closed*, e três estão abertas. A 22, com SSH, que é o acesso remoto por linha de comando. E a 80 e a 443, com o Apache, um programa servidor de páginas, na versão 2.4.49. Guarda esse número. O último comando simula o acesso presumido, ou seja, a gente faz de conta que a nossa máquina já está dentro da rede da sede. O `-p` escolhe três portas, e o `--script ldap-rootdse` pede a ficha de apresentação do LDAP, o protocolo usado para consultar o Active Directory. Quem responde é o controlador de domínio, o servidor que guarda esse cadastro. Ele informa o domínio `corp.tatame.local` e o nível funcional 6, que corresponde ao Windows Server 2012 R2. Lembra da vaga de emprego? É a mesma versão. A pista da calçada se confirmou lá dentro."
Atenção: as linhas coloridas que começam com comentário são notas didáticas do laboratório, não saída real dos programas. O terminal é simulado; avise que ninguém deve repetir esses comandos contra domínios reais, porque `tatame.com.br` é usado apenas como exemplo didático. Use "▶ Próximo comando" um a um e leia a nota de rodapé de cada passo.
Conclusão: "Varredura e enumeração dizem onde procurar falhas: a `hml-gestao`, com Apache 2.4.49, sobe para o topo da lista."
[Tela: gravação do laboratório do slide 9.]

**Slide 10 — Laboratório: a varredura vista no fio (14:05–16:20)**
Objetivo: ver, pacote a pacote, o rastro da varredura SYN, como um analista veria.
Na tela:
1. Com "Sem filtro" ativo, mostrar a lista e a barra de baixo: "Pacotes: 203 · Exibidos: 203 (100,0%)".
2. Clicar em "SYN enviados": a caixa de filtro mostra `tcp.flags.syn == 1 && tcp.flags.ack == 0` e 100 pacotes.
3. Clicar em "SYN/ACK": 3 pacotes, das portas 80, 443 e 22.
4. Clicar em "RST": 100 pacotes.
5. Clicar em uma linha vermelha que sai de 192.0.2.66 e ler o painel de detalhes.
Fala: "E como essa varredura aparece para quem está do outro lado? Para isso existe o Wireshark, a terceira ferramenta da ementa. Ele grava e mostra tudo o que passa pela rede. A informação não viaja inteira: ela vai em pedaços pequenos, os pacotes, como cartas no correio. Aqui, cada linha é um pacote. Vamos ler as colunas: número, tempo em segundos, quem enviou, quem recebeu, protocolo, tamanho e um resumo na coluna *Info*. O que está na tela é a varredura que a gente acabou de fazer na `hml-gestao`. Repara em duas coisas. Os 203 pacotes acontecem em cerca de um décimo de segundo. E a porta de origem, 41322, nunca muda. Nenhuma pessoa navega assim. Isso é assinatura de varredura. Agora os filtros. O primeiro aparece escrito na caixa, e a gente lê assim: pacotes com a marca SYN ligada e a marca ACK desligada. Os dois 'e comercial' querem dizer 'e'. Traduzindo: só os pedidos de conexão, só os 'posso entrar?'. São 100, um por porta, e fora da ordem numérica. O filtro de SYN/ACK mostra só três respostas de 'pode entrar': as portas 22, 80 e 443. São exatamente as que o Nmap listou como abertas. O de RST mostra 100 pacotes. Faz a conta comigo: 97 são a homologação dizendo 'porta fechada', e 3 são o próprio Kali desistindo logo depois de receber o SYN/ACK. É por isso que essa varredura se chama meia abertura: ela estende a mão e recolhe antes de apertar. Clico numa linha vermelha. No painel de detalhes, as marcas aparecem como um código, 0x004 para o RST. E tem uma consequência importante: como o aperto de mão nunca termina, a aplicação quase não registra nada. Quem vê é a rede."
Atenção: a captura é simulada e mostra só a fase de descoberta de portas. A faixa amarela abaixo dos detalhes explica cada filtro; leia-a ao gravar.
Conclusão: "Para quem captura o tráfego, a varredura é barulhenta. O problema da Tatame é que ninguém captura o tráfego da homologação."
[Tela: gravação do laboratório do slide 10.]

**Slide 11 — Enumerar serviços e usuários (16:20–17:35)**
Fala: "Achamos os serviços. E as pessoas? Enumerar é fazer a lista: tirar dos serviços o que eles contam sobre si mesmos, como versões, nome do domínio, pastas compartilhadas e contas. Para usuários, o caminho começa naquele formato nome.sobrenome dos *e-mails* públicos. Depois entra uma falha de projeto muito comum: a tela de login responder de um jeito para quem existe e de outro para quem não existe. É como um porteiro que diz 'esse morador não está' para um nome e 'aqui não mora ninguém com esse nome' para outro. Sem querer, ele confirmou quem mora no prédio. A OWASP, uma fundação que publica guias de segurança para aplicações *web*, descreve esse teste no guia dela; o código está no slide. Dentro da rede, listar as contas do Active Directory é outra técnica, que volta na Aula 7. E tem limite. As regras de engajamento, a RoE, são o documento que diz o que a equipe pode fazer. Aqui elas mandam: uma tentativa por conta, com senha sabidamente errada. Vamos ver esse porteiro em ação?"

**Slide 12 — Laboratório: um login que entrega quem existe (17:35–18:40)**
Objetivo: verificar se o portal confirma quais contas existem, e como a produção evita isso.
Na tela:
1. O laboratório abre na tentativa "1. hml-gestao · caio.mendes".
2. Clicar em "2. hml-gestao · joao.inexistente".
3. Clicar em "3. produção · caio.mendes".
4. Clicar em "4. produção · joao.inexistente" e ler a tabela.
Fala: "À esquerda está o formulário de login. À direita, as quatro tentativas e a tabela que anota a mensagem e o tempo de cada uma. Começo pela homologação. Tento a conta do Caio Mendes com uma senha errada. A resposta é 'Senha incorreta para caio.mendes.', em 212 milissegundos. Agora uma conta inventada, joao.inexistente: 'Usuário não encontrado.', em 31 milissegundos. Percebeu? Mudou a mensagem e mudou o tempo. No primeiro caso, o servidor achou a conta e foi conferir a senha, e isso demora. No segundo, ele nem chegou na senha. Agora o portal de produção, que é o que vale de verdade. As duas tentativas recebem a mesma frase, 'Usuário ou senha inválidos.', em cerca de 200 milissegundos. Não dá para distinguir uma da outra. Esse porteiro aprendeu a responder igual para todo mundo."
Atenção: o laboratório não testa senhas; cada conta recebe uma única tentativa com senha sabidamente errada, como manda a RoE.
Conclusão: "Resposta genérica e tempo constante impedem a enumeração. É a recomendação que vai para o relatório da `hml-gestao`."
[Tela: gravação do laboratório do slide 12.]

**Slide 13 — Laboratório: o reconhecimento na plataforma Rede Tatame (18:40–20:20)**
Objetivo: ver o que o SOC enxerga do reconhecimento e o que muda com o monitor de certificados.
Na tela:
1. Conferir que a plataforma abriu na aba "Cenários", com a velocidade "1 s = 15 s".
2. No cartão "Reconhecimento externo", clicar em "Iniciar cenário" e esperar os cinco passos terminarem (cerca de 30 segundos).
3. Abrir a aba "Telemetria" e ligar "Monitor de certificados (CT)".
4. Abrir "Regras do CEP" e ligar a "R12 · Certificado novo para subdomínio fora do inventário".
5. Voltar a "Cenários" e clicar em "Repetir com as fontes e regras atuais".
6. Abrir a aba "Superfície" e localizar a linha de `hml-gestao.tatame.com.br`.
Fala: "Agora a gente troca de cadeira e senta do lado da defesa. Esta é a plataforma da disciplina, um simulador da Rede Tatame vista pelo SOC. Dois nomes novos. Telemetria são as fontes de dados que o SOC recebe. E o CEP é o motor de regras: ele lê os eventos que chegam e dispara um alerta quando uma regra bate. Inicio o cenário de reconhecimento externo e espero os cinco passos. Na primeira rodada, os indicadores mostram 1 de 5 detectado. Só a varredura da borda, pela regra R4. Ela conta excesso de respostas de erro por endereço: os códigos 403, acesso negado, e 404, página não encontrada. O resto passa sem alerta, inclusive a varredura da `hml-gestao`. Dá para melhorar? Dá. Eu ligo duas coisas. Na Telemetria, o monitor de certificados, o CT. E, nas regras, a R12, que avisa quando surge um certificado para um nome fora do inventário. Repito o cenário. A segunda rodada mostra 2 detectados: o certificado da homologação vira alerta logo no início. Só que a varredura na `hml-gestao` continua não detectada, porque ninguém coleta os registros dela. Para fechar, a aba Superfície mostra a homologação fora do inventário e sem WAF, com aquele Apache que a gente vai estudar na próxima aula."
Atenção: use "Repetir com as fontes e regras atuais"; o botão "Reiniciar" do topo volta tudo ao padrão e apagaria os ajustes. Cada rodada leva cerca de 30 segundos na velocidade padrão; se quiser encurtar, troque para "1 s = 1 min".
Conclusão: "Monitorar certificados mostra ao SOC o mesmo nome que o Red Team achou, mas só a coleta da homologação revelaria a varredura."
[Tela: gravação do laboratório do slide 13.]

**Slide 14 — Informação pública e varredura também têm regras (20:20–21:10)**
Fala: "Um cuidado antes de seguir: público não quer dizer liberado. Nomes, cargos e *e-mails* são dados pessoais e estão sujeitos à LGPD, a Lei Geral de Proteção de Dados. A varredura só alcança as redes e os horários da carta, e só a partir da origem registrada. O servidor da agência e o da PagaFácil, a empresa de pagamentos, a gente não toca. Por quê? Porque acessar sistema de terceiro sem autorização pode configurar o crime do art. 154-A do Código Penal, a invasão de dispositivo informático. E se aparecerem fichas de alunos menores na `hml-gestao`? A equipe registra a evidência mínima, avisa a CISO e não copia nada. É esse cuidado que separa o Red Team de um invasor."

**Slide 15 — Antes do código: onde achar e como instalar (21:10–21:50)**
Fala: "Para o próximo laboratório, você precisa de três coisas, todas gratuitas. O Visual Studio Code, que é o editor onde a gente escreve e roda o código, com a extensão Python da Microsoft. O Python 3.12, baixado de python.org; no Kali, ele já vem instalado. E o módulo `venv`, que vem junto com o Python. Os quatro módulos que o nosso script importa são da biblioteca padrão, aquele conjunto que já acompanha o Python; dá para conferir em docs.python.org. Ou seja, não tem nada de terceiros para baixar."

**Slide 16 — Laboratório: do achado solto ao relatório de exposição (21:50–24:15)**
Objetivo: transformar os achados em números para a diretoria, respeitando o escopo.
Na tela:
1. O VS Code ocupa o slide inteiro. O roteiro do laboratório abre com a tecla G ou com o botão "☰ Roteiro", na barra de status; deixar esse painel fechado durante a gravação.
2. Clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto".
3. No explorador, abrir `escopo.json`.
4. Voltar a `consolidar_recon.py` e mostrar as três linhas destacadas.
5. Clicar em "Executar".
Fala: "A gente juntou um monte de achado solto. Agora vamos organizar isso em números que a diretoria entenda. Começo pela preparação, que roda quatro comandos. O `python3 --version` confirma que temos o Python 3.12. O segundo cria o ambiente virtual `.venv`, uma cópia isolada do Python só para este projeto. O terceiro ativa esse ambiente, e repara que a linha de comando passa a começar com `(.venv)`. O `pip` é o instalador de pacotes do Python, e o `pip list` mostra só ele mesmo: a gente não instalou nada. Agora abro o `escopo.json`, um arquivo de configuração. Ele diz que a Tatame tem 400 pessoas com *e-mail* e lista três hospedagens fora do escopo: a agência, a página de status e a PagaFácil. Volto ao script e leio de cima para baixo. Os `import` trazem as ferramentas. Depois ele lê o escopo e os quatro arquivos da pasta `dados`: os nomes dos certificados, os *hosts* que respondem, o inventário da TI e os *e-mails* públicos. Agora as três linhas destacadas, que são o coração do programa. A primeira monta a lista `desconhecidos`. Dá para ler como uma frase em português: guarde cada *host* que responde e não está no inventário. Isso tem nome: *shadow IT*, a TI que existe sem a TI saber. A segunda é um `if`, um 'se'. Se a hospedagem estiver na lista de terceiros, a ação é não acessar e avisar o cliente. A terceira usa o `Counter`, um contador, para descobrir o formato de *e-mail* mais comum. Clico em Executar e a gente lê a saída. 180 nomes. 120 respondem. 15 estão fora do inventário, 12,5%. E 260 de 400 *e-mails*, 65%. Na lista, três linhas vermelhas são de terceiros, e a `hml-gestao` aparece em amarelo. Depois, o formato nome.sobrenome em 243 de 260, 93,5%. E no fim, a exposição por área: academias com 132, atendimento com 46 e financeiro com 31."
Atenção: ao abrir o slide, o código de `consolidar_recon.py` é digitado sozinho no editor; o botão "Digitar ao vivo" repete a digitação, se quiser mostrar de novo. Os arquivos de dados mostram só as primeiras linhas, e a saída usa a base completa. Os *e-mails* estão pseudonimizados. A preparação do ambiente leva cerca de 10 segundos; espere "✓ Ambiente pronto" antes de executar.
Conclusão: "O relatório mostra o tamanho do problema e onde agir primeiro: inventário, terceiros e treinamento das academias."
[Tela: gravação do laboratório do slide 16.]

**Slide 17 — Que rastro o reconhecimento e a enumeração deixam (24:15–24:55)**
Fala: "Agora do lado da defesa, respondendo à pergunta da unidade: que rastro tudo isso deixa? O passivo quase não deixa rastro. A proteção é publicar menos e monitorar certificados. A varredura aparece no *firewall*, no WAF e na captura de pacotes. A enumeração de usuários aparece como falhas de login para muitas contas, várias delas inexistentes. A enumeração interna, como excesso de consultas ao Active Directory; na plataforma, é a regra R13, que vem desligada. E fica a lição da `hml-gestao`: quem não coleta o tráfego de um servidor não vê a varredura contra ele."

**Slide 18 — Exemplo numérico: quanto a Tatame expõe sem saber (24:55–25:15)**
Fala: "Vamos juntar os números da aula. 15 dividido por 120 dá 12,5% da superfície ativa desconhecida. 260 dividido por 400 dá 65% das pessoas expostas. 243 dividido por 260 dá 93,5% dos *e-mails* no formato dominante. E a varredura da homologação: 203 pacotes, três portas abertas em cem."

**Slide 19 — De volta ao problema (25:15–25:40)**
Fala: "Então, de volta à pergunta lá do começo: o que a Tatame expõe? Expõe 15 servidores fora do inventário, serviços com versões identificáveis e um portal de homologação que confirma contas. O Red Team descobriu tudo isso dentro do escopo. E como a defesa fecha essa lacuna? Com inventário atualizado, monitor de certificados, mensagem de login genérica e coleta do tráfego da homologação."

**Slides 20 a 22 — Pontos-chave, referências e encerramento (25:40–25:55)**
Fala: "Os pontos-chave e as referências ficam no material para você consultar. Na próxima aula, os serviços que a gente encontrou hoje viram candidatos a vulnerabilidade e porta de entrada. Obrigado pela companhia, e até lá!"
[Slides: pontos-chave e referências ficam disponíveis no material. Envato: "digital footprint data".]

## Aula 6 — Exploração de vulnerabilidades e obtenção de acesso inicial

### Texto base

Concluídos o reconhecimento e a enumeração, o Red Team tem nas mãos uma lista de serviços, versões e, em geral, centenas de achados de um *scanner* de vulnerabilidades. A pergunta agora é outra: **quais desses achados dariam a um adversário real o primeiro ponto de apoio no ambiente, e como provar isso sem causar dano?** É a tática TA0001 (*Initial Access*) da matriz MITRE ATT&CK, estudada na Unidade 1.

#### Da vulnerabilidade à exploração controlada

**Vulnerabilidade** é uma fraqueza conhecida em um *software*, em uma configuração ou em um processo. **Exploração** é o uso dessa fraqueza para obter algo que não deveria ser possível, como ler arquivos protegidos ou executar comandos. Entre uma e outra há uma distância importante: o *scanner* deduz muitas falhas apenas pelo número de versão anunciado pelo serviço, gera falsos positivos e não comprova que a falha pode ser explorada naquele ambiente.

Em um exercício autorizado, a validação segue o princípio de **demonstrar, e não executar**: confirmar a falha com o teste menos invasivo disponível, registrar a evidência mínima (código de resposta, versão, horário) e parar. Ler dados pessoais, instalar programas no alvo ou derrubar um serviço ficam fora das regras de engajamento, salvo previsão expressa e justificada.

#### CVE e CVSS: nome e gravidade

Cada vulnerabilidade conhecida recebe um identificador **CVE** (*Common Vulnerabilities and Exposures*), no formato CVE-ano-número, coordenado pela MITRE; a NVD, mantida pelo NIST, acrescenta severidade e produtos afetados. Um exemplo é a CVE-2021-41773, falha de travessia de diretório (*path traversal*) no servidor Apache HTTP 2.4.49. O **CVSS** (*Common Vulnerability Scoring System*), mantido pelo FIRST, atribui a cada falha uma nota de 0 a 10 a partir do vetor de ataque, da complexidade, dos privilégios e da interação exigidos e do impacto. A versão 4.0 foi publicada em 2023, mas a 3.1 ainda é a mais usada. As faixas são: 0,1 a 3,9, baixa; 4,0 a 6,9, média; 7,0 a 8,9, alta; 9,0 a 10,0, crítica. A nota-base mede **severidade técnica**, e não **risco**.

#### EPSS e KEV: o que o adversário usaria primeiro

O **EPSS** (*Exploit Prediction Scoring System*), também do FIRST, estima a probabilidade de exploração de uma falha nos 30 dias seguintes. O catálogo **KEV** (*Known Exploited Vulnerabilities*), da agência norte-americana CISA, lista falhas com exploração confirmada. Para o Blue Team, essas referências ordenam a correção; para o Red Team, ordenam o teste, porque um adversário emulado tende a usar primeiro o que já funciona contra outras vítimas. Somadas à exposição e à criticidade do ativo, elas dizem por onde começar.

[Imagem 1 — Matriz de prioridade com o eixo horizontal "severidade (CVSS)" e o eixo vertical "probabilidade de exploração (EPSS)", destacando o quadrante superior direito como "testar e corrigir primeiro". Texto alternativo: "Gráfico de dispersão de vulnerabilidades com CVSS no eixo x e EPSS no eixo y, com a região de prioridade destacada". Pode ser recriado pela equipe de produção.]

#### Metasploit Framework em ambiente controlado

O **Metasploit Framework** é um projeto de código aberto mantido pela Rapid7 e incluído no Kali Linux. Ele organiza os testes em **módulos**: *auxiliary* (varredura, enumeração e verificação, sem abrir acesso), *exploit* (exploração de uma falha específica), *payload* (o código que roda no alvo depois da exploração) e *post* (ações após o acesso), entre outros. No console `msfconsole`, o comando `search` localiza módulos por produto ou CVE, `info` descreve o que o módulo faz e quais opções exige, `use` e `set` escolhem e configuram o módulo, e `run` executa um `auxiliary/scanner`. Muitos módulos de exploração oferecem ainda o comando `check`, que pergunta se o alvo parece vulnerável sem explorá-lo. As respostas distinguem evidência direta (*vulnerable*) de evidência indireta (*appears*), que pode vir só da versão.

Em um engajamento, a regra de engajamento define quais tipos de módulo são permitidos. Neste curso, os laboratórios usam apenas `search`, `info`, módulos *auxiliary* e `check`, sempre contra *hosts* fictícios dentro do escopo.

[Imagem 2 — Tela de terminal escuro com uma sessão de console de testes mostrando uma lista de módulos e a mensagem "The target appears to be vulnerable". Texto alternativo: "Terminal com sessão de verificação de vulnerabilidade, sem exploração". Pode ser recriado pela equipe de produção a partir do laboratório da aula.]

#### Os vetores de acesso inicial

| Técnica ATT&CK | Como o adversário entra | O que a RoE costuma permitir |
|---|---|---|
| T1190 — *Exploit Public-Facing Application* | Falha em aplicação exposta à internet | Verificar a falha; não ler dados reais |
| T1133 — *External Remote Services* | VPN, RDP ou portal remoto exposto | Verificação de versão e comportamento |
| T1078 — *Valid Accounts* | Conta legítima obtida por vazamento ou reuso de senha | Só contas de teste criadas para o exercício |
| T1566 — *Phishing* (.001 anexo, .002 *link*) | Mensagem que leva a pessoa a agir | Campanha educativa, sem guardar senhas |

Nem todo acesso inicial depende de CVE. Contas válidas e falhas de lógica, como a autorização por objeto mal implementada em uma API, não aparecem no relatório do *scanner* e só são reveladas por teste.

[Imagem 3 — Diagrama com quatro portas de entrada de uma empresa: servidor exposto, VPN, aplicativo com login e caixa de *e-mail*, todas convergindo para a rede interna. Texto alternativo: "Diagrama dos quatro vetores de acesso inicial convergindo para a rede da empresa". Sugestão de busca no Envato: "network entry points diagram".]

#### *Phishing* como vetor autorizado

Muitos adversários preferem uma pessoa a uma falha técnica. Uma simulação de *phishing* autorizada exige aval formal da liderança, com RH, jurídico e encarregado de dados cientes; finalidade educativa, com orientação imediata para quem clica, e não punição; proteção de dados, sem armazenar senhas e com acesso restrito aos resultados individuais, conforme a LGPD; e limites de pretexto, vetando temas como demissões ou saúde. A métrica mais útil para a defesa é a **taxa de reporte**: um aviso rápido permite ao SOC bloquear a mensagem para todos.

#### Que rastro isso deixa para o Blue Team?

Verificações de falhas *web* deixam linhas incomuns no log do servidor, como caminhos com sequências codificadas e muitas respostas de erro. Tentativas em serviços remotos aparecem nos registros da VPN e da auditoria de identidade; o uso de contas válidas aparece como sequências de falhas seguidas de sucesso; o *phishing* passa pelo *gateway* de *e-mail*, pelo DNS e pelo *proxy*. Um ativo que não envia logs a ninguém, porém, não deixa rastro útil, por mais ruidoso que seja o teste. Por isso o Red Team registra hora e origem de cada verificação, para que o relatório compare o que foi feito com o que o SOC viu.

[Imagem 4 — Painel de monitoramento com alertas de login suspeito e de requisições anômalas a um servidor *web*. Texto alternativo: "Tela de monitoramento de segurança com alertas gerados por tentativas de acesso inicial". Sugestão de busca no Envato: "security operations center dashboard alerts".]

#### Exemplo numérico: CVSS ou EPSS?

Uma equipe que corrige 150 vulnerabilidades por semana recebe um relatório com 1.200 achados. Se priorizar tudo com CVSS ≥ 7,0 (480 achados), levará 480 ÷ 150 = **3,2 semanas** só nessa fila. Considere três casos com valores ilustrativos:

| Vulnerabilidade | CVSS | EPSS | No KEV? | Ativo |
|---|---|---|---|---|
| A | 9,8 | 0,02 (2%) | Não | Servidor interno isolado |
| B | 7,5 | 0,94 (94%) | Sim | Portal de homologação exposto à internet |
| C | 5,3 | 0,40 (40%) | Não | Serviço de acesso remoto exposto |

Pelo CVSS, A viria primeiro. Pelo risco, **B é a prioridade**, de teste e de correção: tem exploração confirmada, alta probabilidade e está exposta. Se a fila crítica incluir apenas KEV ou EPSS ≥ 10% em ativos expostos e restarem 60 achados, ela será tratada em 60 ÷ 150 = **0,4 semana**, cerca de dois dias úteis.

#### Pontos-chave

- CVE identifica a falha; CVSS mede a severidade técnica; EPSS e KEV indicam a probabilidade e a confirmação de exploração.
- Em exercício autorizado, a exploração é demonstrada com o teste menos invasivo, como `check` e módulos *auxiliary* do Metasploit.
- O acesso inicial (TA0001) inclui aplicações expostas, serviços remotos, contas válidas e *phishing*.
- Cada vetor tem limites próprios na RoE e deixa rastros que o Blue Team pode aprender a detectar.

### Referências da aula

CYBERSECURITY AND INFRASTRUCTURE SECURITY AGENCY. *Known exploited vulnerabilities catalog*. Disponível em: <https://www.cisa.gov/known-exploited-vulnerabilities-catalog>. Acesso em: 22 nov. 2026.

FORUM OF INCIDENT RESPONSE AND SECURITY TEAMS. *Common vulnerability scoring system version 4.0*: specification document. 2023. Disponível em: <https://www.first.org/cvss/>. Acesso em: 22 nov. 2026.

FORUM OF INCIDENT RESPONSE AND SECURITY TEAMS. *Exploit prediction scoring system (EPSS)*. Disponível em: <https://www.first.org/epss/>. Acesso em: 22 nov. 2026.

MITRE. *Initial access (TA0001)*. In: MITRE ATT&CK. Disponível em: <https://attack.mitre.org/tactics/TA0001/>. Acesso em: 22 nov. 2026.

RAPID7. *Metasploit documentation*. Disponível em: <https://docs.metasploit.com/>. Acesso em: 22 nov. 2026.

WEIDMAN, Georgia. *Testes de invasão*: uma introdução prática ao hacking. São Paulo: Novatec, 2014.

### Roteiro da Videoaula 6 — "Como provar que a porta está aberta sem atravessá-la?"

Duração-alvo: 20 a 30 minutos. Deck: unidade_2/slides/aula6.html (22 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:40)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa unidade, agora com a aula de exploração de vulnerabilidades e obtenção de acesso inicial. Na aula passada, a gente acompanhou o Red Team, a equipe que simula o ataque com autorização, descobrindo o que a Rede Tatame expõe na internet. Hoje a pergunta muda: entre centenas de falhas, quais serviriam de porta de entrada para um adversário? E mais: como provar cada uma sem atravessá-la? Olhando o sumário, a gente sai do problema e vai até o laboratório final. No caminho, vamos ver como as falhas ganham nome e nota, conhecer a ferramenta Metasploit, passar pelas formas de entrar e fechar com o rastro que tudo isso deixa."
[Câmera: professor em plano médio.]

**Slide 3 — O problema de hoje na Rede Tatame (0:40–2:20)**
Fala: "A gente sempre começa pela pergunta da aula, que está no quadro amarelo: entre 1.200 achados, quais dão acesso inicial, e como provar isso sem causar dano? Mas de onde vêm esses 1.200? A equipe rodou um *scanner*. *Scanner* é um programa que procura falhas conhecidas, e ele devolveu essa lista sobre a borda, que é a parte da Tatame voltada para a internet, e sobre a sede. Agora imagina a situação. O Bruno Sato, do Red Team, tem até 27 de novembro para mostrar à Marina Prado, a CISO, por onde o Grupo Cobalto Austral entraria. CISO é uma sigla em inglês, de Chief Information Security Officer. Em português, é a diretora de segurança da informação, a pessoa que responde pela segurança da empresa inteira. Do outro lado, o Caio Mendes, da TI, que é a área de tecnologia da informação, só consegue corrigir 150 falhas por semana. Não dá para consertar tudo de uma vez, então alguém precisa escolher. Olha o mapa à direita. Em vermelho está a `hml-gestao`, aquele servidor de testes esquecido da aula passada. O `hml` do nome vem de homologação, que é o ambiente onde a equipe testa o sistema antes de colocar no ar. Ele está sem WAF. WAF quer dizer Web Application Firewall, um *firewall* de aplicação *web*. Na prática, é um filtro que fica na frente do *site* e barra os pedidos maliciosos antes de eles chegarem ao servidor. E esse servidor ainda guarda uma cópia do banco de alunos. E o exercício tem uma regra: provar o risco sem derrubar nada e sem tocar em dado pessoal. Então, por onde a gente começa?"
[Take de apoio: porta entreaberta em corredor escuro — Envato, "door ajar dark corridor".]

**Slide 4 — Da vulnerabilidade ao acesso inicial (2:20–3:50)**
Fala: "A gente começa separando duas palavras que parecem iguais e não são. Vulnerabilidade é a fraqueza: pensa numa fechadura com defeito. Exploração é usar essa fraqueza para conseguir o que não deveria ser possível, ou seja, abrir a porta. E o *scanner*, onde fica nessa história? No meio do caminho. Ele olha o número da versão do programa e deduz a falha, como quem vê a marca da fechadura e conclui que ela tem defeito. Às vezes ele erra, e a gente chama isso de falso positivo. E, mesmo quando acerta, ele não prova nada. Agora o termo da aula: acesso inicial. Lembra do MITRE ATT&CK, o catálogo público de como os atacantes agem? MITRE é o nome da organização americana, sem fins lucrativos, que mantém esse catálogo. E ATT&CK, além de querer dizer ataque, é uma sigla em inglês para táticas, técnicas e conhecimento comum do adversário. Ou seja, é um grande mapa do comportamento de quem ataca. Nele, cada objetivo do atacante é uma tática, com um código que começa com TA, de tática. O acesso inicial é a TA0001: o primeiro ponto de apoio dentro do ambiente, o pé na porta. Só que, num exercício autorizado, a regra é demonstrar, e não executar. Na prática, isso quer dizer: o teste menos invasivo, a evidência mínima, e parar. Mas, com 1.200 falhas na mesa, como todo mundo sabe de qual delas a gente está falando?"

**Slide 5 — CVE dá o nome; CVSS mede a gravidade técnica (3:50–5:30)**
Fala: "Com o CVE. CVE é a sigla de Common Vulnerabilities and Exposures, que em português fica vulnerabilidades e exposições comuns. Ele é um identificador público, uma espécie de RG da falha, para o mundo inteiro falar da mesma coisa sem confusão. O formato é sempre o mesmo: CVE, o ano e um número. Quem coordena é a MITRE, a mesma organização do catálogo que a gente acabou de ver. Depois vem a NVD, de National Vulnerability Database, a base nacional de vulnerabilidades do governo norte-americano, que acrescenta detalhes, como os produtos afetados. Então o CVE dá o nome. E a nota? A nota é o CVSS, de Common Vulnerability Scoring System, ou sistema comum de pontuação de vulnerabilidades. É uma régua que mede a gravidade de 0 a 10, mantida por uma organização chamada FIRST. FIRST também é sigla: é o fórum internacional que reúne as equipes de resposta a incidentes de segurança. O que entra nessa conta? Se o ataque pode vir pela internet, se é difícil de fazer, se exige uma conta e qual é o tamanho do estrago. Lê comigo a tabela à direita: de 7,0 a 8,9, a falha é alta; de 9,0 em diante, crítica. Agora guarda o quadro azul, porque muita gente tropeça aqui: essa nota mede gravidade técnica, e não risco. Ela não conta se alguém está usando a falha por aí, nem se o servidor é importante para a empresa. É como um defeito de fábrica num carro: a nota diz o quanto o defeito é sério, mas não diz se o carro está na estrada ou parado na garagem. E quem diz se a falha está sendo usada?"

**Slide 6 — EPSS e KEV: a falha está sendo explorada? (5:30–6:45)**
Fala: "Aí entram duas referências que completam o quadro. A primeira é o EPSS, também do FIRST. EPSS quer dizer Exploit Prediction Scoring System, um sistema de pontuação que prevê a exploração. *Exploit* é o nome que se dá ao programa ou à técnica que se aproveita de uma falha. Então o EPSS é uma previsão, parecida com a previsão do tempo: a probabilidade, de 0 a 100%, de a falha ser explorada nos próximos 30 dias. A segunda é o KEV, de Known Exploited Vulnerabilities, ou vulnerabilidades exploradas conhecidas. É um catálogo da CISA, a agência de cibersegurança e de segurança de infraestrutura dos Estados Unidos. Ele lista as falhas que já estão sendo exploradas no mundo real. Aqui não é mais previsão: já está chovendo. A frase de baixo resume as três: o CVSS diz quão grave, o EPSS diz quão provável, o KEV diz que já acontece. E para que serve isso? Para o Blue Team, a equipe de defesa, isso ordena a correção. Para o Red Team, ordena o teste. Faz sentido, não faz? O adversário que a gente está imitando usaria primeiro o que já funciona contra outras vítimas. Vamos ver isso numa falha de verdade?"

**Slide 7 — Laboratório: a falha da `hml-gestao` em três fontes (6:45–9:20)**
Objetivo: ler uma falha real, a da `hml-gestao`, pelas três referências e decidir se ela merece teste.
Na tela:
1. Na aba "Registro e CVSS", clicar em cada parte do vetor: AV:N, AC:L, PR:N, UI:N, S:U, C:H, I:N e A:N.
2. Clicar na aba "EPSS".
3. Clicar na aba "KEV".
4. Clicar na aba "Na Rede Tatame".
Fala: "Vamos ler juntos uma falha real. Lembra da varredura da aula passada? Ela encontrou na `hml-gestao` o Apache, que é um programa servidor de páginas, na versão 2.4.49. Essa versão tem a CVE-2021-41773, uma travessia de diretório. O que é isso? O servidor deveria entregar só os arquivos da pasta do *site*. É como um balconista que só pode pegar o que está na prateleira da loja. Com essa falha, dá para pedir arquivos de fora dessa pasta, como se o balconista fosse buscar coisas lá no estoque dos fundos. Agora olha o vetor, essa fileira de siglas que explica de onde vem a nota. Cada par tem duas partes: antes dos dois-pontos vem a pergunta, e depois vem a resposta. Eu vou clicar uma a uma, e a faixa escura traduz. AV:N: o AV é *attack vector*, o vetor de ataque, ou seja, por onde o ataque chega. E o N é de *network*, rede. Então o ataque vem pela rede, pela internet. AC:L: o AC é *attack complexity*, a complexidade do ataque, e o L é de *low*, baixa. Não depende de sorte. PR:N: o PR é *privileges required*, os privilégios exigidos, e o N aqui é de *none*, nenhum. Não precisa de conta. UI:N: o UI é *user interaction*, a interação do usuário, e de novo nenhuma. Ninguém precisa clicar em nada. Juntando essas quatro, qualquer pessoa na internet consegue tentar. O S:U é o escopo, *scope* em inglês, e o U é de *unchanged*, inalterado. Quer dizer que o estrago fica no próprio servidor. E as três últimas são o impacto. O C é de confidencialidade, e está alto, porque dá para ler arquivos. O I é de integridade e o A é de disponibilidade, *availability* em inglês, e os dois estão em nenhum. Por isso a nota fica em 7,5: alta, e não crítica. Passo para a aba EPSS, aquela previsão de exploração. A probabilidade é muito alta: a planilha do exercício registrou 0,94, ou 94%, no dia da coleta. Na aba KEV, o catálogo das falhas já exploradas, a resposta é sim, e desde a primeira versão do catálogo, em novembro de 2021. E a última aba mostra o que a RoE permite. RoE vem de Rules of Engagement, as regras de engajamento do exercício. É o documento que diz o que a equipe pode fazer. Aqui, ela permite verificar a travessia, sem copiar ou baixar arquivos e sem executar comando."
Atenção: o valor do EPSS muda todos os dias; o 0,94 é o da planilha fictícia do exercício. A página é de estudo e usa domínio `example.com`.
Conclusão: "Olha só: uma falha 'só' alta, mas explorada e exposta, vai para o topo da lista de teste."
[Tela: gravação do laboratório do slide 7.]

**Slide 8 — Laboratório: o cubo de risco (9:20–10:30)**
Objetivo: ver gravidade, probabilidade e importância do ativo ao mesmo tempo.
Na tela:
1. Arrastar a cena para girar o cubo de lado.
2. Localizar a esfera 003 (VPN) e a 002 (`hml-gestao`), no alto e dentro da caixa vermelha.
3. Localizar a esfera 001 (SRV-LEGADO-07), embaixo, fora da caixa.
Fala: "Este cubo junta as três medidas num desenho só. Cada esfera é um achado. O eixo da frente é o CVSS, a gravidade. O vertical é o EPSS, a probabilidade. E a profundidade é a criticidade do ativo, ou seja, quanto aquele equipamento importa para o negócio. Repara na caixa vermelha, com o rótulo 'testar primeiro'. Ela é a região onde tudo se junta: gravidade alta, probabilidade alta e ativo importante. Já os anéis amarelos marcam o que está no KEV. Agora eu giro o cubo, para a gente ver de lado. A esfera 003 é a VPN. VPN quer dizer Virtual Private Network, rede privada virtual. É o túnel protegido por onde os funcionários acessam a rede da sede estando fora dela. A 002 é a `hml-gestao`. As duas estão lá no alto e dentro da caixa. Agora procura a 001. Achou? Ela está embaixo. Tem CVSS 9,8, quase o máximo, mas o EPSS é de 2% e ela fica num servidor isolado. Resultado: está longe da caixa. É aquele carro com defeito sério, só que parado na garagem."
Atenção: as esferas pequenas são achados ilustrativos de fundo; os números que valem são os rótulos. A cena precisa de internet para carregar o three.js.
Conclusão: "Ou seja: CVSS alto não quer dizer porta de entrada provável."
[Tela: gravação do laboratório do slide 8.]

**Slide 9 — Metasploit Framework: uma biblioteca de módulos (10:30–11:35)**
Fala: "Agora a ferramenta de hoje: o Metasploit. É um programa de código aberto, mantido pela empresa Rapid7, que reúne milhares de testes prontos. Ele já vem no Kali Linux, aquele sistema operacional cheio de ferramentas de segurança que o Red Team usa. Pensa numa biblioteca: cada teste é um livro na estante, e aqui o livro se chama módulo. A tabela mostra os quatro tipos. Os *auxiliary*, auxiliares, varrem e verificam sem abrir acesso. Os *exploit* exploram a falha de fato; muitos deles têm um comando chamado `check`, que só pergunta se o alvo parece vulnerável. O *payload*, que quer dizer carga, é o programa que rodaria no alvo depois da exploração. E os *post* agem depois da entrada, assunto da próxima aula. E na Tatame, o que pode? A RoE libera só os auxiliares e o `check`. Embaixo estão os comandos que a gente vai usar: `search` para achar o módulo, `info` para ler o que ele faz, `use` para escolher, `set` para configurar, e `run` ou `check` para rodar. Vamos para o terminal?"

**Slide 10 — Laboratório: Metasploit com `check`, dentro do escopo (11:35–14:40)**
Objetivo: confirmar as duas portas de entrada mais prováveis, a `hml-gestao` e a VPN, sem explorar nenhuma.
Na tela (um clique em "▶ Próximo comando" para cada comando):
1. `cat roe/escopo-externo.txt`.
2. `msfconsole -q`.
3. `search cve:2021-41773`.
4. `info auxiliary/scanner/http/apache_normalize_path`.
5. `use auxiliary/scanner/http/apache_normalize_path`, `set RHOSTS 203.0.113.45`, `set ACTION CHECK_TRAVERSAL` e `set CVE CVE-2021-41773`.
6. `run`.
7. `search netguard`, `use auxiliary/scanner/http/netguard_sslvpn_check` e `set RHOSTS 203.0.113.30`.
8. `check`.
9. `vulns`.
Fala: "A gente está na máquina `lab-tatame` do Red Team, no Kali, em 18 de novembro. Vamos comando por comando, sem pressa. O primeiro é o `cat`, que só mostra o conteúdo de um arquivo. E o arquivo é o escopo do dia. Em verde aparecem os dois alvos e o teste permitido em cada um, inclusive a verificação de travessia, sem guardar conteúdo. Em vermelho, o que está proibido, como *payload* e cópia de arquivos, e o que está fora do escopo. Ler isso antes de abrir a ferramenta é hábito de profissional. Segundo comando: `msfconsole`, que abre o console do Metasploit. O `msf` do começo é a abreviação de Metasploit Framework, e console é a tela de comandos. O `-q`, de *quiet*, que é silencioso, dispensa a tela de abertura. Repara no começo da linha, que a gente chama de *prompt*: ele virou `msf6`, porque esta é a versão 6. A partir de agora, quem recebe os comandos é o Metasploit. Terceiro: `search`, que é buscar, e depois a CVE. Voltam dois módulos. O de cima, em cinza, começa com `exploit`, e esse a gente não vai usar. O de baixo, destacado, começa com `auxiliary/scanner`: é o nosso. Quarto: `info` e o nome do módulo. É como ler a bula antes de tomar o remédio. Ele tem três ações, e a seta marca a padrão, `CHECK_TRAVERSAL`, que é verificar a travessia. É a única que a RoE libera; as outras duas tentariam executar código ou ler arquivo. A linha de opções mostra ainda que o módulo cobre duas CVEs e que a padrão é a da versão 2.4.50. Agora eu configuro. O `use` escolhe o módulo, e o *prompt* muda de novo, mostrando o nome dele. Depois vêm os `set`. Cada um grava uma opção e responde com o valor. `RHOSTS` é o alvo, o endereço da `hml-gestao`. O nome vem de *remote hosts*, as máquinas remotas. `ACTION`, que é ação, deixa explícito que é só verificação. E em `CVE` eu troco para a 41773. Por quê? Porque o nosso servidor é o 2.4.49. Aí, sim, `run`. O que o módulo faz? Ele pede um arquivo-padrão do sistema pelo caminho de travessia e só confere se a resposta tem a assinatura esperada. Não exibe nem guarda o conteúdo. A linha com o sinal de mais é a resposta: o alvo é vulnerável à CVE-2021-41773. Primeira porta confirmada. Vamos à VPN. O `search netguard` acha um módulo, e aqui vai um aviso: ele é fictício, criado para o laboratório. O ritual é o mesmo: `use`, `set RHOSTS` com o endereço da VPN, e agora `check`. Ele detecta a versão 9.1 e responde *appears to be vulnerable*, parece vulnerável. Por que 'parece'? Porque a evidência é indireta: vem da versão e do comportamento. Por fim, o `vulns`, de *vulnerabilities*, lista o que ficou registrado no banco de dados do Metasploit, com data e hora. E a linha verde confirma o mais importante: nenhum *payload*, nenhuma sessão aberta."
Atenção: a sessão é simulada e as linhas coloridas são realces didáticos. O NetGuard e a CVE-2026-0000 são fictícios. Avise que esses comandos só podem ser usados em laboratório autorizado. O botão "⏭ Executar tudo" roda a sequência de uma vez; para gravar, vá um a um e leia a nota de rodapé de cada passo.
Conclusão: "Fechamos com duas portas de entrada confirmadas, duas evidências com hora para o relatório e nenhum dano."
[Tela: gravação do laboratório do slide 10.]

**Slide 11 — As portas de entrada e a regra para cada uma (14:40–16:10)**
Fala: "Mas falha em *software* não é a única porta. A tabela traz quatro técnicas de acesso inicial. No ATT&CK, aquele catálogo da MITRE, a técnica é o jeito de alcançar o objetivo, e o código dela começa com T, de técnica. Vamos linha por linha. A T1190 é a aplicação exposta na internet com falha, como a `hml-gestao`. Entra aqui também o BOLA da API do app. Calma, que são duas siglas de uma vez. API é Application Programming Interface, interface de programação de aplicações: é a porta por onde o aplicativo do celular conversa com o servidor. E BOLA é Broken Object Level Authorization, uma autorização quebrada no nível do objeto. Traduzindo: é um defeito em que o sistema entrega a ficha de outro aluno só porque alguém trocou o número no pedido. Ele confere quem você é, mas esquece de conferir se aquela ficha é sua. A T1133 é o serviço de acesso remoto, como a VPN. A T1078 são as contas válidas: o atacante tem a senha certa, e isso basta. Ele não arromba nada, entra com a chave. E a T1566 é o *phishing*, a mensagem falsa que leva a pessoa a agir. O nome vem de *fishing*, pescaria em inglês: o atacante joga a isca e espera alguém morder. Agora olha a última coluna, que traz a regra do exercício para cada uma: verificar sem ler dados, só `check`, só contas de teste e campanha educativa sem guardar senha. Essa última merece um slide só para ela."

**Slide 12 — *Phishing* como vetor autorizado (16:10–17:00)**
Fala: "O Cobalto Austral gosta de entrar por pessoas, e por isso o *phishing* entra no exercício. Só que com quatro cuidados. O primeiro é a autorização formal, com o RH, que é a área de recursos humanos, o jurídico e o DPO todos cientes. DPO é a sigla de Data Protection Officer. Na nossa lei, a LGPD, a Lei Geral de Proteção de Dados, ele se chama encarregado: é a pessoa que cuida da proteção dos dados pessoais na empresa. O segundo é a finalidade educativa: quem clica recebe orientação, e não punição. O terceiro: nenhuma senha real é guardada. E o quarto são pretextos que não machuquem ninguém, então nada de demissão, saúde ou salário. E sabe qual é a métrica que mais ajuda a defesa? É a taxa de reporte: quantas pessoas avisaram."

**Slide 13 — Laboratório: quatro portas de entrada, uma semana de exercício (17:00–18:30)**
Objetivo: ver as quatro portas testadas e o que cada teste provou, inclusive o que o SOC não viu.
Na tela:
1. Ler o passo "O ponto de partida".
2. Clicar em "▶ Avançar" para "T1133 · Serviço remoto exposto" e para "T1190 · Aplicação exposta".
3. Avançar para "Rastro · Ninguém viu a hml-gestao".
4. Avançar para "T1078 · Contas válidas" e para "T1566.002 · Phishing simulado".
5. Avançar para "O que vai para o relatório".
Fala: "Agora a semana inteira num desenho só. À esquerda está o Red Team, saindo do endereço 192.0.2.66, aquele registrado na carta de autorização. À direita está o SOC, de Security Operations Center, o centro de operações de segurança. É a central de monitoramento, onde trabalha a Luiza Ferraz. Vou avançando. As duas primeiras setas roxas levam a VPN e a `hml-gestao` ao relatório: são os testes que a gente acabou de fazer. No passo de rastro, repara na linha tracejada âmbar. Ela vai da homologação para 'Sem alerta'. Por quê? Porque a homologação não passa pelo WAF, aquele filtro que protege os *sites*, e ninguém coleta os *logs* dela. *Logs* são os registros do que acontece no servidor, como um diário de bordo. Seguindo: no app, as contas de teste mostram que basta a senha, já que não há MFA. MFA é Multi-Factor Authentication, a autenticação multifator: além da senha, a pessoa precisa de um segundo fator, como um código no celular. Aqui a seta azul indica que a regra R2 da plataforma avisou o SOC. Depois vem o *phishing* da Aula 1: a Carla Dias clicou, mas o MFA da VPN bloqueou a senha, e a regra R1 alertou. E o último passo resume tudo: quatro portas, duas falhas confirmadas, uma entrada por conta válida e um *phishing* contido."
Atenção: o botão "⏯ Auto" toca a sequência sozinho; para gravar, prefira "▶ Avançar" e espere cerca de dois segundos por passo.
Conclusão: "Cada porta tem uma prova diferente, e cada prova tem hora e origem para a gente comparar com o SOC."
[Tela: gravação do laboratório do slide 13.]

**Slide 14 — Antes do código: onde achar e como instalar (18:30–19:20)**
Fala: "Antes do código, vamos conferir o que precisa estar instalado. São três coisas. O VS Code, que é o Visual Studio Code, o editor onde a gente escreve e roda o programa, com a extensão Python da Microsoft. O Python 3.12, que você baixa de python.org. E o módulo `venv`, de *virtual environment*, ambiente virtual, que já vem com ele. O *script*, que é o nosso programa de hoje, só usa o `csv`, que faz parte da biblioteca padrão, o conjunto que acompanha o Python. CSV quer dizer *comma-separated values*, valores separados por vírgula, e a gente já vai ver um arquivo desses. Então não tem pacote de terceiros para baixar. E se um dia tiver? Aí você confere o nome no PyPI, o Python Package Index, que é o repositório oficial de pacotes, letra por letra."

**Slide 15 — Laboratório: priorizar por risco e decidir como validar (19:20–21:40)**
Objetivo: ordenar sete achados por risco e decidir, para cada um, se o Red Team valida, só reporta ou deixa para a correção.
Na tela:
1. O VS Code ocupa o slide inteiro. O roteiro do laboratório abre com a tecla G ou com o botão "☰ Roteiro", na barra de status; deixar o painel fechado durante a gravação.
2. Clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto".
3. No explorador, abrir `achados.csv` e voltar a `priorizar.py`.
4. Clicar em "Priorizar".
5. Clicar em "Calcular filas".
Fala: "Vamos passo a passo. Primeiro a preparação, que roda quatro comandos. O primeiro confere a versão do Python. O segundo cria o ambiente virtual `.venv`, uma cópia isolada do Python só para este projeto. O terceiro ativa esse ambiente, e aparece `(.venv)` no começo da linha. O quarto, `pip list`, lista os pacotes instalados, e só aparece o próprio `pip`, que é o instalador. Agora abro o `achados.csv`. CSV é uma tabela em texto, com as colunas separadas por vírgula. Cada linha é um achado, com CVSS, EPSS, KEV, exposição, criticidade e o efeito da falha. As linhas destacadas são velhas conhecidas: a `hml-gestao`, a VPN e o portal `gestao`. Volto ao script, que tem três funções. Função é um pedaço de código com nome, que recebe um dado e devolve uma resposta, como uma receita. A primeira, `probabilidade`, devolve 1 se a falha está no KEV; se não está, devolve o EPSS. A segunda, `risco`, faz uma multiplicação. É o CVSS, vezes a probabilidade, vezes o peso da exposição, que é 1 para internet, 0,6 para rede interna e 0,3 para isolado. E ainda vezes 1,5 se o ativo é crítico. A terceira, `validacao`, está destacada e decide com dois 'se'. Se o efeito está em `PROIBIDO_NA_ROE`, que é a negação de serviço, ou seja, derrubar o sistema, o achado só é reportado. Se o risco é 5 ou mais, vai para o `check`. Senão, fila de correção. Clico em Priorizar. A primeira linha da saída é a ordem pelo CVSS, e olha a 001 aparecendo em segundo lugar. Agora a tabela por risco. Faz a conta da VPN comigo: 10 vezes 1 vezes 1 vezes 1,5 dá 15. A `hml-gestao`: 7,5 vezes 1,5, que dá 11,25. As duas vão para o `check`. O `gestao` tem o mesmo risco, mas a falha dele é de negação de serviço, então fica só no relatório. E a 001? Cai para o sexto lugar, com 0,06. Agora clico em Calcular filas. O `fila.py` divide os achados pela capacidade de 150 por semana, aquela do Caio. Os 480 achados da fila de CVSS dão 3,2 semanas. Os 60 da fila crítica dão 0,4 semana, cerca de dois dias úteis."
Atenção: a saída mostrada é a que o código produz de verdade; os decimais aparecem com ponto, como no Python. A preparação é simulada e leva cerca de 10 segundos.
Conclusão: "Repara: o código cruza risco e RoE antes de qualquer teste."
[Tela: gravação do laboratório do slide 15.]

**Slide 16 — Exemplo numérico: CVSS ou EPSS? (21:40–22:05)**
Fala: "O texto base traz essa mesma conta com três casos, e vale rever. O caso A tem 9,8, num servidor isolado e com EPSS de 2%. O B tem 7,5, está no KEV e exposto. O C tem 5,3 e EPSS de 40%. Quem viria primeiro? Pelo CVSS, o A. Pelo risco, o B. E lembra das filas: a crítica, de 60 achados, cabe em 0,4 semana, contra 3,2 semanas da fila por CVSS."

**Slide 17 — Laboratório: superfície e acesso inicial pelo app (22:05–23:55)**
Objetivo: ver a fila de risco na plataforma e uma entrada por contas válidas que nenhum *scanner* acha.
Na tela:
1. Conferir que a plataforma abriu na aba "Superfície", com "ordenar por risco" marcado, e ler as duas primeiras linhas.
2. Abrir a aba "Cenários" e, no cartão "Abuso da API do app", clicar em "Iniciar cenário". Esperar os quatro passos, cerca de 30 segundos na velocidade "1 s = 15 s".
3. Abrir a aba "Regras do CEP" e ligar a R3, "Token lendo fichas de muitos alunos diferentes (BOLA)".
4. Voltar a "Cenários" e clicar em "Repetir com as fontes e regras atuais".
Fala: "Esta é a plataforma da disciplina, o simulador da Rede Tatame vista pela defesa. Começo na aba Superfície. A coluna de risco põe a VPN em primeiro, com 43,8, e a `hml-gestao` em segundo, com 32,4. Estranhou os números? A escala é outra porque a fórmula didática, que aparece embaixo da tabela, é outra. Mas a ordem é a mesma do nosso script. Agora vamos ao app dos alunos. Eu inicio o cenário de abuso da API. Lembra? API é a porta por onde o aplicativo conversa com o servidor. No primeiro passo, o atacante testa 2.000 senhas vazadas, e a regra R2 detecta. Só que 14 logins dão certo. E, com eles, o atacante lê as fichas de outros alunos, trocando o número na URL. URL é a sigla de Uniform Resource Locator, localizador uniforme de recursos. No dia a dia, é o endereço que aparece na barra do navegador, e aqui é o endereço do pedido. É o BOLA que a gente viu na tabela, aquela autorização quebrada. Esses passos aparecem em amarelo: 'visto nos logs, sem alerta'. Olha os indicadores: um detectado e três vistos sem alerta. Dá para melhorar? Dá. Abro as regras do CEP. Aqui CEP não é o do correio: é Complex Event Processing, processamento de eventos complexos, o motor que lê os eventos e dispara alertas. E ligo a R3. Ela observa o *token*, que é o crachá digital que o app recebe depois do login, e avisa quando um mesmo crachá lê fichas de muitos alunos. Repito o cenário. Agora os dois passos de leitura viram detectados: três de quatro. Só o login com conta válida continua sem regra."
Atenção: não use o botão "Reiniciar" do topo entre as rodadas, porque ele volta as regras ao padrão. Os alertas novos aparecem na aba "SOC". Se aparecer o alerta da R11 sobre a conta `svc-backup`, ele é benigno e não faz parte do cenário.
Conclusão: "Conta válida e falha de lógica entram sem CVE. Só o teste revela as duas, e só uma regra própria detecta."
[Tela: gravação do laboratório do slide 17.]

**Slide 18 — Que rastro o acesso inicial deixa? (23:55–24:35)**
Fala: "E do lado da defesa, que rastro fica? Cada porta tem a sua fonte. A aplicação exposta aparece no log do servidor *web*. O serviço remoto aparece no log da VPN e na auditoria de identidade, que é o registro de quem fez login e como. As contas válidas aparecem como muitas falhas seguidas de um sucesso. E o *phishing* aparece no *gateway* de *e-mail*, o filtro por onde as mensagens passam, e também no aviso da própria pessoa. A exceção, de novo, é a `hml-gestao`, sem coleta. E tem um detalhe bom: cada `check` do Red Team tem hora e origem, para comparar com o que o SOC viu."

**Slide 19 — De volta ao problema (24:35–25:10)**
Fala: "Vamos voltar à pergunta do começo. Entre 1.200 achados, quais dão acesso inicial, e como provar sem causar dano? Gravidade, probabilidade, exploração confirmada e criticidade puseram a VPN e a `hml-gestao` no topo. O Metasploit confirmou as duas com *scanner* e `check`, sem *payload*. O código separou o que se valida do que só se reporta. E a plataforma mostrou as entradas sem CVE. Então a resposta é esta: as portas reais são a VPN, a `hml-gestao`, as contas sem MFA e o *phishing*. E o Red Team prova cada uma com o teste menos invasivo que a RoE permite."

**Slides 20 a 22 — Pontos-chave, referências e encerramento (25:10–25:20)**
Fala: "Na próxima aula, a gente vê o que o adversário faz depois de entrar: escalada de privilégios, movimentação lateral e persistência. Até lá!"
[Slides: pontos-chave e referências ficam disponíveis no material. Envato: "open door light network".]

## Aula 7 — Escalada de privilégios, movimentação lateral e persistência

### Texto base

O acesso inicial raramente é o objetivo final. Um *e-mail* clicado dá ao adversário uma única máquina, quase sempre com um usuário sem privilégios. O que transforma esse ponto de apoio em incidente grave é a **pós-exploração**, um ciclo que se repete a cada máquina nova: descobrir o ambiente (TA0007, *Discovery*), obter permissões mais altas (TA0004, *Privilege Escalation*), saltar para outra máquina (TA0008, *Lateral Movement*) e garantir a volta (TA0003, *Persistence*). Muitos exercícios começam direto nessa fase, em um cenário de **acesso presumido** (*assumed breach*): a organização entrega ao Red Team uma conta comum, como se o *phishing* tivesse funcionado, e mede o que acontece depois. Nesta aula, cada técnica é tratada em nível conceitual e sempre acompanhada do rastro que deixa para o Blue Team.

#### Descoberta: o mapa antes do salto

Dentro da rede, o adversário precisa saber onde estão os servidores, quais serviços respondem e quem pertence a quais grupos. A descoberta de serviços (T1046, *Network Service Discovery*) usa varreduras internas, e a descoberta de contas e grupos do domínio (T1087.002 e T1069.002) usa consultas LDAP ao Active Directory (AD). No Kali Linux, o Nmap e os módulos *auxiliary* do Metasploit, como o `smb_version`, cumprem esse papel. O rastro são muitas conexões a partir de uma única estação e consultas volumosas ao diretório feitas por uma conta comum.

#### Escalada de privilégios

| Caminho | Técnica | Rastro típico |
|---|---|---|
| Falha sem correção no sistema ou em um serviço | T1068 | Processo com privilégio de sistema criado por usuário comum (evento 4688, Sysmon 1) |
| Desvio do controle de conta de usuário (UAC) | T1548.002 | Processo elevado sem tela de confirmação |
| Grupo amplo com administração local ou senha de administrador reaproveitada | T1078.002 e T1078.003 | *Logon* (4624) seguido de privilégios especiais (4672) fora do padrão da conta |
| Senha esquecida em *script* | T1552.001 | Leitura do arquivo por quem não o usa (4663, se auditado) |

Repare que dois dos quatro caminhos não exploram nenhuma falha de *software*: bastam uma configuração fraca e uma credencial válida. Por isso, separar contas administrativas das de uso diário e restringir a administração local está entre as recomendações mais frequentes dos relatórios. Em seguida vem o acesso a credenciais (TA0006): um administrador com sessão aberta em uma máquina deixa material de autenticação na memória do processo LSASS, e o acesso a essa memória (T1003.001) é um dos comportamentos mais vigiados pelo EDR (Sysmon 10).

[Imagem 1 — Escada com degraus rotulados "usuário comum", "administrador local", "suporte" e "administrador do domínio". Texto alternativo: "Escada representando a escalada de privilégios do usuário comum ao administrador do domínio". Sugestão de busca no Envato: "stairs levels access hierarchy".]

#### Movimentação lateral

Com uma conta mais forte, o adversário salta. Pelo RDP (T1021.001), o *logon* aparece como evento 4624 do tipo 10, remoto interativo; pelos compartilhamentos administrativos via SMB (T1021.002), como 4624 do tipo 3, de rede, acompanhado dos eventos 5140 e 5145; no reuso de *hash* (T1550.002), surge autenticação NTLM onde o normal seria Kerberos. O sinal raramente é o evento em si, que administradores geram todos os dias, e sim a combinação incomum: uma conta do suporte abrindo RDP a partir do notebook da recepção.

[Imagem 2 — Diagrama de uma rede corporativa com uma estação comprometida e setas indicando saltos sucessivos até um controlador de domínio. Texto alternativo: "Diagrama de movimentação lateral de uma estação de trabalho até o controlador de domínio". Sugestão de busca no Envato: "network diagram lateral movement".]

#### Persistência

| Técnica | Mecanismo | Rastro típico |
|---|---|---|
| T1053.005 | Tarefa agendada | Evento 4698, se a auditoria *Other Object Access Events* estiver ligada |
| T1543.003 | Serviço do Windows | Evento 7045 (log *System*) e 4697 |
| T1136.001 e T1136.002 | Conta local ou de domínio criada | Evento 4720 e inclusão em grupo |
| T1547.001 | Chave de registro *Run* | Sysmon 13 |

#### Caminhos de ataque em grafos

No AD, as permissões formam uma rede: o usuário A administra a máquina B, onde o administrador C faz *logon*, e C pertence a um grupo que controla o domínio. O **BloodHound** representa essas relações como um **grafo** e calcula **caminhos de ataque** até o grupo *Domain Admins*. A defesa usa a mesma visão: eliminar uma relação mal configurada pode cortar dezenas de caminhos. Vale a frase atribuída a John Lambert, da Microsoft: os defensores pensam em listas, os atacantes pensam em grafos.

[Imagem 3 — Grafo com nós de usuários, computadores e grupos, destacando em vermelho o caminho mais curto até o grupo de administradores do domínio. Texto alternativo: "Grafo de caminhos de ataque no Active Directory com o caminho crítico destacado". Pode ser recriado pela equipe de produção.]

#### Limites no engajamento

As regras de engajamento dizem até onde a equipe vai. O impacto é **demonstrado, e não executado**: em vez de copiar fichas de alunos, registra-se a evidência mínima de acesso. Credenciais obtidas são protegidas e trocadas ao final. Persistência só é aceita com **marca** (nome que cita o chamado do exercício), programa inofensivo, registro de hora, máquina e *hash*, e remoção conferida até o último dia da janela. Módulos *post* do Metasploit, criação de contas no domínio e redes fora do escopo ficam vetados quando a autorização não os prevê.

[Imagem 4 — Etiqueta amarela presa a um cabo de servidor com a inscrição "teste autorizado, remover até 27/11". Texto alternativo: "Etiqueta de identificação em equipamento, representando o artefato de teste marcado e com prazo de remoção". Sugestão de busca no Envato: "server cable tag label".]

#### Exemplo numérico: cortando caminhos

Em um domínio com 5.000 contas, a análise de grafo mostra que 1.200 delas (**24%**) têm algum caminho até os administradores do domínio. Quase todos passam por dois servidores em que administradores fazem *logon* rotineiramente e por um grupo de suporte com permissões excessivas. Corrigidos esses três pontos, restam 40 contas com caminho: 40 ÷ 5.000 = **0,8%**, uma redução de 1.160 ÷ 1.200 ≈ **97%** dos caminhos.

#### Pausa para reflexão

> No último dia de um exercício autorizado, o administrador de TI da organização pede ao Red Team que não remova a tarefa agendada marcada que ficou em um servidor de arquivos: "deixe ligada mais 30 dias, para ver se o SOC acha sozinho".
>
> 1. O Red Team pode atender ao pedido? Considere a janela de execução, a carta de autorização e quem a assinou.
> 2. Que risco um artefato de persistência esquecido cria para a organização?
> 3. Que alternativa testa a detecção de persistência sem deixar nada para trás?
>
> **Desafio prático:** redija o item "Persistência" das regras de engajamento: técnicas permitidas, marcação, registro, prazo de remoção e quem confere a limpeza.

#### Pontos-chave

- Descoberta, escalada, movimentação lateral e persistência formam um ciclo que se repete a cada máquina.
- Contas válidas e configurações fracas escalam privilégio sem nenhuma falha de *software*.
- Cada técnica deixa um evento conhecido; sem regra que o observe, ninguém é avisado.
- Em engajamento, o impacto é demonstrado e a persistência é marcada, registrada e removida.

### Referências da aula

LAMBERT, John. *Defenders think in lists. Attackers think in graphs. As long as this is true, attackers win*. 2015. Disponível em: <https://github.com/JohnLaTwC/Shared/blob/master/Defenders%20think%20in%20lists.%20Attackers%20think%20in%20graphs.%20As%20long%20as%20this%20is%20true%2C%20attackers%20win.md>. Acesso em: 22 nov. 2026.

MITRE. *Lateral movement (TA0008)*. In: MITRE ATT&CK. Disponível em: <https://attack.mitre.org/tactics/TA0008/>. Acesso em: 22 nov. 2026.

MITRE. *Persistence (TA0003)*. In: MITRE ATT&CK. Disponível em: <https://attack.mitre.org/tactics/TA0003/>. Acesso em: 22 nov. 2026.

MITRE. *Privilege escalation (TA0004)*. In: MITRE ATT&CK. Disponível em: <https://attack.mitre.org/tactics/TA0004/>. Acesso em: 22 nov. 2026.

SANTOS, Joas Antonio dos. *Introdução ao Red Team Operations 2.0*: um guia básico para suas operações de Red Team. Rio de Janeiro: Brasport, 2024. *E-book*.

WEIDMAN, Georgia. *Testes de invasão*: uma introdução prática ao hacking. São Paulo: Novatec, 2014.

### Roteiro da Videoaula 7 — "Da recepção ao administrador do domínio: quantos passos o SOC enxerga?"

Duração-alvo: 20 a 30 minutos. Deck: unidade_2/slides/aula7.html (22 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:35)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa unidade, agora com a aula de escalada de privilégios, movimentação lateral e persistência. Hoje, o adversário já está do lado de dentro. Olhando o sumário aqui: a gente sai do problema e vai até o laboratório final, um passo de cada vez. Vamos ver como ele mapeia a rede, aumenta os próprios poderes, salta de uma máquina para outra e tenta ficar. E, em cada passo, que rastro sobra para o Blue Team, a equipe de defesa. Tudo isso na Rede Tatame, a nossa rede fictícia de academias, e dentro de um exercício autorizado."
[Câmera: professor em plano médio.]

**Slide 3 — O problema de hoje na Rede Tatame (0:35–3:00)**
Fala: "Como sempre, a gente começa pela pergunta da aula, que está no quadro amarelo: a partir de um usuário comum da recepção, até onde o adversário chega no domínio, e que rastro cada passo deixa para o SOC? SOC é a sigla de Security Operations Center, o centro de operações de segurança. É a central de monitoramento da Tatame, onde a equipe de defesa acompanha os alertas. E onde a gente está na história? Na fase 2 do exercício de novembro. A Marina Prado, que é a CISO, autorizou um cenário de acesso presumido. CISO vem do inglês Chief Information Security Officer. Em português, é a diretora de segurança da informação, a pessoa que responde pela segurança da empresa inteira. E o que é acesso presumido? Em vez de gastar dias tentando entrar, a gente presume que o atacante já entrou, como se um *e-mail* falso tivesse funcionado. Então o Red Team do Bruno Sato, a equipe vermelha, que simula o ataque com autorização, recebeu duas coisas: uma conta de teste com os direitos de um usuário da recepção e uma máquina virtual com o Kali Linux, aquele sistema operacional que já vem cheio de ferramentas de segurança, ligada na rede do laboratório. Máquina virtual é um computador que existe só em *software*, rodando dentro de outro. Agora olha o mapa à direita. O caminho em vermelho sai de um notebook da sede, vai ao servidor de arquivos e dali ao controlador do Active Directory. Active Directory quer dizer diretório ativo, e a gente abrevia como AD. É o cadastro central do Windows: nele ficam todas as contas e permissões da empresa. O conjunto que ele administra a gente chama de domínio. E o servidor que guarda esse cadastro é o controlador de domínio. O mapa desenha o NB-FIN-031. Os nomes das máquinas da Tatame seguem um padrão: NB é notebook, FIN é o setor financeiro, e SRV, que vai aparecer bastante, é servidor. Já o notebook da recepção, o NB-REC-001, fica na mesma rede. E por que isso importa tanto? Porque quem controla o domínio controla o SRV-ARQ-01, o servidor de arquivos, que tem fichas de alunos menores, e também o ERP. ERP é a sigla de Enterprise Resource Planning, planejamento de recursos da empresa. Na prática, é o sistema de gestão, onde fica o financeiro. É a chave mestra do prédio."
[Take de apoio: recepção de academia com computador no balcão — Envato, "gym reception computer".]

**Slide 4 — Do ponto de apoio ao domínio: um ciclo (3:00–4:05)**
Fala: "O acesso inicial entrega ao adversário pouca coisa: uma máquina e um usuário comum. É como entrar no prédio com o crachá de visitante. A partir daí, ele entra num ciclo de quatro táticas. Lembra do MITRE ATT&CK, o catálogo público de como os atacantes agem? MITRE é o nome da organização americana, sem fins lucrativos, que mantém esse catálogo. E ATT&CK, além de lembrar a palavra ataque, é uma sigla em inglês para táticas, técnicas e conhecimento comum do adversário. Nele, tática é o objetivo do atacante naquele momento, e o código começa com TA, de tática. Primeiro, descoberta: mapear usuários, grupos e servidores. Segundo, escalada de privilégios. Privilégio é aquilo que uma conta tem permissão de fazer; escalar é conseguir permissões mais altas. Terceiro, movimentação lateral: saltar para outra máquina. E, por último, persistência: garantir a volta, mesmo depois de uma reinicialização ou de uma troca de senha. E repara: em cada máquina nova, o ciclo recomeça. Por isso, em cada etapa, a gente vai fazer a mesma pergunta: que registro isso gera para o defensor? Vamos começar pela escalada."

**Slide 5 — Escalada de privilégios: quatro caminhos comuns (4:05–5:30)**
Fala: "Antes da tabela, uma base. O Windows anota o que acontece nele em registros numerados, que a gente chama de eventos. São esses números que aparecem na coluna de rastro. A tabela mostra quatro caminhos de escalada, e a coluna do meio traz a técnica do ATT&CK. Técnica é o jeito de fazer, e o código dela começa só com T, de técnica. O primeiro caminho explora uma falha sem correção. Como ele aparece para a defesa? Como um programa com poder de sistema criado por um usuário comum. O segundo desvia do UAC. UAC é User Account Control, o controle de conta de usuário. É aquela tela do Windows que escurece e pergunta 'deseja permitir?' antes de uma ação de administrador. Agora olha só os dois últimos: nenhum explora falha de *software*. Um grupo amplo demais com poder de administrador, ou uma senha de administrador reaproveitada, já basta. O rastro, nesse caso, é uma entrada na máquina, que o Windows chama de *logon*, o evento 4624, seguida do 4672, que registra privilégios especiais. E o último caminho é uma senha esquecida dentro de um *script*, que é um arquivo com comandos de manutenção. É o bilhetinho com a senha colado debaixo do teclado. Na Tatame, esses dois acontecem juntos, e no mesmo lugar: o notebook da recepção. Quer ver o caminho inteiro?"

**Slide 6 — Laboratório: da recepção ao controlador de domínio (5:30–8:35)**
Objetivo: mostrar o caminho completo na sede e o rastro esperado em cada etapa, a primeira parte da resposta à pergunta da aula.
Na tela:
1. Mostrar o diagrama parado: na linha de cima, NB-REC-001, Diretório, SRV-ARQ-01 e SRV-AD-01; embaixo, Persistência, EDR, SIEM e Revisão purple.
2. Clicar em "▶ Avançar" para o passo 1, "Ponto de apoio (acesso presumido)".
3. "▶ Avançar" para o passo 2, "Descoberta (TA0007) · 10h02": seta vermelha do notebook ao Diretório.
4. "▶ Avançar" para o passo 3, "Escalada local (TA0004) · 11h40": acende só o NB-REC-001.
5. "▶ Avançar" para o passo 4, "Movimentação lateral (TA0008) · 13h20": seta vermelha até o SRV-ARQ-01 e linha âmbar até o SIEM, que fica com contorno vermelho.
6. "▶ Avançar" para o passo 5, "Credenciais (TA0006) · 14h05": linha azul até o EDR.
7. "▶ Avançar" pelos passos 6, "Contas válidas (T1078) · 15h10", e 7, "Persistência (TA0003) · 15h30".
8. Terminar no passo 8, "Revisão purple", com o contador em 8/8.
Fala: "Primeiro, duas peças da linha de baixo. EDR quer dizer Endpoint Detection and Response, detecção e resposta no *endpoint*. E *endpoint* é a ponta da rede: o notebook, o computador, o servidor. Então o EDR é um agente de proteção instalado em cada máquina, que fica vigiando o comportamento dos programas, como um segurança em cada sala. Já o SIEM vem de Security Information and Event Management, gerenciamento de informações e eventos de segurança. É o sistema que junta os registros de todos os equipamentos num lugar só e gera os alertas para o SOC. Pensa na sala das câmeras do prédio. Agora eu vou avançando, e a gente lê junto a legenda de cada passo. O passo 1 é o ponto de apoio, o nosso acesso presumido. Passo 2, às 10h02: a equipe lista serviços e grupos do domínio a partir do Kali. O rastro esperado são consultas volumosas ao AD. Na plataforma da disciplina, o simulador da Tatame, isso é a regra de detecção R13, que vem desligada. Passo 3, a escalada. Olha só: o grupo TODOS-SEDE, do qual todo mundo faz parte, é administrador do notebook da recepção. Então a conta comum já tem poder total ali. E, nesse mesmo notebook, tem um *script* de manutenção com a senha do sup.heitor, do suporte. Passo 4: com a conta do suporte, a equipe abre RDP do notebook para o SRV-ARQ-01. RDP é Remote Desktop Protocol, o protocolo de área de trabalho remota do Windows. Com ele, a pessoa usa um computador a distância como se estivesse sentada na frente dele. O evento 4624 do tipo 10, que é a entrada remota, estava lá, registrado. Só que não tinha regra. Por isso a linha é âmbar, e o SIEM fica com contorno vermelho. Passo 5: um administrador do domínio, o adm.caio, tem sessão aberta nesse servidor. Ter sessão aberta é estar conectado nele. A equipe então emula, ou seja, imita de forma controlada, o acesso à memória do LSASS. O nome é comprido: Local Security Authority Subsystem Service, o serviço da autoridade de segurança local. O que importa é o papel dele: é o processo do Windows que confere os *logins* e guarda na memória as credenciais de quem está conectado. Credencial é aquilo que prova quem você é, como a senha. E aí, finalmente, o EDR alerta: linha azul. Passo 6: com a conta do administrador, o acesso ao controlador de domínio parece trabalho normal, e a equipe só grava o arquivo-marca combinado. Passo 7: duas persistências marcadas com o código do chamado, uma tarefa agendada e uma chave Run. E o passo 8 é a revisão *purple*. *Purple* é roxo em inglês, a mistura do vermelho com o azul: é quando Red e Blue sentam juntos e comparam o que foi feito com o que foi visto. Quase tudo deixou evento, e só uma etapa virou alerta."
Atenção: o diagrama é conceitual e não mostra como executar nenhuma técnica. O botão "⏯ Auto" avança sozinho; na gravação, prefira "▶ Avançar". Nas linhas, azul é alerta e âmbar é evento registrado sem alerta; o contorno vermelho marca onde a defesa não reagiu.
Conclusão: "Da recepção ao administrador do domínio são poucos saltos, e quase todos deixaram evento. O problema é que só um virou alerta."
[Tela: gravação do laboratório do slide 6.]

**Slide 7 — Descoberta e movimentação lateral (8:35–10:05)**
Fala: "Agora vamos olhar com lupa duas dessas táticas. Na descoberta, o adversário lista os serviços da rede interna e as contas e os grupos do domínio. Já na movimentação lateral, cada caminho deixa uma assinatura diferente. O RDP, que a gente acabou de ver, gera *logon* do tipo 10. Outro caminho são os compartilhamentos administrativos. São pastas ocultas do Windows, como C$ e ADMIN$, usadas para administrar a máquina a distância; o acesso a elas gera *logon* do tipo 3, de rede. E tem ainda o reuso de *hash*. O Windows não guarda a senha em si. Ele guarda uma versão embaralhada dela, o *hash*, e às vezes o atacante consegue se autenticar só com esse embaralhado, sem nunca saber a senha. O rastro aqui é a autenticação pelo NTLM onde o normal seria o Kerberos. NTLM vem de NT LAN Manager, e é o protocolo antigo do Windows para conferir quem é o usuário. O Kerberos é o protocolo atual. O nome dele não é sigla: vem do cão de três cabeças que guarda a entrada, na mitologia grega. Agora o quadro azul, que traz um ponto importante. O Metasploit, a biblioteca de testes que vem no Kali, tem dois tipos de módulo que interessam hoje: os *auxiliary*, de descoberta, e os *post*, de pós-exploração. As regras de engajamento da Tatame, o documento que diz o que a equipe pode e o que não pode fazer no exercício, autorizaram só os primeiros. Então vamos usá-los?"

**Slide 8 — Laboratório: descoberta do domínio no Kali Linux (10:05–13:25)**
Objetivo: mapear serviços e grupos do domínio dentro do que a fase 2 autoriza, e perceber que cada consulta deixa rastro.
Na tela:
1. Clicar em "▶ Próximo comando": `cat escopo/fase2_acesso_presumido.txt`.
2. "▶ Próximo comando": `nmap -sV -Pn -p 88,135,389,445,3389` contra os três servidores.
3. "▶ Próximo comando": `msfconsole` com o módulo `auxiliary/scanner/smb/smb_version`.
4. "▶ Próximo comando": `ldapsearch` com a conta de teste.
5. "▶ Próximo comando": `sha256sum` da evidência, gravado no `registro.log`.
6. Ler a nota de rodapé de cada comando antes de avançar.
Fala: "A gente está na máquina virtual do Red Team, e vamos comando por comando. O primeiro não ataca nada. O `cat` só mostra o conteúdo de um arquivo, e o arquivo aqui é o escopo da fase 2. Origem autorizada 10.10.250.66, conta de teste tst.redteam01, três servidores como alvo, Metasploit só com módulos de descoberta. E a linha amarela lembra que persistência, só com a marca RT-APR2291. O segundo comando é o Nmap, de Network Mapper, o mapeador de redes. Ele varre portas, aqueles números em que cada serviço atende, como os ramais de uma empresa. Olha as opções. O `-sV` pergunta qual é o serviço e a versão. O `-Pn` manda ir direto às portas, sem testar antes se a máquina está ligada. E o `-p` traz a lista de portas que interessam. Agora a saída. O SRV-AD-01 responde em quatro portas. Na 88 está o Kerberos, o serviço de autenticação do domínio. Na 389, o LDAP, de Lightweight Directory Access Protocol, protocolo leve de acesso a diretórios. É a língua que os programas usam para fazer perguntas ao AD. Na 445, o SMB, de Server Message Block. É o protocolo das pastas compartilhadas do Windows, aquelas pastas de rede. E, na 3389, a área de trabalho remota, o RDP. Os outros dois servidores não têm Kerberos nem LDAP. Ou seja: o controlador de domínio é só o primeiro. Terceiro comando, o do Metasploit. O `msfconsole -q` abre o programa sem a tela de abertura. E o `-x` entrega, entre aspas, os comandos que ele deve rodar em sequência: escolher o módulo `smb_version`, definir os alvos, rodar e sair. Esse módulo só pergunta a cada servidor que versão de SMB ele fala e se ele exige assinatura. Assinatura é a conferência de que a mensagem não foi alterada no caminho. As linhas com sinal de mais mostram Windows Server 2012 R2 nos três. E a linha amarela traz o achado: o SRV-ARQ-01 ainda aceita SMB 1, a versão antiga e insegura, e dois servidores não exigem assinatura. O quarto comando é o `ldapsearch`, que faz perguntas ao AD usando o LDAP, aquela língua de consulta. A gente lê por partes. O `-H` diz a que servidor perguntar. O `-D` diz com que conta, e é a de teste. O `-W` pede a senha na hora, e ela não aparece na tela. O `-b` diz onde procurar: o domínio inteiro. Depois vem o filtro, com três nomes de grupo. E a palavra `member`, no fim, pede só os membros. E a resposta? O adm.caio em Domain Admins, que é o grupo dos administradores do domínio. As contas sup.heitor e sup.iris no SUPORTE-N1, o suporte de nível 1, que faz o primeiro atendimento. E a conta atd.elisa no LEGADO-ERP. Guarda esses nomes. E repara na nota: é exatamente essa consulta que a regra R13 detecta. O último comando é o `sha256sum`. O SHA-256 é um algoritmo de *hash* seguro, de Secure Hash Algorithm, que devolve um resultado de 256 bits. Ele calcula o *hash* do arquivo de evidência. Aqui, o *hash* funciona como uma impressão digital: prova que o arquivo não foi alterado. E o `tee -a` acrescenta essa linha ao registro da operação."
Atenção: o terminal é simulado; os servidores, endereços e contas são fictícios. Comente que, no mundo real, esses comandos só podem ser usados contra ambientes com autorização escrita. A saída do Nmap foi resumida para os dois últimos servidores. O comando do Metasploit é longo e quebra em duas linhas no terminal.
Conclusão: "A descoberta já aponta o caminho: grupos, servidores e uma configuração fraca. E cada consulta ao AD deixa rastro para quem tiver a regra ligada."
[Tela: gravação do laboratório do slide 8.]

**Slide 9 — Defensores pensam em listas, atacantes em grafos (13:25–14:15)**
Fala: "No Active Directory, as permissões formam uma rede de relações. Olha só: o usuário A administra a máquina B, onde o administrador C costuma se conectar, e C pertence a um grupo que controla o domínio. Um desenho assim, de pontos ligados por linhas, se chama grafo. Pensa num mapa de metrô: estações e as linhas entre elas. O BloodHound é uma ferramenta que desenha esse mapa e calcula os caminhos de ataque até o grupo Domain Admins. É o aplicativo de rotas do atacante. E a boa notícia é que a defesa pode usar a mesma visão: eliminar uma única relação mal configurada corta dezenas de caminhos de uma vez. Esse é o sentido da frase do John Lambert, no quadro azul. Vamos ver esse mapa em três dimensões?"
[Take de apoio: quadro de investigação com fios ligando fotos — Envato, "investigation board strings".]

**Slide 10 — Laboratório: o grafo do diretório em 3D (14:15–15:25)**
Objetivo: descobrir quais relações, se cortadas, eliminam mais caminhos até o topo.
Na tela:
1. Mostrar a cena parada: embaixo os usuários, no meio grupos e computadores, no topo o losango amarelo "DOMAIN ADMINS". No painel, "10 de 11 usuários comuns com caminho" e "rec.ana: 7 saltos".
2. Arrastar para girar a cena e seguir as arestas vermelhas de rec.ana.
3. Clicar em "Cortar sessão no SRV-ARQ-01": o painel vai para 3 de 11 e rec.ana fica sem caminho.
4. Clicar em "Cortar sessão no SRV-ERP-01": o painel cai para 1 de 11.
5. Clicar em "Cortar admin do NB-REC-001": o painel continua em 1 de 11.
6. Clicar em "Restaurar" e voltar aos 10 de 11.
Fala: "Olha a cena. Cada esfera é um ponto, e cada linha, que a gente chama de aresta, é uma relação. Esfera vermelha é um usuário comum com algum caminho até o topo; azul é quem não tem. São 11 usuários comuns, porque o adm.caio já é administrador e não entra na conta. Vou seguir o caminho da rec.ana, a recepcionista, em 7 saltos. Ela é do grupo TODOS-SEDE, que administra o NB-REC-001, onde há uma sessão do sup.heitor, que é do SUPORTE-N1, que administra o SRV-ARQ-01, onde há uma sessão do adm.caio, que está no topo. Reconheceu? É o mesmo caminho do diagrama, com os mesmos grupos que o Kali listou. Agora, os cortes. Quando eu tiro a sessão do administrador no SRV-ARQ-01, sete usuários perdem o caminho de uma vez, e o painel cai para 3 de 11. Cortando a sessão no SRV-ERP-01, caem os dois desenvolvedores: 1 de 11. O terceiro corte tira do TODOS-SEDE a administração do notebook da recepção. O número não muda agora, mas esse corte fecha a escalada local por outro lado. E quem sobra? A atd.elisa, pelo grupo antigo LEGADO-ERP."
Atenção: nenhuma técnica de ataque é executada; a cena só lê relações de permissão. Os rótulos do fundo ficam menores pela perspectiva; gire a cena antes de ler um nome. A cena precisa de internet para carregar o three.js.
Conclusão: "Poucas correções bem escolhidas cortam quase todos os caminhos da recepção ao domínio."
[Tela: gravação do laboratório do slide 10.]

**Slide 11 — Antes do código: onde achar e como instalar (15:25–16:05)**
Fala: "Dá para fazer essa mesma conta com código? Dá. Antes, o que o laboratório exige. Primeiro, o Visual Studio Code, o editor onde a gente escreve e roda o programa, com a extensão Python da Microsoft. Segundo, o Python 3.8 ou mais novo. Por que essa versão? Porque o código usa um operador, o dois-pontos-igual, que só existe a partir dela. Fora isso, só módulos da biblioteca padrão, aqueles que já vêm com o Python. E o BloodHound, que aparece citado no comentário? Ele não é instalado. O laboratório reproduz apenas a ideia do grafo, em cima de um diretório fictício."

**Slide 12 — Laboratório: menor caminho por busca em largura (16:05–18:15)**
Objetivo: contar, com código, quantos usuários chegam a Domain Admins antes e depois das correções.
Na tela:
1. O VS Code ocupa o slide inteiro. O roteiro do laboratório abre com a tecla G ou com o botão "☰ Roteiro", na barra de status; deixar esse painel fechado durante a gravação.
2. Clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto".
3. Com `caminhos.py` aberto, destacar a função `menor_caminho`.
4. Abrir `grafo.json` no explorador e mostrar a lista "arestas".
5. Clicar em "Antes das correções" e esperar a saída.
6. Abrir `correcoes.json`.
7. Clicar em "Depois das correções" e ler a saída.
Fala: "Primeiro, o ambiente. O terminal confere o Python 3.12 e cria o ambiente virtual `.venv`, que é uma cópia isolada do Python só para este projeto. Depois ele ativa esse ambiente, e dá para ver isso no `(.venv)` do começo da linha. O `pip list` mostra só o `pip`, o instalador de pacotes, porque o script usa apenas a biblioteca padrão. Agora, os dados. O `grafo.json` é um arquivo de texto no formato JSON, de JavaScript Object Notation. É um jeito padronizado de escrever dados, com nomes e valores. Ele traz a lista de arestas, e cada aresta tem três partes: origem, relação e destino. MemberOf é ser membro de um grupo. AdminTo é administrar uma máquina. HasSession é ter sessão aberta nela. E GenericAll é ter controle total sobre um objeto. Vamos ao código, de cima para baixo. O primeiro bloco lê o grafo e, se eu passar um arquivo na linha de comando, lê também a lista de arestas removidas. Depois vem um laço, que é um trecho que se repete para cada aresta. Ele monta o `vizinhos`: para cada ponto, aonde dá para ir a partir dele. Repara na linha destacada, com o `if`: ela pula as arestas removidas. É essa linha que faz a correção ter efeito. Chegamos à função `menor_caminho`, que é uma busca em largura. Pensa numa pedra caindo na água e nas ondas se abrindo. A função usa uma fila: visita primeiro todos os vizinhos que estão a um salto, depois os que estão a dois, e assim por diante. Por isso, o primeiro caminho que ela encontra é sempre o mais curto. Agora eu clico em 'Antes das correções'. A saída: 10 de 11, ou 91%. A atd.elisa chega em 3 saltos; os dois do suporte e os dois desenvolvedores, em 4; e cinco usuários em 7, entre eles a rec.ana. Abro o `correcoes.json`: são os mesmos três cortes da cena 3D. Rodo com eles: 1 de 11, ou 9%. Sobra só a atd.elisa, pelo LEGADO-ERP, e essa é a próxima correção a propor."
Atenção: o terminal é simulado e mostra a saída que o código produz de verdade; o código pode ser rodado em casa com os mesmos arquivos. É o mesmo grafo da cena 3D, por isso os números batem. A preparação do ambiente leva cerca de 10 segundos.
Conclusão: "Com o cálculo, a Tatame mostra o efeito de cada correção antes mesmo de aplicá-la."
[Tela: gravação do laboratório do slide 12, com zoom na função `menor_caminho`.]

**Slide 13 — Persistência: ficar depois da reinicialização (18:15–19:20)**
Fala: "Falta a última tática do ciclo, a persistência. Pensa em alguém que entrou na casa e, antes de sair, faz uma cópia da chave. Uma tarefa agendada é um programa que o Windows roda sozinho em horário marcado; ela gera o evento 4698, desde que a auditoria esteja ligada. Um serviço novo é um programa que inicia junto com o sistema, e gera o 7045. Uma conta criada pelo adversário gera o 4720. E a chave Run, que eu fiquei devendo? O Windows tem um banco de configurações chamado registro. A chave Run é uma anotação nesse registro que manda executar um programa a cada *logon*. Ela aparece no evento 13 do Sysmon, de System Monitor, o monitor do sistema. É uma ferramenta gratuita da Microsoft que registra com mais detalhe o que acontece na máquina. E, no quadro azul, a regra do exercício: persistência, só com marca. Isso quer dizer código do chamado no nome, programa inofensivo, registro de hora, máquina e *hash*, e remoção conferida no último dia da janela. Mas será que o SOC viu tudo isso acontecer?"

**Slide 14 — Laboratório: que evento existe em cada etapa (19:20–20:45)**
Objetivo: separar o que virou alerta do que ficou só nos registros, a parte da pergunta sobre o que o SOC enxerga.
Na tela:
1. Clicar na busca salva "1. Logon remoto atípico".
2. Clicar em "2. Acesso à memória do LSASS".
3. Clicar em "3. Tarefa agendada criada".
4. Clicar em "4. Inicialização automática alterada".
Fala: "Agora a gente troca de cadeira e senta do lado da defesa. A Luiza Ferraz, do SOC, está revisando o dia 18 no SIEM, aquela central que junta os registros, com a linha do tempo do Red Team em mãos. No alto aparece a consulta, que é o texto que filtra os registros. Eu vou lendo o que cada uma seleciona. A busca 1 pede *logons* do tipo 10, os remotos, que saem de notebooks da recepção para servidores. Volta um evento: às 13:20:44, sup.heitor, do NB-REC-001 para o SRV-ARQ-01. E a coluna 'alerta?' diz não. A busca 2 procura programas fora de uma lista aprovada abrindo a memória do LSASS, aquele processo que guarda as credenciais. Volta um: às 14:05:12, um `atualizador.exe` rodando de uma pasta pública, com severidade crítica. Esse é o único alerta do dia. A busca 3 lista os eventos 4698, de tarefa agendada. São dois. Um é a tarefa de *backup* do svc-backup, que é aprovada. O outro é a tarefa RT-APR2291-marca, criada às 15:31 no SRV-ARQ-01, sem alerta. E a busca 4 lê o evento 13 do Sysmon nas chaves Run: lá está a marca do Red Team no notebook da recepção, às 15:44, também sem alerta."
Atenção: as consultas estão em uma sintaxe parecida com KQL só para ilustrar o filtro; explique o que cada linha seleciona, sem entrar na sintaxe. Lembre que as duas persistências são marcadas e constam da planilha do Red Team.
Conclusão: "O SOC tinha o evento de quase tudo, mas só foi avisado do LSASS. Evento sem regra fica guardado, e ninguém é avisado."
[Tela: gravação do laboratório do slide 14.]

**Slide 15 — Laboratório: a movimentação lateral na plataforma (20:45–22:20)**
Objetivo: ver a emulação inteira na plataforma e medir o que muda com duas regras novas.
Na tela:
1. Conferir que a plataforma abriu na aba "Cenários". No topo, trocar a "Velocidade" para "1 s = 1 min".
2. No cartão "Emulação do Grupo Cobalto Austral", clicar em "Iniciar cenário" e esperar cerca de 15 segundos, até o passo do impacto.
3. Ler os indicadores abaixo da linha do tempo: 3 detectados, 2 não detectados, 3 vistos sem alerta.
4. Abrir "Regras do CEP" e ligar a R5, "RDP de estação de trabalho para servidor", e a R13, "Consulta em massa ao AD".
5. Voltar a "Cenários" e clicar em "Repetir com as fontes e regras atuais". Esperar o fim e ler: 6 detectados, 0 vistos sem alerta.
6. Abrir "Cobertura ATT&CK" e localizar T1021.001 e T1087.002 como "comprovada".
Fala: "E se a regra existisse? Vamos testar na plataforma da disciplina. Aqui a emulação entra de outro jeito: pela VPN, com a senha vazada de caio.mendes. VPN quer dizer Virtual Private Network, rede privada virtual. É o túnel protegido por onde os funcionários acessam a rede da sede estando fora dela. Mas as etapas internas são as mesmas: consulta em massa ao AD, RDP para o SRV-ARQ-01, LSASS, RDP para o SRV-ERP-01, cópia de fichas, exclusão das cópias de sombra, que são os *backups* automáticos do Windows, e, por fim, o impacto. Na primeira rodada, os indicadores mostram 3 detectados, 2 não detectados e 3 vistos sem alerta. Esses três são a consulta ao AD e os dois RDPs, com o ícone amarelo, 'visto nos logs, sem alerta'. Ou seja, o evento chegou, mas o CEP não tinha regra ligada para ele. Aqui CEP não é o do correio: é Complex Event Processing, processamento de eventos complexos, o motor que lê os eventos e dispara os alertas. Então eu ligo duas. A R5 avisa quando sai RDP de uma estação de trabalho para um servidor. E a R13, a da consulta em massa ao AD. Repito o cenário com as mesmas fontes. Agora são 6 detectados e nenhum visto sem alerta. E, na aba de cobertura, as duas técnicas passam a comprovadas. E os dois passos que continuam sem detecção? Eles dependem de outra fonte, a de saída de rede, que fica para a Unidade 3."
Atenção: não use o botão "Reiniciar" do topo entre as rodadas, porque ele volta as regras ao padrão; o "Repetir com as fontes e regras atuais" mantém a R5 e a R13. Na aba "SOC" aparece também um alerta benigno da R11 sobre a conta `svc-backup`, que não faz parte do cenário. Se quiser mostrar a contenção, volte a velocidade para "1 s = 15 s", repita o cenário e, no "SOC", clique em "Conter" no alerta da R11 que cita caio.mendes: o cenário para em 1 de 8 passos.
Conclusão: "O evento já existia. Faltava a regra, e com ela o SOC passa a enxergar a movimentação lateral."
[Tela: gravação do laboratório do slide 15, com as duas rodadas.]

**Slide 16 — Impacto demonstrado, e não executado (22:20–22:55)**
Fala: "Até onde a equipe vai? Quem define isso são as regras de engajamento. Em vez de copiar fichas de alunos do SRV-ARQ-01, o Red Team registra a evidência mínima de que teria acesso. Em vez de alterar o domínio, grava um arquivo-marca combinado. As credenciais são protegidas e trocadas no fim, e as persistências marcadas são removidas no último dia, com registro. O que ficou fora da autorização? Módulos *post*, criação de contas no domínio e a rede de pagamentos. E existe o freio de emergência: a palavra de parada 'LARANJA' interrompe qualquer etapa."

**Slide 17 — Pausa para reflexão (22:55–23:25)**
Fala: "Agora pensa comigo. No último dia, o Caio Mendes chega para o Bruno e pede: deixa a tarefa agendada ligada mais 30 dias, para a gente ver se o SOC acha sozinho. O Red Team pode atender? Quem assinou a autorização, e até quando ela vale? Que risco um artefato esquecido cria? E que alternativa testa a detecção de persistência sem deixar nada para trás? Pausa o vídeo, responde e faz o desafio: escrever o item 'Persistência' das regras de engajamento."
[Câmera: professor em plano fechado.]

**Slide 18 — Exemplo numérico: cortando caminhos em escala (23:25–23:45)**
Fala: "E numa empresa maior, a conta ainda fecha? Olha o exemplo. Em um domínio com 5.000 contas, 1.200 têm caminho até os administradores do domínio, 24%. Corrigidos dois servidores com *logon* rotineiro de administradores e um grupo de suporte com permissões excessivas, restam 40 contas, 0,8%. São 97% dos caminhos cortados com apenas três correções."

**Slide 19 — De volta ao problema (23:45–24:15)**
Fala: "Vamos voltar à pergunta do começo: a partir de um usuário comum da recepção, até onde o adversário chega, e que rastro ele deixa? O diagrama e o Kali mostraram a rota até a sessão do administrador do domínio. O grafo e o código calcularam 10 de 11 usuários com caminho, e 1 depois de três correções. O SIEM mostrou que quase tudo deixou evento, mas só o LSASS virou alerta. E a plataforma mostrou que a R5 e a R13 transformam esses eventos em detecção."

**Slides 20 a 22 — Pontos-chave, referências e encerramento (24:15–24:35)**
Fala: "Para levar com você: o ciclo se repete a cada máquina; contas válidas escalam sem nenhuma falha de *software*; cada técnica deixa um evento conhecido; e, em engajamento, a persistência é marcada e removida. Na próxima aula, o adversário tenta apagar esses rastros, e a gente vai ver como o defensor percebe isso. Até lá!"
[Envato: "keychain master key", "security operations center screens".]

## Aula 8 — Evasão básica de defesas e limpeza de rastros em laboratório

### Texto base

Um adversário que chegou aos servidores de uma empresa tem um novo problema: continuar lá sem ser notado. Cada minuto a mais dentro do ambiente aumenta as chances de alcançar o objetivo, e cada alerta disparado aumenta as chances de ser expulso. Por isso, grupos reais investem em técnicas para se esconder, cegar os controles e apagar o que deixaram para trás. Nesta aula, estudamos essas técnicas como o defensor as enxerga: pelo rastro que cada uma produz. Encerramos com a outra face do tema, a limpeza legítima que o Red Team faz ao final de um exercício, e com o relatório que fecha a operação.

#### Furtividade e enfraquecimento de defesas

No MITRE ATT&CK atual, a evasão de defesas ocupa duas táticas. A **Furtividade** (*Stealth*, TA0005) reúne o que o adversário faz para se esconder: apagar arquivos usados (T1070.004 — *File Deletion*), alterar as datas de um arquivo para que ele pareça antigo (T1070.006 — *Timestomp*), disfarçar um programa com o nome de outro legítimo (T1036 — *Masquerading*) e ofuscar conteúdo (T1027 — *Obfuscated Files or Information*). O **Enfraquecimento de defesas** (*Defense Impairment*, TA0112) reúne o que ele faz para cegar os controles: parar ou modificar o antivírus e o agente EDR (T1685 — *Disable or Modify Tools*), desativar o log de eventos do Windows (T1685.001) e apagar logs já gravados (T1685.005 — *Clear Windows Event Logs*). Materiais anteriores a 2026 chamam tudo de *Defense Evasion* (TA0005) e usam T1562 (*Impair Defenses*) para os controles desligados.

[Imagem 1 — Ilustração de uma silhueta apagando pegadas na areia enquanto uma câmera de segurança registra a cena. Texto alternativo: "Pessoa tentando apagar pegadas observada por uma câmera, representando a remoção de indicadores que ainda deixa rastro". Sugestão de busca no Envato: "erasing footprints security camera".]

#### Toda técnica de evasão deixa um rastro próprio

Essas técnicas, porém, também geram evidências. Ao apagar o log de Segurança, o próprio Windows grava o evento **1102** (*The audit log was cleared*), com a conta que fez a limpeza; quando outro log é apagado, aparece o evento **104** no log de Sistema. Parar o agente EDR gera, no log de Sistema, o evento **7036** (serviço entrou no estado parado) e, se o tipo de início for alterado, o **7040**; um serviço novo instalado aparece como **7045**. No console do EDR, o agente parado deixa de enviar o sinal periódico de vida, o *heartbeat*, e abre uma **lacuna de telemetria**. O Sysmon, ferramenta gratuita da Microsoft que detalha a atividade do Windows, registra a mudança de data de criação de um arquivo (evento **2**), arquivos apagados (eventos **23** e **26**) e processos criados (evento **1**), o que revela um `svchost.exe` rodando fora da pasta `C:\Windows\System32`.

[Imagem 2 — Tabela visual com quatro colunas ligando técnica, evento gerado, log de origem e o que o analista procura. Texto alternativo: "Quadro que associa técnicas de evasão aos eventos 1102, 7036, 7040 e Sysmon 2 que elas geram". Pode ser recriado pela equipe de produção.]

#### Duas defesas que tornam a evasão cara

O rastro só ajuda se sobreviver. A primeira defesa é **encaminhar os logs para fora da máquina** assim que são gerados, pelo *Windows Event Forwarding* (WEF) ou pelo agente do SIEM, como o Wazuh. Assim, apagar o log local leva só uma cópia; a central continua íntegra e ainda recebe o 1102. A segunda é a **proteção contra adulteração** (*tamper protection*) do EDR, que impede que o agente seja parado ou desinstalado sem autorização central e avisa o SOC da tentativa. Há ainda uma terceira, de processo: tratar o silêncio como sinal. Um servidor que para de enviar *heartbeat* no meio do expediente, sem reinício planejado, merece investigação.

[Imagem 3 — Diagrama com um servidor enviando eventos ao SIEM em tempo real e uma cópia local sendo apagada, enquanto a cópia central permanece. Texto alternativo: "Fluxo de encaminhamento de logs mostrando que apagar a cópia local não apaga a cópia central". Pode ser recriado pela equipe de produção.]

#### Evasão em um exercício autorizado

Em um engajamento, a evasão só entra para **medir a detecção**. As regras de engajamento listam cada técnica, os servidores em que ela pode ser emulada e a janela, sempre combinadas com o White Team, que controla o exercício. Desligar uma defesa de produção exige autorização expressa e prazo para religar; limpar um log só é aceitável depois de confirmar que ele foi encaminhado ao SIEM, porque a cópia central é evidência que o exercício precisa preservar. Na Rede Tatame, a carta assinada por Marina Prado permitiu parar o agente EDR em dois servidores por até 40 minutos e limpar o log de Segurança do `SRV-ARQ-01` depois de conferido o encaminhamento.

#### Limpeza legítima de rastros

No fim do exercício, "limpar rastros" ganha outro sentido. O Red Team **remove tudo o que criou** (contas, tarefas agendadas, serviços, chaves de registro, arquivos de teste, regras de *firewall*) e entrega um **inventário de artefatos**, marcados com o código do exercício (na Tatame, `RT-APR2291`), ao Blue Team, que confere cada item com uma varredura própria. Nenhum registro de auditoria é apagado. Se o Blue Team encontrar um artefato que não consta do inventário, ele deixa de ser assunto do exercício e passa a ser tratado como suspeita de incidente real. As credenciais usadas também são trocadas ao final.

#### O relatório de Red Team

O relatório serve a dois públicos. Uma estrutura comum inclui **sumário executivo**, com resultado e riscos em linguagem de negócio; **narrativa do ataque**, com a linha do tempo de cada etapa; **achados**, com evidências, severidade e técnica ATT&CK; **análise de detecção e resposta**, com o que foi visto, quando e o que passou despercebido; a situação da **limpeza**; e **recomendações priorizadas**. A linha do tempo permite ao Blue Team comparar, minuto a minuto, o que o Red Team fez com o que os registros mostram.

[Imagem 4 — Capa estilizada de relatório técnico com seções numeradas e uma linha do tempo com marcos verdes e vermelhos. Texto alternativo: "Estrutura de um relatório de Red Team com linha do tempo de técnicas detectadas e não detectadas". Sugestão de busca no Envato: "report timeline infographic".]

#### Exemplo numérico: a fase de evasão da Rede Tatame

Na tarde de 25/11/2026, o Red Team emulou seis técnicas de evasão. Duas viraram alerta em tempo real: a tentativa de parar o EDR do `SRV-ARQ-01`, barrada pela proteção contra adulteração, e a limpeza do log de Segurança, vista pelo evento 1102 no SIEM. A taxa de detecção foi de 2 ÷ 6 ≈ **33%**. No `SRV-ERP-01`, sem proteção contra adulteração, o agente ficou parado das 14h48 às 15h26: uma lacuna de **38 minutos**. Uma regra "agente sem *heartbeat* por mais de 10 minutos" teria disparado às 14h58, reduzindo o tempo cego em 28 ÷ 38 ≈ **74%**. Na limpeza, dos 12 artefatos inventariados, o Blue Team conferiu 11 (11 ÷ 12 ≈ **92%**); a conta local `tst.local01` continuava no `SRV-ERP-01` e voltou para o Red Team remover.

#### O que você verá na próxima unidade

Na Unidade 3 — Defesa, Monitoramento e Detecção, trocamos de lado. Os rastros desta unidade, da varredura no WAF ao log apagado e ao agente em silêncio, viram matéria-prima da defesa. Você vai estudar a arquitetura de monitoramento, com logs, SIEM e telemetria de *endpoints* (Aula 9); a detecção baseada em assinaturas, comportamento e regras (Aula 10); a caça a ameaças com hipóteses, consultas e análise de anomalias (Aula 11); e o *hardening* de sistemas e a redução da superfície de ataque (Aula 12).

#### Pontos-chave

- A evasão de defesas ocupa hoje duas táticas do ATT&CK: Furtividade (TA0005) e Enfraquecimento de defesas (TA0112).
- Cada técnica deixa rastro próprio: eventos 1102 e 104, 7036 e 7040, Sysmon 2 e 23 e a ausência de *heartbeat*.
- Logs encaminhados na hora e proteção contra adulteração do EDR tornam a evasão cara e visível.
- Limpeza legítima é remover os próprios artefatos e provar a remoção; o relatório mostra também o que a defesa não viu.

### Referências da aula

MICROSOFT. *Sysmon v15*. In: Microsoft Learn: Sysinternals. Disponível em: <https://learn.microsoft.com/sysinternals/downloads/sysmon>. Acesso em: 22 nov. 2026.

MITRE. *Defense impairment (TA0112)*. In: MITRE ATT&CK. Disponível em: <https://attack.mitre.org/tactics/TA0112/>. Acesso em: 22 nov. 2026.

MITRE. *Stealth (TA0005)*. In: MITRE ATT&CK. Disponível em: <https://attack.mitre.org/tactics/TA0005/>. Acesso em: 22 nov. 2026.

MITRE. *Indicator removal (T1070)*. In: MITRE ATT&CK. Disponível em: <https://attack.mitre.org/techniques/T1070/>. Acesso em: 22 nov. 2026.

SANTOS, Joas Antonio dos. *Introdução ao Red Team Operations 2.0*: um guia básico para suas operações de Red Team. Rio de Janeiro: Brasport, 2024.

WEIDMAN, Georgia. *Testes de invasão*: uma introdução prática ao hacking. São Paulo: Novatec, 2014.

### Roteiro da Videoaula 8 — "38 minutos de silêncio: o que o adversário apaga e o que fica"

Duração-alvo: 20 a 30 minutos. Deck: unidade_2/slides/aula8.html (21 slides).

**Slides 1 e 2 — Capa e sumário (0:00–0:35)**
Fala: "Bem-vinda e bem-vindo! Vamos continuar a nossa unidade, agora com a aula de evasão básica de defesas e limpeza de rastros em laboratório. É a Aula 8, a última da Unidade 2. Olhando o sumário aqui: a gente sai do problema, passa por como o adversário tenta se esconder e por como a defesa enxerga cada tentativa, e chega ao laboratório final, onde a gente fecha o exercício da Rede Tatame, a nossa rede fictícia de academias, do jeito certo: com a limpeza comprovada e o relatório na mão."
[Câmera: professor em plano médio.]

**Slide 3 — O problema de hoje na Rede Tatame (0:35–2:55)**
Fala: "Como sempre, a gente começa pela pergunta da aula, que está no quadro amarelo: como o Blue Team, a equipe azul, que é a defesa, enxerga um adversário que tenta se esconder? E como o Red Team, a equipe vermelha, que simula o ataque com autorização, encerra o exercício com o ambiente limpo e comprovado? Agora, de onde vem essa pergunta? Estamos em 25 de novembro, o último dia útil do exercício autorizado. O Red Team de Bruno Sato emulou a fase de evasão do Grupo Cobalto Austral. Emular é imitar o jeito de agir de um grupo criminoso, só que com autorização. E evasão é tudo o que o atacante faz para não ser percebido. Isso estava previsto nas regras de engajamento, o documento que diz o que a equipe pode e o que não pode fazer. Só que, na revisão, Luiza Ferraz encontrou duas coisas estranhas. Ela trabalha no SOC. SOC é a sigla de Security Operations Center, o centro de operações de segurança, a central de monitoramento da empresa. Primeira coisa estranha: o agente EDR do `SRV-ERP-01` ficou calado das 14h48 às 15h26. Vamos por partes. O `SRV-ERP-01` é o servidor do ERP, de Enterprise Resource Planning, o sistema de gestão da empresa, onde fica o financeiro. E EDR quer dizer Endpoint Detection and Response, detecção e resposta no *endpoint*. *Endpoint* é a ponta da rede: o notebook, o computador, o servidor. Então o EDR é o programa de proteção instalado em cada máquina. Pensa nele como um vigia: ele observa o comportamento dos outros programas e avisa uma central. E um vigia que para de dar notícia preocupa, concorda? Segunda coisa estranha: o log de Segurança do `SRV-ARQ-01`, o servidor de arquivos, foi apagado às 14h10. *Log* é o diário do sistema, onde ele anota o que acontece. O de Segurança guarda, por exemplo, quem entrou na máquina. Olha o mapa: os dois servidores da sede aparecem destacados, junto com o console do EDR, que é a tela central onde os vigias prestam contas, e o SIEM. SIEM vem de Security Information and Event Management, gerenciamento de informações e eventos de segurança. É o sistema que reúne os registros de todos os equipamentos num lugar só, para a equipe pesquisar e receber alertas. Um vigia calado e um diário apagado. O que a defesa ainda consegue ver?"
[Take de apoio: sala de monitoramento com telas escuras e uma tela sem sinal — Envato, "security operations center screens".]

**Slide 4 — Evasão de defesas: continuar no ambiente sem ser visto (2:55–4:25)**
Fala: "Antes de responder, uma base rápida. O MITRE ATT&CK é o catálogo público de como os atacantes agem. MITRE é o nome da organização americana, sem fins lucrativos, que mantém o catálogo. E ATT&CK, além de lembrar a palavra ataque, é uma sigla em inglês para táticas, técnicas e conhecimento comum do adversário. Ele funciona com dois níveis. A tática é o objetivo do atacante naquele momento, e o código dela começa com TA, de tática. A técnica é o jeito de alcançar esse objetivo, e o código começa só com T, de técnica. No catálogo atual, a evasão ocupa duas táticas. A primeira é a Furtividade, TA0005. Ela reúne o que o adversário faz para se esconder: apagar arquivos que usou, alterar a data de um arquivo para ele parecer antigo, disfarçar um programa com o nome de outro. É o ladrão que anda na ponta dos pés. A segunda é o Enfraquecimento de defesas, TA0112. Aqui ele não se esconde; ele cega os controles. Para o agente EDR, que é a técnica T1685, desativa o log do Windows ou apaga logs já gravados. É o ladrão que cobre a câmera. E um aviso para quando você for estudar: em material anterior a 2026, tudo isso aparece com outro nome, *Defense Evasion*, que é evasão de defesas, e com outro código para os controles desligados, o T1562. Certo, mas quando o ladrão cobre a câmera, sobra alguma coisa? Vamos ver."
Atenção: os IDs estão no slide; leia só as duas táticas e a técnica T1685, para não transformar o slide numa lista falada.

**Slide 5 — Laboratório: onde o rastro sobrevive (4:25–6:45)**
Objetivo: mostrar, técnica por técnica, o que a evasão apaga e o que ela deixa para o defensor.
Na tela:
1. Ler o primeiro passo, "Antes · Cada evento sai da máquina em segundos", que já abre na tela.
2. Clicar em "▶ Avançar" para "14h02 · Tentar parar o EDR no SRV-ARQ-01 (T1685)".
3. "▶ Avançar" para "14h10 · Limpar o log de Segurança (T1685.005)".
4. "▶ Avançar" para "E se o log não saísse da máquina?".
5. "▶ Avançar" para "14h48 · Parar o EDR no SRV-ERP-01 (T1685)".
6. "▶ Avançar" para "15h05 e 15h20 · Data alterada e arquivo apagado (T1070.006, T1070.004)".
7. "▶ Avançar" para o último passo, "15h26 · Fim da janela: o Red Team religa o agente".
Fala: "Vamos acompanhar essa tarde juntos, passo a passo. No primeiro passo, repara nas setas azuis. Cada anotação do log do Windows se chama evento, e cada tipo de evento tem um número. Os servidores mandam esses eventos para um encaminhador, o agente do Wazuh, e ele entrega tudo ao SIEM em segundos. O Wazuh é o SIEM de código aberto que a Tatame usa. Código aberto quer dizer que qualquer pessoa pode baixar, usar e estudar o programa, sem pagar licença. Ao mesmo tempo, o agente EDR manda ao console dele um sinal de vida a cada poucos instantes. Esse sinal se chama *heartbeat*, a batida do coração. É o agente dizendo: 'estou aqui, estou funcionando'. Guarda essas duas ideias, porque a aula inteira gira em torno delas. Avanço. Às 14h02, o Red Team tenta parar o EDR no `SRV-ARQ-01`. Não consegue. A tentativa esbarra na proteção contra adulteração, o recurso que impede alguém de desligar o agente. E olha a seta verde: o aviso chega à Luiza, lá no SOC. Avanço de novo. Às 14h10, o log local é apagado. Parece o fim da evidência, né? Mas olha a seta azul: o encaminhador já tinha enviado tudo. É como rasgar o diário depois que a cópia já foi para o correio. E tem mais: o próprio ato de apagar gera um evento, o 1102, 'o log de auditoria foi limpo'. No passo seguinte, a gente vê o cenário contrário. Sem encaminhamento, a linha tracejada leva à caixa 'Evidência perdida'. Agora as 14h48, no `SRV-ERP-01`. Ali a proteção contra adulteração estava desligada por causa de uma exceção antiga, uma daquelas liberações que alguém abre para resolver um problema e esquece de fechar, e o console do EDR fica vermelho: acabou o *heartbeat*. As setas em âmbar mostram que dois eventos continuam chegando ao SIEM. O 7040 avisa que um serviço teve o início alterado, e o 7036, que um serviço parou. Eles chegam, só que não existe regra para transformar isso em alerta. O mesmo vale para a data alterada e para o arquivo apagado, no passo seguinte. E no último passo, o balanço da tarde: dois alertas, quatro rastros sem alerta e 38 minutos sem EDR."
Atenção: o botão "⏯ Auto" toca a sequência sozinho; para gravar, use "▶ Avançar" e espere a animação de cerca de dois segundos em cada passo.
Conclusão: "A evasão tira cópias e sinais de vida, mas não alcança o que já saiu da máquina."
[Tela: gravação do laboratório do slide 5.]

**Slide 6 — Toda técnica de evasão deixa um rastro próprio (6:45–8:05)**
Fala: "Esta tabela é a cola do defensor. Para cada técnica, ela mostra o rastro que fica. Vamos linha por linha. *Log* apagado gera o evento 1102, ou o 104, quando é outro log que foi limpo. EDR parado deixa duas marcas: a ausência de *heartbeat* e, no log de Sistema, o 7036 e o 7040 que a gente acabou de ver. Serviço novo instalado gera o 7045. As três últimas linhas dependem do Sysmon, de System Monitor, o monitor do sistema. Ele é uma ferramenta gratuita da Microsoft que registra, com muito mais detalhe, o que acontece na máquina. Com ele, a data de criação alterada aparece no evento 2, e o arquivo apagado, no 23 e no 26. E ele mostra também o disfarce. Olha que interessante: o `svchost.exe` é um programa legítimo do Windows, e a casa dele é a pasta System32. Se aparece um `svchost.exe` rodando de outra pasta, é um impostor. É como alguém com o crachá certo entrando pela porta errada. E o quadro azul resume as duas defesas que deixam tudo isso caro para o atacante: encaminhar os logs para fora da máquina na hora e ligar a proteção contra adulteração. Bom, a tabela diz que o rastro existe. Será que a gente encontra esses rastros no SIEM da Tatame?"

**Slide 7 — Laboratório: a caça aos rastros no Wazuh (8:05–10:00)**
Objetivo: encontrar no SIEM o rastro de cada técnica de evasão do exercício.
Na tela:
1. Ao abrir o slide, a busca "1. Log de auditoria apagado (1102)" já roda sozinha; ler o resultado.
2. Clicar em "2. Agente EDR sem heartbeat".
3. Clicar em "3. Serviço de segurança parado (7036)".
4. Clicar em "4. Data de criação alterada (Sysmon 2)".
5. Clicar em "5. SRV-ERP-01, 14h40 – 15h30".
Fala: "Este console imita o Wazuh, que a gente vai estudar a fundo na Unidade 3. Lá no alto fica a consulta, o texto que filtra os eventos. Ela é escrita em DQL, de Dashboards Query Language, a linguagem de consulta do painel. A receita é sempre a mesma: o nome do campo, dois-pontos e o valor que a gente procura. Lê a primeira comigo: canal igual a *Security* e número do evento igual a 1102. Canal é o nome do log de onde o evento veio. Traduzindo: 'me mostre os eventos 1102 do log de Segurança'. E volta um único evento: às 14h10, no `SRV-ARQ-01`, com a conta que fez a limpeza e nível alto. Esse tinha regra e virou alerta. Agora a busca 2, que lista as lacunas de *heartbeat* acima de 10 minutos. São duas. O `NB-FIN-031`, um notebook do financeiro, ficou 55 minutos fora. Assusta? Olha a coluna 'explicação': foi um reinício planejado, o evento 1074. Tudo certo com ele. Já o `SRV-ERP-01`, o servidor do sistema de gestão, ficou 38 minutos fora, e sem explicação nenhuma. A busca 3 filtra os eventos 7036 e 7040 desse servidor, e a tabela conta a história em três linhas. Alguém mudou o início do agente para desabilitado. O agente parou. E, às 15h26, ele voltou a rodar. A busca 4 é ruidosa. Isso quer dizer que ela traz muita coisa normal no meio. Instaladores mudam datas o tempo todo; é o caso do `msiexec.exe`, o instalador do Windows, na primeira linha. O que destoa é a segunda: um programa rodando da pasta pública e recuando para 2024 a data de um arquivo criado hoje. Arquivo novo com certidão antiga. Por fim, a busca 5 junta tudo numa linha do tempo. Repara na coluna 'alerta?': ela diz 'não' quatro vezes."
Atenção: os dados são fictícios e o Wazuh é simulado; a nota escura abaixo de cada tabela resume a leitura e pode ser lida em voz alta.
Conclusão: "Os rastros estavam no SIEM o tempo todo. Só que apenas dois tinham regra."
[Tela: gravação do laboratório do slide 7.]

**Slide 8 — Laboratório: sem o EDR, o SOC fica cego (10:00–12:05)**
Objetivo: medir, na plataforma, o que deixa de ser visto quando o agente EDR para.
Na tela:
1. A plataforma abre na aba *Telemetria*, já reiniciada. Desmarcar "EDR dos notebooks e servidores".
2. No topo, trocar a velocidade para "1 s = 1 min".
3. Abrir *Cenários* e, no cartão "Emulação do Grupo Cobalto Austral", clicar em "Iniciar cenário". Esperar o último passo, cerca de 15 segundos.
4. Ler os indicadores abaixo da linha do tempo: 1 detectado, 4 não detectados, 3 vistos sem alerta.
5. Voltar a *Telemetria* e marcar de novo "EDR dos notebooks e servidores".
6. Em *Cenários*, clicar em "Repetir com as fontes e regras atuais" e esperar o fim.
Fala: "E esses 38 minutos sem EDR, custam o quê? Vamos medir. Esta é a plataforma da disciplina, o simulador da Rede Tatame. A aba Telemetria lista as fontes de dados que o SOC recebe. A palavra telemetria quer dizer medição a distância: são os dados que as máquinas mandam sozinhas para a central. As regras de detecção, numeradas de R1 a R13, dependem dessas fontes: sem a fonte, a regra não tem o que ler. É como um alarme sem sensor na porta. Eu vou desmarcar a fonte EDR. É o nosso jeito de simular, aqui, a técnica T1685: o agente parou. Troco a velocidade, vou em Cenários e inicio a emulação do Cobalto Austral. Agora olha os ícones da primeira rodada. O login na VPN é detectado pela regra R11. VPN quer dizer Virtual Private Network, rede privada virtual: é o túnel protegido por onde os funcionários acessam a rede da sede estando fora dela. Por quê? Porque ela usa outra fonte, a auditoria de identidade, que é o registro de quem fez login. Só que dois passos graves aparecem com o X vermelho, 'não detectado'. Um é a leitura da memória do LSASS. O nome é comprido: Local Security Authority Subsystem Service, o serviço da autoridade de segurança local. É o processo do Windows que confere os *logins* e guarda na memória as credenciais, como as senhas, de quem está conectado. O outro é a exclusão das cópias de sombra, os *backups* automáticos do Windows. As regras que pegariam esses dois passos, a R6 e a R7, dependem justamente do EDR. E o último passo é o impacto consumado. Os indicadores resumem: 1 detectado, 4 não detectados. Agora eu volto à Telemetria, religo o EDR e repito o cenário com as mesmas regras. Olha a diferença: as duas linhas viram 'detectado', e o contador passa para 3 detectados e 2 não detectados. Mesmas regras, mesmo ataque. A única coisa que mudou foi o vigia estar acordado."
Atenção: não use o botão "Reiniciar" do topo entre as duas rodadas, porque ele volta as fontes ao padrão. Os alertas levam alguns segundos para aparecer depois do passo; espere o ícone mudar da lupa para ✅. Se o SOC mostrar um alerta da R11 sobre a conta `svc-backup`, ele é benigno e não faz parte do cenário.
Conclusão: "Com o agente parado, o que vem depois deixa de ser visto. Por isso a ausência de *heartbeat* precisa virar alerta."
[Tela: gravação do laboratório do slide 8.]

**Slide 9 — O que vale em evasão num exercício autorizado (12:05–13:10)**
Fala: "Agora, uma pausa importante. Tudo isso aconteceu num exercício, então tinha regra para tudo. A evasão só entra para medir a detecção, técnica por técnica, e é combinada com o White Team, a equipe branca, que arbitra e controla o exercício. É o juiz da partida. Na Tatame, a carta assinada por Marina Prado, a CISO, permitia. CISO vem de Chief Information Security Officer, a diretora de segurança da informação, que responde pela segurança da empresa inteira. Essa carta permitia parar o EDR em dois servidores por até 40 minutos. O Red Team religou às 15h26, dentro do prazo. O log só podia ser limpo depois de confirmado o encaminhamento ao SIEM. Ou seja, primeiro garantir que a cópia existe; só depois apagar. E existe uma palavra de segurança, 'LARANJA': se alguém falar, tudo para na hora, porque há risco real. O quadro azul traz o ponto central: no fim do exercício, limpar rastros quer dizer remover o que o Red Team criou. Nenhum registro de auditoria é apagado."

**Slide 10 — Antes do código: onde achar e como instalar (13:10–13:50)**
Fala: "Para o próximo laboratório, você precisa de duas coisas. O VS Code, que é o Visual Studio Code, o editor onde a gente escreve e roda o programa, com a extensão Python da Microsoft. E o Python 3.12, baixado de python.org. O *script*, que é o nosso programa de hoje, usa só os módulos `csv` e `json`. Módulo é uma caixa de ferramentas pronta que o programa pega emprestada. Os dois fazem parte da biblioteca padrão, ou seja, já vêm junto com o Python. E fica uma dica de segurança: se algum tutorial mandar instalar 'csv' pelo `pip`, o instalador de pacotes, desconfie. Pacote com nome de módulo padrão é golpe conhecido."

**Slide 11 — Laboratório: lacunas de telemetria e sinais de evasão (13:50–16:35)**
Objetivo: achar, com um script de caça, o silêncio do EDR e os sinais de evasão que nenhuma regra mostrou.
Na tela:
1. O VS Code ocupa o slide inteiro, como no meu computador. O roteiro do laboratório abre com a tecla G ou com o botão "☰ Roteiro", na barra de status; deixar fechado durante a gravação.
2. Clicar em "⬇ Preparar o ambiente" e esperar o botão mudar para "✓ Ambiente pronto".
3. No explorador, abrir `sessoes_edr.csv` e depois `eventos.jsonl`.
4. Voltar a `lacunas.py` e mostrar as linhas destacadas.
5. Clicar em "▶ Procurar lacunas".
Fala: "Vamos com calma, um passo de cada vez. Clico em preparar o ambiente, e ele roda quatro comandos. O primeiro confere a versão do Python. O segundo cria o ambiente virtual `.venv`, uma cópia isolada do Python só para este projeto. Assim, o que a gente instala aqui não bagunça o resto do computador. O terceiro ativa esse ambiente, e repara que aparece `(.venv)` no começo da linha de comando. O quarto, `pip list`, mostra só o `pip`, porque não há nada para instalar. Agora os dados. O `sessoes_edr.csv` é um arquivo CSV, de *comma-separated values*, valores separados por vírgula. É uma tabela em texto, como uma planilha bem simples, exportada do console do EDR. Cada linha é um período em que o agente esteve conectado. Olha o `SRV-ERP-01`: ele tem duas linhas, uma até 14h48 e outra a partir de 15h26. O buraco entre elas é exatamente o que a gente procura. Já o `eventos.jsonl` traz os eventos que o Wazuh recebeu, um por linha, cada um com hora, máquina, canal e número. O JSON do nome vem de JavaScript Object Notation, um jeito padronizado de escrever dados com nomes e valores. E o L do fim é de *lines*, linhas: cada linha é um registro completo. Volto ao script, e a gente lê de cima para baixo. O `LIMITE` vale 10: dez minutos sem contato já contam como lacuna. O `SINAIS` é um dicionário, uma tabela de consulta. Você entrega um par, canal e número do evento, e ele devolve a técnica correspondente. Depois vem o primeiro laço. Laço é um trecho que se repete, aqui uma vez para cada máquina. Ele põe as sessões em ordem e compara o fim de uma com o início da seguinte. A linha destacada é a do `gap`, que em inglês quer dizer vão, buraco. É a nossa lacuna: início da sessão seguinte menos fim da anterior, em minutos. Passou do limite? Então as linhas seguintes procuram uma justificativa: um evento 1074, de reinício planejado, até cinco minutos antes. O segundo laço percorre os eventos, um por um, e consulta o dicionário. E ele trata um caso especial, nas duas últimas linhas destacadas: `svchost.exe` fora da System32, o impostor que a gente viu na tabela. Clico em 'Procurar lacunas' e leio a saída de cima para baixo. O notebook do financeiro tem lacuna, mas explicada. O `SRV-ERP-01` tem 38 minutos sem explicação, em vermelho. Depois vêm oito sinais, em dois servidores; os amarelos são os que nenhuma regra transformou em alerta. E a última linha, das 15h26, é o agente voltando, o que fecha a lacuna."
Atenção: a preparação do ambiente é simulada e leva cerca de 10 segundos. O botão "⌨ Digitar ao vivo" redigita o arquivo aberto, se quiser mostrar o código sendo escrito.
Conclusão: "A lacuna sem explicação é o achado que nenhuma regra mostrou, e ela vira regra na Unidade 3."
[Tela: gravação do laboratório do slide 11.]

**Slide 12 — Limpeza legítima: remover o que criou e provar que removeu (16:35–17:35)**
Fala: "Agora vem o outro sentido de limpar rastros, o sentido bom. Pensa numa equipe de filmagem que usou a sua casa: no fim, ela precisa levar embora tudo o que trouxe e provar que não ficou nada. Durante toda a operação, o Red Team mantém um inventário, uma lista de tudo o que criou: cada conta, tarefa agendada, serviço, chave de registro e arquivo. Cada item desses é um artefato, e todos levam no nome o código do exercício, `RT-APR2291`. Assim ninguém confunde com outra coisa. No fim da janela, a equipe remove tudo e registra como removeu. O Blue Team confere item a item, com uma varredura própria. E o White Team só fecha o exercício quando as pendências zeram e as credenciais usadas foram trocadas. Repara na frase de baixo, que é séria: se aparecer um artefato fora do inventário, ele deixa de ser assunto do exercício e vira suspeita de incidente real. E depois de limpar, como a equipe conta essa história?"

**Slide 13 — O relatório de Red Team serve a dois públicos (17:35–18:15)**
Fala: "Com o relatório, que fala com dois públicos e tem seis partes. O sumário executivo é uma página em linguagem de negócio, para a diretoria. A narrativa do ataque conta o caminho, da Aula 5 à Aula 8. Os achados vêm cada um com a técnica do ATT&CK, aquele catálogo da MITRE, para todo mundo falar a mesma língua. Depois, a análise do que foi e do que não foi detectado. A situação da limpeza. E as recomendações, cada uma com um dono, porque recomendação sem dono ninguém executa. E é a linha do tempo que permite ao Blue Team comparar, minuto a minuto, o ataque com os registros."

**Slide 14 — Antes do código: o que falta instalar para gerar o relatório (18:15–19:10)**
Fala: "O segundo laboratório lê um arquivo YAML. O nome é uma brincadeira dos criadores: YAML Ain't Markup Language, algo como 'YAML não é linguagem de marcação'. O que importa é o que ele é: um formato de texto para guardar dados organizados, bem fácil de ler, em que o recuo de cada linha mostra o que pertence a quê. Só que o Python não lê YAML sozinho. Ele precisa de um pacote de terceiros, ou seja, feito por outra equipe e baixado da internet, o PyYAML. E aqui tem uma pegadinha. No código está escrito `import yaml`, mas o pacote se chama PyYAML. Quem confirma isso é a documentação do projeto. Instalar pelo palpite é o caminho para baixar um pacote falso de nome parecido. Outro cuidado: a versão fica fixada no arquivo `requirements.txt`, a lista de pacotes do projeto, com dois sinais de igual. Assim todo mundo instala exatamente a mesma."

**Slide 15 — Laboratório: relatório da evasão e conferência da limpeza (19:10–20:45)**
Objetivo: gerar a seção de evasão e limpeza do relatório a partir do registro da operação.
Na tela:
1. Clicar em "⬇ Preparar o ambiente" e esperar "✓ Ambiente pronto".
2. Com o `operacao.yaml` aberto, mostrar as linhas destacadas.
3. Abrir `gerar_relatorio.py`.
4. Clicar em "▶ Gerar relatório"; ao terminar, o editor abre o `relatorio.md`.
Fala: "Desta vez, a preparação instala um pacote de verdade. O comando é `pip install -r requirements.txt`. O `-r` manda o `pip` ler a lista que está no arquivo. Ele baixa o PyYAML 6.0.3, e o `pip list` confirma que o pacote está lá. Agora o `operacao.yaml`, o registro da operação. Ele tem duas listas. Em `evasao` estão as seis técnicas da tarde, cada uma com hora, código, nome e um campo `detectada`. Esse campo vale *true*, verdadeiro, ou *false*, falso. A linha destacada é a parada do EDR no `SRV-ERP-01`, com `detectada: false`. São os nossos 38 minutos. Em `artefatos` estão os 12 itens do inventário. A linha destacada é a conta `tst.local01`. Segundo o Red Team, ela foi removida. Mas olha o campo `conferido: false`: o Blue Team ainda não confirmou. Abro o script, e três linhas fazem o trabalho. A `detectadas` percorre as técnicas e guarda só as que foram vistas. A `taxa` divide essa quantidade pelo total. E a `pendentes` separa os artefatos que não estão, ao mesmo tempo, removidos e conferidos. Precisa das duas coisas para sair da lista. Clico em 'Gerar relatório' e leio a saída, linha por linha. Seis técnicas, duas detectadas, 33%. As quatro lacunas aparecem em vermelho. 11 de 12 artefatos conferidos. E a pendência da conta `tst.local01`, que volta ao White Team. O `relatorio.md`, um arquivo de texto com formatação simples, traz a mesma informação em tabela, pronta para entrar no documento final."
Atenção: o relatório gerado é o rascunho de uma seção; o documento completo da operação junta as quatro aulas da unidade.
Conclusão: "O exercício só termina quando a pendência zera, e o relatório já mostra o que a defesa não viu."
[Tela: gravação do laboratório do slide 15.]

**Slide 16 — Exemplo numérico (20:45–21:10)**
Fala: "Vamos fazer as contas da tarde. 15h26 menos 14h48 dá 38 minutos de lacuna. E se existisse uma regra de 10 minutos sem *heartbeat*? O alerta sairia às 14h58, e o tempo cego cairia 28 dos 38 minutos, cerca de 74%. A detecção da evasão foi de 2 em 6, ou 33%. E a limpeza conferida, 11 de 12, cerca de 92%."

**Slide 17 — O que você verá na próxima unidade (21:10–21:40)**
Fala: "E o que vem depois? Na Unidade 3, a gente troca a camisa vermelha pela azul. Cada rastro que apareceu nesta unidade vira matéria-prima da defesa. Começamos pela arquitetura de monitoramento, com logs, SIEM, aquela central de registros, e telemetria de *endpoints*, que são os computadores e servidores na ponta da rede. Depois vem a detecção por assinaturas, comportamento e regras. Em seguida, a caça a ameaças. E, por fim, o *hardening*, o endurecimento das configurações para reduzir a superfície de ataque."
[Take de apoio: analista diante de painéis de monitoramento — Envato, "cyber security analyst dashboard".]

**Slide 18 — De volta ao problema (21:40–22:20)**
Fala: "Voltando à pergunta lá do começo. O diagrama e o Wazuh mostraram que os eventos de log apagado, de serviço parado e de data alterada chegaram ao SIEM, porque os logs saem da máquina na hora. A plataforma e o script mostraram o que some sem o EDR e acharam os 38 minutos sem explicação. O relatório conferiu 11 dos 12 artefatos. Então, a resposta. O Blue Team enxerga a evasão pelo rastro que ela mesma gera, desde que os logs sejam encaminhados e alguém procure o silêncio. E o Red Team encerra o exercício removendo o que criou e entregando o inventário para conferência, sem apagar nenhum registro."

**Slides 19 a 21 — Pontos-chave, referências e encerramento (22:20–22:30)**
Fala: "Com isso, a gente fecha a Unidade 2 e a parte ofensiva da disciplina. Na próxima aula, a Aula 9, começamos a montar a arquitetura de monitoramento da Rede Tatame. Até lá!"
[Slides: pontos-chave e referências ficam disponíveis no material.]

## Quiz não avaliativo

### Questão 1 (verdadeiro ou falso)

Uma vulnerabilidade com nota CVSS 9,8 deve sempre ser testada e corrigida antes de uma vulnerabilidade com nota CVSS 7,5, pois a nota CVSS expressa o risco que cada falha representa para a organização.

( ) Verdadeiro  
(X) Falso

### Questão 2 (múltipla escolha)

Durante um exercício autorizado, o SIEM recebe, às 14h05, um evento 1102 do log de Segurança do servidor SRV-ARQ-01. Até as 14h04, o servidor enviava eventos normalmente. O que esse registro indica e por que o SOC ainda consegue vê-lo?

a) Indica uma falha de disco, e o SOC só o vê porque o servidor foi reiniciado.  
b) Indica um *login* bem-sucedido de administrador, registrado normalmente pelo Windows.  
*c) Indica que o log de auditoria foi apagado (técnica T1685.005, *Clear Windows Event Logs*), e o SOC o vê porque os eventos já tinham sido encaminhados para fora da máquina.  
d) Indica que o antivírus foi atualizado, e o SOC o vê porque o EDR gera o evento 1102 a cada atualização.

### Feedback

**Questão 1 — Falso.** A nota-base do CVSS mede a severidade técnica da falha, e não o risco. A priorização por risco também considera a probabilidade de exploração (EPSS), a exploração confirmada (catálogo KEV da CISA) e a exposição e a criticidade do ativo. Uma falha 7,5 em um portal exposto à internet, presente no KEV e com EPSS alto, pode ser muito mais urgente do que uma falha 9,8 em um servidor interno isolado.

**Questão 2 — Alternativa c.** O evento 1102 ("*The audit log was cleared*") é gerado pelo próprio Windows quando alguém apaga o log de Segurança, técnica que, desde a versão 19 do ATT&CK (abril de 2026), fica na tática Enfraquecimento de defesas (*Defense Impairment*, TA0112) como T1685.005; materiais anteriores a classificam como T1070.001, na antiga *Defense Evasion*. Apagar o log local não apaga o que já foi encaminhado ao SIEM, por isso o encaminhamento dos registros para fora da máquina é uma das defesas mais simples contra essa técnica. As demais alternativas atribuem ao evento significados que ele não tem.

## Material complementar

### Direto da fonte (livro da Biblioteca Virtual)

- **Texto provocativo:** Por que um invasor gastaria semanas procurando uma falha técnica se pode simplesmente pedir a senha a alguém? Escrito por profissionais brasileiros de segurança ofensiva, o capítulo indicado mostra como pretexto, urgência e autoridade são explorados em ataques de engenharia social, e como um *red team* autorizado reproduz essas técnicas de forma ética para medir a resiliência das pessoas e dos processos. É leitura essencial para entender o *phishing* como vetor de acesso inicial e planejar simulações com responsabilidade.
- **Nome do livro:** SOARES, Cleber; FRANCO, Deivison Pinheiro; SANTOS, Joas Antonio dos. *Introdução à segurança ofensiva*: uma abordagem para pentesters e red teams. Rio de Janeiro: Brasport, 2023. *E-book*.
- **Capítulo:** 3 — Técnicas de engenharia social
- **Link de acesso:** <https://plataforma.bvirtual.com.br/Acervo/Publicacao/213767>
- **Aula em que entra:** Aula 6

### Para mergulhar no assunto (saiba mais)

- **Texto provocativo:** Em 2016, três pesquisadores subiram ao palco da DEF CON e mostraram que, em muitas empresas, o caminho de um usuário comum até o controle total do domínio é uma questão de teoria dos grafos. A palestra apresentou o BloodHound e mudou a forma como Red Teams e Blue Teams enxergam o Active Directory. Assista e pense: quantos caminhos desses existem na rede em que você trabalha?
- **Indicação:** ROBBINS, Andy; VAZARKAR, Rohan; SCHROEDER, Will. *Six degrees of domain admin*: using graph theory to accelerate red team operations. Palestra apresentada na DEF CON 24, Las Vegas, 6 ago. 2016. Vídeo gratuito no canal oficial da DEF CON no YouTube: <https://www.youtube.com/watch?v=wP8ZCczC1OU>.
- **Links complementares:** guia de referência do Nmap, do próprio projeto — <https://nmap.org/book/man.html> (Aula 5); catálogo KEV da CISA — <https://www.cisa.gov/known-exploited-vulnerabilities-catalog> (Aula 6); táticas Furtividade (*Stealth*, TA0005) e Enfraquecimento de defesas (*Defense Impairment*, TA0112) no MITRE ATT&CK, que substituíram a antiga *Defense Evasion* na versão 19 — <https://attack.mitre.org/tactics/TA0005/> e <https://attack.mitre.org/tactics/TA0112/> (Aula 8).
- **Aula em que entra:** Aula 7 (links complementares: Aulas 5, 6 e 8)

### Podcast (curadoria, até 45 min)

- **Texto provocativo:** Se uma voz idêntica à do seu diretor ligasse pedindo um Pix urgente, você desconfiaria? Neste episódio de cerca de 20 minutos, o pesquisador Daniel Barbosa, da ESET Brasil, mostra como a inteligência artificial tornou a engenharia social mais convincente, com vozes e vídeos falsos, e por que urgência e autoridade continuam sendo os gatilhos centrais dos golpes. Ouça pensando no *phishing* como vetor de acesso inicial da Aula 6: quais pistas ainda funcionam quando a isca é quase perfeita?
- **Nome do podcast:** Podcast Canaltech
- **Nome do episódio:** Golpes com IA e fraudes no Pix: como funcionam os crimes digitais em 2026 (7 jan. 2026)
- **Link:** <https://canaltech.com.br/podcast/podcast-canaltech/golpes-com-ia-e-fraudes-no-pix-como-funcionam-os-crimes-digitais-em-2026-6287/> (também no Spotify, Apple Podcasts e Deezer)
- **Aula em que entra:** Aula 6

### Artigo científico

- **Texto provocativo:** Se a sua simulação de *phishing* teve 2% de cliques, isso é uma boa notícia ou apenas sinal de que a isca era fácil demais? Pesquisadoras do NIST propõem um método para classificar a dificuldade de uma mensagem de *phishing* a partir das pistas que ela contém e do quanto o pretexto se encaixa na rotina do público. O artigo ajuda a interpretar com mais honestidade o resultado de um teste de acesso inicial por engenharia social.
- **Link:** <https://academic.oup.com/cybersecurity/article/6/1/tyaa009/5905453> (acesso aberto; DOI: <https://doi.org/10.1093/cybsec/tyaa009>)
- **Aula em que entra:** Aula 6
- **Referência ABNT:** STEVES, Michelle; GREENE, Kristen; THEOFANOS, Mary. Categorizing human phishing difficulty: a Phish Scale. *Journal of Cybersecurity*, v. 6, n. 1, tyaa009, 2020. DOI: 10.1093/cybsec/tyaa009.
