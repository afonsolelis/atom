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

> "Bem-vinda e bem-vindo! Vamos continuar a nossa disciplina, agora abrindo a Unidade 4, a última, com a aula de painéis de monitoramento, alertas e limites de alarme. Olhando o sumário: a gente sai de um problema bem real, passa pelo painel, pelos limites e pelo plano de ação, e termina no laboratório e na atividade. E olha o caminho que você já fez até aqui: planejou o voo, processou as imagens, instalou sensores e fez as leituras chegarem por MQTT a um banco de séries temporais. Só que dado guardado não resolve nada sozinho. Agora ele precisa virar decisão. Nesta unidade, a gente vai montar painéis e alertas, integrar drones e sensores ao BIM e ao planejamento da obra, usar a tecnologia a favor da segurança do trabalho, com a NR-18, e, para fechar, proteger o sistema e as pessoas, com LGPD e cibersegurança. Quatro aulas, um mesmo fio: transformar medição em ação."

**[TELA]** Slide 4 — segunda-feira, 7h: 37 alarmes no fim de semana.

> "E a cena de hoje acontece mais do que se imagina. Segunda-feira, sete da manhã. A obra tem sessenta sensores e gera milhares de leituras por dia. No fim de semana, o painel disparou 37 alarmes, e o engenheiro de plantão foi acordado várias vezes. Na segunda, a equipe vai conferir: 35 eram falsos. Um pico de interferência de rádio, um sensor com bateria fraca mandando lixo, o sol da tarde batendo numa escora metálica e dilatando o aço. E o que acontece com essa equipe? Na primeira semana, todo mundo corre. Na segunda semana, corre menos. Na terceira, o pessoal já ignora o celular à noite. É a velha história do menino que gritava 'lobo'. E é exatamente aí que um dos alarmes é real. Esse fenômeno tem nome: fadiga de alarmes. Ele é bem conhecido em hospitais e na indústria de processo, e chega às obras junto com a IoT, a internet das coisas. Então a pergunta da aula é esta: como montar um painel que leva à decisão, e não ao cansaço?"

### 2. Do banco de séries ao painel (2:20 – 5:00)

**[TELA]** Slide 5 — a pilha: sensor, MQTT, Node-RED, InfluxDB e Grafana.

> "Vamos lembrar onde a gente parou na Aula 12. O sensor mede, o datalogger ou o ESP32 publica a leitura por MQTT, o Node-RED trata e encaminha, e o InfluxDB guarda a série temporal. Falta a última camada, a vitrine: a visualização. E a ferramenta mais usada para isso, em obras e em muitos outros setores, é o Grafana. O Grafana é um software de código aberto que se conecta ao banco como uma fonte de dados, em inglês data source, consulta um intervalo de tempo e desenha painéis. Um conjunto de painéis forma um dashboard. Agora repara num detalhe importante: o Grafana não guarda o dado. Ele é como um garçom, que vai até a cozinha buscar o prato toda vez que a tela é atualizada. Por isso, o pedido, que é a consulta, precisa ser bem feito."

**[TELA]** Slide 6 — captura de um dashboard do Grafana e os quatro tipos de painel.

> "Olha na tela um dashboard típico do Grafana: fundo escuro, números grandes no alto e gráficos de série temporal embaixo. Para o monitoramento de obras, quatro tipos de painel resolvem quase tudo. O primeiro é a série temporal: a curva de cada instrumento ao longo do tempo, com os limites desenhados como faixas coloridas, que no Grafana se chamam thresholds. O segundo é o valor único ou o mostrador, o stat e o gauge: a última leitura, pintada de verde, amarelo, laranja ou vermelho, como um semáforo. O terceiro é a linha do tempo de estados, a state timeline, que mostra em que horários cada sensor esteve em cada nível. E o quarto é a planta ou o mapa: os instrumentos posicionados sobre a planta da obra, ou até sobre o ortomosaico que o drone gerou na Unidade 2, cada um colorido pelo seu estado."

> "Dois recursos fazem muita diferença no dia a dia. As variáveis de painel, como sensor ou frente de serviço, deixam você trocar de instrumento num menu, sem duplicar telas. E a agregação. Pensa comigo: um piezômetro lido a cada 15 minutos gera quase cem pontos por dia. Sessenta sensores, um ano, são milhões de pontos. O painel não precisa desenhar todos. A consulta pede a média horária ou o máximo diário, e o dado bruto continua guardado no banco para quem precisar dele."

### 3. O que um bom painel mostra (5:00 – 7:00)

**[TELA]** Slide 7 — as três perguntas do painel operacional.

> "Agora, o que faz um painel ser bom? Eu uso um teste simples, o teste dos dez segundos. Em dez segundos, o painel precisa responder a três perguntas. Algo está fora do normal? Onde? E está piorando? Se o engenheiro precisa abrir cinco abas e fazer conta de cabeça para responder, o painel falhou. E como ele responde às três? Mostrando a planta com o status de cada instrumento, as séries com os limites desenhados e a velocidade, em milímetros por dia, por exemplo. E mais uma lista de alertas com reconhecimento: quem viu, quando viu e o que fez."

**[TELA]** Slide 8 — o sensor mudo: saúde dos instrumentos (painel do Edifício Aurora, fictício).

Na tela (passo a passo do que clicar, na ordem):
1. O painel abre com o relógio "Edifício Aurora (fictício) · 14:00" andando (1 s = 10 min), os seis instrumentos verdes na planta (o FIS-05 em cinza, "manutenção") e o indicador "INC-01: verde, transmitindo".
2. Na fala "Pense no inclinômetro que parou de mandar dados": clicar em "Romper o cabo". A série "INC-01 · deslocamento a 6,5 m (mm)" para e ganha a faixa "sem leituras", mas o ponto INC-01 da planta continua verde e o indicador passa a "INC-01 no painel: verde · sem leitura há 10 min", 20 min, 30 min…
3. Na fala "Sensor mudo não é sensor verde": clicar em "Regra de sensor mudo: desligada" (o botão passa a "Regra de sensor mudo: ligada"). O ponto INC-01 fica lilás com um "?", o indicador mostra "INC-01: SEM DADOS · estado desconhecido", a coluna "última leitura" da tabela "Saúde dos sensores" fica destacada e o "Registro de alarmes" ganha a linha "INC-01 · SEM DADOS há … · NOVO · plantão avisado".
4. Para repetir a demonstração, clicar em "↺".

> "E tem um item que quase todo painel esquece: a saúde dos sensores. Bateria, intensidade do sinal e, principalmente, a hora da última leitura. Pense no inclinômetro que parou de mandar dados ontem à tarde. Se o painel mostra a última leitura recebida, ele continua verde, bonito. Só que ninguém sabe o que está acontecendo com aquela parede. Guarda esta frase. Sensor mudo não é sensor verde. É um estado desconhecido, e precisa de alerta próprio. Olha como o painel muda quando eu ligo essa regra. E tem um detalhe que dá frio na barriga: às vezes, o sensor parou justamente porque a estrutura se moveu e rompeu o cabo."

> "Um último cuidado, sobre o público. O painel operacional, o da equipe de instrumentação, é detalhado e em tempo real. O painel gerencial, o da diretoria, resume tendências, pendências e indicadores de avanço, e esses indicadores a gente vai ver na próxima aula. E fuja dos vícios clássicos: gráfico sem limite desenhado, eixo cortado que transforma meio milímetro numa montanha, arco-íris de cores e, o pior de todos, alerta sem dono. Falando em limite: quem decide onde ele fica?"

### 4. Limites de atenção, alerta e alarme (7:00 – 8:50)

**[TELA]** Slide 9 — de onde vêm os limites; os três níveis.

> "Vamos falar dos limites, começando por de onde eles vêm. Não é o painel que inventa o limite. Ele vem do projeto: o projetista calculou quanto a cortina pode deslocar, quanto o edifício vizinho pode recalcar, que esforço o tirante aguenta. Vem também de normas, da retroanálise de obras parecidas e da sensibilidade de quem está ao lado. Um casarão tombado tolera muito menos que um galpão novo. Com esse valor admissível na mão, a prática é escalonar três níveis acima do normal, como degraus de uma escada. Atenção: o comportamento saiu do esperado, mas está longe do limite. Alerta: está chegando perto do admissível, e as medidas preventivas entram em curso. Alarme: chegou ao valor que exige intervenção imediata, ainda com margem em relação ao estado-limite. A ideia é que cada degrau dê tempo para o próximo."

**[TELA]** Slide 10 — foto: os prédios inclinados de Santos.

> "E cada nível se define por valor e por velocidade. Olha essa foto: é um dos prédios inclinados da orla de Santos, no litoral paulista. São edifícios com fundação rasa sobre camadas de argila mole, que recalcaram de forma diferencial ao longo de décadas, ou seja, um lado afundou mais que o outro. O recalque diferencial é lento. Uma leitura isolada não diz quase nada; é a série longa, com limites claros, que mostra a tendência. E repara: um recalque pequeno que está acelerando preocupa mais do que um recalque grande que já estabilizou. É como febre: além do número no termômetro, importa saber se ela está subindo. Por isso o nível de atenção tem dois gatilhos: um valor, em milímetros, e uma velocidade, em milímetros por dia."

### 5. O plano de ação por gatilhos (8:50 – 10:10)

**[TELA]** Slide 11 — a tabela TARP: nível, gatilho, ação, quem e prazo.

> "Agora a frase mais importante da aula: limite sem ação é enfeite. Os níveis se organizam num plano de ação por gatilhos, em inglês trigger action response plan, o TARP. Ele é um anexo do plano de monitoramento e diz, para cada nível, o que acontece, quem faz e em quanto tempo. Olha o exemplo na tela, para o topo de uma cortina de contenção, com valores ilustrativos. Verde, abaixo de 10 milímetros e menos de meio milímetro por dia: rotina. Amarelo, atenção, a partir de 10 milímetros ou de meio milímetro por dia: aumentar a frequência de leitura, inspecionar e avisar o projetista, no mesmo dia. Laranja, alerta, a partir de 14 milímetros ou de um milímetro por dia: preparar e iniciar o reforço previsto e restringir a frente, em 24 horas. Vermelho, alarme, 18 milímetros: paralisar a escavação na frente, executar a contingência e isolar a área, imediatamente, sob o responsável técnico."

> "Repara que cada linha tem um nome e um prazo. Quando o alerta chega às três da manhã, ninguém precisa decidir, de pijama, quem liga para quem: está escrito. Beleza. Mas e aqueles 37 alarmes do fim de semana?"

### 6. Fadiga de alarmes: persistência, histerese e incerteza (10:10 – 12:50)

**[TELA]** Slide 12 — o princípio da gestão de alarmes: todo alarme exige uma ação.

> "Voltemos a eles. A indústria de processo, as refinarias e as plantas químicas, enfrentou esse problema há décadas e criou normas de gestão de alarmes, como a ANSI/ISA-18.2, equivalente à IEC 62682. O princípio central serve direitinho para a obra: todo alarme deve exigir uma ação. Se não exige, é ruído e deve sair. Com esse princípio na mão, quatro técnicas resolvem a maior parte dos falsos alarmes."

**[TELA]** Slide 13 — simulação: histerese ligada e desligada. Clique em "Sem histerese" e depois em "Com histerese".

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o botão "Sem histerese" aceso e desenha as seis leituras do I-2, uma por segundo (9,8; 10,1; 9,9; 10,2; 9,9; 10,1), recomeçando a cada 9 segundos e meio; acima, os indicadores "Notificações" e "Leituras: n de 6 · sem histerese".
2. Na fala "Sem histerese, clico aqui": clicar em "Sem histerese" para a animação recomeçar. Aparecem as etiquetas "🔔 alerta" nas leituras 2, 4 e 6 e "✓ normalizado" nas leituras 3 e 5; ao fim, "Notificações: 5 (3 alertas, 2 normalizações)".
3. Na fala "Agora clico em com histerese": clicar em "Com histerese". Surge a linha tracejada "só sai abaixo de 9,5", a faixa "ATENÇÃO" vai da leitura 2 até a 6 e o indicador fecha em "Notificações: 1 (1 alerta, 0 normalizações)".

> "A primeira é a persistência: exigir que a condição dure um tempo mínimo, ou duas leituras seguidas, antes de notificar. No Grafana, isso se chama pending period. A segunda é a histerese, e olha a simulação. O inclinômetro oscila em torno de 10 milímetros, com um ruído de uns três décimos: 9,8; 10,1; 9,9; 10,2; 9,9; 10,1. Sem histerese, clico aqui: cada vez que a leitura cruza os 10 para cima, sai uma notificação de alerta, e cada vez que volta para baixo, outra de normalização. Alertas nas leituras 2, 4 e 6; normalizações nas leituras 3 e 5. Três alertas e duas normalizações: cinco notificações em seis leituras. O celular do engenheiro não para. Agora clico em com histerese: o nível entra em 10,0, mas só sai abaixo de 9,5. É a lógica do termostato da geladeira, que liga numa temperatura e só desliga em outra, para o motor não ficar ligando e desligando sem parar. Olha a diferença: o sensor entra em atenção na leitura de 10,1 e fica em atenção. Uma notificação só. E repara que o limite do projeto não mudou: mudou só a regra de saída."

> "A terceira técnica é a confirmação: antes do alarme máximo, um segundo instrumento ou uma leitura manual confirma. É a segunda opinião do médico. E a quarta é a incerteza, a mesma regra de decisão da Aula 8, aplicada aos sensores da Aula 9. Se a leitura mais a incerteza alcança o limite, trate como atenção; se a leitura menos a incerteza já passou do limite, o nível está confirmado. E não se esqueça da limpeza da série, da Aula 12: um pico espúrio que sobe seis milímetros e volta no dia seguinte não pode acordar ninguém. Certo. E como a gente configura tudo isso na prática?"

### 7. Alertas no Grafana (12:50 – 14:30)

**[TELA]** Slide 14 — anatomia de uma regra de alerta no Grafana.

> "No Grafana Alerting, uma regra de alerta tem cinco partes. A consulta: por exemplo, o máximo dos últimos 15 minutos do inclinômetro I-2. A condição: acima de 14 milímetros. O intervalo de avaliação: a cada minuto, digamos. O período pendente: a condição tem de se manter, por exemplo, por 30 minutos. É a persistência que a gente acabou de ver. E os rótulos, como severidade igual a alerta e frente igual a cortina norte. Os rótulos funcionam como o endereço no envelope: são eles que, pelas políticas de notificação, levam a mensagem ao ponto de contato certo, seja o e-mail da equipe, um aplicativo de mensagens, um SMS ou o telefone de plantão. E existe o silenciamento, para manutenção programada. Sempre com hora para acabar, senão vira esquecimento."

**[TELA]** Slide 15 — foto: sala de controle do Centro de Operações Rio; a regra crítica na borda.

> "Olha essa sala de controle, do Centro de Operações do Rio, com a parede de telas. É bonito, mas não se iluda: a tela não salva ninguém sozinha. Dois cuidados. Primeiro, a regra crítica, por exemplo, ligar a bomba reserva se o nível d'água subir, roda também na borda, ou seja, no controlador do canteiro ou no Node-RED junto ao gateway, como você viu nas Aulas 10 e 12. O painel depende da internet; a bomba não pode depender. Segundo, o sistema precisa avisar quando para de receber dados. No Grafana, há tratamento para ausência de dados na regra. Configure isso: é o seu alerta de sensor mudo."

### 8. Exemplo numérico (14:30 – 15:50)

**[TELA]** Slide 16 — calculadora: velocidade e tempo até o próximo nível.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: eles abrem com "Leitura atual do I-2" em 11,5 mm, "Velocidade" em 1,2 mm/dia, "Alarmes no fim de semana" em 37 e "Alarmes verdadeiros" em 2.
2. Na fala "Pelo valor, ele está em atenção": apontar "Pelo valor: atenção", "Pela velocidade: alerta" e o destaque "Nível do I-2: ALERTA".
3. Na fala "Quanto tempo até o alerta por valor?": apontar "Dias até 14 mm: 2,1 dias" e "Dias até 18 mm: 5,4 dias", com as duas barras.
4. Na fala "Mexo aqui na velocidade": arrastar "Velocidade" de 1,2 até 0,3 mm/dia. Muda para "Pela velocidade: normal", "Nível do I-2: ATENÇÃO", "Dias até 14 mm: 8,3 dias" e "Dias até 18 mm: 21,7 dias", e as barras crescem. Devolver a 1,2.
5. Na fala "E a última conta": apontar "Alarmes que exigiam ação: 5,4 %".

> "Vamos às contas, sem pressa. O inclinômetro I-2 está em 11,5 milímetros e sobe 1,2 milímetro por dia. Pelo valor, ele está em atenção, entre 10 e 14. E pela velocidade? 1,2 é maior que 1: ele já está em alerta. Quanto tempo até o alerta por valor? Quatorze menos 11,5 dá 2,5, dividido por 1,2: uns 2,1 dias. E até o alarme? Dezoito menos 11,5 dá 6,5, dividido por 1,2: 5,4 dias. Conclusão: pela velocidade, o I-2 já está em alerta. O reforço é preparado agora, e a frequência de leitura passa para a cada seis horas. Mexo aqui na velocidade: se ela cair para 0,3, o prazo até os 14 milímetros passa de 2,1 para 8,3 dias, e o nível volta a ser só atenção. Viu? É a velocidade que manda."

> "E a última conta, a dos 37 alarmes. Dois eram verdadeiros. Dois divididos por 37 dá 0,054: só 5,4% dos alarmes exigiam ação. Em 19 de cada 20 vezes, o alarme era ruído. É a receita da fadiga. E são exatamente esses 35 que a persistência, a histerese e o alerta de saúde do sensor eliminam. Quer ver isso acontecendo na nossa obra?"

### 9. Laboratório: o fim de semana dos alarmes no simulador (15:50 – 17:50)

**[TELA]** Slide 17 — laboratório no simulador da obra Torre A, aberto na aba Alarmes (regras, notificações e o TARP dos inclinômetros).

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Alarmes": relógio em "07:00", indicador "Notificações: 0" e "Regras ligadas: 1 de 7" (só "Limite por velocidade" marcado; "Histerese" e "Persistência (2 leituras)" desmarcadas).
2. Na fala "Vou rodar o fim de semana": clicar na aba "Cenários" e, no cartão "37 alarmes num fim de semana" (velocidade 1 s = 1 h, duração 2,5 dias), em "Iniciar cenário". O relógio pula para "00:00" (sábado, 21/11; a data só aparece na coluna "Hora" das notificações) e o botão do topo passa a "Pausar".
3. Na fala "Volto à aba Alarmes": clicar na aba "Alarmes". A tabela "Notificações" se enche de linhas do I-2 ("atenção", "valor 10,… mm", seguida de "normal", "normalizou (9,… mm)") e do PZ-01 ("valor 7,0… m"). Quando o cenário termina, cerca de 60 segundos depois (o botão volta a "Iniciar"), apontar "Notificações no cenário: 44" e "Sensores em alerta ou alarme: 0".
4. Na fala "Agora eu ligo as duas regras": no painel "Regras", marcar "Histerese" e "Persistência (2 leituras)" (o indicador passa a "Regras ligadas: 3 de 7").
5. Na fala "E repito o cenário": clicar na aba "Cenários", em "Repetir este cenário" (na linha do tempo), e voltar à aba "Alarmes". Ao fim, "Notificações no cenário: 0" e a tabela mostra "Nenhuma notificação."; apontar o painel "TARP dos inclinômetros", embaixo.

Atenção: "Repetir este cenário" mantém as regras marcadas. Só com a "Histerese", o fim de semana ainda dá 34 notificações; com as duas regras, nenhuma. Ao sair e voltar a este slide, o simulador reinicia sozinho, com as duas regras desligadas.

> "Então vamos para a Torre A, o simulador da disciplina. O painel está como num sistema recém-instalado: só o limite por velocidade está ligado. Vou rodar o fim de semana. Sábado, meia-noite, ninguém na obra, e cada hora passa em um segundo. O I-2, o inclinômetro junto ao prédio antigo, está em uns 9,7 milímetros, oscilando com o ruído normal do instrumento, logo abaixo do nível de atenção, de 10. O piezômetro PZ-01 está em uns 6,85 metros, logo abaixo dos 7. Os dois estão na beirinha do limite."

> "Volto à aba Alarmes e olha a tabela. Atenção, normalizou; atenção, normalizou. Parece pisca-pisca de Natal. Cada cruzamento do limite, para cima ou para baixo, vira uma notificação no celular do engenheiro. No fim do fim de semana: 44 notificações, 32 do I-2 e 12 do PZ-01. Mais até que os 37 da nossa história. E quantas exigiam alguma ação? Nenhuma. Nenhum sensor chegou sequer a alerta. Na segunda-feira, essa equipe já não confia no painel."

> "Agora eu ligo as duas regras que a gente viu. A histerese, que só deixa o I-2 sair da atenção abaixo de 9,5 milímetros, e o PZ-01 abaixo de 6,8 metros. E a persistência, que só sobe de nível quando duas leituras seguidas confirmam. E repito o cenário: o mesmo fim de semana, com o mesmo ruído. Resultado: zero notificações. O engenheiro dormiu. E repara no TARP, embaixo: os limites continuam 10, 14 e 18 milímetros. O limite do projeto não mudou; mudou a regra de notificação. Se o I-2 começar a subir de verdade, duas leituras acima de 10 bastam para o aviso chegar. Painel que avisa demais deixa de ser ouvido; painel bem configurado é ouvido quando importa."

### 10. Atividade e encerramento (17:50 – 19:20)

**[TELA]** Slide 18 — atividade prática no Grafana.

> "A atividade de hoje é mão na massa. Abra o Grafana, instalado no seu computador ou na demonstração pública, em play.grafana.org. Monte um dashboard com três painéis: uma série temporal de um sensor, que pode ser simulado ou vir do InfluxDB da Aula 12, com as faixas de atenção, alerta e alarme; um painel de valor colorido pelo nível; e um painel com a hora da última leitura. Depois, crie uma regra de alerta com período pendente e escreva a linha do TARP correspondente: gatilho, ação, responsável e prazo."

**[TELA]** Slide 19 — pontos-chave.

> "Vamos recapitular. O Grafana consulta o banco de séries e mostra séries com limites, valor atual, estados e a planta. Os limites vêm do projeto, em atenção, alerta e alarme, por valor e por velocidade. O TARP dá a cada nível uma ação, um dono e um prazo. Persistência, histerese, confirmação e incerteza combatem a fadiga de alarmes, e sensor mudo também é alarme. E a regra crítica roda na borda."

**[TELA]** Slide 20 — encerramento.

> "Mas repara: o painel mostra o sensor. E o cronograma, o orçamento, o modelo da obra, onde ficam? Na próxima aula, a gente pendura drones e sensores no BIM e no planejamento e controle. Te espero na Aula 14!"

---

## Roteiro da Videoaula 14 — "O drone diz 41%, a planilha diz 62%: quem está certo?"

**Aula 14 — Integração dos dados com BIM e com o planejamento e controle de obras**

**Duração-alvo:** cerca de 18:50 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:40)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo! Vamos continuar a nossa disciplina, agora com a aula de integração dos dados com o BIM e com o planejamento e controle de obras. Olhando o sumário: a gente sai de uma reunião de obra que não fecha, passa pelo modelo, pelo cronograma e pelo custo, e termina no laboratório e na atividade. Na aula passada, o painel transformou leituras em alertas com dono. Hoje a gente sobe um degrau: vai ligar o que os drones e os sensores medem ao modelo da obra e ao planejamento e controle, ou seja, ao cronograma, à medição de avanço, à curva S e ao custo."

**[TELA]** Slide 3 — foto: "avanço físico de 62%, conforme o cronograma".

> "A cena é esta. Reunião mensal de obra. A gerenciadora projeta a planilha e anuncia: avanço físico de 62%, conforme o cronograma. Todo mundo concorda com a cabeça. Só que o drone voou ontem, a nuvem de pontos está pronta, e os sensores mandam leitura a cada 15 minutos. Cadê tudo isso na reunião? O problema é que cada dado mora numa casa diferente: o drone numa pasta, os sensores numa plataforma, o cronograma numa planilha e o projeto num arquivo que ninguém abre na reunião. E aí ninguém consegue responder a duas perguntas simples. O que foi construído é o que deveria estar pronto nesta data? E quanto isso custou, comparado ao que foi feito? Guarda esse 62%. No fim desta aula, você vai mostrar que ele não para em pé."

### 2. BIM: o modelo é informação (1:40 – 3:30)

**[TELA]** Slide 4 — CAD × BIM; foto de um modelo BIM.

> "Primeiro, vamos desfazer uma confusão. Muita gente acha que BIM é desenho em 3D. Não é. BIM, de Building Information Modeling, é modelagem da informação da construção. E a palavra mais importante aí é informação. No CAD, uma linha é uma linha: o software não sabe que aquilo é um pilar. No BIM, cada elemento é um objeto, com geometria, propriedades e relações. É como se cada peça da obra tivesse certidão de nascimento. Aquele retângulo é o pilar P12, de concreto C35, concretado em 14 de março, que pertence ao terceiro pavimento e apoia a viga V20. É essa a definição que você encontra no Manual de BIM, de Eastman e colegas, um dos livros da nossa bibliografia. Olha o modelo na tela: telhado, fachadas, estacionamento. Cada peça ali sabe o que é."

**[TELA]** Slide 5 — openBIM, IFC, GUID, IfcSensor e IfcTask.

> "Só que, numa obra real, cada equipe usa um software diferente. Como esses modelos conversam? Pelo openBIM, baseado no IFC, as Industry Foundation Classes. O IFC é um esquema aberto, mantido pela buildingSMART e normalizado como ISO 16739-1. Aberto quer dizer que não pertence a nenhum fabricante. E agora o detalhe que importa para a nossa disciplina: cada objeto do IFC tem um identificador global único, o GUID. Pensa nele como o CPF do elemento. É nesse identificador que a gente pendura tudo o que vem do canteiro. Existe até uma classe para instrumentos, o IfcSensor, e uma para atividades do cronograma, o IfcTask. Ou seja: o sensor e o cronograma cabem dentro do modelo."

### 3. 4D, 5D e a lei (3:30 – 5:20)

**[TELA]** Slide 6 — as dimensões do BIM.

> "Olha o quadro das chamadas dimensões do BIM. O 3D é o modelo com informação. Quando eu ligo cada elemento a uma atividade do cronograma, eu ganho o 4D: o modelo cresce no tempo, como um filme da obra. Eu arrasto uma data e vejo o que deveria estar pronto naquele dia. Quando eu ligo também quantidades e custos, chego ao 5D: orçamento, medição e fluxo de caixa extraídos do modelo. Depois do 5D, a numeração vira bagunça, e cada autor chama o 6D de uma coisa. Não se prenda ao número. O que importa é o uso."

**[TELA]** Slide 7 — linha do tempo do Decreto nº 10.306/2020 e a ISO 19650.

> "E isso já é lei para muita obra no Brasil. A Estratégia BIM BR, do Decreto 9.983, de 2019, hoje está no Decreto 11.888, de 2024, que substituiu o anterior. O Decreto 10.306, de 2020, tornou o BIM obrigatório, em fases, nas obras federais abrangidas. Desde 2021, nos projetos. Desde 2024, e é essa a fase que nos interessa, também na execução: orçamentação, planejamento e controle da obra e atualização do modelo as-built, que é o modelo do que foi realmente construído. A partir de 2028, na gestão e manutenção. E a Lei 14.133, de licitações, manda adotar o BIM preferencialmente sempre que adequado ao objeto. Para organizar tanta informação, a série ISO 19650 traz o ambiente comum de dados, o CDE. Nele, cada arquivo passa por estados: em elaboração, compartilhado, publicado, arquivado. E repara: leitura de sensor e nuvem de pontos também são informação da obra. Precisam de dono, versão e estado."

### 4. Do canteiro ao modelo: os três fluxos (5:20 – 7:00)

**[TELA]** Slide 8 — diagrama: drone, sensores e pendências chegando ao GUID.

> "Agora, a integração propriamente dita. São três fluxos chegando ao modelo, como três rios que deságuam no mesmo lugar. Primeiro fluxo: drone para modelo. A nuvem de pontos, já registrada nas coordenadas do projeto, como você viu na Aula 7, é comparada ao modelo, e a técnica dessa comparação você aprendeu na Aula 8. Aqui, a pergunta é de controle: quais elementos já existem? Cada elemento confirmado recebe uma data de execução. Segundo fluxo: sensores para modelo. O identificador de cada inclinômetro, piezômetro ou extensômetro da Aula 9 é associado ao GUID do elemento onde ele está. A partir daí, o painel da aula passada pinta o próprio modelo: a parede da cortina fica amarela quando o inclinômetro entra em atenção. Terceiro fluxo: pendências. Cada desvio, cada não conformidade, vira um tópico BCF, o BIM Collaboration Format, preso ao elemento, com responsável e prazo."

**[TELA]** Slide 9 — foto: scan-to-BIM de uma casa de máquinas (nuvem em cinza, tubos modelados em azul).

> "Olha essa imagem: a nuvem de pontos de uma casa de máquinas, em cinza, e as tubulações modeladas por cima, em azul. É assim que o capturado e o modelado se encontram. Mas tem um cuidado: o vínculo entre sensor e elemento também é informação gerida. Imagina se o inclinômetro I-2 for associado por engano ao trecho errado da cortina. O modelo pinta de amarelo a parede que está bem e deixa verde a que está se mexendo. É etiqueta trocada no remédio. Por isso, esse vínculo tem dono, é conferido em campo e fica registrado no CDE."

### 5. O 4D e a medição de avanço físico (7:00 – 8:30)

**[TELA]** Slide 10 — o BIM 4D em 3D: arraste a semana.

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com o controle "Semana da obra" em 22: indicadores "Semana 22 · previsto 8,2 pav.", "Executado 6,2 pav." e "Executado ÷ previsto 0,75"; no topo do prédio, "Atraso: 2,0 pavimento(s)", com dois pavimentos em vermelho.
2. Na fala "Arrasto da semana 22 até a 32": arrastar o controle até 32. O contorno azul chega ao 12º pavimento ("previsto 12,0 pav."), o sólido fica em "Executado 9,2 pav.", a razão vai a 0,77 e o topo mostra "Atraso: 2,8 pavimento(s)", com três pavimentos em vermelho.
3. Na fala "você vê onde está": arrastar a cena com o mouse para girar o prédio e mostrar os pavimentos vermelhos.

Atenção: pare na semana 32 (é o que o painel do slide pede). Da semana 34 em diante o atraso diminui e, na 40, o prédio aparece "Dentro do previsto".

> "Vamos ver o 4D funcionando. Na tela, um edifício. O contorno é o que o cronograma previa até a semana escolhida; o sólido é o que a nuvem confirmou como executado; e o vermelho é o que estava previsto e não foi feito. Arrasto da semana 22 até a 32: olha o vermelho crescendo, de dois para quase três pavimentos de atraso. Percebe a diferença? Na planilha, o atraso é um número. No 4D, você vê onde está, em que pavimento e desde quando."

**[TELA]** Slide 11 — foto aérea: conjunto residencial em construção; avanço físico ponderado.

> "E como se mede o avanço físico? Olha essa vista de drone de um conjunto residencial: blocos em estágios diferentes. Dá para contar quantos estão com cobertura, quantos só com estrutura. Mas atenção: serviços diferentes não se somam. Não dá para somar metro cúbico de concreto com metro quadrado de alvenaria, do mesmo jeito que não dá para somar banana com laranja. Por isso, cada serviço recebe um peso, em geral a sua participação no orçamento, como ensina o Mattos no Planejamento e controle de obras, outro livro da nossa bibliografia. O avanço global é a média ponderada. E aqui está a mudança: o modelo dá as quantidades previstas, e o drone, a nuvem e as câmeras dão as quantidades executadas. A medição sai do campo, não da planilha preenchida de memória."

### 6. Curva S e valor agregado (8:30 – 10:00)

**[TELA]** Slide 12 — curva S prevista e realizada.

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o controle "Mês da medição" em 10 e a curva realizada (amarela) se desenhando por baixo da prevista (azul); indicadores "Mês 10 · previsto 45,0%", "Realizado 40,8%" e "Desvio -4,2 p.p.".
2. Na fala "que começa devagar, acelera no meio da obra": arrastar o controle para 4 ("previsto 7,7%", "Realizado 7,5%") e depois para 8 ("previsto 30,2%", "Realizado 28,2%"): o desvio cresce mês a mês.
3. Na fala "Se a realizada fica abaixo, a obra está atrasada": voltar ao mês 10 e apontar a barra vermelha "−4,2 p.p." entre as duas curvas.

> "Lembra da curva S, lá da Aula 1? É o avanço acumulado previsto ao longo do tempo, que começa devagar, acelera no meio da obra e desacelera no fim. Com a medição de campo, a gente desenha a curva realizada ao lado da prevista. Se a realizada fica abaixo, a obra está atrasada. Mas atraso em prazo é só metade da história. Falta a outra metade: o custo."

**[TELA]** Slide 13 — valor planejado, valor agregado e custo real; IDP e IDC.

> "Para isso existe o gerenciamento do valor agregado, que compara três grandezas na mesma data. VP, valor planejado: o custo orçado do que deveria estar pronto. VA, valor agregado: o custo orçado do que foi executado de fato, ou seja, o avanço físico medido vezes o orçamento. E CR, custo real: o que efetivamente se gastou. Com elas, a gente monta dois índices. O IDP, índice de desempenho de prazo, é igual a VA sobre VP. O IDC, índice de desempenho de custo, é igual a VA sobre CR. A leitura é simples: abaixo de 1, o IDP diz que a obra está atrasada; abaixo de 1, o IDC diz que ela está gastando mais do que agrega. E repara onde entra a nossa disciplina: o VA depende do avanço físico. Se o avanço é chutado, o VA é chutado, e os índices também."

### 7. Exemplo numérico (10:00 – 11:40)

**[TELA]** Slide 14 — calculadora de avanço ponderado e valor agregado.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: eles abrem com "Fundações executadas" em 100 %, "Estrutura executada" em 50 %, "Alvenaria executada" em 10 %, "Instalações executadas" em 5 % e "Custo real CR" em 8,60 R$ mi.
2. Na fala do avanço ("Dá 0,4075"): apontar as barras "100% → 15,00 p.p.", "50% → 22,50 p.p.", "10% → 2,50 p.p." e "5% → 0,75 p.p." e a barra "Obra inteira" com "AF = 40,75%", antes da marca "previsto 45%".
3. Na fala "Agora o valor agregado": apontar as barras VP 9,00, VA 8,15 e CR 8,60, "IDP = VA/VP 0,91 atrasada", "IDC = VA/CR 0,95 gasta mais do que agrega" e "Custo final estimado = 20 ÷ IDC ≈ R$ 21,1 mi".
4. Na fala "Mexo aqui no avanço da estrutura": arrastar "Estrutura executada" de 50 até 70 %. Muda para "70% → 31,50 p.p.", "AF = 49,75%", VA 9,95, "IDP = VA/VP 1,11 adiantada", "IDC = VA/CR 1,16 gasta menos do que agrega" e "≈ R$ 17,3 mi". Devolver a 50 %.

> "Vamos à conta, passo a passo. Obra de 20 milhões de reais. No mês 10, a curva S previa 45%. A medição deu o seguinte. Fundações, peso de 15%, 100% concluídas, conforme o as-built. Estrutura, peso de 45%: a nuvem confirma 2.250 de 4.500 metros cúbicos, ou seja, 50%. Alvenaria, peso de 25%, 10%, medida no ortomosaico. Instalações, peso de 15%, 5%, pela vistoria. Agora é só multiplicar cada peso pelo que foi feito e somar. Avanço físico: 0,15 vezes 1, mais 0,45 vezes 0,5, mais 0,25 vezes 0,1, mais 0,15 vezes 0,05. Dá 0,4075, uns 40,8%. Arredondando, 41%."

> "Agora o valor agregado. VP: 45% de 20 milhões, 9 milhões. VA: 40,75% de 20 milhões, 8,15 milhões. O custo real apurado foi de 8,6 milhões. IDP: 8,15 sobre 9, cerca de 0,91. A obra agregou 91% do que deveria: está atrasada. IDC: 8,15 sobre 8,6, cerca de 0,95. Está gastando 5% a mais do que agrega. Mantido esse desempenho, o custo final estimado é 20 milhões dividido por 0,95: uns 21,1 milhões. E o 4D mostra onde está o problema: a estrutura atrasada está puxando a alvenaria. Então, quem está certo, a planilha dos 62% ou o drone dos 41%? O drone, com o modelo e a medição rastreável. Mexo aqui no avanço da estrutura: se fosse 70%, o IDP passaria de 1. É o campo que decide."

### 8. A rotina de integração na obra (11:40 – 14:20)

**[TELA]** Slide 15 — a rotina semanal: voo, processamento, comparação, 4D e reunião.

> "Tudo isso parece bonito no slide. Mas como vira rotina numa obra de verdade? Eu gosto de pensar numa semana típica. Segunda-feira de manhã, o drone voa a missão de sempre, com o mesmo plano de voo e os mesmos pontos de controle, para que um mês seja comparável com o outro. Segunda à tarde, as imagens são processadas e geram ortomosaico e nuvem de pontos. Terça, a nuvem é registrada nas coordenadas do projeto e comparada ao modelo: os elementos confirmados recebem a data de execução no 4D, e os desvios viram tópicos BCF. Enquanto isso, as leituras dos sensores chegam o tempo todo e vão pintando o modelo pelo nível de alerta. Quarta, o planejamento atualiza o avanço físico ponderado, o valor agregado e a curva S realizada. E quinta é a reunião de obra, que agora começa pelo painel, e não pela planilha."

> "Repara em três cuidados nessa rotina. Primeiro, a repetibilidade. Se cada voo usa altura, sobreposição e pontos de controle diferentes, a comparação de um mês com o outro mistura mudança da obra com mudança do método. É como se pesar cada dia numa balança diferente. Segundo, a rastreabilidade: cada número do relatório precisa apontar para a fonte, ou seja, qual voo, qual nuvem, qual versão do modelo, qual sensor. É o ambiente comum de dados que guarda essa trilha. Terceiro, a responsabilidade: o software sugere que um elemento foi executado, mas quem confirma a medição, que vai virar pagamento, é o engenheiro. Em contrato de obra pública, inclusive, a medição tem efeito financeiro, e o fiscal precisa conseguir refazer a conta."

> "E há uma vantagem que aparece logo nos primeiros meses: a conversa na reunião muda de natureza. Em vez de discutir se a estrutura está em 60% ou em 50%, a equipe olha o 4D, vê quais pavimentos atrasaram e pergunta por quê. Faltou fôrma? A grua ficou parada por vento? A concretagem esperou o resultado do ensaio? É o planejamento e controle do Mattos funcionando com dado de campo. E, quando o atraso aparece cedo, ainda dá tempo de reprogramar a sequência, reforçar a equipe ou renegociar o fornecimento, antes que ele vire multa contratual."

### 9. Do modelo ao gêmeo digital (14:20 – 15:20)

**[TELA]** Slide 16 — sombra digital e gêmeo digital: fechando a malha.

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com o botão "Malha fechada" aceso, os indicadores "Distorção angular: 0" e "Situação: normal" e os pontos amarelos "dados dos sensores →" indo do prédio real ao gêmeo digital.
2. Na fala "o dado vai sozinho da obra para o modelo": clicar em "Malha aberta" e depois em "▶ Simular recalque". Os dois prédios inclinam juntos, o gêmeo passa de verde a amarelo e vermelho e, em uns dois segundos, aparece "Situação: ALERTA — limite 1/500". Clicar de novo em "▶ Simular recalque" para parar.
3. Na fala "Quando a decisão também volta automaticamente à obra": clicar em "↺ Reiniciar", em "Malha fechada" e em "▶ Simular recalque". Perto de "Distorção angular: 1/1.000" surge o fluxo vermelho "← comando / ação na obra", o indicador fica em "Situação: atenção · ação aplicada" e a inclinação praticamente para.

> "Uma última peça. Quando o modelo é atualizado automaticamente pelo canteiro, com a nuvem confirmando elementos e os sensores pintando a cortina, ele é uma sombra digital: o dado vai sozinho da obra para o modelo. Olha a simulação em malha aberta: o gêmeo acompanha o recalque e fica vermelho, mas ninguém age. A sombra imita, só que não segura ninguém. Quando a decisão também volta automaticamente à obra, com a plataforma reprogramando a frente no 4D e acionando a equipe, temos um gêmeo digital: em malha fechada, a ação chega antes do alerta, e a inclinação para. Na prática da construção, o mais comum, e muito útil, é a sombra digital com um engenheiro fechando a malha da Aula 1: medir, comparar com o planejado, decidir, agir e medir de novo."

### 10. Laboratório: o sensor pinta o elemento do modelo (15:20 – 17:30)

**[TELA]** Slide 17 — laboratório no simulador da obra Torre A, aberto na aba Drone e BIM com o cenário do recalque do I-2 já em andamento.

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Drone e BIM" e o cenário "O I-2 acelera ao lado do prédio antigo" começa sozinho: relógio a partir de "07:00", 1 s = 1 h, botão do topo em "Pausar". Não clicar em nada nos primeiros segundos.
2. Na fala "Olha a linha do I-2": na tabela "Sensores no modelo BIM", apontar a linha "I-2 · Cortina de estacas — painel P05 (junto ao prédio antigo) · 0Fh3Wd8Lp1QsY6uRz9KcB2". O nível aparece "atenção" logo no começo (11,3 mm) e passa a "alerta" com cerca de 12 h de série, uns 12 segundos depois do início (velocidade de 1,31 mm/dia).
3. Na fala "Antes do voo": apontar os indicadores "Avanço medido: 38,7%", "Previsto (curva S): 45,0%", "Dito na reunião: 62%" e "IDP = VA/VP: 0,86".
4. Na fala "Clico em Voar e processar": clicar em "Voar e processar o voo desta semana". O simulador vai sozinho para a aba "Canteiro" e o ponto "drone" varre o terreno em oito faixas; esperar a varredura terminar nessa aba (cerca de 4 segundos). Apontar o ponto I-2 laranja na cortina.
5. Na fala "Volto à aba Drone e BIM": clicar na aba "Drone e BIM". A tabela "Voos" ganha a linha "16/11 · 2,1 cm/px · 6 · 2,3 cm · 46.900 m³ · 40,8%", ao lado da mensagem "Voo de 16/11 processado: 46.900 m³ escavados (a planilha dizia 48.200)."; os indicadores passam a "Avanço medido: 40,8%", "VP · VA · CR (R$ mi): 9,00 · 8,15 · 8,60", "IDP = VA/VP: 0,91" e "IDC = VA/CR: 0,95"; em "Avanço físico ponderado", as barras ficam em "100% / 100%", "50% / 55%", "10% / 15%" e "5% / 10%".

Atenção: a varredura do drone só avança com a aba Canteiro aberta; se voltar antes, ela fica parada e o voo não é processado. O cenário do recalque continua rodando durante o voo (dura 4 dias simulados, cerca de 96 segundos). Ao sair e voltar a este slide, o simulador reinicia e o cenário recomeça.

> "Agora, a Torre A. O simulador abre na aba Drone e BIM com um cenário já rodando: o I-2, o inclinômetro da cortina junto ao prédio antigo, começa em 11,5 milímetros e sobe 1,2 milímetro por dia. São os mesmos números da conta da aula passada. Cada segundo aqui é uma hora de obra."

> "Olha a linha do I-2 na tabela de sensores no modelo BIM. Ela liga o sensor ao elemento: cortina de estacas, painel P05, junto ao prédio antigo, com o seu GUID. É o segundo fluxo da aula funcionando. O nível já aparece em atenção, porque passou dos 10 milímetros. E, com umas 12 horas de série, a velocidade fica calculável: cerca de 1,3 milímetro por dia, acima de 1. O painel P05 passa a alerta cerca de um dia e meio antes de o valor chegar aos 14. E olha o ganho: quem abre o modelo vê qual parede está se mexendo, e não só qual sensor."

> "Agora o primeiro fluxo. Antes do voo, o avanço medido é o do voo de 9 de novembro: 38,7%, contra 45% previstos e os 62% ditos na reunião. Clico em Voar e processar o voo desta semana. O simulador vai para o canteiro, e o drone varre o terreno em faixas, como quem corta grama. Volto à aba Drone e BIM: o voo de 16 de novembro mediu 46.900 metros cúbicos escavados, e a planilha dizia 48.200. O avanço ponderado sobe para 40,8%. VP de 9 milhões, VA de 8,15 e custo real de 8,6. IDP de 0,91 e IDC de 0,95: exatamente a nossa conta. Então fica assim: o GUID leva a leitura ao elemento; o voo leva o executado ao cronograma e ao custo. E os 62% da reunião continuam sem parar em pé."

### 11. Atividade e encerramento (17:30 – 18:50)

**[TELA]** Slide 18 — atividade prática.

> "A atividade de hoje: pegue o cronograma de uma obra, pode ser acadêmico, com quatro ou cinco serviços e seus pesos. Para uma data, invente as quantidades que o drone e os sensores mediram. Calcule o avanço físico ponderado, o VP, o VA, um custo real plausível, o IDP e o IDC. Desenhe a curva S prevista e a realizada. E escreva o tópico BCF da frente mais atrasada: elemento, problema, responsável e prazo."

**[TELA]** Slide 19 — pontos-chave.

> "Vamos recapitular. BIM é modelo de informação, e o IFC com o GUID liga sensores, nuvens e pendências a cada elemento. 4D é modelo mais cronograma; 5D, mais custos; e, desde 2024, as obras federais abrangidas usam BIM no planejamento e controle. O avanço físico é ponderado; o modelo dá o previsto, e o campo dá o executado. Curva S e valor agregado transformam medição em decisão."

**[TELA]** Slide 20 — encerramento.

> "Só que a obra não é só prazo e custo. É gente trabalhando em altura, ao lado de máquinas e sob a lança de uma grua. Quem cuida dessa gente? Na próxima aula, a NR-18 e a tecnologia a favor da segurança. Te espero na Aula 15!"

---

## Roteiro da Videoaula 15 — "Rajada de quase 47 km/h na grua: a tecnologia vê o risco antes do acidente?"

**Aula 15 — Segurança do trabalho, NR-18 e tecnologia para prevenção**

**Duração-alvo:** cerca de 18:30 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:50)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo! Vamos continuar a nossa disciplina, agora com a aula de segurança do trabalho, NR-18 e tecnologia para prevenção. Olhando o sumário: a gente sai de uma manhã de risco no canteiro, passa pela norma, pelos sensores, pelas câmeras e pelo drone, e termina no laboratório e na atividade. Até aqui, a gente monitorou a estrutura, o terreno, o prazo e o custo. Hoje o assunto é o mais importante de todos: as pessoas. Vamos falar da norma regulamentadora da construção, a NR-18, e de como drones, sensores e câmeras ajudam a prevenir acidentes. E também de onde ficam os limites dessas tecnologias."

**[TELA]** Slide 3 — terça-feira, 10h: três riscos no mesmo canteiro.

> "Começo com uma manhã de terça-feira, dez horas. O anemômetro da grua, o aparelho que mede o vento, marca rajadas de 13 metros por segundo. Só que esse número aparece apenas no visor da cabine: o operador, concentrado na carga, não repara e continua içando fôrmas. Na rampa da escavação, um caminhão dá ré com o alarme sonoro desligado, porque a vizinhança reclamou do barulho, e passa a meio metro de um ajudante. E, no nono pavimento, falta um trecho de guarda-corpo, que alguém tirou para passar material e não recolocou. Três sustos esperando para acontecer. Nenhum desses riscos é novo, e a NR-18 trata de todos eles. O que mudou é que hoje temos sensores, câmeras e drones capazes de ver o risco antes do acidente. Então a pergunta da aula é: como ligar a norma à tecnologia, sem achar que a tecnologia substitui a norma?"

### 2. A NR-18 hoje e o PGR (1:50 – 3:40)

**[TELA]** Slide 4 — a estrutura da NR-18 vigente.

> "Vamos começar pela norma. A NR-18 se chama Segurança e Saúde no Trabalho na Indústria da Construção. Ela foi reformulada pela Portaria 3.733, de 2020, entrou em vigor em 3 de janeiro de 2022 e recebeu alterações depois disso. O texto atual é bem mais enxuto que o antigo e está organizado por temas. Olha na tela: responsabilidades, o Programa de Gerenciamento de Riscos, áreas de vivência, instalações elétricas, etapas de obra, escadas e rampas, proteção contra quedas de altura, no item 18.9, máquinas, equipamentos e ferramentas, no 18.10, movimentação de materiais, andaimes, sinalização, no 18.13, e capacitação. Uma dica de quem já tropeçou nisso: sempre confira o texto vigente no site do Ministério do Trabalho antes de citar um item, porque a norma continua recebendo ajustes."

**[TELA]** Slide 5 — o PGR do canteiro: itens 18.4.1 a 18.4.3.1.

> "O coração da norma é o PGR, o Programa de Gerenciamento de Riscos, que substituiu o antigo PCMAT. Ele é obrigatório nos canteiros e contempla os riscos ocupacionais e as respectivas medidas de prevenção. É elaborado por profissional legalmente habilitado em segurança do trabalho e implementado sob responsabilidade da organização. Além do que a NR-01 já exige, ele traz documentos como os projetos dos sistemas de proteção coletiva, os projetos dos sistemas de proteção individual contra quedas, quando aplicáveis, e a relação dos EPI, os equipamentos de proteção individual. E aqui está o ponto que conversa com a nossa disciplina: o PGR deve estar atualizado de acordo com a etapa em que se encontra o canteiro. E a obra muda toda semana! Um sistema de monitoramento é uma ótima forma de saber se o programa acompanha essa mudança."

### 3. Riscos críticos e a hierarquia das medidas (3:40 – 5:10)

**[TELA]** Slide 6 — a hierarquia: eliminar, proteção coletiva, administrativa, EPI.

> "Quais são os riscos mais graves num canteiro? Quedas de altura, soterramento em escavações, choque elétrico, atropelamento e esmagamento por máquinas e queda de materiais. E como se combate um risco? A NR-01 dá a ordem, e a ordem importa. Primeiro, eliminar o risco. Depois, adotar proteção coletiva. Em seguida, medidas administrativas e de organização do trabalho. E, por último, o equipamento de proteção individual. Ou seja: o EPI é a última barreira, não a primeira. É o goleiro do time, e ninguém ganha jogo só com o goleiro."

**[TELA]** Slide 7 — foto: edifício envolvido por andaimes com tela de proteção; o guarda-corpo da NR-18.

> "Olha essa fachada envolvida por andaimes com tela de proteção: ela retém material e reduz a queda de objetos sobre a rua. Isso é proteção coletiva. A NR-18 diz que a proteção coletiva é obrigatória onde houver risco de queda de trabalhadores ou de projeção de materiais, projetada por profissional habilitado. E, na periferia da edificação, desde os serviços da primeira laje. Quando é guarda-corpo, a norma fixa as dimensões: travessão superior a 1,2 metro, intermediário a 0,7 e rodapé de 15 centímetros. E trabalho acima de 2 metros com risco de queda segue também a NR-35. Guarda a frase do dia: a tecnologia entra dentro dessa hierarquia. Um sensor não substitui o guarda-corpo. Mas pode avisar quando ele sumiu."

### 4. A NR-18 já exige sensores (5:10 – 6:40)

**[TELA]** Slide 8 — máquinas: alarme de ré e limitador de carga.

> "E tem uma coisa curiosa: parte do que a norma exige já é sensoriamento. Máquinas autopropelidas, como retroescavadeiras e caminhões, devem ter retrovisores e alarme sonoro acoplado ao câmbio na marcha a ré. Está no item 18.10.1.6. Equipamentos de guindar têm limitador de carga ou de momento com alarme sonoro. Lembra do caminhão da nossa cena, com o alarme de ré desligado? Aquilo não é uma questão de boa vizinhança. É descumprimento da norma."

**[TELA]** Slide 9 — foto: grua no poço da edificação; o anemômetro e os limites de 42 e 72 km/h.

> "E a grua. Olha essa grua montada no poço de um edifício, com trabalhadores de capacete e colete ao lado. A NR-18 exige que a grua tenha anemômetro e um dispositivo automático com alarme sonoro que indique ventos acima de 42 quilômetros por hora. Acima desse valor, o trabalho tem de ser precedido de análise de risco específica e autorizado por permissão de trabalho. E acima de 72 quilômetros por hora, sob nenhuma condição a grua pode operar. Agora pensa na nossa disciplina: esse anemômetro é um sensor. Se ele estiver ligado à plataforma IoT das Aulas 11 e 12, o vento deixa de ser um número preso na cabine. Ele aparece no painel da Aula 13, com histórico, com previsão e com alerta ao encarregado e ao técnico de segurança."

### 5. Sensores vestíveis, gases e cercas virtuais (6:40 – 7:50)

**[TELA]** Slide 10 — simulação 3D: cerca virtual em torno da escavadeira. Clique em "Aproximar trabalhador".

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com a escavadeira girando dentro do círculo "Zona de exclusão · 8 m" e o "Ajudante (crachá UWB)" andando fora dele; indicadores "Distância à escavadeira: …" (cerca de 17 m), "Aviso na cabine: não" e "Entradas na zona: 0".
2. Na fala "Clico e o trabalhador se aproxima": clicar em "Aproximar trabalhador" (o botão passa a "Afastar trabalhador"). Ele caminha até uns 5,4 m da máquina; ao cruzar os 8 m, a escavadeira para de girar e pisca, os rótulos mudam para "⚠ Cabine: pessoa na zona · giro bloqueado" e "📳 Crachá vibrando", e os indicadores mostram "Aviso na cabine: SIM" e "Entradas na zona: 1".
3. Na fala "E, em escavações, poços e galerias": clicar em "Afastar trabalhador"; o aviso volta a "não". Para zerar o contador, "↺ Zerar eventos".

> "Outra frente é a localização em tempo real. Etiquetas UWB, um rádio de banda ultralarga com precisão de decímetros, ou BLE, o Bluetooth de baixo consumo, com precisão de alguns metros, vão no capacete ou no crachá. Com elas, a gente cria cercas virtuais. Olha a simulação: em volta da escavadeira há uma zona de exclusão de 8 metros, a área de giro da máquina. Clico e o trabalhador se aproxima. Entrou na zona: o giro da máquina é bloqueado, o operador recebe um aviso na cabine, e o trabalhador, um alerta vibratório. Ninguém precisa ver o outro para que o aviso chegue. E, em escavações, poços e galerias, os detectores de gases avisam antes da entrada. É a NR-33, de espaços confinados. Somam-se ainda os sensores da Aula 9: inclinação em escoramentos, vibração e poeira. Só um lembrete, que vai ser o tema da próxima aula: localização de pessoa é dado pessoal."

### 6. Visão computacional: EPI e zonas de risco (7:50 – 9:40)

**[TELA]** Slide 11 — foto: caixa de referência e caixa prevista; a IoU.

> "Agora as câmeras. Com detecção de objetos, uma rede neural reconhece capacete, colete de alta visibilidade e pessoas dentro de zonas de risco desenhadas na imagem. O colete, aliás, é exigido pela NR-18 em áreas de movimentação de veículos e cargas. E como a gente sabe se o detector acertou? Olha a imagem: a caixa verde é a referência, desenhada por uma pessoa; a vermelha, a prevista pelo modelo. A qualidade da caixa se mede pela IoU, a interseção sobre a união das duas áreas. Quanto mais as duas caixas se sobrepõem, mais perto de 1. Acima de 0,5, costuma contar como acerto."

**[TELA]** Slide 12 — precisão, revocação e o limiar.

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o controle "Limiar de decisão" em 0,50: histogramas "■ com capacete (280)" e "■ sem capacete (120)", matriz "VP · achou 102", "FN · perdeu 18", "FP · aviso falso 34" e "VN 246", e ao lado "Precisão P: 0,75", "Revocação R: 0,85" e "F1: 0,80".
2. Na fala "Limiar baixo encontra mais situações de risco": arrastar o limiar até 0,30. A matriz passa a VP 117, FN 3 e FP 120; "Precisão P: 0,49", "Revocação R: 0,97", "F1: 0,66".
3. Na fala "Limiar alto, o contrário": arrastar até 0,70. VP 70, FN 50 e FP 4; "Precisão P: 0,95", "Revocação R: 0,58", "F1: 0,72".
4. Na fala "ajusta-se o limiar para revocação alta": voltar a 0,50.

> "E o modelo como um todo se avalia por duas métricas. Precisão: dos avisos que o modelo deu, quantos estavam certos? Revocação: das situações de risco que existiam, quantas o modelo encontrou? O modelo devolve uma probabilidade, e o limiar de decisão é escolha do engenheiro. É como regular a sensibilidade de um alarme de carro. Limiar baixo encontra mais situações de risco, com mais avisos falsos: em 0,3, o modelo acha 117 das 120 pessoas sem capacete, mas dá 120 avisos falsos. Limiar alto, o contrário: em 0,7, só 4 avisos falsos, mas 50 pessoas sem capacete passam despercebidas. E qual erro custa mais? Em segurança, é o falso negativo: a pessoa sem capacete que passa despercebida. Por isso, ajusta-se o limiar para revocação alta, e os avisos são conferidos por uma pessoa. E um projeto ético detecta o EPI, não a pessoa. Sem reconhecimento facial, e, de preferência, processando na borda, sem mandar o vídeo inteiro para a nuvem."

### 7. Drones na inspeção de segurança (9:40 – 10:30)

**[TELA]** Slide 13 — foto: viaduto visto do drone durante inspeção.

> "E o drone, onde entra? Ele inspeciona sem expor ninguém. Bandejas e redes de proteção, guarda-corpos da periferia, coberturas, taludes e escoramentos de escavação, ancoragens de andaimes. Olha essa vista de um viaduto durante uma inspeção: o drone chegou onde uma pessoa precisaria de cesto aéreo e cinto. Um voo semanal com fotos georreferenciadas vira evidência datada para o PGR. O guarda-corpo do nono pavimento estava lá na terça? A foto responde. E valem as regras das Aulas 3 e 4: operação segundo o RBAC 100 da ANAC, acesso ao espaço aéreo pelo DECEA, área de segurança delimitada e nada de sobrevoar trabalhadores sem a devida análise de risco. O drone que inspeciona a segurança não pode virar um risco."

### 8. Segurança no painel e no TARP (10:30 – 13:00)

**[TELA]** Slide 14 — o TARP de segurança: vento na grua, cercas virtuais e proteções inspecionadas.

> "Agora vamos juntar a segurança com o que você aprendeu na Aula 13. Os dados de segurança também entram no painel e também precisam de um plano de ação por gatilhos, o TARP. Pensa no vento da grua. A norma dá dois números: 42 e 72 quilômetros por hora. Mas o plano da obra pode, e deve, criar um degrau antes. Por exemplo, um nível de atenção em 30 quilômetros por hora, valor ilustrativo: o encarregado é avisado, os içamentos de peças de grande área, que pegam muito vento, como uma vela de barco, são reprogramados, e a equipe acompanha a previsão. Em 42, o alerta: só se trabalha com análise de risco e permissão de trabalho. Em 72, o alarme: a grua para, na condição de repouso que o fabricante determina. Cada degrau tem um responsável e um prazo, exatamente como no TARP da cortina."

> "O mesmo raciocínio vale para as cercas virtuais e para as câmeras. Um evento isolado de pessoa na zona de giro da escavadeira gera aviso local, na hora. Mas, se a mesma frente acumula dez eventos por dia, o problema não é o trabalhador. É o layout do canteiro, a rota de pedestres ou o planejamento do serviço. Aí o alerta vai para o técnico de segurança e para o engenheiro, e a resposta é mudar a organização do trabalho. Repara como isso conversa com a hierarquia das medidas: a tecnologia mostra onde a proteção coletiva ou a organização estão falhando."

> "E há uma diferença de indicadores que vale guardar. A taxa de frequência de acidentes, que a gente vai calcular daqui a pouco, é um indicador de resultado: ela olha pelo retrovisor e só se mexe depois que alguém se machuca. Já os dados dos sensores, das câmeras e dos voos de inspeção são indicadores antecipados, o para-brisa: quantos guarda-corpos faltando, quantas entradas em zona de risco, quantas horas de vento acima da atenção, quantos quase-acidentes registrados. Uma obra madura acompanha os dois. Os antecipados mostram o risco crescendo; o de resultado confirma se a prevenção funcionou."

### 9. Exemplo numérico (13:00 – 14:40)

**[TELA]** Slide 15 — calculadora: vento, detector e taxa de frequência.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre na aba "Vento", com "Rajada medida" em 13,0 m/s: "13,0 m/s × 3,6 = 46,8 km/h", o marcador na faixa "alerta: AR + PT" da régua e a frase "ALERTA: só com análise de risco e permissão de trabalho".
2. Na fala "E o limite de 72 quilômetros por hora": arrastar "Rajada medida" até 20,0 m/s: "20,0 m/s × 3,6 = 72,0 km/h" e "PROIBIDO: a grua não opera". Devolver a 13,0.
3. Na fala "Segunda: o detector de capacete": clicar na aba "Detector" ("Acertos (de 120 sem capacete)" em 102, "Avisos falsos" em 34): apontar "VP · achou 102", "FN · perdeu 18", "FP · aviso falso 34", "Precisão = 102 ÷ 136" com 0,75, "Revocação = 102 ÷ 120" com 0,85, "F1" com 0,80 e a frase "Encontra 85% das situações de risco; 25% dos avisos são falsos."
4. Na fala "Terceira: como medir": clicar na aba "Taxa de frequência" ("Acidentes com afastamento" 4, "Trabalhadores" 180, "Horas por mês" 220 h): apontar "Horas-homem = 180 × 220 h × 12 meses = 475.200 h" e "TF = 4 × 1.000.000 ÷ 475.200 ≈ 8,4".

> "Vamos às contas, uma de cada vez. Primeira: o vento. Rajada de 13 metros por segundo. Para passar para quilômetros por hora, multiplico por 3,6: 46,8, quase 47 quilômetros por hora. Acima de 42: precisa de análise de risco e permissão de trabalho. E o limite de 72 quilômetros por hora, dividido por 3,6, dá 20 metros por segundo: aí, proibido. O alerta da plataforma deve disparar nos 42, não depois."

> "Segunda: o detector de capacete. Em 400 imagens de teste, há 120 pessoas sem capacete. O modelo acertou 102, perdeu 18 e deu 34 avisos falsos. Precisão: 102 sobre 136, 0,75. De onde vem o 136? São os 102 acertos mais os 34 avisos falsos. Revocação: 102 sobre 120, 0,85. F1, que resume as duas métricas num número só, perto de 0,80. Leitura: o modelo encontra 85% das situações de risco, e um em cada quatro avisos é falso. Ótimo para chamar o encarregado; nunca para punir alguém automaticamente."

> "Terceira: como medir se a obra está ficando mais segura. A NBR 14280 usa a taxa de frequência: número de acidentes vezes um milhão, dividido pelas horas-homem de exposição. Cento e oitenta trabalhadores, 220 horas por mês, 12 meses: 475.200 horas-homem. Quatro acidentes com afastamento: quatro vezes um milhão, dividido por 475.200, dá uma taxa de frequência de cerca de 8,4. É esse indicador, acompanhado mês a mês, que diz se a tecnologia está fazendo diferença."

### 10. Pausa para reflexão (14:40 – 15:30)

**[TELA]** Slide 16 — pausa para reflexão: prevenção ou vigilância?

> "Agora, pare o vídeo um instante e pense comigo. A construtora quer câmeras com reconhecimento facial em todos os acessos e frentes, para identificar quem está sem capacete e aplicar advertências. O crachá UWB que evita o atropelamento na rampa também registra, minuto a minuto, onde cada trabalhador esteve. O objetivo, segurança, é legítimo. Mas existem alternativas menos invasivas: detectar o capacete sem identificar a pessoa e avisar o encarregado; calcular a proximidade com a máquina na borda, sem guardar o histórico com nome. Então, onde termina a prevenção e começa a vigilância? Pense na finalidade, na necessidade, na transparência, no prazo de guarda e em quem vai acessar as imagens."

### 11. Laboratório: a rajada na grua da Torre A (15:30 – 17:30)

**[TELA]** Slide 17 — laboratório no simulador da obra Torre A, aberto na aba Cenários (cartões dos sete cenários).

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Cenários", com o relógio em "07:00".
2. Na fala "clico em Iniciar cenário": no cartão "Rajada de quase 47 km/h na grua" (velocidade 1 s = 1 min, duração 2 h), clicar em "Iniciar cenário". Aparece a "Linha do tempo", com os passos "+0 min", "+30 min" (atenção), "+36 min" (alerta), "+40 min" (pico) e "+1,2 h"; o botão do topo passa a "Pausar".
3. Na fala "Abro Séries temporais": clicar na aba "Séries temporais" e, no seletor "Sensor", escolher "Anemômetro AN-01 (grua)". A curva sobe sobre as faixas, com as linhas "atenção 30,0" e "alerta 42,0"; o pico, perto das 07:40, fica um pouco acima de 47 km/h.
4. Na fala "Na aba Alarmes": clicar na aba "Alarmes" e ler a tabela "Notificações", de baixo para cima: "seg 16/11 07:32 · AN-01 · atenção · valor 35,0 km/h · Avisar o operador e o encarregado."; "07:36 · alerta · valor 43,8 km/h · Só com análise de risco e permissão de trabalho; avisar o operador."; depois "07:46 · atenção · normalizou (37,4 km/h)" e "07:50 · normal · normalizou (29,2 km/h)".

Atenção: o relógio anda 1 minuto por segundo, então o alerta chega uns 36 segundos depois de "Iniciar cenário" e a última normalização, uns 50 segundos depois; o cenário inteiro dura 2 minutos. Se a aba Alarmes for aberta antes, as notificações vão aparecendo no alto da tabela.

> "Vamos ver isso na Torre A. O anemômetro AN-01 está no topo da grua G1, ligado por cabo ao gateway, e manda uma leitura a cada dois minutos. Abro a aba Cenários e clico em Iniciar cenário, no cartão da rajada. Aqui, cada segundo é um minuto de obra, a partir das sete da manhã."

> "Abro Séries temporais e escolho o AN-01. O vento começa moderado, perto de 20 quilômetros por hora, e vai subindo. Repara nas linhas: atenção em 30, o degrau do plano da obra, e alerta em 42, o número da NR-18. Por volta das sete e quarenta, o pico chega perto de 47 quilômetros por hora, uns 13 metros por segundo. É a rajada da nossa cena. Acima de 42, mas longe dos 72 da proibição."

> "Agora a pergunta do título: quem fica sabendo? Na aba Alarmes, cada notificação já traz a ação. Às 7h32, atenção, já com 35 quilômetros por hora, acima dos 30 do plano: avisar o operador e o encarregado. Às 7h36, alerta, com 43,8: só com análise de risco e permissão de trabalho, e avisar o operador. E, quando o vento cai, às 7h46 e às 7h50, as normalizações. Repara que o anemômetro já existia na grua, porque a norma exige. O que mudou foi o caminho: o número que antes ficava num visor da cabine agora chega ao painel, ao celular do encarregado e ao técnico de segurança, com hora, histórico e a ação escrita no TARP. É a tecnologia trabalhando dentro da norma, e não no lugar dela. E o degrau de atenção que o plano da obra escolher é só mais um limite configurado na plataforma."

### 12. Atividade e encerramento (17:30 – 18:30)

**[TELA]** Slide 18 — atividade prática.

> "A atividade de hoje: para uma obra que você conheça, liste cinco riscos críticos do PGR e, para cada um, indique a proteção coletiva exigida pela NR-18, uma tecnologia que ajude a verificá-la, com o gatilho de alerta, o responsável pela resposta e o cuidado de privacidade necessário."

**[TELA]** Slide 19 — pontos-chave.

> "Vamos recapitular. A NR-18 exige o PGR, atualizado conforme a etapa. A ordem é eliminar, proteger coletivamente, organizar e, por último, o EPI. A norma já pede sensores, como o alarme de ré e o anemômetro da grua, com 42 e 72 quilômetros por hora. Visão computacional detecta EPI com revocação alta e sem identificar pessoas. E o drone inspeciona sem expor ninguém."

**[TELA]** Slide 20 — encerramento.

> "Só que tem um porém. Câmeras, crachás e sensores coletam dados de gente e abrem portas para invasores. Como proteger tudo isso? Na última aula, LGPD, cibersegurança e o fechamento da disciplina. Te espero na Aula 16!"

---

## Roteiro da Videoaula 16 — "A senha do gateway era 'admin': o elo mais fraco do monitoramento"

**Aula 16 — Privacidade, LGPD e cibersegurança em sistemas IoT de obras (fechamento da disciplina)**

**Duração-alvo:** cerca de 19:00 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:30)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo! Vamos continuar a nossa disciplina, agora com a última aula: privacidade, LGPD e cibersegurança em sistemas IoT de obras. Olhando o sumário: a gente sai de duas perguntas incômodas numa reunião, passa pela lei, pelos controles de segurança e pelas contas, e termina no laboratório e na despedida. São dois assuntos que costumam ficar para o fim e que, quando dão problema, param a obra: a proteção de dados pessoais, com a LGPD, e a cibersegurança dos sistemas IoT. E, no final, eu vou costurar com você as dezesseis aulas da disciplina."

**[TELA]** Slide 3 — as duas perguntas da reunião de aprovação.

> "A cena: o sistema de monitoramento está no ar. Sessenta sensores, um gateway LoRaWAN com 4G, câmeras com inteligência artificial nos acessos, voo semanal de drone e o painel no Grafana. Tudo funcionando, todo mundo orgulhoso. Aí, na reunião de aprovação, duas pessoas fazem as perguntas que faltavam. A advogada: podemos filmar os trabalhadores e a casa do vizinho? Por quanto tempo guardamos isso? E o gerente de TI: a senha do gateway ainda é a de fábrica? E se alguém alterar as leituras do inclinômetro? Silêncio na sala. Um monitoramento que expõe pessoas ou aceita dado adulterado não protege ninguém. Vamos responder às duas, começando pela advogada."

### 2. LGPD: dado pessoal no canteiro (1:30 – 2:30)

**[TELA]** Slide 4 — foto: câmera de vigilância num poste; o que é dado pessoal.

> "A Lei Geral de Proteção de Dados, a LGPD, é a Lei 13.709, de 2018. Ela define dado pessoal como informação relacionada a pessoa natural identificada ou identificável. Identificável é a palavra-chave: não precisa ter o nome. No monitoramento de obras, isso inclui o rosto que aparece na foto do drone ou na câmera, a placa do caminhão, o quintal do vizinho, a localização do trabalhador com crachá UWB, o registro de entrada no canteiro e até o registro de quem acessou a plataforma. E há uma categoria especial: os dados sensíveis. Biometria, como o reconhecimento facial, e dados de saúde são sensíveis, com regras mais restritas. Olha essa câmera domo presa ao poste: ela gira, dá zoom e enxerga muito além do canteiro. E tudo o que ela vê, ela trata."

### 3. Bases legais, princípios e o trabalhador (2:30 – 3:40)

**[TELA]** Slide 5 — as bases legais do art. 7º e os princípios do art. 6º.

> "Para tratar dado pessoal, é preciso uma base legal, prevista no artigo 7º. Pensa na base legal como o motivo que a lei aceita. As mais comuns no canteiro são: o cumprimento de obrigação legal, por exemplo, registros exigidos pelas normas de segurança; a execução de contrato; a proteção da vida e da incolumidade física; e o legítimo interesse. E um ponto que pega muita gente: na relação de emprego, o consentimento é frágil. O trabalhador dificilmente se sente livre para dizer não ao patrão. Por isso, o consentimento raramente é a melhor base no canteiro."

> "Além da base legal, todo tratamento respeita os princípios do artigo 6º. Quatro são essenciais aqui. Finalidade: para que serve o dado. Necessidade: o mínimo de dados para essa finalidade. Transparência: avisar quem é filmado e por quê. E segurança: proteger o dado. Quer um exemplo concreto? A câmera instalada para detectar capacete não pode virar, sem aviso, ferramenta para avaliar a produtividade de cada trabalhador. Mudou a finalidade, mudou tudo."

### 4. Privacidade desde a concepção e governança (3:40 – 5:40)

**[TELA]** Slide 6 — máscara de privacidade, desfoque e retenção. Clique em "Máscara de privacidade".

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com os três botões desligados: a câmera vê o "lote vizinho" (pessoa na janela e outra no quintal), a escavação com três trabalhadores (um "sem capacete") e o carro com a placa "ABC1D23"; indicadores "Dados pessoais expostos: 7" e "Imagens guardadas: 2.160 (sem prazo, crescendo)", com o número subindo.
2. Na fala "Clico e aplico a máscara de privacidade": clicar em "Máscara de privacidade". O lote vizinho fica coberto pela tarja "MÁSCARA DE PRIVACIDADE" e o indicador cai para "Dados pessoais expostos: 4".
3. Na fala "Clico de novo e ligo o desfoque": clicar em "Desfocar rostos e placas". Os rostos dos trabalhadores e a placa ficam pixelados: "Dados pessoais expostos: 0".
4. Na fala "o prazo de guarda definido": clicar em "Prazo de guarda: 30 dias". O contador volta a "Imagens guardadas: 2.160 (30 dias, depois apaga)".

> "Na prática, o jeito certo é pensar em privacidade desde a concepção do sistema, e não remendar depois. Olha a simulação: a câmera enxerga o canteiro e as janelas do prédio vizinho. Clico e aplico a máscara de privacidade: as janelas ficam cobertas na gravação, e os dados pessoais expostos caem de 7 para 4. Clico de novo e ligo o desfoque automático de rostos e placas: zero. Somam-se a isso o enquadramento do voo do drone no canteiro, o prazo de guarda definido, ou seja, a imagem de segurança fica guardada por um tempo certo e depois é apagada, o aviso nos acessos e a comunicação prévia aos vizinhos. E vale o princípio da aula passada: detectar o EPI, não identificar a pessoa."

**[TELA]** Slide 7 — controlador, operador, encarregado, RIPD e a ANPD.

> "E a governança, quem é quem? O controlador é quem decide sobre o tratamento, em geral, a construtora. O operador trata em nome dele: é a empresa de monitoramento contratada. O encarregado é o canal com os titulares, que são as pessoas donas dos dados, e com a autoridade. Para tratamentos de risco, faz-se o relatório de impacto, o RIPD. Quem fiscaliza é a ANPD, a Autoridade Nacional de Proteção de Dados. Se houver um incidente de segurança com risco ou dano relevante aos titulares, ele deve ser comunicado à ANPD e aos titulares; pelo regulamento da ANPD, a Resolução 15, de 2024, em regra, em três dias úteis. E as sanções incluem multa de até 2% do faturamento, limitada a 50 milhões de reais por infração. Agora repara no artigo 46: os agentes de tratamento devem adotar medidas de segurança técnicas e administrativas. É exatamente aqui que a LGPD encontra a cibersegurança, e que a pergunta da advogada encontra a do gerente de TI."

### 5. Por que um sistema IoT de obra é alvo (5:40 – 7:10)

**[TELA]** Slide 8 — confidencialidade, integridade e disponibilidade.

> "Segurança da informação protege três propriedades. Confidencialidade: só quem deve vê o dado. Integridade: o dado não foi alterado. Disponibilidade: o dado e o sistema estão lá quando a gente precisa. No monitoramento de obras, a mais crítica é a integridade. Pensa comigo: uma leitura de inclinômetro adulterada pode esconder um recalque. Um alerta apagado pode atrasar uma evacuação. É como um termômetro que alguém travou em 36 e meio: o paciente arde em febre, e ninguém vê. Na nossa disciplina, segurança da informação é questão de segurança estrutural."

**[TELA]** Slide 9 — foto: gateway LoRaWAN no alto de um mastro; a botnet Mirai.

> "E por que o IoT é alvo fácil? Olha esse gateway LoRaWAN no alto de um mastro, sobre a cidade. Ele fica exposto no campo, roda anos sem ninguém mexer, raramente é atualizado e, muitas vezes, sai de fábrica com usuário e senha padrão. Em 2016, uma rede de dispositivos sequestrados, a botnet Mirai, tomou o controle de centenas de milhares de câmeras e roteadores simplesmente testando senhas de fábrica, e usou esses aparelhos para derrubar grandes serviços da internet. Era como andar pela rua testando a mesma chave em todas as portas. Não à toa, senhas fracas, padrão ou embutidas aparecem em primeiro lugar na lista OWASP IoT Top 10, a referência de vulnerabilidades em internet das coisas."

### 6. Controles mínimos de cibersegurança (7:10 – 9:40)

**[TELA]** Slide 10 — credenciais únicas e o Ato nº 77/2021 da Anatel.

> "Então, quais são os controles mínimos? São cinco. Primeiro, credenciais. Trocar toda senha de fábrica no comissionamento, que é a hora de pôr o equipamento para funcionar, ter uma credencial por dispositivo e usar autenticação forte na plataforma e no Grafana. Isso é tão importante que a Anatel, no Ato 77, de 2021, passou a exigir de roteadores e modems a troca da senha padrão e atualizações de segurança. Se a agência reguladora exige isso do roteador da sua casa, o gateway da obra não pode ficar atrás."

**[TELA]** Slide 11 — o caminho do dado: LoRaWAN com AES-128 e MQTT sobre TLS, com ACL por tópico.

Na tela (passo a passo do que clicar, na ordem):
1. O diagrama abre com os três botões desligados: "Inclinômetro I-2 → Gateway → Broker MQTT → Painel", o trecho "LoRaWAN · AES-128" com cadeado verde e o trecho "MQTT · porta 1883" em laranja, "texto puro"; o "interceptador" lê `{"id":"I-2","mm":11.5}` e os indicadores mostram "Interceptador lê a leitura: SIM" e "Publicações indevidas aceitas: 0".
2. Na fala "E o MQTT da Aula 12 deve rodar sobre TLS": clicar em "MQTT com TLS (8883)". O trecho vira "MQTT/TLS · porta 8883" com cadeado, o interceptador só vê "▒▒▓░▒▓▒░▓▒▒▓░ (cifrado)" e o indicador passa a "Interceptador lê a leitura: não".
3. Na fala "Se alguém roubar a credencial dele": clicar em "Credencial do I-2 roubada". Aparecem três tentativas: "PUBLISH obra/cortina/I-2" ("aceito (tópico do próprio I-2)"), "PUBLISH obra/cortina/PZ-01" e "PUBLISH obra/alertas (apagar)", estas duas com "ACEITO: dado falso no sistema"; o contador "Publicações indevidas aceitas" sobe.
4. Na fala "Com a ACL ligada": clicar em "ACL por tópico". O broker passa a "ACL por tópico", as duas tentativas indevidas ficam "bloqueado pela ACL" e o contador para de subir.

> "Segundo, criptografia no caminho. Lembra da Aula 11? O LoRaWAN cifra as mensagens com chaves AES-128 entre o sensor e o servidor de rede. E o MQTT da Aula 12 deve rodar sobre TLS, na porta 8883, e não na 1883, em texto puro. Texto puro é cartão-postal: qualquer um no caminho lê. Com TLS, é carta lacrada: quem intercepta a mensagem não lê nem altera o conteúdo. E mais: cada dispositivo se autentica com usuário e senha ou com certificado próprio, e o broker tem listas de controle de acesso por tópico, as ACL. O inclinômetro I-2 só pode publicar em obra, barra cortina, barra I-2. Se alguém roubar a credencial dele e o broker não tiver ACL, ele publica o que quiser. Com a ACL ligada, não consegue publicar em nome do piezômetro, nem apagar o tópico de alertas."

**[TELA]** Slide 12 — foto: switches num rack; a rede segmentada.

> "Terceiro, segmentação de rede. Olha esses switches no rack: é aqui que a rede se divide. Sensores, gateway e câmeras ficam numa rede separada, uma VLAN, isolada da rede administrativa do escritório da obra e, principalmente, do Wi-Fi dos visitantes. Um firewall libera só o tráfego necessário. Se um notebook infectado entrar no Wi-Fi, ele não alcança o broker. Quarto, firmware, o programa interno de cada aparelho: inventário de dispositivos e versões, atualizações assinadas, de preferência remotas, as chamadas atualizações OTA, e substituição do aparelho que não recebe mais correções. E quinto, rastreabilidade: registro de acessos e de alterações, cópia de segurança das séries e conferência de lacunas e saltos estranhos."

### 7. Plano de resposta a incidentes e contrato (9:40 – 12:10)

**[TELA]** Slide 13 — as etapas da resposta a incidentes e as cláusulas do contrato de monitoramento.

> "Só que nenhum controle é perfeito. Por isso, além de prevenir, a obra precisa saber o que fazer quando algo dá errado, como num plano de abandono de prédio. Um plano de resposta a incidentes tem etapas simples. Preparar: saber quem é acionado, ter as cópias de segurança e os contatos prontos. Detectar: perceber o problema, por exemplo, um acesso fora de hora registrado no log ou uma série com um salto impossível. Conter: isolar o gateway, bloquear a credencial, desligar o acesso externo. Erradicar e recuperar: corrigir a causa, trocar todas as senhas, atualizar o firmware, recompor as séries a partir das cópias, registrando cada correção. E, no fim, aprender: o que deixou a porta aberta e como fechá-la de vez. Em paralelo, avalia-se o risco aos titulares e, se for relevante, comunica-se a ANPD e as pessoas afetadas no prazo."

> "E onde isso tudo fica escrito? No contrato. O plano de monitoramento deve ser anexo do contrato, e não um extra. Do lado da proteção de dados, o contrato define quem é controlador e quem é operador, as instruções para o tratamento, a confidencialidade e o dever de avisar imediatamente o controlador sobre qualquer incidente. Do lado da segurança, os requisitos mínimos: troca de credenciais padrão, criptografia, segmentação, atualização de firmware, logs e cópias de segurança. Do lado do serviço, o nível de serviço, o SLA: disponibilidade da plataforma, tempo entre a leitura e o painel e prazo para reparar um sensor quebrado. Parece muito, 99,5%? Num mês de 30 dias, um SLA de 99,5% admite 3,6 horas fora do ar. Se a escavação é crítica, o contrato pede mais e exige a regra na borda."

> "E não esqueça a propriedade dos dados. As séries, as nuvens e as imagens são da obra, e o contrato deve garantir a entrega em formatos abertos, como CSV e IFC, no fim do serviço, além do prazo de guarda e do descarte do que não for mais necessário. Por fim, a responsabilidade técnica: o monitoramento tem um profissional responsável, com a respectiva ART. É assim que tecnologia, lei e engenharia se encontram num documento só."

### 8. Exemplo numérico (12:10 – 13:50)

**[TELA]** Slide 14 — calculadora de senhas, teto da multa e prazo do incidente.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre na aba "Senha", com "Tamanho da senha" em 6 caracteres, "Símbolos possíveis" em 10 e "Tentativas por segundo = 10 elevado a" em 2: "Combinações = 10⁶ ≈ 1.000.000", o tempo "2,8 h" em vermelho e a frase "Ataque online: tentativas contra a interface do gateway."
2. Na fala "Agora, uma senha aleatória de 12 caracteres": clicar em "12 de 62 símbolos, 10⁹/s (offline)": "Combinações = 62¹² ≈ 3,2 × 10²¹", o tempo "≈ 102 mil anos" em verde e "Ataque offline: hash de senha vazado, testado com GPU."
3. Na fala "E a senha de fábrica?": clicar em "Senha de fábrica": "Senha de fábrica: 1 tentativa."
4. Na fala "Segunda, o teto da multa": clicar na aba "Multa" ("Faturamento no Brasil" em 900 R$ mi): "2% × R$ 900 mi = R$ 18,0 mi" e "Multa = R$ 18,0 mi". Na fala "Faturamento de 3,5 bilhões": arrastar o controle até 3.500 R$ mi: "2% × R$ 3.500 mi = R$ 70,0 mi", "Passa do teto: a multa fica limitada a R$ 50 mi por infração." e "Multa = R$ 50,0 mi".
5. Na fala "Terceira, o prazo": clicar na aba "Prazo" ("Dia da descoberta (0 = seg … 4 = sex)" em 3): os cartões marcam "qui" como "descoberta", "sex" e "seg" como dias úteis, "ter" como "prazo final", e a frase diz "Descoberta na quinta: comunicação até terça seguinte."

> "Vamos às contas. Primeira, a senha do gateway. Uma senha numérica de seis dígitos tem um milhão de combinações. A cem tentativas por segundo, que é um ataque online, direto na tela de login do gateway, cai em no máximo dez mil segundos, umas 2,8 horas. Dá tempo de o invasor almoçar e voltar. Agora, uma senha aleatória de 12 caracteres, escolhidos entre 62 símbolos: maiúsculas, minúsculas e algarismos. São 62 elevado a 12, cerca de 3,2 vezes 10 elevado a 21 combinações. Mesmo num ataque offline, em que o invasor já roubou o arquivo com o hash da senha, que é a senha embaralhada, e testa com placa de vídeo a um bilhão de tentativas por segundo, seriam uns cem mil anos. E a senha de fábrica? Uma tentativa. Ela está no manual, que está na internet."

> "Segunda, o teto da multa. Até 2% do faturamento no Brasil no último exercício, limitada a 50 milhões por infração. Faturamento de 900 milhões: 2% dá 18 milhões. Faturamento de 3,5 bilhões: 2% daria 70 milhões, mas o teto limita a 50. Terceira, o prazo. A construtora descobre na quinta-feira que as imagens das câmeras foram expostas. Três dias úteis, sem feriados: conta comigo, sexta, segunda e terça. A comunicação à ANPD sai até terça-feira. E isso só é possível se o plano de resposta a incidentes já estiver escrito antes."

### 9. Encerramento da disciplina (13:50 – 15:40)

**[TELA]** Slide 15 — a jornada das quatro unidades.

> "E chegamos ao fechamento. Olha na tela a jornada que a gente fez. Na Unidade 1, os fundamentos: os indicadores de controle de avanço e a curva S, os tipos de drones e seus sensores, a regulamentação da ANAC, do DECEA e da Anatel e o planejamento de uma missão segura, com meteorologia e checklists. Na Unidade 2, o drone em ação: fotogrametria com sobreposição e pontos de controle, o GNSS e a precisão dos produtos, os ortomosaicos, os modelos de superfície e as nuvens de pontos, e os volumes e a comparação entre o projetado e o executado. Na Unidade 3, os sensores: inclinômetros, extensômetros, acelerômetros, temperatura, umidade e poeira, as plataformas embarcadas com Arduino e ESP32, as redes LoRaWAN, Wi-Fi e celulares e o MQTT com as séries temporais. E nesta unidade, a gestão: painéis e alertas, BIM e valor agregado, segurança do trabalho e, hoje, proteção de dados e cibersegurança. É bastante coisa, e você deu conta de tudo."

**[TELA]** Slide 16 — foto: edifício em construção com grua; a malha fechada.

> "Se eu tivesse de resumir tudo numa ideia só, seria a malha fechada. Medir, comparar com um limite, decidir, agir e medir de novo. O drone e o sensor medem. O painel e o BIM comparam. O TARP e o engenheiro decidem e agem. E tudo isso com segurança para quem trabalha e com respeito a quem é medido. Tecnologia nenhuma substitui o engenheiro que conhece o solo, a estrutura e a obra. Mas o engenheiro que domina essa tecnologia decide mais cedo, com mais confiança e com mais gente protegida."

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

> "Antes da despedida, uma última visita à Torre A, com a pergunta do gerente de TI. O simulador abre na aba Segurança e LGPD com tudo desligado, como muito sistema sai da caixa: gateway com admin e admin, painel na internet pela porta 80, broker na 1883, sem TLS. É a casa com a chave debaixo do tapete. Na aba Cenários, inicio: a senha do gateway era admin. Cada segundo, cinco minutos."

> "Volto à Segurança e leio o registro do broker. Aos 20 minutos, um robô encontra o painel do gateway. Aos 25, login admin, admin: sucesso. Aos 35, ele copia a credencial do broker e conecta. E, a partir dos 50 minutos, publica leituras falsas do I-2, de uns 3 milímetros, logo depois de cada leitura real. Olha em Séries temporais, no I-2: o real passa dos 10 milímetros antes das oito da manhã e chega a quase 12; os pontos vermelhos ficam lá embaixo. A última leitura do painel é sempre a falsa, e o I-2 aparece verde. Catorze leituras falsas aceitas. A parede se mexendo, e o painel dizendo que está tudo bem. É a integridade que a gente discutiu, perdida em menos de uma hora."

> "Agora eu ligo a ACL por tópico e repito o cenário. O invasor ainda entra no gateway, mas o broker nega: o cliente GW-01 não pode publicar como sensor. Zero leituras falsas, e o I-2 aparece em atenção, como deveria. E se eu ligar também a credencial única? Cinco tentativas com senhas de fábrica, todas recusadas: o invasor nem entra. Cada proteção fecha uma porta. Senha única, TLS, ACL por tópico, rede separada e firmware em dia: é isso que faz o painel mostrar a obra de verdade."

### 11. Atividade e despedida (17:40 – 19:00)

**[TELA]** Slide 18 — atividade; Slide 19 — pontos-chave; Slide 20 — encerramento da disciplina.

> "A última atividade: para o sistema de monitoramento de uma obra que você escolher, monte uma ficha de privacidade e segurança, com o inventário de dados pessoais, ou seja, o quê, de quem, base legal, finalidade, prazo de guarda e medida de minimização, a arquitetura da rede com a segmentação e onde há TLS, cinco controles de cibersegurança com responsável e o fluxo de resposta a incidente até a comunicação à ANPD. E vamos recapitular: imagens, localização e acessos são dados pessoais; biometria é sensível. Todo tratamento precisa de base legal, finalidade, necessidade e transparência. Integridade do dado é segurança estrutural. Troque as credenciais padrão, use MQTT com TLS, segmente a rede e atualize o firmware."

> "A gente começou esta disciplina com uma pergunta: a obra está como deveria estar? Hoje você sabe responder com método, com dado e com responsabilidade. Da primeira decolagem até a senha do gateway, foi um prazer enorme fazer esta jornada com você. Obrigado pela companhia em cada aula. Leve tudo isso para a obra, cuide de quem trabalha nela, e muito sucesso na carreira!"
