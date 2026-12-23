# Roteiros Estendidos (17–20 minutos) — Unidade 4: Painéis, Integração com BIM e Gestão de Riscos

- **Disciplina:** Drones e Sensores IoT no Monitoramento de Obras
- **Conteudista:** Afonso Cesar Lelis Brandão
- **Videoaulas:** 13 a 16
- **Formato:** roteiro de narração **integral** — o texto em citação (>) é a fala completa. **Esta é a versão a gravar.** Duração-alvo: **17 a 20 minutos** por aula (cerca de 2.400 a 2.800 palavras faladas, a uns 140 palavras/min, já contando as pausas curtas das demonstrações). Os roteiros curtos de `unidade_4.md` são só um guia da sequência.

> **Como usar:** leia as falas em citação na ordem. As marcações **[TELA]** indicam o slide no ar naquele momento, pelo número no deck da aula (`slides/aulaN.html`), na mesma ordem dos slides. Quando a fala manda clicar, o efeito descrito aparece na tela em poucos segundos; tabelas e listas dos slides **não** são lidas item a item: a fala comenta o essencial e o aluno lê o resto na tela. Nos slides interativos, o trecho **Na tela (passo a passo do que clicar, na ordem)** diz qual controle operar, com o rótulo exato que aparece no slide, e em que ponto da fala.

---

## Roteiro da Videoaula 13 — "37 alarmes num fim de semana: por que a equipe parou de ouvir o painel?"

**Aula 13 — Painéis de monitoramento, alertas e limites de alarme**

**Duração-alvo:** cerca de 19:20 (17 a 20 minutos).

### 1. Abertura (0:00 – 2:20)

**[TELA]** Slide 1 — capa; Slide 2 — sumário da aula; Slide 3 — o que você verá nesta unidade.

> "Bem-vinda e bem-vindo! Com esta aula a gente abre a Unidade 4, a última da disciplina, e o assunto são os painéis de monitoramento, os alertas e os limites de alarme. Pelo sumário, a gente parte de um problema bem real, passa pelo painel, pelos limites e pelo plano de ação, e termina no laboratório e na atividade. Até aqui você planejou o voo, processou as imagens, instalou sensores e fez as leituras chegarem por MQTT a um banco de séries temporais. Só que dado guardado não resolve nada, ele precisa virar decisão. Nesta unidade a gente vai montar painéis e alertas e integrar drones e sensores ao BIM e ao planejamento da obra. Depois vai usar a tecnologia a favor da segurança do trabalho, com a NR-18, e, para fechar, proteger o sistema e as pessoas, com LGPD e cibersegurança."

**[TELA]** Slide 4 — segunda-feira, 7h: 37 alarmes no fim de semana.

> "A cena de hoje é uma segunda-feira, sete da manhã, numa obra que tem sessenta sensores e gera milhares de leituras por dia. No fim de semana, o painel disparou 37 alarmes, e o engenheiro de plantão foi acordado várias vezes. Na segunda, a equipe vai conferir e descobre que 35 eram falsos. Era pico de interferência de rádio, sensor com bateria fraca mandando lixo e o sol da tarde batendo numa escora metálica e dilatando o aço. Na primeira semana, todo mundo corre. Na segunda semana, corre menos, e na terceira o pessoal já ignora o celular à noite. É a velha história do menino que gritava 'lobo', e é nessa hora que um dos alarmes é real. Esse fenômeno se chama fadiga de alarmes. Ele é bem conhecido em hospitais e na indústria de processo, e chega às obras junto com a IoT, a internet das coisas. Então a pergunta da aula é esta: como montar um painel que leve a equipe à decisão em vez de cansá-la?"

### 2. Do banco de séries ao painel (2:20 – 5:00)

**[TELA]** Slide 5 — a pilha: sensor, MQTT, Node-RED, InfluxDB e Grafana.

> "Na Aula 12 a gente parou aqui. O sensor mede, o datalogger ou o ESP32 publica a leitura por MQTT, o Node-RED trata e encaminha, e o InfluxDB guarda a série temporal. Falta a última camada, a vitrine, que é a visualização. A ferramenta mais usada para isso, em obras e em muitos outros setores, é o Grafana, um software de código aberto que se conecta ao banco como uma fonte de dados, em inglês data source, consulta um intervalo de tempo e desenha painéis. Um conjunto de painéis forma um dashboard. Só que o Grafana não guarda o dado. Ele trabalha como um garçom, que vai até a cozinha buscar o prato toda vez que a tela é atualizada, e por isso o pedido, que é a consulta, precisa ser bem feito."

**[TELA]** Slide 6 — captura de um dashboard do Grafana e os quatro tipos de painel.

> "Na tela está um dashboard típico do Grafana, com fundo escuro, números grandes no alto e gráficos de série temporal embaixo. Para o monitoramento de obras, quatro tipos de painel resolvem quase tudo. O primeiro é a série temporal, a curva de cada instrumento ao longo do tempo, com os limites desenhados como faixas coloridas, que no Grafana se chamam thresholds. O segundo é o valor único ou o mostrador, o stat e o gauge, com a última leitura pintada de verde, amarelo, laranja ou vermelho, como um semáforo. O terceiro é a linha do tempo de estados, a state timeline, que mostra em que horários cada sensor esteve em cada nível. E o quarto é a planta ou o mapa, com os instrumentos posicionados sobre a planta da obra, ou até sobre o ortomosaico que o drone gerou na Unidade 2, cada um colorido pelo seu estado."

> "Dois recursos ajudam no dia a dia. As variáveis de painel, como sensor ou frente de serviço, deixam você trocar de instrumento num menu, sem duplicar telas. O outro é a agregação. Um piezômetro lido a cada 15 minutos gera quase cem pontos por dia, e sessenta sensores ao longo de um ano dão milhões de pontos. O painel não precisa desenhar todos. A consulta pede a média horária ou o máximo diário, e o dado bruto continua guardado no banco para quem precisar dele."

### 3. O que um bom painel mostra (5:00 – 7:00)

**[TELA]** Slide 7 — as três perguntas do painel operacional.

> "Para saber se um painel é bom, eu uso o teste dos dez segundos. Nesse tempo, o painel precisa responder a três perguntas: se algo está fora do normal, onde, e se está piorando. Se o engenheiro precisa abrir cinco abas e fazer conta de cabeça para responder, o painel falhou. Para isso, ele mostra a planta com o status de cada instrumento, as séries com os limites desenhados e a velocidade, em milímetros por dia, por exemplo. Ele traz ainda uma lista de alertas com reconhecimento, ou seja, quem viu, quando viu e o que fez."

**[TELA]** Slide 8 — o sensor mudo: saúde dos instrumentos (painel do Edifício Aurora, fictício).

Na tela (passo a passo do que clicar, na ordem):
1. O painel abre com o relógio "Edifício Aurora (fictício) · 14:00" andando (1 s = 10 min), os seis instrumentos verdes na planta (o FIS-05 em cinza, "manutenção") e o indicador "INC-01: verde, transmitindo".
2. Na fala "Pense no inclinômetro que parou de mandar dados": clicar em "Romper o cabo". A série "INC-01 · deslocamento a 6,5 m (mm)" para e ganha a faixa "sem leituras", mas o ponto INC-01 da planta continua verde e o indicador passa a "INC-01 no painel: verde · sem leitura há 10 min", 20 min, 30 min…
3. Na fala "Sensor mudo não é sensor verde": clicar em "Regra de sensor mudo: desligada" (o botão passa a "Regra de sensor mudo: ligada"). O ponto INC-01 fica lilás com um "?", o indicador mostra "INC-01: SEM DADOS · estado desconhecido", a coluna "última leitura" da tabela "Saúde dos sensores" fica destacada e o "Registro de alarmes" ganha a linha "INC-01 · SEM DADOS há … · NOVO · plantão avisado".
4. Para repetir a demonstração, clicar em "↺".

> "Tem um item que quase todo painel esquece, a saúde dos sensores, com a bateria, a intensidade do sinal e, principalmente, a hora da última leitura. Pense no inclinômetro que parou de mandar dados ontem à tarde. Se o painel mostra a última leitura recebida, o ponto continua verde, bonito, só que ninguém sabe o que está acontecendo com aquela parede. Sensor mudo não é sensor verde. Ele está num estado desconhecido e precisa de alerta próprio. Quando eu ligo essa regra, dá para ver o painel mudar. Às vezes, o sensor parou justamente porque a estrutura se moveu e rompeu o cabo."

> "Falta um cuidado com o público do painel. O painel operacional, o da equipe de instrumentação, é detalhado e em tempo real. O painel gerencial, o da diretoria, resume tendências, pendências e indicadores de avanço, e esses indicadores a gente vai ver na próxima aula. Evite os vícios clássicos: gráfico sem limite desenhado, eixo cortado que transforma meio milímetro numa montanha, arco-íris de cores e, o pior de todos, alerta sem dono. E quem decide onde fica o limite?"

### 4. Limites de atenção, alerta e alarme (7:00 – 8:50)

**[TELA]** Slide 9 — de onde vêm os limites; os três níveis.

> "O limite vem do projeto, porque foi o projetista que calculou quanto a cortina pode deslocar, quanto o edifício vizinho pode recalcar e que esforço o tirante aguenta. Vem também de normas, da retroanálise de obras parecidas e da sensibilidade de quem está ao lado, já que um casarão tombado tolera muito menos que um galpão novo. Com esse valor admissível na mão, a prática é escalonar três níveis acima do normal, como degraus de uma escada. Na atenção, o comportamento saiu do esperado, mas está longe do limite. No alerta, a leitura está chegando perto do admissível, e as medidas preventivas entram em curso. No alarme, ela chegou ao valor que exige intervenção imediata, ainda com margem em relação ao estado-limite. A ideia é que cada degrau dê tempo para o próximo."

**[TELA]** Slide 10 — foto: os prédios inclinados de Santos.

> "Cada nível se define por valor e por velocidade. Na foto está um dos prédios inclinados da orla de Santos, no litoral paulista. São edifícios com fundação rasa sobre camadas de argila mole, que recalcaram de forma diferencial ao longo de décadas, ou seja, um lado afundou mais que o outro. O recalque diferencial é lento, e uma leitura isolada não diz quase nada. A tendência aparece na série longa, com limites claros. Um recalque pequeno que está acelerando preocupa mais do que um recalque grande que já estabilizou. Com a febre é parecido, porque além do número no termômetro importa saber se ela está subindo. Por isso o nível de atenção tem dois gatilhos, um valor, em milímetros, e uma velocidade, em milímetros por dia."

### 5. O plano de ação por gatilhos (8:50 – 10:10)

**[TELA]** Slide 11 — a tabela TARP: nível, gatilho, ação, quem e prazo.

> "Um limite sem ação definida não serve para nada. Por isso os níveis se organizam num plano de ação por gatilhos, em inglês trigger action response plan, o TARP. Ele é um anexo do plano de monitoramento e diz, para cada nível, o que acontece, quem faz e em quanto tempo. O exemplo da tela é para o topo de uma cortina de contenção, com valores ilustrativos. No verde, abaixo de 10 milímetros e com menos de meio milímetro por dia, a obra segue a rotina. No amarelo, a atenção, a partir de 10 milímetros ou de meio milímetro por dia, a equipe aumenta a frequência de leitura, inspeciona e avisa o projetista, no mesmo dia. No laranja, o alerta, a partir de 14 milímetros ou de um milímetro por dia, ela prepara e inicia o reforço previsto e restringe a frente, em 24 horas. E no vermelho, o alarme, em 18 milímetros, paralisa a escavação na frente, executa a contingência e isola a área, imediatamente, sob o responsável técnico."

> "Cada linha dessa tabela tem um nome e um prazo. Quando o alerta chega às três da manhã, ninguém precisa decidir, de pijama, quem liga para quem, porque já está escrito. E aqueles 37 alarmes do fim de semana, como ficam?"

### 6. Fadiga de alarmes: persistência, histerese e incerteza (10:10 – 12:50)

**[TELA]** Slide 12 — o princípio da gestão de alarmes: todo alarme exige uma ação.

> "A indústria de processo, das refinarias e das plantas químicas, enfrentou esse problema há décadas e criou normas de gestão de alarmes, como a ANSI/ISA-18.2, equivalente à IEC 62682. O princípio central dessas normas serve para a obra: todo alarme deve exigir uma ação, e o que não exige é ruído e deve sair. Quatro técnicas resolvem a maior parte dos falsos alarmes."

**[TELA]** Slide 13 — simulação: histerese ligada e desligada. Clique em "Sem histerese" e depois em "Com histerese".

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o botão "Sem histerese" aceso e desenha as seis leituras do I-2, uma por segundo (9,8; 10,1; 9,9; 10,2; 9,9; 10,1), recomeçando a cada 9 segundos e meio; acima, os indicadores "Notificações" e "Leituras: n de 6 · sem histerese".
2. Na fala "Sem histerese, clico aqui": clicar em "Sem histerese" para a animação recomeçar. Aparecem as etiquetas "🔔 alerta" nas leituras 2, 4 e 6 e "✓ normalizado" nas leituras 3 e 5; ao fim, "Notificações: 5 (3 alertas, 2 normalizações)".
3. Na fala "Agora clico em com histerese": clicar em "Com histerese". Surge a linha tracejada "só sai abaixo de 9,5", a faixa "ATENÇÃO" vai da leitura 2 até a 6 e o indicador fecha em "Notificações: 1 (1 alerta, 0 normalizações)".

> "A primeira é a persistência, exigir que a condição dure um tempo mínimo, ou duas leituras seguidas, antes de notificar. No Grafana, isso se chama pending period. A segunda é a histerese, que está nessa simulação. O inclinômetro oscila em torno de 10 milímetros, com um ruído de uns três décimos, e as leituras vêm em 9,8, depois 10,1, depois 9,9, depois 10,2, de novo 9,9 e 10,1. Sem histerese, clico aqui, e cada vez que a leitura cruza os 10 para cima sai uma notificação de alerta, e cada vez que volta para baixo sai outra, de normalização. Os alertas saem nas leituras 2, 4 e 6 e as normalizações nas leituras 3 e 5. São três alertas e duas normalizações, ou seja, cinco notificações em seis leituras, e o celular do engenheiro não para. Agora clico em com histerese, e o nível entra em 10,0, mas só sai abaixo de 9,5. É a lógica do termostato da geladeira, que liga numa temperatura e só desliga em outra, para o motor não ficar ligando e desligando. O sensor entra em atenção na leitura de 10,1 e fica em atenção, então sai uma notificação só. O limite do projeto continua o mesmo, e o que mudou foi a regra de saída."

> "A terceira técnica é a confirmação, em que um segundo instrumento ou uma leitura manual confirma antes do alarme máximo, como a segunda opinião do médico. A quarta é a incerteza, a mesma regra de decisão da Aula 8, aplicada aos sensores da Aula 9. Se a leitura mais a incerteza alcança o limite, trate como atenção, e se a leitura menos a incerteza já passou do limite, o nível está confirmado. Entra aqui também a limpeza da série, da Aula 12, porque um pico espúrio que sobe seis milímetros e volta no dia seguinte não pode acordar ninguém."

### 7. Alertas no Grafana (12:50 – 14:30)

**[TELA]** Slide 14 — anatomia de uma regra de alerta no Grafana.

> "No Grafana Alerting, uma regra de alerta tem cinco partes. A primeira é a consulta, por exemplo, o máximo dos últimos 15 minutos do inclinômetro I-2. A segunda é a condição, como acima de 14 milímetros. A terceira é o intervalo de avaliação, digamos, a cada minuto. A quarta é o período pendente, em que a condição tem de se manter, por exemplo, por 30 minutos, que é a persistência. E a quinta são os rótulos, como severidade igual a alerta e frente igual a cortina norte. Os rótulos funcionam como o endereço no envelope, porque, pelas políticas de notificação, levam a mensagem ao ponto de contato certo. Pode ser o e-mail da equipe, um aplicativo de mensagens, um SMS ou o telefone de plantão. Existe ainda o silenciamento, para manutenção programada, que deve ter sempre hora para acabar, senão vira esquecimento."

**[TELA]** Slide 15 — foto: sala de controle do Centro de Operações Rio; a regra crítica na borda.

> "Essa é a sala de controle do Centro de Operações do Rio, com a parede de telas. A tela sozinha não salva ninguém, e eu peço dois cuidados. O primeiro é que a regra crítica, por exemplo, ligar a bomba reserva se o nível d'água subir, rode também na borda. A borda é o controlador do canteiro ou o Node-RED junto ao gateway, como você viu nas Aulas 10 e 12. O painel depende da internet, e a bomba não pode depender. O segundo é que o sistema precisa avisar quando para de receber dados. No Grafana, a regra tem um tratamento para ausência de dados, e é ele que você configura como alerta de sensor mudo."

### 8. Exemplo numérico (14:30 – 15:50)

**[TELA]** Slide 16 — calculadora: velocidade e tempo até o próximo nível.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: eles abrem com "Leitura atual do I-2" em 11,5 mm, "Velocidade" em 1,2 mm/dia, "Alarmes no fim de semana" em 37 e "Alarmes verdadeiros" em 2.
2. Na fala "Pelo valor, ele está em atenção": apontar "Pelo valor: atenção", "Pela velocidade: alerta" e o destaque "Nível do I-2: ALERTA".
3. Na fala "Quanto tempo até o alerta por valor?": apontar "Dias até 14 mm: 2,1 dias" e "Dias até 18 mm: 5,4 dias", com as duas barras.
4. Na fala "Mexo aqui na velocidade": arrastar "Velocidade" de 1,2 até 0,3 mm/dia. Muda para "Pela velocidade: normal", "Nível do I-2: ATENÇÃO", "Dias até 14 mm: 8,3 dias" e "Dias até 18 mm: 21,7 dias", e as barras crescem. Devolver a 1,2.
5. Na fala "E a última conta": apontar "Alarmes que exigiam ação: 5,4 %".

> "Vamos às contas. O inclinômetro I-2 está em 11,5 milímetros e sobe 1,2 milímetro por dia. Pelo valor, ele está em atenção, entre 10 e 14. Pela velocidade, como 1,2 é maior que 1, ele já está em alerta. Quanto tempo até o alerta por valor? Quatorze menos 11,5 dá 2,5, que dividido por 1,2 dá uns 2,1 dias. Até o alarme, dezoito menos 11,5 dá 6,5, que dividido por 1,2 dá 5,4 dias. Então o reforço do I-2 é preparado agora, e a frequência de leitura passa para a cada seis horas. Mexo aqui na velocidade, e se ela cair para 0,3 o prazo até os 14 milímetros passa de 2,1 para 8,3 dias, e o nível volta a ser só atenção. Nessa conta, quem define o nível é a velocidade."

> "E a última conta é a dos 37 alarmes, dos quais dois eram verdadeiros. Dois divididos por 37 dá 0,054, ou seja, só 5,4% dos alarmes exigiam ação. Em 19 de cada 20 vezes, o alarme era ruído, e é assim que a fadiga se instala. São esses 35 alarmes falsos que a persistência, a histerese e o alerta de saúde do sensor eliminam."

### 9. Laboratório: o fim de semana dos alarmes no simulador (15:50 – 17:50)

**[TELA]** Slide 17 — laboratório no simulador da obra Torre A, aberto na aba Alarmes (regras, notificações e o TARP dos inclinômetros).

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Alarmes": relógio em "07:00", indicador "Notificações: 0" e "Regras ligadas: 1 de 7" (só "Limite por velocidade" marcado; "Histerese" e "Persistência (2 leituras)" desmarcadas).
2. Na fala "Vou rodar o fim de semana": clicar na aba "Cenários" e, no cartão "37 alarmes num fim de semana" (velocidade 1 s = 1 h, duração 2,5 dias), em "Iniciar cenário". O relógio pula para "00:00" (sábado, 21/11; a data só aparece na coluna "Hora" das notificações) e o botão do topo passa a "Pausar".
3. Na fala "Volto à aba Alarmes": clicar na aba "Alarmes". A tabela "Notificações" se enche de linhas do I-2 ("atenção", "valor 10,… mm", seguida de "normal", "normalizou (9,… mm)") e do PZ-01 ("valor 7,0… m"). Quando o cenário termina, cerca de 60 segundos depois (o botão volta a "Iniciar"), apontar "Notificações no cenário: 44" e "Sensores em alerta ou alarme: 0".
4. Na fala "Agora eu ligo as duas regras": no painel "Regras", marcar "Histerese" e "Persistência (2 leituras)" (o indicador passa a "Regras ligadas: 3 de 7").
5. Na fala "E repito o cenário": clicar na aba "Cenários", em "Repetir este cenário" (na linha do tempo), e voltar à aba "Alarmes". Ao fim, "Notificações no cenário: 0" e a tabela mostra "Nenhuma notificação."; apontar o painel "TARP dos inclinômetros", embaixo.

Atenção: "Repetir este cenário" mantém as regras marcadas. Só com a "Histerese", o fim de semana ainda dá 34 notificações; com as duas regras, nenhuma. Ao sair e voltar a este slide, o simulador reinicia sozinho, com as duas regras desligadas.

> "Vamos para a Torre A, o simulador da disciplina. O painel está como num sistema recém-instalado, só com o limite por velocidade ligado. Vou rodar o fim de semana. É sábado, meia-noite, não tem ninguém na obra, e cada hora passa em um segundo. O I-2, o inclinômetro junto ao prédio antigo, está em uns 9,7 milímetros, oscilando com o ruído normal do instrumento, logo abaixo do nível de atenção, de 10. O piezômetro PZ-01 está em uns 6,85 metros, logo abaixo dos 7. Os dois estão na beirinha do limite."

> "Volto à aba Alarmes e a tabela está cheia de pares de atenção e normalizou, como pisca-pisca de Natal. Cada cruzamento do limite, para cima ou para baixo, vira uma notificação no celular do engenheiro. No fim são 44 notificações, 32 do I-2 e 12 do PZ-01, mais até que os 37 da nossa história. E quantas exigiam alguma ação? Nenhuma, porque nenhum sensor chegou sequer a alerta. Na segunda-feira, essa equipe já não confia no painel."

> "Agora eu ligo as duas regras. A histerese só deixa o I-2 sair da atenção abaixo de 9,5 milímetros, e o PZ-01 abaixo de 6,8 metros. A persistência só sobe de nível quando duas leituras seguidas confirmam. E repito o cenário, o mesmo fim de semana com o mesmo ruído, e saem zero notificações. O engenheiro dormiu. No TARP, embaixo, os limites continuam em 10, 14 e 18 milímetros, e o que mudou foi só a regra de notificação. Se o I-2 começar a subir de verdade, duas leituras acima de 10 bastam para o aviso chegar."

### 10. Atividade e encerramento (17:50 – 19:20)

**[TELA]** Slide 18 — atividade prática no Grafana.

> "Na atividade de hoje, abra o Grafana, instalado no seu computador ou na demonstração pública, em play.grafana.org. Monte um dashboard com três painéis. O primeiro é uma série temporal de um sensor, que pode ser simulado ou vir do InfluxDB da Aula 12, com as faixas de atenção, alerta e alarme. O segundo é um painel de valor colorido pelo nível, e o terceiro, um painel com a hora da última leitura. Depois, crie uma regra de alerta com período pendente e escreva a linha do TARP correspondente, com gatilho, ação, responsável e prazo."

**[TELA]** Slide 19 — pontos-chave.

> "Recapitulando, o Grafana consulta o banco de séries e mostra séries com limites, valor atual, estados e a planta. Os limites vêm do projeto, em atenção, alerta e alarme, por valor e por velocidade. O TARP dá a cada nível uma ação, um dono e um prazo. Persistência, histerese, confirmação e incerteza combatem a fadiga de alarmes, e sensor mudo também é alarme. E a regra crítica roda na borda."

**[TELA]** Slide 20 — encerramento.

> "O painel de hoje mostra o sensor. E o cronograma, o orçamento e o modelo da obra, onde ficam? Na próxima aula, a gente pendura drones e sensores no BIM e no planejamento e controle. Te espero na Aula 14!"

---

## Roteiro da Videoaula 14 — "O drone diz 41%, a planilha diz 62%: quem está certo?"

**Aula 14 — Integração dos dados com BIM e com o planejamento e controle de obras**

**Duração-alvo:** cerca de 18:50 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:40)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo! A aula de hoje é sobre a integração dos dados com o BIM e com o planejamento e controle de obras. Pelo sumário, a gente parte de uma reunião de obra que não fecha, passa pelo modelo, pelo cronograma e pelo custo, e termina no laboratório e na atividade. Na aula passada, o painel transformou leituras em alertas com dono. Hoje a gente sobe um degrau e liga o que os drones e os sensores medem ao modelo da obra e ao planejamento e controle. Esse controle reúne o cronograma, a medição de avanço, a curva S e o custo."

**[TELA]** Slide 3 — foto: "avanço físico de 62%, conforme o cronograma".

> "A cena é uma reunião mensal de obra. A gerenciadora projeta a planilha e anuncia: 'avanço físico de 62%, conforme o cronograma'. Todo mundo concorda com a cabeça. Só que o drone voou ontem, a nuvem de pontos está pronta, e os sensores mandam leitura a cada 15 minutos. Cadê tudo isso na reunião? O problema é que cada dado mora numa casa diferente, o drone numa pasta, os sensores numa plataforma, o cronograma numa planilha e o projeto num arquivo que ninguém abre na reunião. Aí ninguém consegue responder a duas perguntas simples. A primeira é se o que foi construído é o que deveria estar pronto nesta data. A segunda é quanto isso custou, comparado ao que foi feito. Guarde esse 62%, porque no fim desta aula você vai mostrar que ele não para em pé."

### 2. BIM: o modelo é informação (1:40 – 3:30)

**[TELA]** Slide 4 — CAD × BIM; foto de um modelo BIM.

> "Muita gente acha que BIM é desenho em 3D, e essa confusão eu quero desfazer logo. BIM, de Building Information Modeling, é modelagem da informação da construção, e a palavra que pesa aí é informação. No CAD, uma linha é uma linha, e o software não sabe que aquilo é um pilar. No BIM, cada elemento é um objeto, com geometria, propriedades e relações, como se cada peça da obra tivesse certidão de nascimento. Aquele retângulo é o pilar P12, de concreto C35, concretado em 14 de março, que pertence ao terceiro pavimento e apoia a viga V20. É essa a definição que você encontra no Manual de BIM, de Eastman e colegas, um dos livros da nossa bibliografia. No modelo da tela tem telhado, fachadas e estacionamento, e cada peça ali sabe o que é."

**[TELA]** Slide 5 — openBIM, IFC, GUID, IfcSensor e IfcTask.

> "Só que, numa obra real, cada equipe usa um software diferente. Como esses modelos conversam? Pelo openBIM, baseado no IFC, as Industry Foundation Classes. O IFC é um esquema aberto, mantido pela buildingSMART e normalizado como ISO 16739-1, e aberto quer dizer que não pertence a nenhum fabricante. Para a nossa disciplina, interessa que cada objeto do IFC tem um identificador global único, o GUID, que funciona como o CPF do elemento. É nesse identificador que a gente pendura tudo o que vem do canteiro. Existe até uma classe para instrumentos, o IfcSensor, e uma para atividades do cronograma, o IfcTask, ou seja, o sensor e o cronograma cabem dentro do modelo."

### 3. 4D, 5D e a lei (3:30 – 5:20)

**[TELA]** Slide 6 — as dimensões do BIM.

> "Esse quadro mostra as chamadas dimensões do BIM. O 3D é o modelo com informação. Quando eu ligo cada elemento a uma atividade do cronograma, eu ganho o 4D, em que o modelo cresce no tempo, como um filme da obra. Aí eu arrasto uma data e vejo o que deveria estar pronto naquele dia. Quando eu ligo também quantidades e custos, chego ao 5D, com orçamento, medição e fluxo de caixa extraídos do modelo. Depois do 5D, a numeração vira bagunça, e cada autor chama o 6D de uma coisa. Não se prenda ao número, porque o que interessa é o uso."

**[TELA]** Slide 7 — linha do tempo do Decreto nº 10.306/2020 e a ISO 19650.

> "E isso já é lei para muita obra no Brasil. A Estratégia BIM BR, do Decreto 9.983, de 2019, hoje está no Decreto 11.888, de 2024, que substituiu o anterior. O Decreto 10.306, de 2020, tornou o BIM obrigatório, em fases, nas obras federais abrangidas. Desde 2021 ele vale nos projetos. Desde 2024, e é essa a fase que nos interessa, vale também na execução. A execução inclui a orçamentação, o planejamento e controle da obra e a atualização do modelo as-built, que é o modelo do que foi realmente construído. A partir de 2028, vale na gestão e manutenção. E a Lei 14.133, de licitações, manda adotar o BIM preferencialmente sempre que adequado ao objeto. Para organizar tanta informação, a série ISO 19650 traz o ambiente comum de dados, o CDE, em que cada arquivo passa pelos estados em elaboração, compartilhado, publicado e arquivado. Leitura de sensor e nuvem de pontos também são informação da obra, e por isso precisam de dono, versão e estado."

### 4. Do canteiro ao modelo: os três fluxos (5:20 – 7:00)

**[TELA]** Slide 8 — diagrama: drone, sensores e pendências chegando ao GUID.

> "A integração são três fluxos chegando ao modelo, como três rios que deságuam no mesmo lugar. O primeiro fluxo vai do drone para o modelo. A nuvem de pontos, já registrada nas coordenadas do projeto, como você viu na Aula 7, é comparada ao modelo, e a técnica dessa comparação você aprendeu na Aula 8. Aqui a pergunta é de controle, ou seja, quais elementos já existem, e cada elemento confirmado recebe uma data de execução. O segundo fluxo vai dos sensores para o modelo. O identificador de cada inclinômetro, piezômetro ou extensômetro da Aula 9 é associado ao GUID do elemento onde ele está. A partir daí, o painel da aula passada pinta o próprio modelo, e a parede da cortina fica amarela quando o inclinômetro entra em atenção. O terceiro fluxo é o das pendências. Cada desvio, cada não conformidade, vira um tópico BCF, o BIM Collaboration Format, preso ao elemento, com responsável e prazo."

**[TELA]** Slide 9 — foto: scan-to-BIM de uma casa de máquinas (nuvem em cinza, tubos modelados em azul).

> "Nessa imagem, a nuvem de pontos de uma casa de máquinas aparece em cinza, e as tubulações modeladas por cima, em azul. É assim que o capturado e o modelado se encontram. Só que o vínculo entre sensor e elemento também é informação gerida. Imagine que o inclinômetro I-2 seja associado por engano ao trecho errado da cortina. O modelo pinta de amarelo a parede que está bem e deixa verde a que está se mexendo, como uma etiqueta trocada no remédio. Por isso, esse vínculo tem dono, é conferido em campo e fica registrado no CDE."

### 5. O 4D e a medição de avanço físico (7:00 – 8:30)

**[TELA]** Slide 10 — o BIM 4D em 3D: arraste a semana.

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com o controle "Semana da obra" em 22: indicadores "Semana 22 · previsto 8,2 pav.", "Executado 6,2 pav." e "Executado ÷ previsto 0,75"; no topo do prédio, "Atraso: 2,0 pavimento(s)", com dois pavimentos em vermelho.
2. Na fala "Arrasto da semana 22 até a 32": arrastar o controle até 32. O contorno azul chega ao 12º pavimento ("previsto 12,0 pav."), o sólido fica em "Executado 9,2 pav.", a razão vai a 0,77 e o topo mostra "Atraso: 2,8 pavimento(s)", com três pavimentos em vermelho.
3. Na fala "você vê onde está": arrastar a cena com o mouse para girar o prédio e mostrar os pavimentos vermelhos.

Atenção: pare na semana 32 (é o que o painel do slide pede). Da semana 34 em diante o atraso diminui e, na 40, o prédio aparece "Dentro do previsto".

> "Na tela, o 4D está funcionando num edifício. O contorno é o que o cronograma previa até a semana escolhida, o sólido é o que a nuvem confirmou como executado, e o vermelho é o que estava previsto e não foi feito. Arrasto da semana 22 até a 32, e o vermelho cresce de dois para quase três pavimentos de atraso. Na planilha, esse atraso é um número. No 4D, você vê onde está o atraso, em que pavimento e desde quando."

**[TELA]** Slide 11 — foto aérea: conjunto residencial em construção; avanço físico ponderado.

> "E como se mede o avanço físico? Nessa vista de drone de um conjunto residencial, os blocos estão em estágios diferentes, e dá para contar quantos estão com cobertura e quantos só com estrutura. Só que serviços diferentes não se somam. Não dá para somar metro cúbico de concreto com metro quadrado de alvenaria, do mesmo jeito que não dá para somar banana com laranja. Por isso, cada serviço recebe um peso, em geral a sua participação no orçamento, como ensina o Mattos no Planejamento e controle de obras, outro livro da nossa bibliografia. O avanço global é a média ponderada. O que muda com a nossa disciplina é a origem dos números, porque o modelo dá as quantidades previstas, e o drone, a nuvem e as câmeras dão as quantidades executadas. A medição sai do campo, e não da planilha preenchida de memória."

### 6. Curva S e valor agregado (8:30 – 10:00)

**[TELA]** Slide 12 — curva S prevista e realizada.

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o controle "Mês da medição" em 10 e a curva realizada (amarela) se desenhando por baixo da prevista (azul); indicadores "Mês 10 · previsto 45,0%", "Realizado 40,8%" e "Desvio -4,2 p.p.".
2. Na fala "que começa devagar, acelera no meio da obra": arrastar o controle para 4 ("previsto 7,7%", "Realizado 7,5%") e depois para 8 ("previsto 30,2%", "Realizado 28,2%"): o desvio cresce mês a mês.
3. Na fala "Se a realizada fica abaixo, a obra está atrasada": voltar ao mês 10 e apontar a barra vermelha "−4,2 p.p." entre as duas curvas.

> "Lembra da curva S, lá da Aula 1? É o avanço acumulado previsto ao longo do tempo, que começa devagar, acelera no meio da obra e desacelera no fim. Com a medição de campo, a gente desenha a curva realizada ao lado da prevista. Se a realizada fica abaixo, a obra está atrasada. Só que o prazo é metade da análise, e a outra metade é o custo."

**[TELA]** Slide 13 — valor planejado, valor agregado e custo real; IDP e IDC.

> "Para o custo existe o gerenciamento do valor agregado, que compara três grandezas na mesma data. O VP, valor planejado, é o custo orçado do que deveria estar pronto. O VA, valor agregado, é o custo orçado do que foi executado de fato, ou seja, o avanço físico medido vezes o orçamento. E o CR, custo real, é o que efetivamente se gastou. Com elas, a gente monta dois índices. O IDP, índice de desempenho de prazo, é igual a VA sobre VP. O IDC, índice de desempenho de custo, é igual a VA sobre CR. Abaixo de 1, o IDP diz que a obra está atrasada, e abaixo de 1, o IDC diz que ela está gastando mais do que agrega. A nossa disciplina entra no VA, que depende do avanço físico. Se o avanço é chutado, o VA é chutado, e os índices também."

### 7. Exemplo numérico (10:00 – 11:40)

**[TELA]** Slide 14 — calculadora de avanço ponderado e valor agregado.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: eles abrem com "Fundações executadas" em 100 %, "Estrutura executada" em 50 %, "Alvenaria executada" em 10 %, "Instalações executadas" em 5 % e "Custo real CR" em 8,60 R$ mi.
2. Na fala do avanço ("Dá 0,4075"): apontar as barras "100% → 15,00 p.p.", "50% → 22,50 p.p.", "10% → 2,50 p.p." e "5% → 0,75 p.p." e a barra "Obra inteira" com "AF = 40,75%", antes da marca "previsto 45%".
3. Na fala "Agora o valor agregado": apontar as barras VP 9,00, VA 8,15 e CR 8,60, "IDP = VA/VP 0,91 atrasada", "IDC = VA/CR 0,95 gasta mais do que agrega" e "Custo final estimado = 20 ÷ IDC ≈ R$ 21,1 mi".
4. Na fala "Mexo aqui no avanço da estrutura": arrastar "Estrutura executada" de 50 até 70 %. Muda para "70% → 31,50 p.p.", "AF = 49,75%", VA 9,95, "IDP = VA/VP 1,11 adiantada", "IDC = VA/CR 1,16 gasta menos do que agrega" e "≈ R$ 17,3 mi". Devolver a 50 %.

> "Vamos à conta, passo a passo. A obra é de 20 milhões de reais e, no mês 10, a curva S previa 45%. A medição deu o seguinte. As fundações têm peso de 15% e estão 100% concluídas, conforme o as-built. A estrutura tem peso de 45%, e a nuvem confirma 2.250 de 4.500 metros cúbicos, ou seja, 50%. A alvenaria tem peso de 25% e está em 10%, medida no ortomosaico. As instalações têm peso de 15% e estão em 5%, pela vistoria. Agora é só multiplicar cada peso pelo que foi feito e somar. O avanço físico é 0,15 vezes 1, mais 0,45 vezes 0,5, mais 0,25 vezes 0,1, mais 0,15 vezes 0,05. Dá 0,4075, uns 40,8%, que a gente arredonda para 41%."

> "Agora o valor agregado. O VP é 45% de 20 milhões, que dá 9 milhões. O VA é 40,75% de 20 milhões, 8,15 milhões. O custo real apurado foi de 8,6 milhões. O IDP é 8,15 sobre 9, cerca de 0,91, então a obra agregou 91% do que deveria e está atrasada. O IDC é 8,15 sobre 8,6, cerca de 0,95, então ela está gastando 5% a mais do que agrega. Mantido esse desempenho, o custo final estimado é 20 milhões dividido por 0,95, uns 21,1 milhões. E o 4D mostra onde está o problema, que é a estrutura atrasada puxando a alvenaria. Então, quem está certo, a planilha dos 62% ou o drone dos 41%? O drone, porque ele vem com o modelo e com a medição rastreável. Mexo aqui no avanço da estrutura, e se ele fosse 70% o IDP passaria de 1."

### 8. A rotina de integração na obra (11:40 – 14:20)

**[TELA]** Slide 15 — a rotina semanal: voo, processamento, comparação, 4D e reunião.

> "No slide tudo isso parece arrumado. Mas como vira rotina numa obra de verdade? Eu gosto de pensar numa semana típica. Na segunda-feira de manhã, o drone voa a missão de sempre, com o mesmo plano de voo e os mesmos pontos de controle, para que um mês seja comparável com o outro. Na segunda à tarde, as imagens são processadas e geram ortomosaico e nuvem de pontos. Na terça, a nuvem é registrada nas coordenadas do projeto e comparada ao modelo, os elementos confirmados recebem a data de execução no 4D, e os desvios viram tópicos BCF. Enquanto isso, as leituras dos sensores chegam o tempo todo e vão pintando o modelo pelo nível de alerta. Na quarta, o planejamento atualiza o avanço físico ponderado, o valor agregado e a curva S realizada. E na quinta acontece a reunião de obra, que agora começa pelo painel, e não pela planilha."

> "Essa rotina pede três cuidados. O primeiro é a repetibilidade. Se cada voo usa altura, sobreposição e pontos de controle diferentes, a comparação de um mês com o outro mistura mudança da obra com mudança do método, como se você se pesasse cada dia numa balança diferente. O segundo é a rastreabilidade, porque cada número do relatório precisa apontar para a fonte, ou seja, qual voo, qual nuvem, qual versão do modelo e qual sensor. É o ambiente comum de dados que guarda essa trilha. O terceiro é a responsabilidade. O software sugere que um elemento foi executado, mas quem confirma a medição, que vai virar pagamento, é o engenheiro. Em contrato de obra pública, inclusive, a medição tem efeito financeiro, e o fiscal precisa conseguir refazer a conta."

> "Uma vantagem aparece logo nos primeiros meses, que é a mudança da conversa na reunião. Em vez de discutir se a estrutura está em 60% ou em 50%, a equipe olha o 4D, vê quais pavimentos atrasaram e pergunta por quê. Pode ter faltado fôrma, a grua pode ter ficado parada por vento, ou a concretagem pode ter esperado o resultado do ensaio. É o planejamento e controle do Mattos funcionando com dado de campo. E, quando o atraso aparece cedo, ainda dá tempo de reprogramar a sequência, reforçar a equipe ou renegociar o fornecimento, antes que ele vire multa contratual."

### 9. Do modelo ao gêmeo digital (14:20 – 15:20)

**[TELA]** Slide 16 — sombra digital e gêmeo digital: fechando a malha.

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com o botão "Malha fechada" aceso, os indicadores "Distorção angular: 0" e "Situação: normal" e os pontos amarelos "dados dos sensores →" indo do prédio real ao gêmeo digital.
2. Na fala "o dado vai sozinho da obra para o modelo": clicar em "Malha aberta" e depois em "▶ Simular recalque". Os dois prédios inclinam juntos, o gêmeo passa de verde a amarelo e vermelho e, em uns dois segundos, aparece "Situação: ALERTA — limite 1/500". Clicar de novo em "▶ Simular recalque" para parar.
3. Na fala "Quando a decisão também volta automaticamente à obra": clicar em "↺ Reiniciar", em "Malha fechada" e em "▶ Simular recalque". Perto de "Distorção angular: 1/1.000" surge o fluxo vermelho "← comando / ação na obra", o indicador fica em "Situação: atenção · ação aplicada" e a inclinação praticamente para.

> "Falta uma última peça. Quando o modelo é atualizado automaticamente pelo canteiro, com a nuvem confirmando elementos e os sensores pintando a cortina, ele é uma sombra digital, porque o dado vai sozinho da obra para o modelo. Na simulação em malha aberta, o gêmeo acompanha o recalque e fica vermelho, mas ninguém age. A sombra imita a obra, só que não segura ninguém. Quando a decisão também volta automaticamente à obra, com a plataforma reprogramando a frente no 4D e acionando a equipe, temos um gêmeo digital. Em malha fechada, a ação chega antes do alerta, e a inclinação para. Na prática da construção, o mais comum, e muito útil, é a sombra digital com um engenheiro fechando a malha da Aula 1, ou seja, medir, comparar com o planejado, decidir, agir e medir de novo."

### 10. Laboratório: o sensor pinta o elemento do modelo (15:20 – 17:30)

**[TELA]** Slide 17 — laboratório no simulador da obra Torre A, aberto na aba Drone e BIM com o cenário do recalque do I-2 já em andamento.

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Drone e BIM" e o cenário "O I-2 acelera ao lado do prédio antigo" começa sozinho: relógio a partir de "07:00", 1 s = 1 h, botão do topo em "Pausar". Não clicar em nada nos primeiros segundos.
2. Na fala "Olha a linha do I-2": na tabela "Sensores no modelo BIM", apontar a linha "I-2 · Cortina de estacas — painel P05 (junto ao prédio antigo) · 0Fh3Wd8Lp1QsY6uRz9KcB2". O nível aparece "atenção" logo no começo (11,3 mm) e passa a "alerta" com cerca de 12 h de série, uns 12 segundos depois do início (velocidade de 1,31 mm/dia).
3. Na fala "Antes do voo": apontar os indicadores "Avanço medido: 38,7%", "Previsto (curva S): 45,0%", "Dito na reunião: 62%" e "IDP = VA/VP: 0,86".
4. Na fala "Clico em Voar e processar": clicar em "Voar e processar o voo desta semana". O simulador vai sozinho para a aba "Canteiro" e o ponto "drone" varre o terreno em oito faixas; esperar a varredura terminar nessa aba (cerca de 4 segundos). Apontar o ponto I-2 laranja na cortina.
5. Na fala "Volto à aba Drone e BIM": clicar na aba "Drone e BIM". A tabela "Voos" ganha a linha "16/11 · 2,1 cm/px · 6 · 2,3 cm · 46.900 m³ · 40,8%", ao lado da mensagem "Voo de 16/11 processado: 46.900 m³ escavados (a planilha dizia 48.200)."; os indicadores passam a "Avanço medido: 40,8%", "VP · VA · CR (R$ mi): 9,00 · 8,15 · 8,60", "IDP = VA/VP: 0,91" e "IDC = VA/CR: 0,95"; em "Avanço físico ponderado", as barras ficam em "100% / 100%", "50% / 55%", "10% / 15%" e "5% / 10%".

Atenção: a varredura do drone só avança com a aba Canteiro aberta; se voltar antes, ela fica parada e o voo não é processado. O cenário do recalque continua rodando durante o voo (dura 4 dias simulados, cerca de 96 segundos). Ao sair e voltar a este slide, o simulador reinicia e o cenário recomeça.

> "Agora, a Torre A. O simulador abre na aba Drone e BIM com um cenário já rodando, em que o I-2, o inclinômetro da cortina junto ao prédio antigo, começa em 11,5 milímetros e sobe 1,2 milímetro por dia. São os mesmos números da conta da aula passada. Cada segundo aqui é uma hora de obra."

> "Olha a linha do I-2 na tabela de sensores no modelo BIM. Ela liga o sensor ao elemento, que é a cortina de estacas, painel P05, junto ao prédio antigo, com o seu GUID. É o segundo fluxo da aula funcionando. O nível já aparece em atenção, porque passou dos 10 milímetros. Com umas 12 horas de série, a velocidade fica calculável e dá cerca de 1,3 milímetro por dia, acima de 1. O painel P05 passa a alerta cerca de um dia e meio antes de o valor chegar aos 14. O ganho é que quem abre o modelo vê qual parede está se mexendo, além de qual sensor."

> "Agora o primeiro fluxo. Antes do voo, o avanço medido é o do voo de 9 de novembro, 38,7%, contra 45% previstos e os 62% ditos na reunião. Clico em Voar e processar o voo desta semana. O simulador vai para o canteiro, e o drone varre o terreno em faixas, como quem corta grama. Volto à aba Drone e BIM, e o voo de 16 de novembro mediu 46.900 metros cúbicos escavados, enquanto a planilha dizia 48.200. O avanço ponderado sobe para 40,8%, com VP de 9 milhões, VA de 8,15 e custo real de 8,6. O IDP fica em 0,91 e o IDC em 0,95, os mesmos valores da nossa conta. Então o GUID leva a leitura ao elemento, e o voo leva o executado ao cronograma e ao custo. E os 62% da reunião continuam sem parar em pé."

### 11. Atividade e encerramento (17:30 – 18:50)

**[TELA]** Slide 18 — atividade prática.

> "Na atividade de hoje, pegue o cronograma de uma obra, que pode ser acadêmico, com quatro ou cinco serviços e seus pesos. Para uma data, invente as quantidades que o drone e os sensores mediram. Calcule o avanço físico ponderado, o VP, o VA, um custo real plausível, o IDP e o IDC. Desenhe a curva S prevista e a realizada. E escreva o tópico BCF da frente mais atrasada, com elemento, problema, responsável e prazo."

**[TELA]** Slide 19 — pontos-chave.

> "Recapitulando, BIM é modelo de informação, e o IFC com o GUID liga sensores, nuvens e pendências a cada elemento. O 4D é o modelo mais o cronograma, o 5D acrescenta os custos, e, desde 2024, as obras federais abrangidas usam BIM no planejamento e controle. O avanço físico é ponderado, o modelo dá o previsto, e o campo dá o executado. Curva S e valor agregado transformam medição em decisão."

**[TELA]** Slide 20 — encerramento.

> "Só que a obra não se resume a prazo e custo. Tem gente trabalhando em altura, ao lado de máquinas e sob a lança de uma grua. Quem cuida dessa gente? Na próxima aula, a gente vê a NR-18 e a tecnologia a favor da segurança. Te espero na Aula 15!"

---

## Roteiro da Videoaula 15 — "Rajada de quase 47 km/h na grua: a tecnologia vê o risco antes do acidente?"

**Aula 15 — Segurança do trabalho, NR-18 e tecnologia para prevenção**

**Duração-alvo:** cerca de 18:30 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:50)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo! A aula de hoje é sobre segurança do trabalho, NR-18 e tecnologia para prevenção. Pelo sumário, a gente parte de uma manhã de risco no canteiro, passa pela norma, pelos sensores, pelas câmeras e pelo drone, e termina no laboratório e na atividade. Até aqui, a gente monitorou a estrutura, o terreno, o prazo e o custo. Hoje o assunto é o mais importante de todos, as pessoas. Eu vou falar da norma regulamentadora da construção, a NR-18, de como drones, sensores e câmeras ajudam a prevenir acidentes, e também de onde ficam os limites dessas tecnologias."

**[TELA]** Slide 3 — terça-feira, 10h: três riscos no mesmo canteiro.

> "Eu começo com uma manhã de terça-feira, dez horas. O anemômetro da grua, o aparelho que mede o vento, marca rajadas de 13 metros por segundo. Só que esse número aparece apenas no visor da cabine, e o operador, concentrado na carga, não repara e continua içando fôrmas. Na rampa da escavação, um caminhão dá ré com o alarme sonoro desligado, porque a vizinhança reclamou do barulho, e passa a meio metro de um ajudante. E, no nono pavimento, falta um trecho de guarda-corpo, que alguém tirou para passar material e não recolocou. São três sustos esperando para acontecer. Nenhum desses riscos é novo, e a NR-18 trata de todos eles. A diferença é que hoje temos sensores, câmeras e drones capazes de ver o risco antes do acidente. Então a pergunta da aula é esta: como ligar a norma à tecnologia, sem achar que a tecnologia substitui a norma?"

### 2. A NR-18 hoje e o PGR (1:50 – 3:40)

**[TELA]** Slide 4 — a estrutura da NR-18 vigente.

> "Vamos começar pela norma. A NR-18 se chama Segurança e Saúde no Trabalho na Indústria da Construção. Ela foi reformulada pela Portaria 3.733, de 2020, entrou em vigor em 3 de janeiro de 2022 e recebeu alterações depois disso. O texto atual é bem mais enxuto que o antigo e está organizado por temas, que estão na tela. Ele começa pelas responsabilidades, pelo Programa de Gerenciamento de Riscos, pelas áreas de vivência, pelas instalações elétricas, pelas etapas de obra e por escadas e rampas. Depois vêm a proteção contra quedas de altura, no item 18.9, máquinas, equipamentos e ferramentas, no 18.10, a movimentação de materiais, os andaimes, a sinalização, no 18.13, e a capacitação. Eu já tropecei nisso, então deixo uma dica: sempre confira o texto vigente no site do Ministério do Trabalho antes de citar um item, porque a norma continua recebendo ajustes."

**[TELA]** Slide 5 — o PGR do canteiro: itens 18.4.1 a 18.4.3.1.

> "O centro da norma é o PGR, o Programa de Gerenciamento de Riscos, que substituiu o antigo PCMAT. O PGR é obrigatório nos canteiros e contempla os riscos ocupacionais e as respectivas medidas de prevenção. É elaborado por profissional legalmente habilitado em segurança do trabalho e implementado sob responsabilidade da organização. Além do que a NR-01 já exige, ele traz documentos como os projetos dos sistemas de proteção coletiva e os projetos dos sistemas de proteção individual contra quedas, quando aplicáveis. Traz também a relação dos EPI, os equipamentos de proteção individual. O ponto que conversa com a nossa disciplina é que o PGR deve estar atualizado de acordo com a etapa em que se encontra o canteiro, e a obra muda toda semana. Um sistema de monitoramento é uma ótima forma de saber se o programa acompanha essa mudança."

### 3. Riscos críticos e a hierarquia das medidas (3:40 – 5:10)

**[TELA]** Slide 6 — a hierarquia: eliminar, proteção coletiva, administrativa, EPI.

> "Os riscos mais graves num canteiro são as quedas de altura, o soterramento em escavações, o choque elétrico, o atropelamento e o esmagamento por máquinas e a queda de materiais. Para combater um risco, a NR-01 dá uma ordem, e essa ordem tem de ser seguida. Primeiro, eliminar o risco. Depois, adotar proteção coletiva. Em seguida, medidas administrativas e de organização do trabalho. E, por último, o equipamento de proteção individual. Ou seja, o EPI é a última barreira, e não a primeira. Ele é o goleiro do time, e ninguém ganha jogo só com o goleiro."

**[TELA]** Slide 7 — foto: edifício envolvido por andaimes com tela de proteção; o guarda-corpo da NR-18.

> "Essa fachada está envolvida por andaimes com tela de proteção, que retém material e reduz a queda de objetos sobre a rua. Isso é proteção coletiva. A NR-18 diz que a proteção coletiva é obrigatória onde houver risco de queda de trabalhadores ou de projeção de materiais, projetada por profissional habilitado, e, na periferia da edificação, desde os serviços da primeira laje. Quando é guarda-corpo, a norma fixa as dimensões, com travessão superior a 1,2 metro, intermediário a 0,7 e rodapé de 15 centímetros. E trabalho acima de 2 metros com risco de queda segue também a NR-35. A tecnologia entra dentro dessa hierarquia. Um sensor não substitui o guarda-corpo, mas pode avisar quando ele sumiu."

### 4. A NR-18 já exige sensores (5:10 – 6:40)

**[TELA]** Slide 8 — máquinas: alarme de ré e limitador de carga.

> "Parte do que a norma exige já é sensoriamento. Máquinas autopropelidas, como retroescavadeiras e caminhões, devem ter retrovisores e alarme sonoro acoplado ao câmbio na marcha a ré, e isso está no item 18.10.1.6. Equipamentos de guindar têm limitador de carga ou de momento com alarme sonoro. No caso do caminhão da nossa cena, com o alarme de ré desligado, o que parecia uma questão de boa vizinhança é descumprimento da norma."

**[TELA]** Slide 9 — foto: grua no poço da edificação; o anemômetro e os limites de 42 e 72 km/h.

> "A grua também entra nessa lista. Na foto, ela está montada no poço de um edifício, com trabalhadores de capacete e colete ao lado. A NR-18 exige que a grua tenha anemômetro e um dispositivo automático com alarme sonoro que indique ventos acima de 42 quilômetros por hora. Acima desse valor, o trabalho tem de ser precedido de análise de risco específica e autorizado por permissão de trabalho. E acima de 72 quilômetros por hora, sob nenhuma condição a grua pode operar. Para a nossa disciplina, esse anemômetro é um sensor. Se ele estiver ligado à plataforma IoT das Aulas 11 e 12, o vento deixa de ser um número preso na cabine. Ele aparece no painel da Aula 13, com histórico, com previsão e com alerta ao encarregado e ao técnico de segurança."

### 5. Sensores vestíveis, gases e cercas virtuais (6:40 – 7:50)

**[TELA]** Slide 10 — simulação 3D: cerca virtual em torno da escavadeira. Clique em "Aproximar trabalhador".

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com a escavadeira girando dentro do círculo "Zona de exclusão · 8 m" e o "Ajudante (crachá UWB)" andando fora dele; indicadores "Distância à escavadeira: …" (cerca de 17 m), "Aviso na cabine: não" e "Entradas na zona: 0".
2. Na fala "Clico e o trabalhador se aproxima": clicar em "Aproximar trabalhador" (o botão passa a "Afastar trabalhador"). Ele caminha até uns 5,4 m da máquina; ao cruzar os 8 m, a escavadeira para de girar e pisca, os rótulos mudam para "⚠ Cabine: pessoa na zona · giro bloqueado" e "📳 Crachá vibrando", e os indicadores mostram "Aviso na cabine: SIM" e "Entradas na zona: 1".
3. Na fala "E, em escavações, poços e galerias": clicar em "Afastar trabalhador"; o aviso volta a "não". Para zerar o contador, "↺ Zerar eventos".

> "Outra frente é a localização em tempo real. As etiquetas vão no capacete ou no crachá e usam UWB, um rádio de banda ultralarga com precisão de decímetros, ou BLE, o Bluetooth de baixo consumo, com precisão de alguns metros. Com elas, a gente cria cercas virtuais. Na simulação, em volta da escavadeira há uma zona de exclusão de 8 metros, a área de giro da máquina. Clico e o trabalhador se aproxima. Quando ele entra na zona, o giro da máquina é bloqueado, o operador recebe um aviso na cabine, e o trabalhador, um alerta vibratório. Ninguém precisa ver o outro para que o aviso chegue. E, em escavações, poços e galerias, os detectores de gases avisam antes da entrada, como pede a NR-33, de espaços confinados. Somam-se ainda os sensores da Aula 9, de inclinação em escoramentos, vibração e poeira. Fica um lembrete, que é o tema da próxima aula: localização de pessoa é dado pessoal."

### 6. Visão computacional: EPI e zonas de risco (7:50 – 9:40)

**[TELA]** Slide 11 — foto: caixa de referência e caixa prevista; a IoU.

> "Agora as câmeras. Com detecção de objetos, uma rede neural reconhece capacete, colete de alta visibilidade e pessoas dentro de zonas de risco desenhadas na imagem. O colete, aliás, é exigido pela NR-18 em áreas de movimentação de veículos e cargas. E como a gente sabe se o detector acertou? Na imagem, a caixa verde é a referência, desenhada por uma pessoa, e a vermelha é a prevista pelo modelo. A qualidade da caixa se mede pela IoU, a interseção sobre a união das duas áreas. Quanto mais as duas caixas se sobrepõem, mais perto de 1 fica a IoU, e acima de 0,5 costuma contar como acerto."

**[TELA]** Slide 12 — precisão, revocação e o limiar.

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o controle "Limiar de decisão" em 0,50: histogramas "■ com capacete (280)" e "■ sem capacete (120)", matriz "VP · achou 102", "FN · perdeu 18", "FP · aviso falso 34" e "VN 246", e ao lado "Precisão P: 0,75", "Revocação R: 0,85" e "F1: 0,80".
2. Na fala "Limiar baixo encontra mais situações de risco": arrastar o limiar até 0,30. A matriz passa a VP 117, FN 3 e FP 120; "Precisão P: 0,49", "Revocação R: 0,97", "F1: 0,66".
3. Na fala "Limiar alto, o contrário": arrastar até 0,70. VP 70, FN 50 e FP 4; "Precisão P: 0,95", "Revocação R: 0,58", "F1: 0,72".
4. Na fala "ajusta-se o limiar para revocação alta": voltar a 0,50.

> "O modelo como um todo se avalia por duas métricas. A precisão diz, dos avisos que o modelo deu, quantos estavam certos. A revocação diz, das situações de risco que existiam, quantas o modelo encontrou. O modelo devolve uma probabilidade, e o limiar de decisão é escolha do engenheiro, como quem regula a sensibilidade de um alarme de carro. Limiar baixo encontra mais situações de risco, com mais avisos falsos, e em 0,3 o modelo acha 117 das 120 pessoas sem capacete, mas dá 120 avisos falsos. Limiar alto, o contrário: em 0,7 são só 4 avisos falsos, mas 50 pessoas sem capacete passam despercebidas. E qual erro custa mais? Em segurança, é o falso negativo, a pessoa sem capacete que passa despercebida. Por isso, ajusta-se o limiar para revocação alta, e os avisos são conferidos por uma pessoa. E um projeto ético detecta o EPI, e não a pessoa, ou seja, não usa reconhecimento facial e, de preferência, processa na borda, sem mandar o vídeo inteiro para a nuvem."

### 7. Drones na inspeção de segurança (9:40 – 10:30)

**[TELA]** Slide 13 — foto: viaduto visto do drone durante inspeção.

> "O drone entra na inspeção, porque inspeciona sem expor ninguém. Ele alcança bandejas e redes de proteção, guarda-corpos da periferia, coberturas, taludes e escoramentos de escavação e ancoragens de andaimes. Nessa vista de um viaduto durante uma inspeção, o drone chegou onde uma pessoa precisaria de cesto aéreo e cinto. Um voo semanal com fotos georreferenciadas vira evidência datada para o PGR. O guarda-corpo do nono pavimento estava lá na terça? A foto responde. E valem as regras das Aulas 3 e 4. A operação segue o RBAC 100 da ANAC, o acesso ao espaço aéreo passa pelo DECEA, a área de segurança é delimitada, e nada de sobrevoar trabalhadores sem a devida análise de risco. O drone que inspeciona a segurança não pode virar um risco."

### 8. Segurança no painel e no TARP (10:30 – 13:00)

**[TELA]** Slide 14 — o TARP de segurança: vento na grua, cercas virtuais e proteções inspecionadas.

> "Agora eu junto a segurança com o que você aprendeu na Aula 13. Os dados de segurança também entram no painel e também precisam de um plano de ação por gatilhos, o TARP. No vento da grua, a norma dá dois números, 42 e 72 quilômetros por hora, mas o plano da obra pode, e deve, criar um degrau antes. Por exemplo, um nível de atenção em 30 quilômetros por hora, valor ilustrativo. Nesse nível, o encarregado é avisado, os içamentos de peças de grande área, que pegam muito vento, como uma vela de barco, são reprogramados, e a equipe acompanha a previsão. Em 42 vem o alerta, e só se trabalha com análise de risco e permissão de trabalho. Em 72 vem o alarme, e a grua para, na condição de repouso que o fabricante determina. Cada degrau tem um responsável e um prazo, como no TARP da cortina."

> "O mesmo raciocínio vale para as cercas virtuais e para as câmeras. Um evento isolado de pessoa na zona de giro da escavadeira gera aviso local, na hora. Mas, se a mesma frente acumula dez eventos por dia, o problema deixa de ser o trabalhador e passa a ser o layout do canteiro, a rota de pedestres ou o planejamento do serviço. Aí o alerta vai para o técnico de segurança e para o engenheiro, e a resposta é mudar a organização do trabalho. Isso conversa com a hierarquia das medidas, porque a tecnologia mostra onde a proteção coletiva ou a organização estão falhando."

> "Existe também uma diferença entre indicadores. A taxa de frequência de acidentes, que a gente vai calcular daqui a pouco, é um indicador de resultado, que olha pelo retrovisor e só se mexe depois que alguém se machuca. Já os dados dos sensores, das câmeras e dos voos de inspeção são indicadores antecipados, o para-brisa. Eles contam quantos guarda-corpos estão faltando, quantas entradas em zona de risco houve, quantas horas de vento acima da atenção e quantos quase-acidentes foram registrados. Uma obra madura acompanha os dois. Os antecipados mostram o risco crescendo, e o de resultado confirma se a prevenção funcionou."

### 9. Exemplo numérico (13:00 – 14:40)

**[TELA]** Slide 15 — calculadora: vento, detector e taxa de frequência.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre na aba "Vento", com "Rajada medida" em 13,0 m/s: "13,0 m/s × 3,6 = 46,8 km/h", o marcador na faixa "alerta: AR + PT" da régua e a frase "ALERTA: só com análise de risco e permissão de trabalho".
2. Na fala "E o limite de 72 quilômetros por hora": arrastar "Rajada medida" até 20,0 m/s: "20,0 m/s × 3,6 = 72,0 km/h" e "PROIBIDO: a grua não opera". Devolver a 13,0.
3. Na fala "A segunda conta é a do detector de capacete": clicar na aba "Detector" ("Acertos (de 120 sem capacete)" em 102, "Avisos falsos" em 34): apontar "VP · achou 102", "FN · perdeu 18", "FP · aviso falso 34", "Precisão = 102 ÷ 136" com 0,75, "Revocação = 102 ÷ 120" com 0,85, "F1" com 0,80 e a frase "Encontra 85% das situações de risco; 25% dos avisos são falsos."
4. Na fala "A terceira conta mostra como medir": clicar na aba "Taxa de frequência" ("Acidentes com afastamento" 4, "Trabalhadores" 180, "Horas por mês" 220 h): apontar "Horas-homem = 180 × 220 h × 12 meses = 475.200 h" e "TF = 4 × 1.000.000 ÷ 475.200 ≈ 8,4".

> "Vamos às contas, uma de cada vez. A primeira é a do vento, com a rajada de 13 metros por segundo. Para passar para quilômetros por hora, multiplico por 3,6 e chego a 46,8, quase 47 quilômetros por hora. Como está acima de 42, precisa de análise de risco e permissão de trabalho. E o limite de 72 quilômetros por hora, dividido por 3,6, dá 20 metros por segundo, e aí a operação é proibida. O alerta da plataforma deve disparar nos 42, e não depois."

> "A segunda conta é a do detector de capacete. Em 400 imagens de teste, há 120 pessoas sem capacete. O modelo acertou 102, perdeu 18 e deu 34 avisos falsos. A precisão é 102 sobre 136, que dá 0,75, e o 136 vem dos 102 acertos mais os 34 avisos falsos. A revocação é 102 sobre 120, que dá 0,85. O F1, que resume as duas métricas num número só, fica perto de 0,80. Ou seja, o modelo encontra 85% das situações de risco, e um em cada quatro avisos é falso. Serve muito bem para chamar o encarregado, e nunca para punir alguém automaticamente."

> "A terceira conta mostra como medir se a obra está ficando mais segura. A NBR 14280 usa a taxa de frequência, que é o número de acidentes vezes um milhão, dividido pelas horas-homem de exposição. Cento e oitenta trabalhadores, com 220 horas por mês, em 12 meses, somam 475.200 horas-homem. Com quatro acidentes com afastamento, a conta é quatro vezes um milhão, dividido por 475.200, e dá uma taxa de frequência de cerca de 8,4. É esse indicador, acompanhado mês a mês, que diz se a tecnologia está fazendo diferença."

### 10. Pausa para reflexão (14:40 – 15:30)

**[TELA]** Slide 16 — pausa para reflexão: prevenção ou vigilância?

> "Agora, pare o vídeo um instante para refletir. A construtora quer câmeras com reconhecimento facial em todos os acessos e frentes, para identificar quem está sem capacete e aplicar advertências. O crachá UWB que evita o atropelamento na rampa também registra, minuto a minuto, onde cada trabalhador esteve. O objetivo, que é a segurança, é legítimo. Mas existem alternativas menos invasivas, como detectar o capacete sem identificar a pessoa e avisar o encarregado, ou calcular a proximidade com a máquina na borda, sem guardar o histórico com nome. Então, onde termina a prevenção e começa a vigilância? Pense na finalidade, na necessidade, na transparência, no prazo de guarda e em quem vai acessar as imagens."

### 11. Laboratório: a rajada na grua da Torre A (15:30 – 17:30)

**[TELA]** Slide 17 — laboratório no simulador da obra Torre A, aberto na aba Cenários (cartões dos sete cenários).

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Cenários", com o relógio em "07:00".
2. Na fala "clico em Iniciar cenário": no cartão "Rajada de quase 47 km/h na grua" (velocidade 1 s = 1 min, duração 2 h), clicar em "Iniciar cenário". Aparece a "Linha do tempo", com os passos "+0 min", "+30 min" (atenção), "+36 min" (alerta), "+40 min" (pico) e "+1,2 h"; o botão do topo passa a "Pausar".
3. Na fala "Abro Séries temporais": clicar na aba "Séries temporais" e, no seletor "Sensor", escolher "Anemômetro AN-01 (grua)". A curva sobe sobre as faixas, com as linhas "atenção 30,0" e "alerta 42,0"; o pico, perto das 07:40, fica um pouco acima de 47 km/h.
4. Na fala "Na aba Alarmes": clicar na aba "Alarmes" e ler a tabela "Notificações", de baixo para cima: "seg 16/11 07:32 · AN-01 · atenção · valor 35,0 km/h · Avisar o operador e o encarregado."; "07:36 · alerta · valor 43,8 km/h · Só com análise de risco e permissão de trabalho; avisar o operador."; depois "07:46 · atenção · normalizou (37,4 km/h)" e "07:50 · normal · normalizou (29,2 km/h)".

Atenção: o relógio anda 1 minuto por segundo, então o alerta chega uns 36 segundos depois de "Iniciar cenário" e a última normalização, uns 50 segundos depois; o cenário inteiro dura 2 minutos. Se a aba Alarmes for aberta antes, as notificações vão aparecendo no alto da tabela.

> "Vamos ver isso na Torre A. O anemômetro AN-01 está no topo da grua G1, ligado por cabo ao gateway, e manda uma leitura a cada dois minutos. Abro a aba Cenários e clico em Iniciar cenário, no cartão da rajada. Aqui, cada segundo é um minuto de obra, a partir das sete da manhã."

> "Abro Séries temporais e escolho o AN-01. O vento começa moderado, perto de 20 quilômetros por hora, e vai subindo. No gráfico há duas linhas, a de atenção em 30, que é o degrau do plano da obra, e a de alerta em 42, que é o número da NR-18. Por volta das sete e quarenta, o pico chega perto de 47 quilômetros por hora, uns 13 metros por segundo. É a rajada da nossa cena, acima de 42, mas longe dos 72 da proibição."

> "Agora a pergunta do título: quem fica sabendo? Na aba Alarmes, cada notificação já traz a ação. Às 7h32 vem a atenção, já com 35 quilômetros por hora, acima dos 30 do plano, e a ação é avisar o operador e o encarregado. Às 7h36 vem o alerta, com 43,8, e a ação é trabalhar só com análise de risco e permissão de trabalho, e avisar o operador. Quando o vento cai, às 7h46 e às 7h50, chegam as normalizações. O anemômetro já existia na grua, porque a norma exige. O que mudou foi o caminho do número. Antes ele ficava num visor da cabine, e agora chega ao painel, ao celular do encarregado e ao técnico de segurança, com hora, histórico e a ação escrita no TARP. A tecnologia trabalha dentro da norma, sem tomar o lugar dela. E o degrau de atenção que o plano da obra escolher é só mais um limite configurado na plataforma."

### 12. Atividade e encerramento (17:30 – 18:30)

**[TELA]** Slide 18 — atividade prática.

> "Na atividade de hoje, para uma obra que você conheça, liste cinco riscos críticos do PGR. Para cada um, indique a proteção coletiva exigida pela NR-18 e uma tecnologia que ajude a verificá-la, com o gatilho de alerta, o responsável pela resposta e o cuidado de privacidade necessário."

**[TELA]** Slide 19 — pontos-chave.

> "Recapitulando, a NR-18 exige o PGR, atualizado conforme a etapa. A ordem das medidas é eliminar, proteger coletivamente, organizar e, por último, o EPI. A norma já pede sensores, como o alarme de ré e o anemômetro da grua, com 42 e 72 quilômetros por hora. A visão computacional detecta EPI com revocação alta e sem identificar pessoas. E o drone inspeciona sem expor ninguém."

**[TELA]** Slide 20 — encerramento.

> "Só que câmeras, crachás e sensores coletam dados de gente e abrem portas para invasores. Como proteger tudo isso? Na última aula, a gente vê LGPD, cibersegurança e o fechamento da disciplina. Te espero na Aula 16!"

---

## Roteiro da Videoaula 16 — "A senha do gateway era 'admin': o elo mais fraco do monitoramento"

**Aula 16 — Privacidade, LGPD e cibersegurança em sistemas IoT de obras (fechamento da disciplina)**

**Duração-alvo:** cerca de 19:00 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:30)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo! Esta é a última aula da disciplina, e o assunto é privacidade, LGPD e cibersegurança em sistemas IoT de obras. Pelo sumário, a gente parte de duas perguntas incômodas numa reunião, passa pela lei, pelos controles de segurança e pelas contas, e termina no laboratório e na despedida. São dois assuntos que costumam ficar para o fim e que, quando dão problema, param a obra. São a proteção de dados pessoais, com a LGPD, e a cibersegurança dos sistemas IoT. No final, eu vou ligar com você as dezesseis aulas da disciplina."

**[TELA]** Slide 3 — as duas perguntas da reunião de aprovação.

> "Na cena de hoje, o sistema de monitoramento está no ar, com sessenta sensores, um gateway LoRaWAN com 4G, câmeras com inteligência artificial nos acessos, voo semanal de drone e o painel no Grafana. Está tudo funcionando, e todo mundo está orgulhoso. Aí, na reunião de aprovação, duas pessoas fazem as perguntas que faltavam. A advogada pergunta: 'podemos filmar os trabalhadores e a casa do vizinho? Por quanto tempo guardamos isso?' E o gerente de TI pergunta: 'a senha do gateway ainda é a de fábrica? E se alguém alterar as leituras do inclinômetro?' A sala fica em silêncio. Um monitoramento que expõe pessoas ou aceita dado adulterado não protege ninguém. Eu respondo às duas, começando pela advogada."

### 2. LGPD: dado pessoal no canteiro (1:30 – 2:30)

**[TELA]** Slide 4 — foto: câmera de vigilância num poste; o que é dado pessoal.

> "A Lei Geral de Proteção de Dados, a LGPD, é a Lei 13.709, de 2018. Ela define dado pessoal como informação relacionada a pessoa natural identificada ou identificável. A palavra que pesa é identificável, porque o dado não precisa trazer o nome. No monitoramento de obras, isso inclui o rosto que aparece na foto do drone ou na câmera, a placa do caminhão e o quintal do vizinho. Inclui também a localização do trabalhador com crachá UWB, o registro de entrada no canteiro e até o registro de quem acessou a plataforma. Há ainda uma categoria especial, a dos dados sensíveis, que inclui biometria, como o reconhecimento facial, e dados de saúde, com regras mais restritas. Essa câmera domo presa ao poste gira, dá zoom e enxerga muito além do canteiro, e tudo o que ela vê, ela trata."

### 3. Bases legais, princípios e o trabalhador (2:30 – 3:40)

**[TELA]** Slide 5 — as bases legais do art. 7º e os princípios do art. 6º.

> "Para tratar dado pessoal, é preciso uma base legal, prevista no artigo 7º, que é o motivo que a lei aceita. As mais comuns no canteiro são o cumprimento de obrigação legal, por exemplo, registros exigidos pelas normas de segurança, a execução de contrato, a proteção da vida e da incolumidade física e o legítimo interesse. Na relação de emprego, o consentimento é frágil, já que o trabalhador dificilmente se sente livre para dizer não ao patrão. Por isso, o consentimento raramente é a melhor base no canteiro."

> "Além da base legal, todo tratamento respeita os princípios do artigo 6º, e quatro deles pesam mais aqui. A finalidade diz para que serve o dado. A necessidade pede o mínimo de dados para essa finalidade. A transparência manda avisar quem é filmado e por quê. E a segurança manda proteger o dado. Um exemplo é a câmera instalada para detectar capacete, que não pode virar, sem aviso, ferramenta para avaliar a produtividade de cada trabalhador. Quando a finalidade muda, o tratamento é outro."

### 4. Privacidade desde a concepção e governança (3:40 – 5:40)

**[TELA]** Slide 6 — máscara de privacidade, desfoque e retenção. Clique em "Máscara de privacidade".

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com os três botões desligados: a câmera vê o "lote vizinho" (pessoa na janela e outra no quintal), a escavação com três trabalhadores (um "sem capacete") e o carro com a placa "ABC1D23"; indicadores "Dados pessoais expostos: 7" e "Imagens guardadas: 2.160 (sem prazo, crescendo)", com o número subindo.
2. Na fala "Clico e aplico a máscara de privacidade": clicar em "Máscara de privacidade". O lote vizinho fica coberto pela tarja "MÁSCARA DE PRIVACIDADE" e o indicador cai para "Dados pessoais expostos: 4".
3. Na fala "Clico de novo e ligo o desfoque": clicar em "Desfocar rostos e placas". Os rostos dos trabalhadores e a placa ficam pixelados: "Dados pessoais expostos: 0".
4. Na fala "o prazo de guarda definido": clicar em "Prazo de guarda: 30 dias". O contador volta a "Imagens guardadas: 2.160 (30 dias, depois apaga)".

> "Na prática, o caminho é pensar em privacidade desde a concepção do sistema, em vez de remendar depois. Na simulação, a câmera enxerga o canteiro e as janelas do prédio vizinho. Clico e aplico a máscara de privacidade, as janelas ficam cobertas na gravação, e os dados pessoais expostos caem de 7 para 4. Clico de novo e ligo o desfoque automático de rostos e placas, e os dados expostos vão a zero. Somam-se a isso o enquadramento do voo do drone no canteiro e o prazo de guarda definido, ou seja, a imagem de segurança fica guardada por um tempo certo e depois é apagada. Entram ainda o aviso nos acessos e a comunicação prévia aos vizinhos. E vale o princípio da aula passada, de detectar o EPI sem identificar a pessoa."

**[TELA]** Slide 7 — controlador, operador, encarregado, RIPD e a ANPD.

> "O controlador é quem decide sobre o tratamento, em geral, a construtora. O operador trata em nome dele, e é a empresa de monitoramento contratada. O encarregado é o canal com os titulares, que são as pessoas donas dos dados, e com a autoridade. Para tratamentos de risco, faz-se o relatório de impacto, o RIPD. Quem fiscaliza é a ANPD, a Autoridade Nacional de Proteção de Dados. Se houver um incidente de segurança com risco ou dano relevante aos titulares, ele deve ser comunicado à ANPD e aos titulares. Pelo regulamento da ANPD, a Resolução 15, de 2024, isso acontece, em regra, em três dias úteis. As sanções incluem multa de até 2% do faturamento, limitada a 50 milhões de reais por infração. E o artigo 46 diz que os agentes de tratamento devem adotar medidas de segurança técnicas e administrativas. É nesse artigo que a LGPD encontra a cibersegurança, e que a pergunta da advogada encontra a do gerente de TI."

### 5. Por que um sistema IoT de obra é alvo (5:40 – 7:10)

**[TELA]** Slide 8 — confidencialidade, integridade e disponibilidade.

> "A segurança da informação protege três propriedades. Pela confidencialidade, só quem deve vê o dado. Pela integridade, o dado não foi alterado. Pela disponibilidade, o dado e o sistema estão lá quando a gente precisa. No monitoramento de obras, a mais crítica é a integridade. Uma leitura de inclinômetro adulterada pode esconder um recalque, e um alerta apagado pode atrasar uma evacuação. É como um termômetro que alguém travou em 36 e meio, em que o paciente arde em febre e ninguém vê. Na nossa disciplina, segurança da informação é questão de segurança estrutural."

**[TELA]** Slide 9 — foto: gateway LoRaWAN no alto de um mastro; a botnet Mirai.

> "E por que o IoT é alvo fácil? Esse gateway LoRaWAN da foto, no alto de um mastro, sobre a cidade, fica exposto no campo, roda anos sem ninguém mexer, raramente é atualizado e, muitas vezes, sai de fábrica com usuário e senha padrão. Em 2016, uma rede de dispositivos sequestrados, a botnet Mirai, tomou o controle de centenas de milhares de câmeras e roteadores testando senhas de fábrica, e usou esses aparelhos para derrubar grandes serviços da internet. Era como andar pela rua testando a mesma chave em todas as portas. Por isso senhas fracas, padrão ou embutidas aparecem em primeiro lugar na lista OWASP IoT Top 10, a referência de vulnerabilidades em internet das coisas."

### 6. Controles mínimos de cibersegurança (7:10 – 9:40)

**[TELA]** Slide 10 — credenciais únicas e o Ato nº 77/2021 da Anatel.

> "Os controles mínimos são cinco. O primeiro são as credenciais, ou seja, trocar toda senha de fábrica no comissionamento, que é a hora de pôr o equipamento para funcionar, ter uma credencial por dispositivo e usar autenticação forte na plataforma e no Grafana. A Anatel, no Ato 77, de 2021, passou a exigir de roteadores e modems a troca da senha padrão e atualizações de segurança. Se a agência reguladora exige isso do roteador da sua casa, o gateway da obra não pode ficar atrás."

**[TELA]** Slide 11 — o caminho do dado: LoRaWAN com AES-128 e MQTT sobre TLS, com ACL por tópico.

Na tela (passo a passo do que clicar, na ordem):
1. O diagrama abre com os três botões desligados: "Inclinômetro I-2 → Gateway → Broker MQTT → Painel", o trecho "LoRaWAN · AES-128" com cadeado verde e o trecho "MQTT · porta 1883" em laranja, "texto puro"; o "interceptador" lê `{"id":"I-2","mm":11.5}` e os indicadores mostram "Interceptador lê a leitura: SIM" e "Publicações indevidas aceitas: 0".
2. Na fala "E o MQTT da Aula 12 deve rodar sobre TLS": clicar em "MQTT com TLS (8883)". O trecho vira "MQTT/TLS · porta 8883" com cadeado, o interceptador só vê "▒▒▓░▒▓▒░▓▒▒▓░ (cifrado)" e o indicador passa a "Interceptador lê a leitura: não".
3. Na fala "Se alguém roubar a credencial dele": clicar em "Credencial do I-2 roubada". Aparecem três tentativas: "PUBLISH obra/cortina/I-2" ("aceito (tópico do próprio I-2)"), "PUBLISH obra/cortina/PZ-01" e "PUBLISH obra/alertas (apagar)", estas duas com "ACEITO: dado falso no sistema"; o contador "Publicações indevidas aceitas" sobe.
4. Na fala "Com a ACL ligada": clicar em "ACL por tópico". O broker passa a "ACL por tópico", as duas tentativas indevidas ficam "bloqueado pela ACL" e o contador para de subir.

> "O segundo é a criptografia no caminho. Na Aula 11 você viu que o LoRaWAN cifra as mensagens com chaves AES-128 entre o sensor e o servidor de rede. E o MQTT da Aula 12 deve rodar sobre TLS, na porta 8883, e não na 1883, em texto puro. Texto puro é cartão-postal, que qualquer um no caminho lê. Com TLS, a mensagem vira carta lacrada, e quem intercepta não lê nem altera o conteúdo. Cada dispositivo se autentica com usuário e senha ou com certificado próprio, e o broker tem listas de controle de acesso por tópico, as ACL. O inclinômetro I-2 só pode publicar em obra, barra cortina, barra I-2. Se alguém roubar a credencial dele e o broker não tiver ACL, o invasor publica o que quiser. Com a ACL ligada, ele não consegue publicar em nome do piezômetro, nem apagar o tópico de alertas."

**[TELA]** Slide 12 — foto: switches num rack; a rede segmentada.

> "O terceiro é a segmentação de rede. Nesses switches do rack é que a rede se divide. Sensores, gateway e câmeras ficam numa rede separada, uma VLAN, isolada da rede administrativa do escritório da obra e, principalmente, do Wi-Fi dos visitantes, e um firewall libera só o tráfego necessário. Se um notebook infectado entrar no Wi-Fi, ele não alcança o broker. O quarto é o firmware, o programa interno de cada aparelho. Ele pede inventário de dispositivos e versões, atualizações assinadas, de preferência remotas, as chamadas atualizações OTA, e substituição do aparelho que não recebe mais correções. E o quinto é a rastreabilidade, com registro de acessos e de alterações, cópia de segurança das séries e conferência de lacunas e saltos estranhos."

### 7. Plano de resposta a incidentes e contrato (9:40 – 12:10)

**[TELA]** Slide 13 — as etapas da resposta a incidentes e as cláusulas do contrato de monitoramento.

> "Só que nenhum controle é perfeito. Por isso, além de prevenir, a obra precisa saber o que fazer quando algo dá errado, como num plano de abandono de prédio. Um plano de resposta a incidentes tem etapas simples. Preparar é saber quem é acionado e ter as cópias de segurança e os contatos prontos. Detectar é perceber o problema, por exemplo, um acesso fora de hora registrado no log ou uma série com um salto impossível. Conter é isolar o gateway, bloquear a credencial e desligar o acesso externo. Erradicar e recuperar é corrigir a causa, trocar todas as senhas, atualizar o firmware e recompor as séries a partir das cópias, registrando cada correção. E, no fim, aprender, ou seja, descobrir o que deixou a porta aberta e como fechá-la de vez. Em paralelo, avalia-se o risco aos titulares e, se for relevante, comunica-se a ANPD e as pessoas afetadas no prazo."

> "Tudo isso fica escrito no contrato. O plano de monitoramento deve ser anexo do contrato, e não um extra. Do lado da proteção de dados, o contrato define quem é controlador e quem é operador, as instruções para o tratamento, a confidencialidade e o dever de avisar imediatamente o controlador sobre qualquer incidente. Do lado da segurança, ele traz os requisitos mínimos, de troca de credenciais padrão, criptografia, segmentação, atualização de firmware, logs e cópias de segurança. Do lado do serviço, ele fixa o nível de serviço, o SLA, com a disponibilidade da plataforma, o tempo entre a leitura e o painel e o prazo para reparar um sensor quebrado. Parece muito, 99,5%? Num mês de 30 dias, um SLA de 99,5% admite 3,6 horas fora do ar. Se a escavação é crítica, o contrato pede mais e exige a regra na borda."

> "Outro item do contrato é a propriedade dos dados. As séries, as nuvens e as imagens são da obra. O contrato deve garantir a entrega em formatos abertos, como CSV e IFC, no fim do serviço, além do prazo de guarda e do descarte do que não for mais necessário. Por fim, vem a responsabilidade técnica, já que o monitoramento tem um profissional responsável, com a respectiva ART."

### 8. Exemplo numérico (12:10 – 13:50)

**[TELA]** Slide 14 — calculadora de senhas, teto da multa e prazo do incidente.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre na aba "Senha", com "Tamanho da senha" em 6 caracteres, "Símbolos possíveis" em 10 e "Tentativas por segundo = 10 elevado a" em 2: "Combinações = 10⁶ ≈ 1.000.000", o tempo "2,8 h" em vermelho e a frase "Ataque online: tentativas contra a interface do gateway."
2. Na fala "Agora, uma senha aleatória de 12 caracteres": clicar em "12 de 62 símbolos, 10⁹/s (offline)": "Combinações = 62¹² ≈ 3,2 × 10²¹", o tempo "≈ 102 mil anos" em verde e "Ataque offline: hash de senha vazado, testado com GPU."
3. Na fala "E a senha de fábrica?": clicar em "Senha de fábrica": "Senha de fábrica: 1 tentativa."
4. Na fala "A segunda conta é a do teto da multa": clicar na aba "Multa" ("Faturamento no Brasil" em 900 R$ mi): "2% × R$ 900 mi = R$ 18,0 mi" e "Multa = R$ 18,0 mi". Na fala "Faturamento de 3,5 bilhões": arrastar o controle até 3.500 R$ mi: "2% × R$ 3.500 mi = R$ 70,0 mi", "Passa do teto: a multa fica limitada a R$ 50 mi por infração." e "Multa = R$ 50,0 mi".
5. Na fala "A terceira conta é a do prazo": clicar na aba "Prazo" ("Dia da descoberta (0 = seg … 4 = sex)" em 3): os cartões marcam "qui" como "descoberta", "sex" e "seg" como dias úteis, "ter" como "prazo final", e a frase diz "Descoberta na quinta: comunicação até terça seguinte."

> "Vamos às contas. A primeira é a da senha do gateway. Uma senha numérica de seis dígitos tem um milhão de combinações. A cem tentativas por segundo, que é um ataque online, direto na tela de login do gateway, ela cai em no máximo dez mil segundos, umas 2,8 horas. Agora, uma senha aleatória de 12 caracteres, escolhidos entre 62 símbolos, que são maiúsculas, minúsculas e algarismos. São 62 elevado a 12, cerca de 3,2 vezes 10 elevado a 21 combinações. Mesmo num ataque offline, seriam uns cem mil anos. Nesse ataque, o invasor já roubou o arquivo com o hash da senha, que é a senha embaralhada, e testa com placa de vídeo a um bilhão de tentativas por segundo. E a senha de fábrica? Uma tentativa, porque ela está no manual, e o manual está na internet."

> "A segunda conta é a do teto da multa, que vai até 2% do faturamento no Brasil no último exercício, limitada a 50 milhões por infração. Com faturamento de 900 milhões, 2% dá 18 milhões. Com faturamento de 3,5 bilhões, 2% daria 70 milhões, mas o teto limita a 50. A terceira conta é a do prazo. A construtora descobre na quinta-feira que as imagens das câmeras foram expostas. São três dias úteis, sem feriados, então a contagem é sexta, segunda e terça, e a comunicação à ANPD sai até terça-feira. Isso só é possível se o plano de resposta a incidentes já estiver escrito antes."

### 9. Encerramento da disciplina (13:50 – 15:40)

**[TELA]** Slide 15 — a jornada das quatro unidades.

> "Chegamos ao fechamento. Na tela está o caminho que a gente fez. Na Unidade 1 vieram os fundamentos. Foram os indicadores de controle de avanço e a curva S, os tipos de drones e seus sensores, a regulamentação da ANAC, do DECEA e da Anatel e o planejamento de uma missão segura, com meteorologia e checklists. Na Unidade 2, a gente pôs o drone em ação. Vieram a fotogrametria com sobreposição e pontos de controle, o GNSS e a precisão dos produtos. Depois, os ortomosaicos, os modelos de superfície e as nuvens de pontos, e por fim os volumes e a comparação entre o projetado e o executado. Na Unidade 3 entraram os sensores, que foram inclinômetros, extensômetros, acelerômetros, temperatura, umidade e poeira, as plataformas embarcadas com Arduino e ESP32, as redes LoRaWAN, Wi-Fi e celulares e o MQTT com as séries temporais. E nesta unidade veio a gestão, com painéis e alertas, BIM e valor agregado, segurança do trabalho e, hoje, proteção de dados e cibersegurança. É bastante coisa, e você deu conta de tudo."

**[TELA]** Slide 16 — foto: edifício em construção com grua; a malha fechada.

> "Se eu tivesse de resumir a disciplina numa ideia só, seria a malha fechada, ou seja, medir, comparar com um limite, decidir, agir e medir de novo. O drone e o sensor medem, o painel e o BIM comparam, e o TARP e o engenheiro decidem e agem, sempre com segurança para quem trabalha e com respeito a quem é medido. Nenhuma tecnologia substitui o engenheiro que conhece o solo, a estrutura e a obra. Mas o engenheiro que domina essa tecnologia decide mais cedo, com mais confiança e com mais gente protegida."

### 10. Laboratório: a senha do gateway da Torre A era admin (15:40 – 17:40)

**[TELA]** Slide 17 — laboratório no simulador da obra Torre A, aberto na aba Segurança e LGPD com todas as proteções desligadas.

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Segurança e LGPD": indicadores "Proteções ligadas: 0 de 6", "Painel do gateway na internet: sim", "Senha do GW-01: admin (fábrica)", "Leituras falsas aceitas: 0" e "Publicações negadas (ACL): 0"; no inventário, "GW-01 · gateway LoRaWAN (grua) · admin/admin · v1.9.0 (2023) · internet, porta 80".
2. Na fala "Na aba Cenários, inicio": clicar na aba "Cenários" e, no cartão "A senha do gateway era admin" (velocidade 1 s = 5 min, duração 4 h), em "Iniciar cenário".
3. Na fala "Volto à Segurança": clicar na aba "Segurança e LGPD" e ler o "Registro do broker", de baixo para cima: "Varredura externa encontrou o painel web do GW-01 (porta 80)." (07:20), "Login admin/admin no painel do GW-01: SUCESSO." (07:25) e "Invasor copia a credencial do broker e conecta pela porta 1883, sem TLS." (07:35). A partir das 07:50, o indicador "Leituras falsas aceitas" começa a subir.
4. Na fala "Olha em Séries temporais": clicar na aba "Séries temporais" e, no seletor "Sensor", escolher "Inclinômetro I-2". A linha real sobe de cerca de 9,4 mm e passa dos 10 mm às 07:52; logo depois de cada leitura real aparece um ponto vermelho ("● falsa") perto de 3 mm, e a linha passa a serrilhar entre os dois. No fim do cenário (cerca de 48 segundos após o início), "Leituras falsas aceitas: 14" na aba Segurança e LGPD.
5. Na fala "Agora eu ligo a ACL por tópico": na aba "Segurança e LGPD", marcar "ACL por tópico no broker"; na aba "Cenários", clicar em "Repetir este cenário"; voltar a "Segurança e LGPD". O registro mostra "Publicação em obra/torre-a/cortina/inclinometro/I-2/desloc NEGADA pela ACL: o cliente GW-01 não pode publicar como sensor.", "Leituras falsas aceitas" fica em 0 e "Publicações negadas (ACL)" sobe (14 no fim).
6. Na fala "E se eu ligar também a credencial única?": marcar "Credencial única por dispositivo", clicar de novo em "Repetir este cenário" (aba "Cenários") e voltar a "Segurança e LGPD": o registro mostra "5 tentativas com senhas de fábrica no GW-01: todas recusadas." e o invasor não passa daí.

Atenção: "Repetir este cenário" mantém as proteções marcadas. Os passos do ataque acontecem nos primeiros 10 segundos de cada rodada; os totais (14 leituras falsas ou 14 publicações negadas) só fecham no fim, cerca de 48 segundos depois.

> "Antes da despedida, eu faço uma última visita à Torre A, com a pergunta do gerente de TI. O simulador abre na aba Segurança e LGPD com tudo desligado, como muito sistema sai da caixa, ou seja, gateway com admin e admin, painel na internet pela porta 80 e broker na 1883, sem TLS. É a casa com a chave debaixo do tapete. Na aba Cenários, inicio o cenário chamado a senha do gateway era admin, em que cada segundo vale cinco minutos."

> "Volto à Segurança e leio o registro do broker. Aos 20 minutos, um robô encontra o painel do gateway. Aos 25, ele faz login com admin e admin, com sucesso. Aos 35, copia a credencial do broker e conecta. E, a partir dos 50 minutos, publica leituras falsas do I-2, de uns 3 milímetros, logo depois de cada leitura real. Olha em Séries temporais, no I-2, que o real passa dos 10 milímetros antes das oito da manhã e chega a quase 12, enquanto os pontos vermelhos ficam lá embaixo. A última leitura do painel é sempre a falsa, e o I-2 aparece verde. Foram catorze leituras falsas aceitas, com a parede se mexendo e o painel dizendo que está tudo bem. É a integridade que a gente discutiu, perdida em menos de uma hora."

> "Agora eu ligo a ACL por tópico e repito o cenário. O invasor ainda entra no gateway, mas o broker nega a publicação, porque o cliente GW-01 não pode publicar como sensor. São zero leituras falsas, e o I-2 aparece em atenção, como deveria. E se eu ligar também a credencial única? São cinco tentativas com senhas de fábrica, todas recusadas, e o invasor nem entra. Cada proteção fecha uma porta. Com senha única, TLS, ACL por tópico, rede separada e firmware em dia, o painel mostra a obra de verdade."

### 11. Atividade e despedida (17:40 – 19:00)

**[TELA]** Slide 18 — atividade; Slide 19 — pontos-chave; Slide 20 — encerramento da disciplina.

> "Na última atividade, para o sistema de monitoramento de uma obra que você escolher, monte uma ficha de privacidade e segurança. Ela traz o inventário de dados pessoais, ou seja, o quê, de quem, base legal, finalidade, prazo de guarda e medida de minimização. Traz também a arquitetura da rede com a segmentação e onde há TLS, cinco controles de cibersegurança com responsável e o fluxo de resposta a incidente até a comunicação à ANPD. Recapitulando, imagens, localização e acessos são dados pessoais, e biometria é dado sensível. Todo tratamento precisa de base legal, finalidade, necessidade e transparência. Integridade do dado é segurança estrutural. Troque as credenciais padrão, use MQTT com TLS, segmente a rede e atualize o firmware."

> "A gente começou esta disciplina com uma pergunta, a de saber se a obra está como deveria estar. Hoje você responde a essa pergunta com método, com dado e com responsabilidade. Da primeira decolagem até a senha do gateway, foi um prazer fazer este percurso com você. Obrigado pela companhia em cada aula, cuide de quem trabalha na obra, e muito sucesso na carreira!"
