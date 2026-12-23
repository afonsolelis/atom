# Roteiros Estendidos (17–20 minutos) — Unidade 3: Sensores IoT e Redes de Comunicação

- **Disciplina:** Drones e Sensores IoT no Monitoramento de Obras
- **Conteudista:** Afonso Cesar Lelis Brandão
- **Videoaulas:** 9 a 12
- **Formato:** roteiro de narração **integral** — o texto em citação (>) é a fala completa. **Esta é a versão a gravar.** Duração-alvo: **17 a 20 minutos** por aula (cerca de 2.400 a 2.800 palavras faladas, a uns 140 palavras/min, já contando as pausas curtas das demonstrações). Os roteiros curtos de `unidade_3.md` são só um guia da sequência.

> **Como usar:** leia as falas em citação na ordem. As marcações **[TELA]** indicam o slide no ar naquele momento, pelo número no deck da aula (`slides/aulaN.html`), na mesma ordem dos slides. Quando a fala manda clicar, o efeito descrito aparece na tela em poucos segundos; tabelas e listas dos slides **não** são lidas item a item: a fala comenta o essencial e o aluno lê o resto na tela. Nos slides interativos, o trecho **Na tela (passo a passo do que clicar, na ordem)** diz qual controle operar, com o rótulo exato que aparece no slide, e em que ponto da fala.

---

## Roteiro da Videoaula 9 — "O que a obra sente e ninguém vê: seis sensores que contam tudo"

**Aula 9 — Sensores para obras: inclinômetros, extensômetros, acelerômetros, temperatura, umidade e poeira**

**Duração-alvo:** cerca de 19:40 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:40)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo. Eu sou o professor Afonso Brandão, e esta é a Aula 9, dos sensores para obras, que abre a Unidade 3, dos sensores e das redes de comunicação. Na Unidade 2, o drone olhou a obra de cima. Agora o monitoramento desce para dentro do solo, entra na estrutura e respira o ar do canteiro. Pelo sumário, a gente sai de um problema de obra, conhece seis sensores e termina no laboratório e na atividade."

**[TELA]** Slide 3 — a obra de três subsolos e as cinco perguntas.

> "É segunda-feira, sete da manhã, numa obra de três subsolos em área urbana. A cortina de estacas está sendo escavada colada num prédio antigo. Uma escora metálica, ao sol da tarde, parece estar ganhando carga. A laje do térreo foi concretada no sábado, e o empreiteiro já quer desformar. A equipe de pintura quer começar a impermeabilização num dia úmido, e a vizinhança liga reclamando da poeira."

> "A obra tem cinco perguntas bem diferentes, se a contenção está andando, se a escora aguenta, se a laje já pode ser desformada, se dá para impermeabilizar hoje e se a poeira passou do aceitável. A resposta das cinco é medir. Só que medir o quê, com qual sensor, instalado onde?"

### 2. O mapa da unidade (1:40 – 2:50)

**[TELA]** Slide 4 — o que você verá nesta unidade: do sensor ao banco de dados.

> "A unidade conta uma história só, a viagem completa de um dado. Hoje, na Aula 9, ficam os sensores e as grandezas que eles medem. Na Aula 10 entram as plataformas embarcadas, como o Arduino, o ESP32 e os dataloggers, que transformam o sinal em número e o guardam. Na Aula 11 vêm as redes que levam o dado para fora do canteiro, por LoRaWAN, Wi-Fi e redes celulares. E na Aula 12 ficam os protocolos e as plataformas que recebem e guardam as leituras, com o MQTT, o Node-RED e o banco de séries temporais InfluxDB."

> "O Eduardo Magrani, no livro A internet das coisas, da nossa bibliografia, descreve objetos que coletam e trocam dados sem alguém intervir a cada leitura. É daí que vem a sigla IoT, Internet das Coisas. No nosso caso, as coisas são um tubo enterrado, uma escora, uma laje e uma caixinha no tapume."

### 3. Do fenômeno ao sensor (2:50 – 4:30)

**[TELA]** Slide 5 — do fenômeno ao sensor: escolher pelo mensurando.

> "O primeiro princípio é que ninguém escolhe sensor pelo catálogo, escolhe pelo mensurando. Mensurando é o valor específico que eu quero conhecer. Movimento do solo é genérico demais. O mensurando é o deslocamento horizontal da cortina a três metros de profundidade, em relação à leitura de antes da escavação. É como ir ao médico, onde 'estou me sentindo mal' ajuda pouco e 'dói aqui, desde ontem' já aponta o exame."

> "Com o mensurando definido, entram cinco critérios. A faixa de medição diz se o sensor mede até onde o fenômeno pode chegar. A resolução é a menor variação que ele indica, e a incerteza é quanto ele pode errar. Resolução e exatidão são coisas diferentes, e um visor com três casas decimais pode errar por um milímetro inteiro. O quarto critério é a deriva, já que o monitoramento dura meses e o sensor não pode andar sozinho, como um relógio que adianta um pouquinho todo dia. Por fim vem a robustez contra lama, chuva, sol, impacto de máquina e cabo pisado por caminhão."

> "Três regras valem para todos os sensores desta aula. A calibração tem que ser rastreável, ou seja, comparada com um padrão confiável e com registro disso. A leitura zero é feita antes de o fenômeno começar. E os limites vêm com a ação definida antes de a obra começar, do tipo passou de tanto, faz-se tal coisa. Sem essas três regras, a obra coleciona gráficos bonitos que ninguém sabe usar."

### 4. Inclinômetros (4:30 – 6:10)

**[TELA]** Slide 6 — o inclinômetro: deslocamento horizontal em profundidade.

> "O primeiro sensor é o inclinômetro, que responde à pergunta da contenção, se o solo e a cortina estão andando na horizontal. A gente instala um tubo-guia, com quatro ranhuras internas, num furo vertical atrás da contenção. O cuidado principal é com o pé do tubo, que fica engastado, isto é, preso firme, em solo ou rocha que não se mova, abaixo da zona de influência da escavação. Esse pé é o nosso ponto fixo."

> "Para ler, a gente baixa uma sonda que corre pelas ranhuras, como um trenzinho no trilho. Dentro da sonda há acelerômetros, que medem a inclinação em relação à vertical, do mesmo jeito que o seu celular sabe se está em pé ou deitado. A sonda para a cada meio metro e, em cada parada, mede o ângulo theta daquele trecho. O desvio horizontal do trecho é o comprimento, meio metro, vezes o seno de theta."

> "Na leitura, o que interessa é sempre a diferença em relação à leitura zero, acumulada de baixo para cima, a partir do pé fixo. E a gente faz uma segunda passada com a sonda girada cento e oitenta graus, que cancela o viés do próprio sensor. Existe também a versão automática, o inclinômetro in-place, em que sensores MEMS, que são microssensores num chip, ficam fixos dentro do tubo e são lidos por um datalogger, o registrador de dados, a cada quinze minutos. E, para a fachada do vizinho, existe o clinômetro de parede, que mede a rotação de um pilar."

### 5. Exemplo: do ângulo ao milímetro (6:10 – 7:10)

**[TELA]** Slide 7 — exemplo numérico: do ângulo ao milímetro.

Na tela (passo a passo do que clicar, na ordem):
1. A simulação abre com o botão "Hoje" aceso: a sonda amarela desce pelo tubo parando a cada meio metro ("parada a … m"), o perfil azul mostra "10,0 mm no topo" e os indicadores marcam "Topo: 10,0 mm" e "Fundo: 0,0 mm".
2. Na fala "em relação à leitura zero": clicar em "Leitura zero". O perfil fica reto sobre a linha tracejada do zero e o indicador vai a "Topo: 0,0 mm".
3. Na fala "Somando as variações": clicar em "Hoje". O perfil volta a abrir para cima até "10,0 mm no topo", com o aviso "abaixo de 3 m, nada mudou" e "pé fixo" sob o tubo.
4. Na fala "Se os trechos de baixo também tivessem mexido": clicar em "E se o pé tivesse andado?". O perfil fica laranja e todo deslocado: "Topo: 14,0 mm", "Fundo: 4,0 mm", o aviso "o fundo também "andou" 4,0 mm: suspeite do pé do tubo" e, sob o tubo, "pé: móvel?". Clicar em "Hoje" antes de passar de slide.

> "A sonda, com meio metro entre as rodas, registrou variações do seno do ângulo, em relação à leitura zero, só nos seis trechos de cima. Foram seis, cinco, quatro, três, um vírgula seis e zero vírgula quatro, tudo vezes dez elevado a menos três. Abaixo disso nada mudou, sinal de que o pé está fixo."

> "Somando as variações, dá vinte vezes dez a menos três, ou seja, zero vírgula zero vinte. Eu multiplico por meio metro e chego a zero vírgula zero dez metro, que são dez milímetros no topo. No gráfico, o perfil é grande em cima e vai se anulando para baixo, que é o formato esperado de uma cortina que flete para dentro da escavação com o pé travado. Se os trechos de baixo também tivessem mexido, a primeira suspeita seria o pé do tubo, antes da cortina."

### 6. Extensômetros (7:10 – 8:30)

**[TELA]** Slide 8 — extensômetros: elétrico de resistência × corda vibrante.

> "O segundo sensor é o extensômetro, que mede deformação específica, em microdeformações. Uma microdeformação é um milionésimo, ou seja, um metro de aço que encolhe um milésimo de milímetro. Existem duas famílias. O extensômetro elétrico de resistência é uma grade metálica colada na peça. Quando a peça deforma, a grade estica ou encurta, e a resistência elétrica muda na proporção do fator do extensômetro, que é cerca de dois. Ele é rápido e ótimo para ensaios, mas sofre com umidade e com deriva quando fica meses na obra."

> "Para o longo prazo, a obra usa o extensômetro de corda vibrante. Ele lembra uma corda de violão, porque é um fio de aço tensionado entre dois blocos presos à peça. Quando a peça deforma, a tensão do fio muda, e a frequência com que ele vibra muda junto, como a nota da corda quando a gente aperta a tarraxa. A deformação é proporcional ao quadrado da frequência. A obra gosta dele porque é estável por anos e porque a informação está na frequência e não na tensão elétrica, então o comprimento do cabo não atrapalha. Ele pode ser soldado numa escora metálica ou amarrado na armadura antes da concretagem, como nessa foto."

### 7. A escora no sol (8:30 – 10:10)

**[TELA]** Slide 9 — simulação: a escora no sol. Comece com 250 µε e ΔT = 0; depois aumente a temperatura e alterne a correção térmica.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles no primeiro parágrafo: eles abrem com "Deformação (já sem a parcela térmica)" em 250 µε, "ΔT desde a leitura zero" em 0 °C e a caixa "Correção térmica (termistor)" marcada. Na fala da lei de Hooke, apontar "σ = 200 GPa × 250 µε = 50 MPa" e "N = σ · A = 600 kN · 67% do projeto", e a barra "utilização: 67%" antes da marca "atenção 70%".
2. Na fala "Agora eu vou esquentar a escora": arrastar "ΔT desde a leitura zero" até 15 °C. Aparece o sol com "+15 °C" e a linha "Leitura bruta: 430 µε (térmica +180 µε)"; como a correção está ligada, a força continua em 600 kN.
3. Na fala "Eu desligo a correção térmica": desmarcar "Correção térmica (termistor)". O resultado vai a "σ = 200 GPa × 430 µε = 86 MPa" e "N = σ · A = 1.032 kN · 115% do projeto", com o aviso "Sem separar a parcela térmica, o calor do dia parece efeito da escavação."; a escora fica vermelha e a barra passa de "alerta 90%" e de "100% = 900 kN".
4. Na fala "Ligo a correção": marcar de novo "Correção térmica (termistor)". A força volta a 600 kN e 67%.

> "Na nossa escora, o extensômetro de corda vibrante, já corrigido para a temperatura, indica duzentas e cinquenta microdeformações desde a leitura zero. Como essa deformação vira força? Em dois passos. O aço tem módulo de elasticidade de duzentos gigapascals e, pela lei de Hooke, tensão é módulo vezes deformação. Duzentos mil megapascals vezes duzentos e cinquenta milionésimos dá cinquenta megapascals. No segundo passo, a área da escora é de cento e vinte centímetros quadrados, ou zero vírgula zero doze metro quadrado. Força é tensão vezes área, o que dá seiscentos quilonewtons. Com carga de projeto de novecentos, a escora está a sessenta e sete por cento."

> "Agora eu vou esquentar a escora em quinze graus, da manhã fria para a tarde de sol. O aço dilata cerca de doze milionésimos por grau, então quinze graus correspondem a cerca de cento e oitenta microdeformações, e a leitura bruta vai a quatrocentas e trinta. A parcela térmica é da mesma ordem do sinal que a gente quer medir. Eu desligo a correção térmica, e a força aparente passa de mil quilonewtons, 115% do projeto. Se ninguém separa a parcela térmica, o calor do dia parece efeito da escavação. Aí alguém manda reforçar uma escora tranquila ou, pior, ignora um aumento real achando que é só o calor. Por isso o extensômetro de corda vibrante traz um termistor embutido, um pequeno sensor de temperatura. Ligo a correção, e a força volta a seiscentos quilonewtons."

### 8. Acelerômetros (10:10 – 11:50)

**[TELA]** Slide 10 — acelerômetros: vibração e assinatura dinâmica.

> "O terceiro sensor é o acelerômetro, que mede aceleração, ou seja, vibração. Os do tipo MEMS são microssistemas num chip, baratos e de baixo consumo, como o do seu celular. Os piezoelétricos são mais sensíveis e alcançam frequências mais altas. Na foto está um acelerômetro sem fio no pendural de uma ponte em arco."

> "Na obra, o acelerômetro tem dois usos. O primeiro é medir a vibração que a obra provoca, como a da cravação de estacas, que no vizinho é avaliada pela velocidade de partícula de pico, em milímetros por segundo. O segundo é identificar as frequências naturais da estrutura, que funcionam como a assinatura dela. Num modelo de massa e mola, a frequência depende da raiz da rigidez sobre a massa. Se a rigidez cai, por fissuração ou dano numa ligação, a frequência cai junto, como um sino trincado, que muda de som. Cinco por cento a menos na frequência correspondem a cerca de dez por cento a menos na rigidez."

> "Aqui volta a regra de Nyquist. Para registrar uma vibração, é preciso amostrar a mais que o dobro da maior frequência de interesse e, na prática, de cinco a dez vezes. Se a cravação tem componentes de até cinquenta hertz, eu quero algumas centenas de amostras por segundo. Abaixo disso, a vibração aparece com uma frequência falsa. É o efeito da roda do carro que, no filme, parece girar para trás, porque são poucas fotos por segundo para um movimento rápido demais."

### 9. Temperatura (11:50 – 13:10)

**[TELA]** Slide 11 — temperatura: o sensor que corrige todos os outros.

> "O quarto sensor é o de temperatura, talvez o mais subestimado. Termistores NTC são baratos e sensíveis. Termorresistências, como a Pt100, são estáveis e exatas. Termopares cobrem faixas enormes, mas precisam de compensação da junta fria. Na obra, a temperatura tem três papéis."

> "O primeiro é corrigir os outros sensores, já que extensômetros, fissurômetros e piezômetros de corda vibrante dependem dela. O segundo é controlar a cura do concreto. Pelo método da maturidade, a gente soma a temperatura do concreto menos uma referência, vezes o intervalo, e essa soma é o fator de Nurse-Saul. Com uma curva calibrada para a mesma mistura, o fator estima a resistência nas primeiras idades. Na laje concretada no sábado, o sensor embutido diz se ela já chegou à resistência de desforma, sem substituir os corpos de prova, que continuam sendo o controle de aceitação. O terceiro papel aparece em concreto massa, como um bloco de fundação grande, em que a gente vigia a diferença entre o núcleo quente e a superfície fria, que pode fissurar a peça. O limite dessa diferença vem do projeto."

### 10. Umidade e ponto de orvalho (13:10 – 14:50)

**[TELA]** Slide 12 — umidade e a calculadora do ponto de orvalho. Comece com 20 °C e 80%; depois mova a temperatura da laje para 18 °C e para 21 °C.

Na tela (passo a passo do que clicar, na ordem):
1. Os controles abrem com "Temperatura do ar" em 20,0 °C, "Umidade relativa" em 80 % e "Temperatura da laje" em 18,0 °C. No gráfico, a linha laranja do ar, a linha tracejada azul "ponto de orvalho: 16,4 °C" e a faixa vermelha "risco: até orvalho + 3 °C".
2. Na fala "o sensor marca vinte graus": apontar o resultado "Ponto de orvalho: 16,4 °C", "Margem da laje: 1,6 °C (exigido ≥ 3 °C)" e "esperar"; o bloco da laje fica vermelho, dentro da faixa de risco, pingando gotas.
3. Na fala "Se a laje subir para vinte e um graus": arrastar "Temperatura da laje" até 21,0 °C. O resultado vai a "Margem da laje: 4,6 °C" e "pode aplicar", e o bloco da laje fica verde, acima da faixa vermelha.

> "O quinto sensor é o de umidade. A umidade relativa do ar é medida por sensores capacitivos, que têm um polímero cuja propriedade elétrica muda conforme absorve vapor d'água. Quase sempre o chip mede temperatura junto, como essa plaquinha vermelha. E por que a obra se importa? Por causa do ponto de orvalho, que é a temperatura em que o vapor começa a condensar. É o copo gelado que sua em cima da mesa. Se a superfície estiver abaixo do ponto de orvalho, aparece água, e isso compromete pintura, impermeabilização e colagem de revestimento. Muitas especificações de pintura exigem a superfície pelo menos três graus acima do ponto de orvalho."

> "Na calculadora, o sensor marca vinte graus e oitenta por cento de umidade. Pela aproximação de Magnus, o ponto de orvalho dá cerca de dezesseis vírgula quatro graus. A laje está a dezoito graus, só um vírgula seis grau acima, e isso não atende a margem de três graus, então a equipe de impermeabilização espera. Se a laje subir para vinte e um graus, a margem passa de quatro graus e o serviço é liberado."

> "A umidade também se mede dentro dos materiais. Sondas em furos na laje dizem quando o concreto está seco para receber piso, pela norma ASTM F2170. E sensores capacitivos medem a umidade do solo em taludes, onde a chuva reduz a resistência."

### 11. Poeira (14:50 – 16:10)

**[TELA]** Slide 13 — poeira: MP10, MP2,5 e calibração por colocalização.

> "O sexto sensor é o de poeira, que é monitorada como material particulado. O MP10 reúne as partículas até dez micrômetros, e o MP2,5, as partículas até dois e meio, que entram fundo no sistema respiratório. Os sensores IoT mais comuns são óticos, ou seja, o ar passa por um feixe de luz, e um fotodetector mede a luz espalhada pelas partículas. Eles são baratos e consomem pouco, mas, com umidade alta, as partículas absorvem água, incham, e o sensor superestima a concentração. Por isso eles precisam ser calibrados por colocalização, em que o sensor fica um tempo ao lado de uma estação de referência e a gente ajusta a curva."

> "A régua nacional é a Resolução CONAMA quinhentos e seis, de 2024. Na etapa em vigor desde 2025, a média de vinte e quatro horas é de cem microgramas por metro cúbico para MP10 e cinquenta para MP2,5. Mas esses são padrões de qualidade do ar ambiente, e não limites de emissão de uma obra. Quem fixa os gatilhos da obra, na divisa, é o plano de monitoramento, junto com as ações, como a aspersão dessa foto da demolição, lavar rodas e cobrir caçambas."

### 12. Os seis sensores (16:10 – 16:40)

**[TELA]** Slide 14 — tabela: os seis sensores, o que medem e onde enganam.

> "Na tabela, o inclinômetro mede deslocamento em profundidade e engana se o pé não estiver fixo. O extensômetro mede deformação e força, e engana com a temperatura. O acelerômetro mede vibração e frequência natural, e engana se a amostragem for baixa. A temperatura corrige os outros e controla a cura. A umidade dá o ponto de orvalho e a secagem. A poeira é medida como MP10 e MP2,5, e engana com ar úmido e sem calibração."

### 13. Laboratório: a escora no sol no simulador da Torre A (16:40 – 18:40)

**[TELA]** Slide 15 — laboratório no simulador da obra Torre A, aberto na aba Cenários (os cartões das sete situações de obra), com a compensação térmica da escora desligada.

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Cenários", com o relógio em "07:00" e a regra de compensação térmica desligada pelo próprio slide. Na fala "Clico em Iniciar cenário": no cartão "Escora no sol", clicar em "Iniciar cenário". A velocidade passa sozinha a "1 s = 15 min", o relógio começa a andar e aparece, no alto, a "Linha do tempo" com os passos do cenário.
2. Na fala "Abro Séries temporais": clicar na aba "Séries temporais" e, no seletor "Sensor", escolher "Extensômetro E-01 (escora)". A curva sai de cerca de 600 kN, cruza as linhas "atenção 780", "alerta 840" e "alarme 960" no fim da manhã e chega perto de 1.030 kN por volta das 13:00 do relógio (cerca de 24 s depois do início); depois começa a descer, sai do alarme perto das 15:20 e, à noite, volta a cerca de 600 kN.
3. Na fala "Na aba Alarmes": clicar na aba "Alarmes" e apontar, em "Notificações", as linhas do E-01 com os níveis "atenção", "alerta" e "alarme", o motivo "valor … kN" e a ação "Inspecionar a escora e o encunhamento; avisar o projetista.". Em "Regras", ligar a chave "Compensação térmica da escora".
4. Na fala "Repito o cenário": clicar na aba "Cenários" e, embaixo da linha do tempo, em "Repetir este cenário". Voltar a "Séries temporais" (o E-01 continua escolhido): agora a curva fica em torno de 600 kN o dia inteiro, sem cruzar a linha de atenção.
5. Na fala "A leitura bruta continua subindo": clicar na aba "Leituras", escolher "E-01" no filtro "Sensor" e apontar a coluna "Bruto" (perto de 430 µε no começo da tarde) ao lado da coluna "Engenharia" (perto de 600 kN, com a nota "compensada (−… µε)").

Atenção: o cenário dura dois dias simulados (cerca de 3 minutos reais); não é preciso esperar o fim. Ligue a compensação só no passo 3: o slide abre com ela desligada de propósito.

> "A mesma escora está na Torre A, a obra fictícia do simulador da disciplina. Lá, o extensômetro E-01 está na escora EM-03, do primeiro nível, e o sistema converte a deformação em carga, a dois vírgula quatro quilonewtons por microdeformação. Com as duzentas e cinquenta de sempre, dá seiscentos quilonewtons. Os limites do projeto são 780 de atenção, 840 de alerta e 960 de alarme. Clico em Iniciar cenário, no cartão Escora no sol. É um dia de sol forte, e o relógio anda quinze minutos por segundo."

> "Abro Séries temporais e escolho o E-01. A curva sai de seiscentos, cruza a atenção, o alerta e, no fim da manhã, o alarme. Por volta da uma da tarde, passa de mil quilonewtons. À tarde ela desce, e à noite está de novo em seiscentos. Nenhuma escavação aconteceu, e a curva subiu só com o sol."

> "Na aba Alarmes, o celular do engenheiro já recebeu atenção, alerta e alarme, cada um mandando inspecionar a escora. Se isso se repete em todo dia de sol, em uma semana ninguém mais acredita no painel, como na história do menino que gritava 'lobo'. Então ligo a Compensação térmica da escora. Repito o cenário, com a mesma manhã de sol, e a carga corrigida fica perto dos seiscentos quilonewtons o dia inteiro."

> "A leitura bruta continua subindo e chega perto de quatrocentas e trinta microdeformações no começo da tarde, porque o aço esquentou de verdade. A temperatura medida separou a parcela térmica antes de a leitura virar carga. Antes, cento e oitenta microdeformações de sol viravam um alarme falso."

### 14. Atividade, pontos-chave e encerramento (18:40 – 19:40)

**[TELA]** Slide 16 — atividade prática.

> "Para a obra do começo da aula, monte uma tabela com os seis sensores. As colunas são mensurando, local de instalação, princípio de funcionamento, principal fonte de erro, forma de correção ou calibração e a decisão que a leitura apoia, como reforçar a escora, liberar a laje, adiar a pintura ou ligar a aspersão."

**[TELA]** Slide 17 — pontos-chave.

> "O sensor se escolhe pelo mensurando, com calibração, leitura zero e limites com ação. O inclinômetro e o extensômetro contam como a contenção e a estrutura se comportam. O acelerômetro e a temperatura mostram como elas vibram e curam, e a umidade e a poeira, como estão o ar e o material."

**[TELA]** Slide 18 — encerramento e gancho para a Aula 10.

> "Só que um sensor sozinho entrega um sinal elétrico, às vezes de poucos microvolts. Quem transforma esse sinal em número confiável, carimba a hora, guarda na memória e funciona meses a bateria no meio da lama? São as plataformas embarcadas, o Arduino, o ESP32 e o datalogger, assunto da Aula 10. Até lá."

---

## Roteiro da Videoaula 10 — "Por que o protótipo mentiu? O que acontece entre o sensor e o número"

**Aula 10 — Plataformas embarcadas e coleta de dados em campo**

**Duração-alvo:** cerca de 19:50 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:40)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo. Eu sou o professor Afonso Brandão, e esta é a Aula 10, sobre plataformas embarcadas e coleta de dados em campo. Na aula passada, você conheceu os seis sensores da obra, o inclinômetro, o extensômetro, o acelerômetro e os de temperatura, umidade e poeira. Hoje a gente abre a caixinha que fica entre o sensor e o dado, a plataforma embarcada, o pequeno computador que lê o sensor lá no canteiro. Pelo sumário, o caminho começa num problema, passa pela cadeia de medição elo por elo, pelas placas, pela energia e pela instalação, e termina no laboratório e na atividade."

**[TELA]** Slide 3 — o protótipo que mostrava uma linha reta.

> "O problema de hoje acontece toda hora. Um estagiário animado montou, num fim de semana, um protótipo com uma placa ESP32, um extensômetro colado numa escora e um rádio. Na segunda-feira, o gráfico mostrava uma linha perfeitamente reta e, pela tela, a escora não carregava nada. Na terça, a bateria acabou. Na quarta, choveu e a água entrou na caixa."

> "O curioso é que o sensor estava certo. Falhou tudo o que fica entre o sensor e o número, ou seja, o condicionamento do sinal, a conversão analógico-digital, a energia e a instalação. Então, por que o protótipo mentiu?"

### 2. A cadeia de medição (1:40 – 2:30)

**[TELA]** Slide 4 — a cadeia de medição embarcada.

> "A cadeia de medição é uma corrente com seis elos. O sensor responde à grandeza física. O condicionamento excita o sensor, amplifica, filtra e adapta o sinal. O conversor analógico-digital, o ADC, transforma tensão em número. O microcontrolador, que é o cérebro da placa, aplica a calibração, carimba a hora e decide quando ler e quando transmitir. A memória local guarda a leitura, e o rádio manda o dado embora. Por baixo de tudo está a energia, que alimenta cada elo."

> "Uma corrente arrebenta no elo mais fraco, e com dado é igual. Um sensor excelente, de milhares de reais, ligado a um conversor ruidoso, produz uma leitura ruim. Por isso, quem projeta monitoramento não pode olhar só para o sensor."

### 3. Condicionamento e ponte de Wheatstone (2:30 – 4:00)

**[TELA]** Slide 5 — condicionamento de sinal e a ponte de Wheatstone.

Na tela (passo a passo do que clicar, na ordem):
1. A animação abre com o controle "Deformação ε" em 100 µε: a viga flete sob a carga, a grade do extensômetro se alonga e o resultado mostra "Vo = 3,3 × 2 × 100 × 10⁻⁶ / 4 = 165 µV".
2. Na fala "O resultado é da ordem de microvolts": arrastar "Deformação ε" até 1.000 µε (o máximo). A viga flete mais e a saída vai a "1.650 µV": nem 2 milivolts. Voltar para 100 µε (165 µV) antes de passar de slide.

> "Muitos sensores entregam sinais fracos demais, ou em formatos que o microcontrolador não lê direto. O caso clássico é o extensômetro elétrico. A variação de resistência dele é minúscula, então a gente o monta numa ponte de Wheatstone, com quatro resistores em losango, alimentados por uma tensão de excitação. A ponte funciona como uma balança de dois pratos. Quando ela está equilibrada, a saída é zero. Quando o extensômetro deforma, a ponte desequilibra e aparece uma tensão de saída."

> "Com um único extensômetro ativo, o que se chama um quarto de ponte, a saída é aproximadamente a tensão de excitação vezes o fator do extensômetro vezes a deformação, tudo dividido por quatro. Guarde essa conta, porque ela explica daqui a pouco a linha reta do estagiário. O resultado é da ordem de microvolts. Microvolts são um sussurro, e o sinal precisa de um amplificador de instrumentação antes de chegar ao conversor."

> "O condicionamento também inclui o filtro anti-aliasing, um filtro passa-baixas, que só deixa passar as frequências baixas, colocado antes do ADC. Ele impede que frequências acima da metade da taxa de amostragem apareçam como sinais falsos. É o Nyquist da aula passada, agora protegido por hardware."

### 4. O laço de corrente 4–20 mA (4:00 – 6:00)

**[TELA]** Slide 6 — o laço de corrente 4–20 mA.

Na tela (passo a passo do que clicar, na ordem):
1. A animação abre com "Pressão no piezômetro" em 70 kPa e a corrente circulando no laço: "I = 4 + p × 16 / 200 = 9,60 mA", "V = I × 120 Ω = 1,15 V" e "p = (I − 4) × 12,5 = 70 kPa".
2. Na fala "O zero da escala fica em quatro miliampères": arrastar "Pressão no piezômetro" até 0 kPa. O resultado vai a "4,00 mA" e "0,48 V": pressão nula ainda tem corrente.
3. Na fala "se a corrente cair a zero": marcar "Romper o cabo". A corrente para e o resultado mostra "I = 0 mA < 4 mA" e "cabo rompido". Desmarcar "Romper o cabo".
4. Na fala "quatro a vinte miliampères viram zero vírgula quarenta e oito a dois vírgula quatro volts": arrastar a pressão até 200 kPa ("20,00 mA", "2,40 V").
5. Na fala "Na tela está o piezômetro de zero a duzentos": voltar a pressão para 70 kPa ("9,60 mA", "1,15 V", "70 kPa").

> "Outro padrão muito comum em obra é o laço de corrente de quatro a vinte miliampères. Em vez de mandar o valor como tensão, o transdutor manda como corrente. Qual é a vantagem? A corrente é a mesma em todo o cabo, como a água num cano, em que o que entra numa ponta sai na outra. Então o cabo longo e o ruído do canteiro atrapalham muito menos."

> "Esse padrão tem ainda o zero vivo. O zero da escala fica em quatro miliampères, e não em zero. Então, se a corrente cair a zero, eu sei que é cabo rompido ou sensor desligado, e não uma leitura nula. O sistema consegue diferenciar 'não tem pressão' de 'perdi o sensor'. Para o microcontrolador ler, um resistor de carga transforma a corrente em tensão. Com cento e vinte ohms, quatro a vinte miliampères viram zero vírgula quarenta e oito a dois vírgula quatro volts, dentro da faixa em que o ADC do ESP32 mede com precisão, que vai até uns dois vírgula quatro volts. Na tela está o piezômetro de zero a duzentos quilopascals, marcando setenta quilopascals. Piezômetro é o sensor que mede a pressão da água no solo. A corrente é quatro mais setenta vezes dezesseis sobre duzentos, o que dá nove vírgula seis miliampères. O sistema faz o caminho de volta a cada leitura, em que a pressão é a corrente menos quatro, vezes doze vírgula cinco. Nove vírgula seis menos quatro dá cinco vírgula seis, que vezes doze vírgula cinco dá setenta quilopascals."

> "Os sensores de corda vibrante são um terceiro caso. Eles precisam ser excitados e ter a frequência medida, o que exige uma interface específica, comum em datalogger profissional e rara em placa de protótipo."

### 5. O ADC e os bits (6:00 – 7:10)

**[TELA]** Slide 7 — simulação: quantos bits tem o seu ADC? Comece com 10 bits e depois passe para 12 e 16.

Na tela (passo a passo do que clicar, na ordem):
1. A simulação abre com o botão "10 bits · Arduino Uno" aceso: o sinal suave e a escada grossa, com os indicadores "1 LSB = 4,9 mV" e "Níveis: 1.024 em 5 V".
2. Na fala "Passo para doze bits": clicar em "12 bits · ESP32". A escada afina: "1 LSB = 806 µV" e "Níveis: 4.096 em 3,3 V".
3. Na fala "Passo para dezesseis bits": clicar em "16 bits · ADS1115". A escada quase some: "1 LSB = 125 µV" e "Níveis: 65.536 em ±4,096 V".

> "O conversor analógico-digital funciona como uma régua. Um ADC de n bits divide a faixa de entrada em dois elevado a n degraus, os risquinhos da régua. O menor degrau se chama LSB, e vale a tensão de referência dividida por dois elevado a n. Na simulação, eu tenho um sinal suave entrando. Com dez bits, como no Arduino Uno, que tem mil e vinte e quatro níveis em cinco volts, cada degrau vale uns quatro vírgula nove milivolts, e a escada aparece no gráfico."

> "Passo para doze bits, como no ESP32, que tem quatro mil e noventa e seis níveis, e a escada fica bem mais fina. Só que o ADC do ESP32 tem fama conhecida de não linearidade e de desvio de uma placa para outra, então ele precisa ser calibrado, ou substituído por um ADC externo. Passo para dezesseis bits, como num ADS1115, e a escada quase some. Para pontes de extensômetros e células de carga existe o HX711, com vinte e quatro bits e ganho interno."

### 6. Exemplo: os 165 microvolts (7:10 – 9:00)

**[TELA]** Slide 8 — exemplo numérico: por que a linha ficou reta?

Na tela (passo a passo do que clicar, na ordem):
1. A simulação abre com o botão "Sem amplificador" aceso e "Deformação máxima da escora" em 100 µε (não mexer): em cima, a deformação real sobe; embaixo, a leitura do ADC fica em zero, uma linha reta. Indicadores: "Sinal no ADC: 165 µV · 1 LSB: 806 µV" e "Degraus: 0".
2. Na fala "A solução é amplificar": clicar em "Ganho 500". A leitura de baixo passa a subir em escada, acompanhando a deformação: "Sinal no ADC: 82,5 mV" e "Degraus: 102".

> "O extensômetro do estagiário tem fator dois, está num quarto de ponte excitado com três vírgula três volts e sofre cem microdeformações. A conta é aquela que eu pedi para guardar. Três vírgula três vezes dois vezes cem milionésimos, dividido por quatro, dá cento e sessenta e cinco microvolts de saída."

> "Um degrau do ADC do ESP32 vale três vírgula três volts divididos por quatro mil e noventa e seis, uns oitocentos e seis microvolts. O sinal inteiro, de cento e sessenta e cinco microvolts, cabe dentro de um único degrau. É como tentar medir a espessura de uma folha de papel com uma trena de obra. O conversor nunca vê a mudança, então a escora carregava e a tela mostrava uma linha reta."

> "A solução é amplificar. Com um amplificador de ganho quinhentos, a saída vai para oitenta e dois vírgula cinco milivolts, uns cem degraus do ADC. Aí cada degrau equivale a mais ou menos uma microdeformação. Os valores são ilustrativos, mas a regra fica. Antes de confiar no gráfico, compare o tamanho do sinal com o tamanho do degrau."

> "No piezômetro de quatro a vinte miliampères, com o resistor de cento e vinte ohms, um degrau do ADC vale uns seis vírgula sete microampères, cerca de nove milímetros de coluna d'água. Para nível d'água em escavação, essa resolução é utilizável."

### 7. Arduino, ESP32 e datalogger (9:00 – 10:20)

**[TELA]** Slide 9 — Arduino, ESP32 e o datalogger profissional.

> "O Arduino é a porta de entrada. Ele é simples, tem uma comunidade enorme e é ótimo para aprender e prototipar, mas não tem rádio nativo. O ESP32, da Espressif, é um microcontrolador de trinta e dois bits com Wi-Fi e Bluetooth integrados, modo de sono profundo e preço baixo. É a escolha natural para protótipos IoT, e você programa essa placa na mesma IDE do Arduino, que é o programa onde se escreve o código."

> "A terceira categoria é o datalogger profissional, que tem entradas para corda vibrante e para pontes, multiplexadores para dezenas de canais, funciona numa faixa larga de temperatura e vem numa caixa com grau de proteção elevado. Tem também relógio estável, memória para meses e certificado de calibração."

> "Na prática, o Arduino e o ESP32 são excelentes para protótipos, para ensino e para monitoramentos de baixa criticidade, como temperatura, umidade, poeira e ocupação de áreas. Quando a leitura embasa uma decisão de segurança, como numa contenção ou num vizinho que recalca, a gente usa instrumentos e dataloggers com calibração rastreável, instalados por equipe qualificada. Isso é responsabilidade técnica, e não preconceito com a placa barata."

### 8. Barramentos digitais (10:20 – 11:00)

**[TELA]** Slide 10 — sensores que já falam digital: I²C, SPI, UART, 1-Wire, SDI-12 e RS-485.

> "Muitos sensores modernos já entregam o valor pronto, em digital, e aí o problema do ADC fica dentro do próprio sensor. Eles conversam com o microcontrolador por barramentos. O I2C e o SPI são de curta distância, na mesma placa. A UART é a serial clássica dos sensores de poeira, e o 1-Wire é o barramento dos termômetros como o DS18B20. O SDI-12 é muito comum em sensores ambientais e dataloggers. O RS-485 com Modbus é o padrão industrial, que aguenta centenas de metros de cabo. Na obra, quando o cabo é longo e o ambiente é hostil, as melhores opções são o RS-485 e o quatro a vinte miliampères."

### 9. Amostragem, relógio e memória (11:00 – 12:10)

**[TELA]** Slide 11 — amostragem, relógio e memória.

> "O microcontrolador decide quando ler, e a taxa segue a velocidade do fenômeno. Um piezômetro pode ser lido a cada quinze minutos, enquanto a vibração de uma cravação exige centenas de amostras por segundo. Um recurso barato é ler várias vezes seguidas e tirar a média. É a sobreamostragem, que reduz o ruído aleatório pela raiz do número de leituras, então dezesseis leituras deixam o ruído quatro vezes menor."

> "Toda leitura precisa de hora confiável, e em UTC, o horário universal, para não brigar com fuso e horário de verão. Para isso a gente usa um relógio de tempo real com bateria própria, sincronizado pela rede ou por GNSS, os satélites de posicionamento. A leitura fica guardada em memória local, cartão SD ou flash, até a confirmação de envio. Se a rede cair por um dia, nada se perde, porque quando ela volta o nó manda tudo com a hora em que mediu, e não com a hora em que chegou."

### 10. Energia: a bateria do estagiário (12:10 – 14:00)

**[TELA]** Slide 12 — calculadora de autonomia. Comece com 0,15 mA em sono; depois mude para 10 mA.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre com os valores do exemplo: "Consumo dormindo" 0,15 mA, "Consumo acordado (ler, Wi-Fi, enviar)" 120 mA, "Tempo acordado por ciclo" 5 s, "Intervalo entre leituras" 15 min e "Capacidade útil da bateria" 7.200 mAh.
2. Na fala "a média dá uns zero vírgula oitenta e dois miliampère": apontar "Consumo médio: 0,82 mA", "Autonomia em horas: 8.825 h" e, em destaque, "Autonomia em dias: 368 dias"; nas barras, "Acordado (mA·s/ciclo)" com 600 mA·s contra "Dormindo (mA·s/ciclo)" com 134 mA·s.
3. Na fala "Agora eu mudo só o consumo dormindo": arrastar "Consumo dormindo" até 10,00 mA (passo de 0,05; as setas do teclado ajudam no ajuste fino). O resultado vai a "Consumo médio: 10,61 mA", "Autonomia em horas: 679 h" e "Autonomia em dias: 28 dias"; a barra "Dormindo" sobe para 8.950 mA·s e passa a do "Acordado".
4. Na fala "E o protótipo do estagiário?": arrastar "Capacidade útil da bateria" de 7.200 até 500 mAh (passo de 100), com o consumo dormindo ainda em 10,00 mA. A autonomia cai para cerca de 47 h (2 dias), a mesma conta da nota abaixo do resultado.

> "A bateria é a segunda falha do estagiário. O consumo médio é a carga gasta num ciclo dividida pela duração do ciclo. A autonomia é a capacidade útil da bateria dividida pelo consumo médio."

> "Nosso nó acorda a cada quinze minutos, ou seja, a cada novecentos segundos. Ele fica cinco segundos acordado a cento e vinte miliampères, lendo, conectando ao Wi-Fi e enviando, e dorme oitocentos e noventa e cinco segundos. Numa placa de baixo consumo, dormindo a zero vírgula quinze miliampère, a média dá uns zero vírgula oitenta e dois miliampère. Com sete mil e duzentos miliampères-hora úteis, são umas oito mil e oitocentas horas, cerca de um ano."

> "Agora eu mudo só o consumo dormindo, para dez miliampères. É o que gasta uma placa de desenvolvimento comum, por causa do regulador e do conversor USB, mesmo com o chip dormindo. A média sobe para dez vírgula seis miliampères, e a bateria dura umas seiscentas e oitenta horas, vinte e oito dias, com o mesmo programa e a mesma bateria. Quem decide a autonomia é o sono, e não o trabalho. É a torneira pingando a noite inteira que esvazia a caixa-d'água. E o protótipo do estagiário? Ele tinha uma placa de desenvolvimento e uma bateria pequena, de uns quinhentos miliampères-hora. Quinhentos dividido por dez vírgula seis dá umas quarenta e sete horas, dois dias. Por isso a bateria acabou na terça."

> "Num gateway ou numa câmera entra o painel solar, com uma bateria para os dias nublados."

### 11. Instalação em campo (14:00 – 15:50)

**[TELA]** Slide 13 — instalação em campo: grau de proteção, surtos, ficha e comissionamento.

> "A terceira falha foi a chuva na caixa. A caixa precisa de grau de proteção adequado, segundo a norma NBR IEC 60529, em que o IP65 aguenta jatos d'água e o IP67, imersão temporária. Os cabos entram por prensa-cabos de verdade, nada de furo com fita isolante, e a caixa leva um saquinho de dessecante. A instalação pede proteção contra surtos e aterramento, principalmente com cabos longos e mastros, porque raio em canteiro não é raro. Os cabos vão em eletroduto, longe do trajeto das máquinas, e a antena fica fora da caixa metálica. E o acesso para manutenção tem que ser seguro, sem expor ninguém a risco."

> "Essa foto mostra uma estação de monitoramento em campo, com a caixa do datalogger presa no mastro, o painel solar inclinado logo abaixo, o sensor com abrigo lá no alto e os cabos descendo organizados. O mastro tira o equipamento do alcance da lama e das máquinas, e o abrigo protege o sensor do sol direto. No canteiro real, um cabo solto no chão dura uma semana, e uma caixa sem identificação é arrancada na primeira limpeza. Combine com a produção onde cada nó vai ficar, sinalize e inclua a instrumentação no planejamento."

> "Cada instalação gera uma ficha, a certidão de nascimento do sensor, com a identificação igual à do banco de dados, o número de série, as coordenadas, a profundidade ou cota, a foto, a data e a hora, os fatores de calibração e a leitura zero. E, antes de dizer que está pronto, vem o comissionamento, que é testar a alimentação, testar a comunicação e verificar se as primeiras leituras fazem sentido físico."

### 12. Do protótipo à produção (15:50 – 16:30)

**[TELA]** Slide 14 — do protótipo à produção.

> "Voltando ao estagiário, a linha reta veio de um sinal de cento e sessenta e cinco microvolts num degrau de oitocentos, e faltou amplificar. A bateria de dois dias veio de uma placa de desenvolvimento dormindo a miliampères, e faltou escolher hardware de baixo consumo. A água na caixa veio da falta de grau de proteção e de prensa-cabos. Mesmo assim o protótipo foi útil, porque ensinou onde estão as armadilhas. O passo seguinte é transformar o protótipo em produto de campo, ou reconhecer quando a aplicação pede um datalogger profissional."

### 13. Laboratório: três horas sem internet na Torre A (16:30 – 18:30)

**[TELA]** Slide 15 — laboratório no simulador da obra Torre A, aberto na aba Leituras, com o cenário "Três horas sem internet no canteiro" já em andamento.

Na tela (passo a passo do que clicar, na ordem):
1. Ao entrar no slide, o simulador reinicia e o cenário "Três horas sem internet no canteiro" começa sozinho na aba "Leituras", com o relógio em "07:00" e a velocidade em "1 s = 5 min" (não mudar). Apontar os indicadores "Leituras recebidas" (subindo), "Reenviadas (guardadas no nó)" (0), "Na fila dos nós" (0) e "Sensores mudos" (0), e as colunas "Medição (UTC)", "Bruto", "Engenharia", "Bateria" e "Rede" da tabela "Leituras recebidas".
2. Na fala "Às oito horas, a fibra do escritório de obra cai": quando o relógio passar de "08:00" (cerca de 12 s depois de entrar no slide), apontar "Leituras recebidas" parado em 86 e "Na fila dos nós" subindo (o mesmo número aparece no rótulo da aba "Leituras"): cerca de 86 às 09:00, 172 às 10:00 e 253 perto das 11:00. "Sensores mudos" vai a 11.
3. Na fala "Às onze, a fibra volta": quando o relógio passar de "11:00" (cerca de 48 s depois de entrar), apontar "Na fila dos nós" voltando a 0 e "Reenviadas (guardadas no nó)" em 258. Marcar a caixa "só com problema (nível, qualidade ou reenvio)": ficam as linhas roxas, com a etiqueta "reenviada" na coluna "Rede".
4. Na fala "Na coluna Medição, em UTC": apontar, nas linhas roxas, horários de medição entre "11-16 11:00Z" e "11-16 14:00Z" e comparar com o relógio do topo, que está no horário de Brasília (3 horas a menos que o UTC).

Atenção: o cenário dura 6 horas simuladas (cerca de 72 s) e para sozinho no fim. Se o tempo se perder, sair do slide e voltar a ele reinicia o cenário do começo.

> "Na Torre A, do simulador da disciplina, o cenário se chama Três horas sem internet no canteiro e já começou. São sete da manhã, e o relógio anda cinco minutos por segundo. Na aba Leituras, cada linha é uma mensagem de um dos onze sensores, com o valor bruto, o valor em engenharia, a bateria e o sinal de rádio."

> "Às oito horas, a fibra do escritório de obra cai, e o gateway no topo da grua fica sem saída para a internet. Gateway é o aparelho que recebe o rádio dos sensores e repassa para a internet. As leituras recebidas param em oitenta e seis, e o indicador Na fila dos nós começa a subir. Os sensores continuam medindo, e cada nó guarda a leitura na memória, com a hora certa. Às nove, são umas oitenta e seis leituras guardadas e, perto das onze, mais de duzentas e cinquenta."

> "Às onze, a fibra volta. A fila zera de uma vez, e as reenviadas marcam duzentas e cinquenta e oito. Marco só com problema, e as linhas roxas são as reenviadas. Na coluna Medição, em UTC, essas leituras chegaram às onze, mas trazem a hora em que foram medidas, entre onze e catorze horas UTC, ou seja, entre oito e onze da manhã em Brasília. O relógio do topo está no horário local, e o banco guarda em UTC, três horas à frente."

> "Nenhuma leitura se perdeu, e o gráfico ganha um atraso no lugar de um buraco. É como a carta que ficou presa numa greve do correio, que chega depois, mas com a data em que foi escrita. Isso depende de relógio certo, em UTC, e de memória no nó."

### 14. Atividade, pontos-chave e encerramento (18:30 – 19:50)

**[TELA]** Slide 16 — atividade prática no Wokwi.

> "Na atividade, no simulador gratuito Wokwi, monte um ESP32 com um sensor de temperatura e umidade DHT22 e um potenciômetro que faça o papel de um transdutor analógico. Programe a leitura a cada dez segundos, converta o valor bruto do ADC para unidade de engenharia e imprima cada leitura com a hora. Depois, escreva a ficha de instalação desse nó numa obra real, com caixa, grau de proteção, alimentação, autonomia estimada, local e leitura zero."

**[TELA]** Slide 17 — pontos-chave.

> "A cadeia vai do sensor ao condicionamento, ao ADC, ao microcontrolador, à memória e ao rádio, e o dado tem a qualidade do elo mais fraco. Compare sempre o sinal com o degrau do ADC. O quatro a vinte miliampères é robusto e denuncia cabo rompido. O Arduino e o ESP32 servem para protótipo e baixa criticidade, e o datalogger calibrado, para decisão de segurança. A autonomia é decidida pelo sono, e a instalação pede proteção, ficha, leitura zero e comissionamento."

**[TELA]** Slide 18 — encerramento e gancho para a Aula 11.

> "O dado agora existe e está guardado no nó, lá no terceiro subsolo, mas precisa sair dali e atravessar a cidade até o servidor. Pode ser por LoRaWAN, Wi-Fi ou rede celular. E por que o sinal some justamente no subsolo? Isso fica para a Aula 11. Até lá."


---

## Roteiro da Videoaula 11 — "Por que o sinal some no subsolo? A rede certa para cada sensor"

**Aula 11 — Redes de comunicação: LoRaWAN, Wi-Fi e redes celulares**

**Duração-alvo:** cerca de 19:30 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:50)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo. Eu sou o professor Afonso Brandão, e esta é a Aula 11, sobre as redes de comunicação LoRaWAN, Wi-Fi e celulares. Você já conhece os sensores e as plataformas embarcadas, então o dado existe e está guardado no nó, que é o conjunto de sensor, placa e rádio lá no canteiro. A pergunta de hoje é como esse dado sobe do terceiro subsolo, atravessa a cidade e chega ao servidor. Pelo sumário, a gente parte de um problema, entende por que o sinal some, compara as três redes e fecha com o laboratório e a atividade."

**[TELA]** Slide 3 — o primeiro dia da rede na obra.

> "O problema é o primeiro dia de uma obra, que serve de exemplo a aula inteira. A construtora instalou piezômetros no terceiro subsolo, inclinômetros atrás da cortina de estacas, um sensor de poeira na divisa com a vizinhança e câmeras no alto da grua. O Wi-Fi do escritório, ótimo para os notebooks, não chegava ao subsolo. O sensor de poeira, ligado com um chip 4G comum, acabou com a bateria em uma semana. E as câmeras, mandando vídeo o dia inteiro, congestionaram a rede de todo mundo, inclusive a do escritório."

> "Nenhum desses problemas é defeito de equipamento, e os três vêm da escolha errada de rede. Cada tecnologia foi feita para um tipo de uso, e a obra usou a ferramenta certa no lugar errado, como chamar uma carreta para entregar pizza. Então, qual é a rede certa para cada sensor?"

### 2. O triângulo de compromissos (1:50 – 2:50)

**[TELA]** Slide 4 — o triângulo alcance × taxa × consumo.

Na tela (passo a passo do que clicar, na ordem):
1. O triângulo abre trocando sozinho de tecnologia a cada 3 segundos; o indicador mostra a nota de cada uma, por exemplo "LoRaWAN · alcance alto · taxa muito baixa · economia de energia alta".
2. Na fala "Redes de longo alcance e baixo consumo transmitem pouco": clicar em "LoRaWAN" (a troca automática para) e depois em "NB-IoT" ("alcance alto · taxa muito baixa · economia de energia alta").
3. Na fala "Redes de alta taxa gastam muita energia ou alcançam pouco": clicar em "4G/5G" ("alcance médio · taxa alta · economia de energia muito baixa") e em "Wi-Fi" ("alcance muito baixo · taxa alta · economia de energia muito baixa"). Nenhum polígono alcança os três vértices.

> "Toda escolha de rede sem fio equilibra três grandezas que puxam em sentidos opostos. O alcance é até onde o sinal chega. A taxa de dados é quanta informação passa por segundo. E o consumo é quanto da bateria cada mensagem custa. A regra desta aula é que não dá para maximizar as três ao mesmo tempo. É o cobertor curto, que cobre a cabeça e descobre o pé."

> "Redes de longo alcance e baixo consumo transmitem pouco, mensagens de poucas dezenas de bytes. Redes de alta taxa gastam muita energia ou alcançam pouco. A esses três critérios se somam o custo do equipamento e da mensalidade, a cobertura naquele endereço e a latência, que é o atraso da mensagem. E quase ninguém pergunta no começo quem opera essa rede, a própria obra ou uma operadora, assunto que volta na pausa para reflexão."

### 3. Propagação e orçamento de enlace (2:50 – 6:20)

**[TELA]** Slide 5 — propagação no canteiro: distância, frequência e obstáculos.

Na tela (passo a passo do que clicar, na ordem):
1. O mapa de 4 km abre com o botão "LoRaWAN" aceso: o círculo de alcance cobre os sete sensores e o indicador mostra "LoRaWAN · alcance ~3 km (urbano; em área aberta passa de 10 km) · conectados: 7/7".
2. Na fala "do que os 2,4 gigahertz do Wi-Fi": clicar em "Wi-Fi". O círculo encolhe para "alcance ~200 m (ao ar livre, antena externa)" e só os dois sensores do canteiro ficam ligados: "conectados: 2/7".
3. Clicar de novo em "LoRaWAN" antes da fala sobre os obstáculos.

> "Primeiro, por que o sinal some. Um sinal de rádio enfraquece com a distância, mesmo no espaço livre, sem nenhum obstáculo, como a voz de quem grita num campo aberto. Essa perda vale vinte vezes o logaritmo da distância em quilômetros, mais vinte vezes o logaritmo da frequência em megahertz, mais trinta e dois vírgula quarenta e quatro. O resultado sai em decibéis, a unidade que a gente usa para ganhos e perdas de sinal."

> "A frequência está na fórmula, e quanto maior a frequência, maior a perda. Por isso as faixas abaixo de um gigahertz, como os 915 megahertz usados pela LoRaWAN no Brasil, chegam mais longe e atravessam melhor os obstáculos do que os 2,4 gigahertz do Wi-Fi. É como a música do vizinho, em que o grave atravessa a parede e o agudo fica do lado de lá. No canteiro, cada parede ou laje de concreto pode tirar dez decibéis ou mais. O subsolo é o pior caso, porque fica cercado de terra e concreto e pode bloquear o sinal quase por completo."

**[TELA]** Slide 6 — calculadora do orçamento de enlace. Comece com o nó no subsolo a 1,5 km e em SF7; depois mude para SF12.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: "Distância ao gateway" abre em 1,5 km, "Perdas por obstáculos, lajes e cabos" em 35 dB e o botão "SF7" aceso. A cascata desce da potência do nó até a barra "recebida".
2. Na fala "a potência recebida é de menos 111,2 dBm": apontar "FSPL (915 MHz) = 95,2 dB" e "Prx = 14 + 2 + 3 − 95,2 − 35 = -111,2 dBm".
3. Na fala "Em SF7, um rádio LoRa típico ouve até menos 123 dBm": apontar "Sensibilidade SF7: -123,0 dBm → margem 11,8 dB" e "Fecha com folga.".
4. Na fala "Vou mudar para SF12": clicar em "SF12". A linha da sensibilidade desce: "Sensibilidade SF12: -137,0 dBm → margem 25,8 dB".

> "Para saber se o sinal chega, a gente faz o orçamento de enlace, o link budget, um orçamento mesmo, de entradas e saídas. A potência recebida é igual à potência transmitida, mais os ganhos das antenas, menos todas as perdas. O enlace funciona se ela superar a sensibilidade do receptor, que é o menor sinal que ele entende, com uma folga, a margem. A gente quer dez decibéis ou mais de margem, porque o canal varia quando chove, quando passa um caminhão ou quando a grua gira."

> "No nosso piezômetro do subsolo, o nó transmite com 14 dBm, que é a unidade de potência do rádio. Ele tem uma antena de 2 dBi, e o gateway, a um quilômetro e meio, tem antena de 3 dBi, e dBi é o ganho da antena. A perda no espaço livre, a 915 megahertz e um quilômetro e meio, dá uns 95,2 decibéis. Eu somo ainda 35 decibéis de perdas por obstáculos, lajes e cabos, um valor ilustrativo, mas realista para um subsolo. A conta, passo a passo, é catorze, mais dois, mais três, menos 95,2, menos 35. No resultado, a potência recebida é de menos 111,2 dBm."

> "Comparo com a sensibilidade. O rádio LoRa tem um ajuste chamado SF, que eu explico daqui a pouco. Em SF7, um rádio LoRa típico ouve até menos 123 dBm, então a margem é de 11,8 decibéis e o enlace fecha, com folga. Vou mudar para SF12, e a sensibilidade vai para menos 137 dBm, com a margem subindo para 25,8, e o enlace fecha com mais folga ainda. Então por que não usar sempre SF12? A resposta vem com a explicação do SF. Ficam duas boas práticas. O gateway vai no alto, no topo da grua, com visada para os sensores. E a antena fica fora da caixa metálica, que é uma gaiola de Faraday, ou seja, uma caixa que prende o sinal lá dentro."

### 4. LoRaWAN (6:20 – 9:50)

**[TELA]** Slide 7 — a arquitetura LoRaWAN: nó, gateway, servidor de rede e aplicação.

> "A primeira tecnologia tem dois nomes que confundem. LoRa é a modulação de rádio, o jeito de colocar a informação na onda. É uma técnica chamada espalhamento espectral por chirp, em que o sinal varre a frequência como um assobio que sobe. LoRaWAN é o protocolo de rede, mantido pela LoRa Alliance, que organiza quem fala com quem."

> "A topologia é em estrela de estrelas. Os nós sensores transmitem para qualquer gateway ao alcance, e pode ser mais de um. O gateway não abre a mensagem, só a encaminha, pela internet, a um servidor de rede, como um carteiro que leva o envelope fechado. O servidor de rede elimina as cópias repetidas que chegaram por gateways diferentes, controla a taxa de dados de cada nó e entrega a mensagem ao servidor de aplicação. Tudo isso vai cifrado, com AES de 128 bits, então o gateway encaminha o pacote sem conseguir ler o conteúdo."

> "Na tela estão um nó numa caixinha preta, com uma sonda de umidade do solo, e um gateway sobre um computador de placa única. A infraestrutura de uma rede LoRaWAN privada cabe numa mesa."

**[TELA]** Slide 8 — fator de espalhamento × tempo no ar × energia.

Na tela (passo a passo do que clicar, na ordem):
1. As barras abrem com o botão "SF7" aceso e os indicadores "Tempo no ar: 62 ms", "Carga a 120 mA: 7,4 mA·s (1,0 × SF7)" e "Sensibilidade: -123,0 dBm"; embaixo, a faixa do canal com pacotes curtos.
2. Na fala "Em SF12, cerca de um segundo e quarenta e oito": clicar em "SF12". Os indicadores vão a "Tempo no ar: 1,48 s", "Carga a 120 mA: 177,9 mA·s (24,0 × SF7)" e "Sensibilidade: -137,0 dBm", e a faixa do canal fica quase toda ocupada.
3. Na fala "o menor SF que garanta o enlace": clicar de novo em "SF7".

> "Volto à pergunta pendente. O parâmetro-chave da LoRa é o fator de espalhamento, o spreading factor, que vai de SF7 a SF12. É como alguém falando com quem está longe, que para ser entendido fala mais devagar, sílaba por sílaba. Cada passo para cima ganha uns dois decibéis e meio de sensibilidade, ou seja, mais alcance, mas praticamente dobra o tempo que a mensagem fica no ar. E tempo no ar é energia gasta."

> "Uma mensagem com 12 bytes de dados, 25 bytes no quadro LoRaWAN, a 125 quilohertz, fica no ar cerca de 62 milissegundos em SF7. Em SF12, cerca de um segundo e quarenta e oito. Transmitindo a 120 miliampères, a mensagem em SF7 custa uns 7,4 miliampères-segundo e, em SF12, uns 178. É cerca de vinte e quatro vezes mais energia por mensagem. E, enquanto um nó fala em SF12, ele ocupa o canal vinte e quatro vezes mais tempo, e os vizinhos esperam a vez."

> "Por isso existe a taxa de dados adaptativa, o ADR. O servidor de rede observa a qualidade com que cada nó chega e manda o nó usar o menor SF que garanta o enlace. No nosso subsolo, se o SF7 já dá quase 12 decibéis de margem, o ADR fica com ele. Alguns planos de frequência limitam o tempo no ar por transmissão, então confira o plano e a regulamentação vigente."

> "As mensagens têm dezenas de bytes, o que basta para um piezômetro e não para uma foto. Os dispositivos classe A só escutam a rede logo depois de transmitir. E no Brasil a LoRaWAN opera de 915 a 928 megahertz, nos planos AU915 ou LA915, sem licença, mas com equipamento homologado pela Anatel. E quando eu preciso mandar muito dado?"

### 5. Wi-Fi (9:50 – 11:20)

**[TELA]** Slide 9 — Wi-Fi: muita taxa, pouco alcance, muita energia.

> "Para isso existe a segunda tecnologia, o Wi-Fi, a família IEEE 802.11, que você conhece de casa. Ele opera em 2,4 e 5 gigahertz e, nas versões mais recentes, em 6 gigahertz, e oferece dezenas a centenas de megabits por segundo. Serve bem para câmeras, para o escritório de obra, para os tablets da fiscalização e para equipamentos que têm tomada por perto."

> "O alcance é de dezenas de metros em ambiente interno e algumas centenas ao ar livre, com antena externa, como esse ponto de acesso no mastro. Para ligar dois prédios distantes, a gente usa enlaces ponto a ponto, com antenas direcionais."

> "O preço do Wi-Fi é o consumo. Conectar-se ao ponto de acesso e manter a associação gasta muita energia, e isso não combina com um sensor a bateria lido a cada poucos minutos. Na Aula 10, o nó gastava uns 120 miliampères durante segundos a cada envio. E o ESP32 clássico só fala em 2,4 gigahertz. Em canteiros grandes, uma boa solução é a rede em malha, o mesh, com vários pontos de acesso que se repetem e acompanham a obra conforme ela cresce. A segurança entra desde o começo, com WPA2 ou WPA3, os padrões de proteção do Wi-Fi, e com a rede dos sensores separada da rede administrativa."

### 6. Redes celulares (11:20 – 12:50)

**[TELA]** Slide 10 — redes celulares: 4G, 5G, LTE-M e NB-IoT.

> "A terceira família é a das redes celulares, as mesmas do seu telefone. A vantagem é que a infraestrutura é da operadora, então você põe um chip no equipamento e pronto. A desvantagem é a mensalidade por chip e a dependência da cobertura naquele endereço."

> "O 4G e o 5G dão alta taxa e servem muito bem para gateways, câmeras e para mandar as imagens do drone. Para sensor a bateria, porém, eles gastam demais, e foi esse o erro do nosso sensor de poeira. Por isso a 3GPP, que padroniza as redes celulares, criou duas versões de baixa potência. O LTE-M, ou Cat-M1, tem taxa de centenas de quilobits até um megabit por segundo e suporte a mobilidade, o que serve para um rastreador num caminhão ou numa máquina que se desloca. O NB-IoT tem taxa menor, mas cobertura profunda, atravessa melhor paredes e subsolos e consome muito pouco."

> "Os dois têm modos de economia de energia, o PSM e o eDRX, em que o módulo dorme por longos períodos sem perder o registro na rede. Antes de escolher, confirme com a operadora, por escrito, a cobertura de LTE-M ou NB-IoT no endereço da obra, de preferência com um teste no subsolo. E lembre que as redes 2G e 3G estão em desligamento gradual, então não compre equipamento que dependa delas."

### 7. Comparando e se protegendo das falhas (12:50 – 14:40)

**[TELA]** Slide 11 — tabela comparativa das redes.

> "Na tabela, a LoRaWAN e o NB-IoT têm longo alcance, pouca taxa e anos de bateria. O LTE-M tem um pouco mais de taxa e mobilidade. O 4G, o 5G e o Wi-Fi têm alta taxa e alto consumo, e o Wi-Fi ainda tem curto alcance."

> "A regra prática é que leitura lenta a bateria vai por LoRaWAN ou NB-IoT, e muito dado com energia disponível vai por Wi-Fi ou 4G e 5G. Isso conserta o primeiro dia da obra. Os piezômetros e os inclinômetros ficam em LoRaWAN ou NB-IoT. O sensor de poeira fica em LoRaWAN, ou em Wi-Fi se ele estiver junto à tomada do tapume. E as câmeras da grua usam um 4G dedicado ou um enlace Wi-Fi ponto a ponto separado do escritório."

**[TELA]** Slide 12 — armazenar e reenviar, e rota alternativa.

Na tela (passo a passo do que clicar, na ordem):
1. A linha do tempo abre com o botão "Sem armazenar e reenviar" aceso e o relógio de 24 h correndo (cerca de 11 s): das 6h às 18h a rede cai e as leituras somem. No fim, "Agora: 24h · no servidor: 48 leituras" e "Perdidas: 48".
2. Na fala "o nó deve fazer armazenar e reenviar": clicar em "Com armazenar e reenviar". O relógio recomeça; das 6h às 18h o indicador "Guardadas no nó" sobe até 48 e, às 18h, todas chegam ao servidor com a hora da medição: no fim, "no servidor: 96 leituras".

> "Toda rede falha. O gateway reinicia, a operadora tem uma pane, alguém desliga o disjuntor do contêiner. Por isso, qualquer que seja a rede, o nó deve fazer armazenar e reenviar, o store-and-forward. Ele guarda cada leitura com o carimbo de tempo da medição, e não o da chegada, e reenvia tudo quando a conexão volta. Assim, uma queda de doze horas vira um atraso no gráfico, sem buraco."

> "Sensores críticos pedem também uma rota alternativa, com dois gateways cobrindo a mesma área, ou um gateway com conexão 4G de reserva caso a internet fixa caia. E muita obra esquece que alguém precisa ser avisado quando um sensor para de transmitir, porque o silêncio pode ser só o sensor que morreu."

### 8. Pausa para reflexão (14:40 – 16:00)

**[TELA]** Slide 13 — pausa para reflexão: rede própria ou da operadora?

> "Agora uma pausa para reflexão, e pare o vídeo se precisar. A construtora pode montar a própria rede LoRaWAN, com gateway no topo da grua, ou usar chips NB-IoT de uma operadora."

> "Na primeira opção, a obra controla tudo, não paga mensalidade por sensor e não depende da cobertura de terceiros. Só que alguém precisa manter o gateway funcionando às duas da manhã. E, quando a grua for desmontada, a rede vai junto. Na segunda opção, a operadora cuida da infraestrutura, mas a obra depende da cobertura no subsolo, paga por chip e fica sem dados se a operadora tiver uma falha."

> "Então quem deve operar a rede que transporta dados de segurança? Pense em três pontos. O primeiro é o que acontece com os sensores que precisam continuar lendo depois da entrega da obra, por exemplo, o recalque do vizinho nos meses seguintes. O segundo é se existe rota alternativa caso a rede principal caia. O terceiro é quem é avisado quando um sensor para de transmitir. Não existe resposta única, mas existe uma resposta errada, que é não ter pensado nisso antes de comprar os equipamentos."

### 9. Laboratório: o sinal sai do 3º subsolo da Torre A? (16:00 – 17:50)

**[TELA]** Slide 14 — laboratório no simulador da obra Torre A, aberto na aba Rede LoRaWAN, com o ADR ligado e 35 dB de perdas no 3º subsolo.

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Rede LoRaWAN", parado em "07:00". Apontar os indicadores "Gateway GW-01" ("ligado"), "Saída para a internet" ("fibra"), "Pior margem" ("PZ-03 · 40,5 dB") e "Leituras na fila" (0) e, na tabela "Enlace de cada sensor", a linha do PZ-03: "55 m", "35 dB", "-82,5 dBm", "SF7", margem "40,5 dB", "62 ms" e "12,5 anos". Os "Controles" ficam abaixo da tabela: rolar o simulador até eles.
2. Na fala "Clico em Iniciar": clicar em "Iniciar", no topo (velocidade "1 s = 5 min"), para o relógio andar e as leituras saírem.
3. Na fala "arrasto as perdas do terceiro subsolo para 70": arrastar "Perdas extras no 3º subsolo (PZ-03)" de 35 até 70 dB. A linha do PZ-03 passa a "-117,5 dBm", "SF9", margem "11,5 dB", "206 ms" e "6,9 anos"; a nota abaixo dos controles diz "PZ-03 em SF9 com margem de 11,5 dB".
4. Na fala "Agora noventa": arrastar até 90 dB. O PZ-03 fica em "-137,5 dBm", "SF12" e margem "-0,5 dB" (linha vermelha), a nota passa a "PZ-03 fora do ar: recebe -137,5 dBm, abaixo da sensibilidade até do SF12" e, com o relógio andando, a coluna "Fila no nó" do PZ-03 e o indicador "Leituras na fila" sobem uma leitura a cada 3 s, mais ou menos.
5. Na fala "Volto para 35": arrastar de volta a 35 dB. A fila se descarrega e volta a 0; o PZ-03 volta a SF7 com 40,5 dB.
6. Na fala "Agora desligo o ADR": desmarcar "ADR (taxa adaptativa)". Todos os sensores vão para "SF12" e "1.483 ms"; o PZ-03 cai para "1,4 anos" de bateria (PO-01 e ACC-01, que falam a cada 5 min, para "0,5 anos"), e a nota avisa "Sem ADR, todos transmitem em SF12".
7. Na fala "Por fim, ligo o Gateway com 4G de reserva": marcar "Gateway com 4G de reserva". A tabela não muda e "Saída para a internet" continua "fibra". Clicar em "Pausar" antes de passar de slide.

Atenção: sem clicar em "Iniciar", a fila não cresce no passo 4, porque o relógio está parado. Ao sair e voltar ao slide, o simulador reinicia com ADR ligado e 35 dB.

> "Agora o orçamento de enlace na Torre A, a obra do simulador da disciplina. Na aba Rede LoRaWAN, cada linha é um sensor, com a distância ao gateway GW-01, no topo da grua, as perdas, a potência recebida, o SF, a margem, o tempo no ar e a bateria estimada. O caso difícil é o PZ-03, o piezômetro do terceiro subsolo. Ele está a só cinquenta e cinco metros da grua, mas com trinta e cinco decibéis de lajes e paredes no caminho. Mesmo assim, recebe menos 82,5 dBm e fecha em SF7 com 40,5 decibéis de margem, porque a distância curta compensa boa parte das perdas."

> "Clico em Iniciar e arrasto as perdas do terceiro subsolo para 70 decibéis. O ADR sobe o PZ-03 para SF9, com 11,5 de margem, e a bateria estimada cai de 12,5 para 6,9 anos. Agora noventa, e a potência recebida vai a menos 137,5 dBm, abaixo da sensibilidade até do SF12. O enlace não fecha, e a fila no nó começa a crescer, porque o nó guarda as leituras e espera. Volto para 35, e a fila é entregue na hora."

> "Agora desligo o ADR. Todos os sensores vão para SF12, com um segundo e meio no ar por mensagem, e a bateria do PZ-03 cai de 12,5 para 1,4 ano. A margem sobra, e a energia é jogada fora. Por fim, ligo o Gateway com 4G de reserva. Nada muda na tabela, porque a reserva só trabalha quando a fibra cai, como no cenário da Aula 10. A rede da obra se projeta com margem de dez decibéis, o menor SF que fecha o enlace e uma rota alternativa."

### 10. Atividade, pontos-chave e encerramento (17:50 – 19:30)

**[TELA]** Slide 15 — atividade prática.

> "A atividade usa a obra do nosso exemplo, com piezômetros no terceiro subsolo, inclinômetros atrás da cortina, sensor de poeira na divisa e câmeras na grua. Escolha a rede de cada grupo de sensores e justifique por alcance, taxa, consumo, custo e cobertura. Desenhe a planta com a posição do gateway, faça o orçamento de enlace do sensor mais desfavorável e defina o que acontece com os dados se a conexão cair por doze horas."

**[TELA]** Slide 16 — pontos-chave.

> "A rede se escolhe pelo compromisso entre alcance, taxa e consumo, somado a custo, cobertura, latência e quem opera. O orçamento de enlace compara a potência recebida com a sensibilidade, e a gente quer dez decibéis de margem ou mais. Na LoRaWAN, SF maior dá alcance ao custo de tempo no ar e energia, e NB-IoT e LTE-M são os celulares de baixa potência, com cobertura a confirmar. E toda rede falha, então o nó armazena e reenvia, e sensor crítico merece rota alternativa."

**[TELA]** Slide 17 — encerramento e gancho para a Aula 12.

> "Hoje o dado saiu do subsolo e atravessou a cidade. Do outro lado, alguém precisa receber as mensagens de sessenta sensores, de fornecedores diferentes, em ordem e sem perder nenhuma. E onde elas são guardadas para virar gráfico e alerta? Na próxima aula, você vai conhecer um carteiro chamado MQTT, o Node-RED e os bancos de séries temporais. Obrigado pela companhia, e até a Aula 12."

---

## Roteiro da Videoaula 12 — "Um carteiro chamado MQTT: como milhares de leituras chegam ao banco de dados sem se perder"

**Aula 12 — Protocolos e plataformas IoT: MQTT e armazenamento de séries temporais**

**Duração-alvo:** cerca de 18:40 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:40)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo. Eu sou o professor Afonso Brandão, e esta é a Aula 12, a última da Unidade 3. Até aqui, o dado nasceu no sensor, na Aula 9, virou número na plataforma embarcada, na Aula 10, e atravessou a rede, na Aula 11. Hoje ele chega ao destino. O assunto é protocolos e plataformas IoT, com o MQTT, o Node-RED e o armazenamento em séries temporais no InfluxDB. Pelo sumário, a gente sai de um problema, conhece cada um deles e termina no laboratório e na atividade."

**[TELA]** Slide 3 — três fornecedores, três portais, uma planilha.

> "Imagine uma obra com sessenta sensores de três fornecedores diferentes. Cada fornecedor tem o seu portal, a sua senha, o seu formato de arquivo e, pior, o seu relógio. Um grava no horário de Brasília, outro em UTC, e outro no horário do datalogger, que ninguém acertou. Toda segunda-feira, o engenheiro baixa três planilhas, acerta os fusos à mão e cola tudo numa quarta planilha para ver se o recalque do vizinho acompanha a subida da água no solo. E quando um sensor para de transmitir, ninguém percebe por dias."

> "Nessa obra os sensores e a rede funcionam, e os dados estão chegando. Falta uma linguagem comum para as mensagens e um lugar comum para guardá-las. Então, como milhares de leituras chegam ao banco de dados sem se perder?"

### 2. A pilha IoT (1:40 – 2:50)

**[TELA]** Slide 4 — a pilha IoT: percepção, rede, plataforma e aplicação.

> "Gubbi e colegas, num artigo de 2013 que está na bibliografia da disciplina, descrevem a Internet das Coisas como a integração de sensores, redes, armazenamento e análise em nuvem, e visualização. Na nossa obra, isso vira quatro camadas, como os andares de um prédio. A percepção reúne sensores e nós, das Aulas 9 e 10. A rede é a da Aula 11, com LoRaWAN, Wi-Fi e celular. A plataforma, que é a aula de hoje, recebe as mensagens, integra e guarda. E a aplicação, que fica para a Unidade 4, traz os painéis, os alertas e a integração com o BIM."

> "Entre a rede e a plataforma, as mensagens precisam de um protocolo de aplicação, que é um combinado sobre como conversar. O HTTP, o protocolo da web, funciona, porque o sensor faz uma requisição e o servidor responde. Só que ele é pesado para um dispositivo pequeno, cheio de cabeçalhos. Existe o CoAP, uma versão enxuta sobre UDP. E existe o MQTT, que virou o padrão de fato da IoT e é o que a gente estuda hoje."

### 3. MQTT: publicar e assinar (2:50 – 4:40)

**[TELA]** Slide 5 — publicar e assinar por meio de um broker.

> "O MQTT é um protocolo leve de mensagens, padronizado pela OASIS nas versões 3.1.1 e 5.0, e funciona sobre TCP/IP, a base da internet. Nele, os dispositivos não conversam diretamente entre si. Todos se conectam a um servidor central, o broker. Ele funciona como uma agência dos correios com caixas postais etiquetadas."

> "Um cliente publica uma mensagem num tópico, que é a etiqueta da caixa postal. O broker entrega essa mensagem a todos os clientes que assinaram aquele tópico. O nome do modelo, publicar e assinar, vem daí. Na tela, o publicador está à esquerda, o broker no centro e, à direita, dois assinantes recebem a mesma mensagem. Os brokers mais conhecidos são o Mosquitto, o EMQX e o HiveMQ."

> "Com isso, o publicador e o assinante não precisam se conhecer. O sensor não sabe quem vai usar a leitura, e o painel não precisa saber de onde ela veio. Se amanhã eu quiser acrescentar um consumidor, como um painel novo, um registro de auditoria ou um sistema de alertas, eu não mexo em nenhum sensor, só faço o novo cliente assinar o tópico. É isso que acaba com as três planilhas da segunda-feira."

> "E de onde vêm as mensagens? Se o nó tem Wi-Fi ou 4G, como o ESP32 da Aula 10, ele publica diretamente no broker. Se a rede é LoRaWAN, quem publica normalmente é o servidor de rede, por meio da sua integração MQTT, ou seja, o nó manda o pacote de rádio, e o servidor decodifica e publica."

### 4. Tópicos e curingas (4:40 – 5:40)

**[TELA]** Slide 6 — simulação dos tópicos e curingas. Use primeiro a assinatura com mais nos níveis de setor e sensor; depois a assinatura com cerquilha e, por fim, a cerquilha no meio.

Na tela (passo a passo do que clicar, na ordem):
1. A simulação abre com o botão "+ setor, + sensor" aceso e o campo "Filtro do assinante (digite ou escolha):" com obra/torre-a/+/piezometro/+/nivel. As mensagens saem dos oito tópicos da lista, passam pelo broker e só as que casam chegam ao assinante.
2. Na fala "Na simulação, chegam os níveis de todos os piezômetros": apontar o indicador "Casam com o filtro: 3 de 8 tópicos" (PZ-01 e PZ-03 da escavação e PZ-07 da divisa); a bateria do PZ-03 e a torre B ficam de fora.
3. Na fala "Agora vou assinar obra, barra, torre-a, barra, cerquilha": clicar em "# torre A". O indicador vai a "Casam com o filtro: 7 de 8 tópicos": só o tópico da torre B não chega.
4. Na fala "a cerquilha só pode ficar no final do tópico": clicar em "# no meio" (obra/#/nivel). A borda do campo fica vermelha e o indicador mostra "Filtro inválido: nada chega".

> "Os tópicos são hierárquicos, com níveis separados por barra, como um endereço com cidade, rua e número. No nosso exemplo, o tópico é obra, barra, torre-a, barra, escavação, barra, piezômetro, barra, PZ-03, barra, nível. Um bom padrão segue a lógica obra, setor, tipo, sensor, grandeza. E evite espaços e acentos, escrevendo escavação sem cedilha e sem til."

> "O assinante pode usar curingas. O sinal de mais substitui exatamente um nível. Vou assinar obra, torre-a, mais, piezômetro, mais, nível. Na simulação, chegam os níveis de todos os piezômetros, de todos os setores, porque o primeiro mais pegou o setor e o segundo, o sensor. Agora vou assinar obra, barra, torre-a, barra, cerquilha. A cerquilha substitui todos os níveis abaixo, e chega tudo da torre A, ou seja, piezômetros, inclinômetros, poeira e status. Um detalhe que cai em prova é que a cerquilha só pode ficar no final do tópico. Não dá para colocá-la no meio."

### 5. QoS, mensagem retida e último desejo (5:40 – 8:00)

**[TELA]** Slide 7 — QoS, mensagem retida e último desejo.

> "Agora, a garantia de entrega. O MQTT tem três níveis de qualidade de serviço, o QoS, e eles valem em cada trecho, do publicador ao broker e do broker ao assinante. Dá para pensar em três jeitos de mandar uma carta. O QoS zero entrega no máximo uma vez. É a carta simples, em que a mensagem vai e ninguém confirma, e se ela se perder, perdeu. O QoS um entrega pelo menos uma vez. É a carta com aviso de recebimento, em que há confirmação e, se ela não vier, a mensagem é reenviada, então pode chegar duplicada. O QoS dois entrega exatamente uma vez, com uma troca de quatro mensagens, e é o mais seguro e o mais lento."

> "Para leitura de sensor, o equilíbrio costuma ser QoS um, com cada leitura identificada pelo carimbo de tempo da medição. Uma duplicata tem o mesmo instante e o mesmo valor, então não cria dado falso."

> "Mais dois recursos são muito úteis no canteiro. Na mensagem retida, o retain, o broker guarda a última mensagem do tópico e entrega a quem assinar depois. Um painel aberto às oito da manhã já recebe o último estado de cada sensor, sem esperar a próxima leitura. O outro é o último desejo, o Last Will. Quando o nó se conecta, ele deixa com o broker uma mensagem de testamento, por exemplo offline no tópico de status. Se o nó cair sem se despedir, o broker publica essa mensagem sozinho. Isso resolve o caso do sensor que parou e ninguém percebeu por dias."

**[TELA]** Slide 8 — segurança do broker.

> "Como é broker de obra, a segurança entra desde o primeiro dia. O broker deve exigir autenticação, com usuário e senha ou certificado para cada dispositivo. Deve usar TLS, a criptografia, na porta 8883, em vez da 1883, que trafega tudo em texto aberto, como um cartão-postal que qualquer um lê no caminho. E cada dispositivo só pode publicar nos seus próprios tópicos, já que um sensor de poeira não tem por que publicar no tópico do piezômetro. Esse tema volta na Aula 16, de cibersegurança."

### 6. Node-RED (8:00 – 9:30)

**[TELA]** Slide 9 — um fluxo no Node-RED.

> "As mensagens estão chegando ao broker. Mas quem as pega, confere, converte e guarda? Uma opção muito usada é o Node-RED, uma ferramenta de código aberto, mantida pela OpenJS Foundation, em que você programa fluxos de dados ligando blocos num editor no navegador, quase como montar um encanamento. Na tela está um exemplo simples do próprio projeto, com entradas à esquerda, um filtro no meio, um atraso e duas saídas, um bipe e um e-mail."

> "No nosso monitoramento, o fluxo típico tem quatro blocos. Um nó mqtt in assina os tópicos dos sensores. Um nó function, escrito em JavaScript, valida a mensagem, aplica a calibração e marca a qualidade da leitura. Por exemplo, ele pega os 9,6 miliampères do piezômetro e transforma em 70 quilopascals, como fizemos na Aula 10. Um nó switch separa as leituras das mensagens de status. E um nó de saída grava tudo no banco de séries temporais. O mesmo fluxo pode avisar a equipe quando um sensor deixa de publicar."

> "O Node-RED pode rodar num computador da obra, num Raspberry Pi junto ao gateway, que é o processamento na borda, ou num servidor em nuvem. Na borda, ou seja, lá no canteiro, ele continua funcionando mesmo se a internet cair."

### 7. A anatomia de uma leitura (9:30 – 10:40)

**[TELA]** Slide 10 — a anatomia de uma leitura.

> "Antes de guardar, vale ver do que é feita uma leitura. Uma série temporal é uma sequência de valores ordenados no tempo, e cada ponto de uma série de sensor precisa de sete coisas. O carimbo de tempo, em UTC, é o da medição e não o da chegada. Depois vêm a identificação do sensor e o valor bruto, em hertz, miliampères ou contagens do ADC. O valor de engenharia, em milímetros ou quilopascals, é obtido com a leitura zero e os fatores de calibração, que devem ter versão. Completam a lista a unidade, a marca de qualidade e a saúde do nó, que é a tensão da bateria e a intensidade do sinal."

> "A regra de ouro é nunca sobrescrever o dado bruto. Se a calibração mudar, ou se você descobrir que um fator estava errado, a correção é uma nova camada, rastreável. Todo dado de campo tem defeitos, como picos espúrios, lacunas, deriva, ciclos térmicos e relógio desacertado. Só com o bruto preservado dá para tratar esses defeitos depois e defender o seu número num laudo. E onde a gente guarda tudo isso?"

### 8. InfluxDB e o line protocol (10:40 – 12:20)

**[TELA]** Slide 11 — o modelo de dados do InfluxDB.

> "A gente guarda em bancos de séries temporais. Eles são otimizados para gravar dados na ordem em que chegam, comprimir valores parecidos e consultar por intervalo de tempo, como num pedido do nível do PZ-03 da última semana. O mais conhecido é o InfluxDB, e nele cada ponto tem quatro partes. A measurement é o tipo de dado, por exemplo piezômetro. As tags são pares chave e valor de texto que descrevem e indexam a série, como obra, setor e sensor. Os fields são os valores medidos, como nível em metros, corrente bruta e tensão da bateria. E o timestamp é o carimbo de tempo."

> "Guarde que a tag é o que identifica a série e o field é o que você mede."

**[TELA]** Slide 12 — o line protocol.

> "Os pontos são escritos num formato de texto chamado line protocol, e na tela está a nossa leitura. Primeiro vem a measurement, piezômetro. Depois de uma vírgula vêm as tags, obra igual a torre-a e sensor igual a PZ-03. Depois de um espaço vêm os fields, nível igual a 7.00, corrente bruta igual a 9.6 e bateria igual a 3.61. Depois de outro espaço vem o instante, um número enorme, em nanossegundos desde primeiro de janeiro de 1970, em UTC. Aqui, é dezenove de novembro de 2026, às cinco da manhã em UTC."

> "O line protocol usa ponto como separador decimal, e não vírgula, então cuidado ao converter da planilha brasileira. E os dados ficam num bucket, ou banco de dados, que tem um período de retenção. As consultas usam InfluxQL ou Flux nas versões 1 e 2, e SQL ou InfluxQL na versão 3."

### 9. Volume, cardinalidade e retenção (12:20 – 14:30)

**[TELA]** Slide 13 — calculadora de volume e cardinalidade. Comece com 60 sensores a cada 15 min; depois ative o acelerômetro contínuo; por fim, ative a tag errada.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: "Sensores" abre em 60 e "Intervalo entre leituras" em 15 min. Na fala "Sessenta sensores, lidos a cada quinze minutos": apontar "Pontos por dia: 5.760" e, embaixo das barras, "≈ 2,1 mi por ano · ≈ 576 kB por dia"; a barra "acelerômetro" está "desligado" e o painel da direita mostra "Séries no índice: 20" ("tags obra e sensor: 20 séries, para sempre").
2. Na fala "Agora vou ligar um único acelerômetro": clicar em "Acelerômetro contínuo 500 Hz". O indicador vai a "Pontos por dia: 129,6 mi", a barra laranja sobe na escala logarítmica e aparece "um só sensor: 23 mil × todos os outros".
3. Na fala "imagine que alguém pôs o identificador de cada leitura como tag": clicar em "Tag errada (ID da leitura)". O contador "Séries no índice" dispara (um dia simulado a cada 2 s), a grade de séries enche e a legenda passa a "+1.920 por dia · ≈ 700 mil por ano".
4. Clicar de novo nos dois botões para desligá-los antes de passar de slide.

> "Sessenta sensores, lidos a cada quinze minutos, são 96 leituras por dia cada um, o que dá 5.760 pontos por dia, uns 2,1 milhões por ano. Parece muito, mas a uns 100 bytes por linha, antes da compressão, são uns 576 quilobytes por dia. Isso cabe em qualquer lugar, e é menos que uma foto de celular."

> "Agora vou ligar um único acelerômetro triaxial, gravando continuamente a 500 hertz. São três eixos, vezes 500, vezes 86.400 segundos do dia, o que dá cerca de 130 milhões de valores por dia. Um único sensor de vibração contínuo produz mais de vinte mil vezes os valores de todos os outros juntos, e é por isso que vibração se grava por evento."

> "O erro clássico está nas tags. Com as tags obra e sensor, vinte piezômetros formam vinte séries, para sempre. Mas imagine que alguém pôs o identificador de cada leitura como tag. Cada ponto vira uma série nova, e vinte vezes 96 dá 1.920 séries novas por dia, umas 700 mil por ano, e o contador dispara. É como abrir uma pasta nova no arquivo para cada folha de papel. Cada combinação de measurement e tags é uma série, e esse número é a cardinalidade. O índice cresce sem parar e as consultas ficam lentas. Por isso o identificador único e o valor medido vão para os fields, nunca para as tags."

**[TELA]** Slide 14 — retenção e agregação.

> "Para lidar com esse volume, os sistemas maduros guardam o dado bruto completo pelo prazo que o contrato e a responsabilidade técnica exigem. Os painéis mostram agregados, como médias horárias e máximos diários, gerados por tarefas periódicas de subamostragem, o downsampling, já que ninguém precisa desenhar dois milhões de pontos num gráfico de celular. E os registros de vibração são gravados por evento, ou seja, o sensor guarda só as janelas em que um gatilho foi ultrapassado, mais um resumo periódico, como o pico de cada intervalo."

### 10. Laboratório: assine o tópico certo na Torre A (14:30 – 16:20)

**[TELA]** Slide 15 — laboratório no simulador da obra Torre A, aberto na aba MQTT, com o relógio já andando.

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "MQTT" e já rodando (o botão do topo mostra "Pausar"; velocidade "1 s = 5 min"). No campo de assinatura está obra/torre-a/#, com a mensagem "Assinatura válida. O broker entrega as mensagens dos tópicos que casam com ela."; a tabela "Mensagens entregues a esta assinatura" mostra "Hora", "Tópico", "QoS" (1) e "Payload" em JSON (por exemplo {"ts":"2026-11-16T10:28:08Z","bruto":8.6847,"valor":5.856,"un":"m","q":"ok","bat":3.67}).
2. Na fala "Clico em todos os piezômetros": clicar no botão "todos os piezômetros". O campo passa a obra/torre-a/+/piezometro/+/nivel e só chegam mensagens de PZ-01, PZ-02 e PZ-03 (o contador ao lado do título conta "… mensagem(ns)").
3. Na fala "Clico em cerquilha barra nível": clicar em "#/nivel (inválido)". Aparece, em vermelho, "Assinatura inválida: o # só pode ser o último nível (e o + ocupa um nível inteiro). O broker recusa." e a tabela fica vazia ("0 mensagem(ns)").
4. Na fala "Agora digito": apagar o campo e digitar obra/torre-a/+/+/I-2/#. A assinatura volta a ser válida e só chegam as mensagens de obra/torre-a/cortina/inclinometro/I-2/desloc, com "valor" perto de 8,6 mm. Na tabela "Tópicos no broker", apontar o I-2 e a linha obra/torre-a/status/GW-01 com "online".
5. Na fala "Agora abro Séries temporais": clicar na aba "Séries temporais" e, no seletor "Sensor", escolher "Piezômetro PZ-03". Apontar o quadro "Line protocol" (leitura,obra=torre-a,setor=escavacao,tipo=piezometro,sensor=PZ-03 valor=…,bruto=…,bat=…,q="ok" e o carimbo em nanossegundos) e os comentários de tags, fields e timestamp; depois, em "Volume de dados", os indicadores "Séries (sensores)" 11, "Pontos por dia" 2.064 e "Pontos por ano" 753.360.

> "O laboratório é na Torre A, a obra do simulador da disciplina, aberta na aba MQTT. Cada leitura dos onze sensores vira uma mensagem num tópico do tipo obra, torre-a, setor, tipo, sensor e grandeza. A assinatura que vem pronta é obra, torre-a, cerquilha, e com ela chega tudo da obra. O payload é um JSON com o carimbo de tempo em UTC, o bruto, o valor, a unidade, a qualidade e a bateria, quase a anatomia inteira de uma leitura."

> "Clico em todos os piezômetros, e a assinatura passa a ser obra, torre-a, mais, piezômetro, mais, nível. Agora só chegam PZ-01, PZ-02 e PZ-03. Clico em cerquilha barra nível, e o simulador avisa que a assinatura é inválida e que o broker recusa. Agora digito obra, torre-a, mais, mais, I-2, cerquilha. O primeiro mais pega o setor, o segundo pega o tipo, e a cerquilha, no final, pega qualquer grandeza do I-2. Só chegam as leituras do inclinômetro junto ao prédio antigo, perto de 8,6 milímetros. Nos tópicos do broker, o status do gateway aparece como online, retido, e se ele cair, o último desejo troca para offline."

> "Agora abro Séries temporais e escolho o PZ-03. Embaixo está o line protocol de verdade. A measurement se chama leitura, as tags são obra, setor, tipo e sensor, os fields são valor, bruto, bateria e qualidade, e o timestamp, em nanossegundos UTC, é a hora da medição. O nível está perto de 5,9 metros, e o bruto, perto de 8,7 miliampères. No volume, onze sensores dão 2.064 pontos por dia, uns 753 mil por ano. Com o tópico bem desenhado e a tag bem escolhida, dá para assinar, consultar e agregar."

### 11. Atividade, pontos-chave, próxima unidade e encerramento (16:20 – 18:40)

**[TELA]** Slide 16 — atividade prática.

> "Na atividade, monte num computador, ou com contêineres Docker, um broker Mosquitto, o Node-RED e o InfluxDB. No Wokwi, faça o ESP32 da Aula 10 publicar, a cada dez segundos, uma leitura em JSON num tópico do tipo obra, sua obra, teste, umidade, UR-01, leitura, com mensagem de último desejo no tópico de status. No Node-RED, assine o tópico, converta o valor, marque a qualidade e grave no InfluxDB com tags e fields bem escolhidos. Para testes, existe o broker público test.mosquitto.org, mas nunca use esse broker para dado real de obra."

**[TELA]** Slide 17 — pontos-chave.

> "O MQTT é publicar e assinar por meio de um broker, com tópicos hierárquicos, curingas, QoS, mensagem retida, último desejo e TLS. O Node-RED liga os fluxos e assina, valida, calibra, marca a qualidade e grava, na borda ou na nuvem. Uma leitura é um registro completo, e o bruto nunca é sobrescrito. E o InfluxDB organiza o ponto em measurement, tags, fields e timestamp, a tag errada explode a cardinalidade, e retenção e agregação controlam o volume."

**[TELA]** Slide 18 — o que você verá na próxima unidade.

> "Com esta aula, você fecha a Unidade 3, que foi do sensor à plataforma embarcada, à rede e ao banco de dados. Os dados agora chegam organizados, e na Unidade 4, Painéis, Integração com BIM e Gestão de Riscos, eles viram decisão. A Aula 13 trata de painéis de monitoramento com alertas e limites de alarme, no Grafana. A Aula 14 trata da integração dos dados de drones e sensores com o BIM e com o planejamento e controle da obra. A Aula 15 mostra a tecnologia a favor da segurança do trabalho, à luz da NR-18. E a Aula 16 trata de privacidade, LGPD e cibersegurança, incluindo a segurança dos brokers e dispositivos que você conheceu hoje."

**[TELA]** Slide 19 — encerramento.

> "Foi um prazer acompanhar o seu dado do subsolo até o banco. Revise a atividade, faça o quiz e as questões da unidade, e a gente se vê na Unidade 4. Obrigado pela companhia, e até a Aula 13."
