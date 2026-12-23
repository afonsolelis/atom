# Roteiros das videoaulas — Unidade 1 — Fundamentos, Regulamentação e Planejamento de Voo

Disciplina: Drones e Sensores IoT no Monitoramento de Obras  
Professor: Afonso Cesar Lelis Brandão

> Cópia para a gravação, montada a partir de `roteiros_15min.md` (fala integral, versão a gravar) e do roteiro do vídeo introdutório de `unidade_1.md`. Os arquivos de origem não foram alterados.

> **Como usar:** leia as falas em citação (>) na ordem. As marcações **[TELA]** indicam o slide no ar naquele momento, pelo número no deck da aula (`slides/aulaN.html`).

---

## Roteiro do vídeo introdutório (até 2 min)

*As marcações [TELA] indicam os slides da apresentação do vídeo introdutório.*

**Abertura (0:00 – 0:20):**
[TELA: Slide 1 — capa; Slide 2 — audiodescrição; Slide 3 — Sobre o professor]
> "Olá! Eu sou o professor Afonso Brandão. Para quem usa audiodescrição, eu sou um homem de pele clara, com cabelos castanho-escuros curtos e barba cheia, também escura e bem aparada. Tenho olhos castanhos e sobrancelhas grossas, e apareço em plano médio, de frente para a câmera. Seja muito bem-vinda e muito bem-vindo à disciplina Drones e Sensores IoT no Monitoramento de Obras."

**Conexão com o mercado (0:20 – 0:50):**
[TELA: Slide 4 — sumário; Slide 5 — foto aérea do canteiro; Slide 6 — canteiro conectado em 3D]
> "Quem trabalha em obra se pergunta todo dia se está tudo sob controle, ou seja, se o cronograma está em dia, se o talude está se movendo e quanto de terra já foi movimentado. Hoje um drone registra o canteiro inteiro em um voo, e os sensores mandam leituras para a nuvem dia e noite. Por isso construtoras, concessionárias e empresas de instrumentação precisam de engenheiros que saibam usar esses dados para decidir."

**Conteúdo e diferencial (0:50 – 1:25):**
[TELA: Slide 7 — o que vamos monitorar; Slide 8 — do diário de obra ao canteiro conectado; Slide 9 — gêmeo digital em 3D; Slide 10 — 16 videoaulas em 4 unidades]
> "A disciplina tem quatro unidades. A primeira trata dos fundamentos, com os indicadores de avanço da obra, os tipos de drone e de sensores, as regras da ANAC, do DECEA e da Anatel e o planejamento de um voo seguro. A segunda é sobre as imagens, e nela entram fotogrametria, GNSS, ortomosaicos, nuvens de pontos e volumes. Na terceira a gente estuda os sensores IoT e as redes que levam o dado do canteiro até a nuvem. E a quarta fecha com painéis de alerta, integração com BIM, segurança do trabalho e proteção de dados."

**Benefício para o aluno (1:25 – 1:45):**
[TELA: Slide 11 — onde isso aparece na sua carreira; Slide 12 — como você será avaliado]
> "Ao final, você consegue planejar o monitoramento de uma obra, interpretar os dados com senso crítico e decidir com base neles. Nas avaliações eu vou perguntar sempre a mesma coisa: o que o engenheiro deve fazer com esse dado?"

**Encerramento (1:45 – 2:00):**
[TELA: Slide 13 — encerramento]
> "A obra conectada já existe e precisa de engenheiros que saibam ler o que ela está dizendo. Eu te espero na Aula 1!"

---

## Roteiro da Videoaula 1 — "A obra está atrasada? Como o drone transforma medição em resposta"

**Duração-alvo:** cerca de 19:20 (17 a 20 minutos).

### 1. Abertura (0:00 – 2:00)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Olá, seja bem-vinda, seja bem-vindo. Eu sou o professor Afonso Brandão, e esta é a primeira aula da disciplina Drones e Sensores IoT no Monitoramento de Obras. IoT é a sigla em inglês para Internet das Coisas, objetos que medem e conversam com a rede sozinhos. Pelo sumário, a gente sai de um problema de obra, passa pelos conceitos e pelas contas e chega ao laboratório e à atividade final. O problema de hoje é uma cena que todo engenheiro de obra já viveu, ou ainda vai viver, a reunião mensal com o cliente, na sala do contêiner, com café e projetor ligado."

**[TELA]** Slide 3 — foto aérea do canteiro com a pergunta: "Afinal, estamos atrasados?".

> "O cronograma diz que, nesta data, a obra deveria estar com 37 e meio por cento executados. O mestre de obras acha que está 'mais ou menos em dia', e o financeiro informa que já foram gastos 1 milhão e 450 mil reais. Aí o cliente olha para você e pergunta: 'Afinal, engenheiro, estamos atrasados? Estamos gastando mais do que deveríamos?' O mestre tem uma impressão. O financeiro tem um número de gasto, mas não sabe quanto esse gasto comprou de obra. O cronograma tem uma previsão, só que ninguém mediu o realizado com rigor. Cada um tem um pedaço, e a resposta inteira não está com ninguém."

> "É essa resposta que a gente constrói hoje. Eu mostro por que e como se monitora uma obra e como se mede o avanço físico quando os serviços são tão diferentes entre si. Depois entram dois índices simples, o IDP e o IDC, que transformam a medição em diagnóstico de prazo e de custo. E você vai ver onde o drone entra nessa conta."

### 2. Por que monitorar uma obra? (2:00 – 4:00)

**[TELA]** Slide 4 — Por que monitorar: as quatro dimensões (prazo, custo, segurança, qualidade).

> "Eu começo por uma definição, porque ela acompanha a disciplina inteira. Monitorar é medir de forma sistemática, ao longo do tempo, as grandezas que indicam se a obra está se comportando como o projeto e o planejamento previram. Sistemática quer dizer que existe um método, e que a medição é feita sempre do mesmo jeito e com o mesmo critério. Ao longo do tempo, porque uma medição isolada vale pouco e o que a gente acompanha é a tendência. É o que acontece quando você se pesa na balança, um dia só diz pouca coisa e a sequência das semanas mostra para onde o peso está indo. E o trecho do como previram pede uma referência para comparar, já que um número sem referência ainda não é informação."

> "As razões para monitorar cabem em quatro dimensões clássicas da gestão. No prazo, a gente compara o avanço físico real com o cronograma, ou seja, quantos metros cúbicos foram escavados e quantos pavimentos foram concretados. No custo entram a medição de serviços para pagamento e o controle de perdas e de retrabalho. A segurança vale para as pessoas e para as estruturas, e nela a gente acompanha recalques, deslocamento de contenções e o nível d'água em escavações. E na qualidade ficam o prumo, o nível, a espessura e o desempenho dos materiais."

> "Toda obra começa com incerteza. O orçamento partiu de uma produtividade estimada, o projeto de fundação partiu de alguns furos de sondagem, e a obra real nunca sai igual ao papel. O monitoramento mostra se cada uma dessas hipóteses estava certa. Nesta aula a gente fica em prazo e custo, e segurança e qualidade voltam nas Unidades 3 e 4. Antes de chegar ao drone, eu quero mostrar como esse acompanhamento sempre foi feito."

### 3. Do diário de obra ao canteiro conectado (4:00 – 5:40)

**[TELA]** Slide 5 — foto aérea do canteiro do Pronto-Socorro Central de Itapevi: as três fragilidades do jeito tradicional.

> "Sempre foi com o diário de obra, vistorias visuais, fotos de celular e campanhas periódicas de topografia. Um técnico vai lá uma vez por mês, mede, anota na planilha, e o dado vira relatório alguns dias depois. Isso funciona, e muita obra boa foi feita assim, mas tem três fragilidades. A primeira é a baixa frequência, já que a medição é mensal e muita coisa acontece entre duas medições. A segunda é o atraso, porque o dado leva dias para virar relatório e chegar a quem decide. E a terceira é a subjetividade, porque 'a escavação está quase no fim' significa uma coisa para o encarregado e outra, bem diferente, para o fiscal do cliente."

**[TELA]** Slide 6 — o canteiro conectado em 3D (gire a cena).

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre girando sozinha; no canto, os contadores "Pavimentos", "Cobertura do voo" e "Leituras recebidas" começam a subir.
2. Na fala "Um drone sobrevoa o canteiro inteiro": arrastar a cena com o mouse até o drone ficar de frente, varrendo o terreno em faixas paralelas; rolar a roda do mouse para aproximar (a dica "Arraste para girar · role para aproximar" fica no rodapé da cena).
3. Na fala "Sensores em contenções e estruturas": apontar os sensores pulsando na escavação e os pacotes indo ao gateway e à nuvem, e o contador "Leituras recebidas".

> "No canteiro conectado, a lógica muda. Um drone sobrevoa o canteiro inteiro em vinte minutos e gera dois produtos. Um é a ortofoto, uma foto aérea com escala constante, que funciona como mapa, e o outro é um modelo 3D do terreno, de onde sai o volume escavado. Sensores em contenções e estruturas mandam leituras sozinhos para a nuvem, dia e noite. A frequência sobe, o atraso cai de dias para horas e o dado passa a ser quantitativo, datado e rastreável. No lugar do 'quase no fim', a gente tem 39 mil metros cúbicos medidos no dia 14, com o arquivo guardado. É desse tipo de dado que os indicadores de controle precisam para funcionar."

### 4. O ciclo do controle: medir, comparar, decidir, agir (5:40 – 8:00)

**[TELA]** Slide 7 — o ciclo dado → informação → decisão → ação, revelado passo a passo.

> "O primeiro alerta da disciplina é que dado sozinho não salva obra nenhuma. O valor está no caminho que o dado percorre, em quatro etapas. A primeira é o dado, a leitura bruta, como 'foram escavados 39 mil metros cúbicos', que sozinho não diz se é bom ou ruim. A segunda é a informação, que é o dado comparado a uma referência. Se 'o previsto para hoje era 45 mil', eu entendo que estou atrasado na terraplenagem. A terceira é a decisão, o julgamento técnico de quem tem conhecimento e autoridade, como 'vamos mobilizar mais uma escavadeira na frente norte'. E a quarta é a ação, a escavadeira chegando ao canteiro. Se o ciclo para no meio, o dado virou só arquivo."

**[TELA]** Slide 8 — malha aberta × malha fechada, com a analogia do termostato.

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o botão "Malha fechada (termostato)" aceso e desenha os 120 minutos em cerca de 6 segundos (acima do gráfico, os indicadores "Modo", "Sala" e "Compressor").
2. Na fala "Em malha aberta, você mede e arquiva": clicar em "Malha aberta (tempo fixo)". A curva recomeça; depois da linha "40 min: sol na janela, sala cheia", a temperatura passa de 27 °C (chega perto de 28 °C no fim) e o indicador "Sala" fica em alerta.
3. Na fala "Em malha fechada, a medição realimenta a execução": clicar em "Malha fechada (termostato)". A curva fica colada na meta de 23 °C, e a faixa "compressor" liga e desliga conforme a medição.
4. Se a animação já tiver terminado, clicar em "↺ Reiniciar" para desenhá-la de novo.

> "A engenharia de controle tem um nome para isso. Em malha aberta, você mede e arquiva, a medição vira relatório, o relatório vai para a pasta, e ninguém compara com a referência a tempo de agir. Em malha fechada, a medição realimenta a execução, ou seja, medir, comparar, decidir, agir e medir de novo, para confirmar que a escavadeira extra resolveu. A analogia clássica é o ar-condicionado de casa, com termostato, que mede a temperatura, compara com os 23 graus que você escolheu, liga ou desliga o compressor e mede de novo. No gráfico, quando o aparelho trabalha só por tempo fixo, sem medir nada, bate o sol na janela e a sala esquenta sem ninguém reagir."

> "Esse ciclo não é novidade na construção. O Aldo Dórea Mattos, no livro Planejamento e controle de obras, que é bibliografia básica desta disciplina, coloca no centro do controle o ciclo PDCA, de planejar, executar, verificar e agir. É a mesma malha fechada, com outro nome. O que a tecnologia faz é encurtar esse ciclo e deixá-lo mais confiável, e a tecnologia que não faz nem uma coisa nem outra é enfeite. Quando o laço passa a ser automático e contínuo entre a obra e um modelo digital, a gente fala em gêmeo digital, um tema que volta na Unidade 4."

### 5. Avanço físico e curva S (8:00 – 10:20)

**[TELA]** Slide 9 — avanço físico ponderado: serviços com unidades diferentes e pesos pelo orçamento.

> "Como medir o avanço de uma obra em que a terraplenagem é medida em metros cúbicos, a estaca em metros, a forma em metros quadrados e a estrutura em pavimentos? Não dá para somar metros cúbicos com metros, seria como somar banana com laranja. A saída é ponderar cada serviço pelo peso dele no orçamento, e o peso é o custo do serviço dividido pelo custo total. Assim, o avanço físico da obra é a soma, para todos os serviços, do peso vezes a porcentagem executada daquele serviço."

> "Se a terraplenagem representa 30% do orçamento e está 65% executada, ela contribui com 0,30 vezes 0,65, ou seja, 19,5 pontos percentuais para o avanço da obra. Você faz essa conta para cada serviço e soma. É simples, mas o avanço físico passa a depender da qualidade da medição de cada serviço. Se o volume de terraplenagem está errado, o avanço da obra inteira sai errado junto."

**[TELA]** Slide 10 — curva S previsto × realizado (passe o mouse pelos meses).

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o botão "Física (%)" aceso e, sem o mouse em cima, o quadro do "Mês 5": "Previsto: 37,5%", "Realizado: 32,5%", "Diferença: −5,0 p.p.".
2. Na fala sobre o formato em S ("No começo, ela é suave"): passar o mouse da esquerda para a direita, do mês 0 ao mês 12. Do mês 6 em diante, o quadro mostra "Realizado: ainda não medido".
3. Na fala "A curva S pode ser física, em porcentagem, ou físico-financeira, em reais": clicar em "Físico-financeira (R$)". No mês 5: "Previsto: R$ 1,50 mi", "Realizado: R$ 1,30 mi", "Diferença: −R$ 200 mil".
4. Clicar em "Física (%)" e deixar o mouse parado no mês 5 para a fala "Aqui na tela, no mês 5".

> "Com o avanço físico na mão, dá para desenhar uma das ferramentas mais usadas do controle de obras, a curva S. Você pega o avanço previsto em cada período, acumula mês a mês e desenha. A curva sai com formato de S, e cada trecho corresponde a uma fase da obra. No começo, ela é suave, porque é a mobilização, com o canteiro sendo montado e pouca produção. No meio a curva fica íngreme, é a produção plena, com várias frentes trabalhando ao mesmo tempo. E no fim ela volta a se achatar, com acabamentos, testes e desmobilização."

> "A curva S pode ser física, em porcentagem, ou físico-financeira, em reais. Ela é a linha de base, o combinado, e a cada medição você desenha a curva do realizado por cima. Se o realizado está abaixo do previsto, a obra está atrasada, e se está acima, adiantada. Aqui na tela, no mês 5, a curva prevista está em 37 e meio por cento e a realizada em 32 e meio. A diferença aparece no desenho, e qualquer pessoa na reunião entende, mesmo sem ser engenheira."

### 6. Valor agregado: IDP e IDC (10:20 – 13:00)

**[TELA]** Slide 11 — as três grandezas: VP, VA e CR.

> "Só que a curva S física responde só metade da pergunta do cliente, porque diz se estamos atrasados, mas não se estamos gastando demais. Para colocar prazo e custo na mesma régua existe a análise de valor agregado, que usa três grandezas, todas em reais e acumuladas até a data de controle."

> "A primeira é o VP, valor planejado, quanto do orçamento deveria ter sido executado até hoje, segundo o cronograma. A segunda é o VA, valor agregado, quanto do orçamento corresponde ao que foi executado. A conta é o avanço físico vezes o orçamento total, que a gente chama de ONT, orçamento no término. E a terceira é o CR, custo real, quanto se gastou para executar o que foi executado. Ou seja, o que eu devia ter feito, o que eu fiz e o que eu paguei."

> "É no VA que muita gente escorrega. Ele não é o que eu gastei, é quanto vale, a preço de orçamento, aquilo que eu construí. Se eu executei 32 e meio por cento de uma obra de 4 milhões, eu agreguei 1 milhão e 300 mil reais de obra, não importa quanto eu tenha pago por isso."

**[TELA]** Slide 12 — os índices IDP e IDC e a estimativa no término.

> "Com as três grandezas, saem dois índices. O IDP, índice de desempenho de prazo, é VA dividido por VP, o que eu agreguei sobre o que eu deveria ter agregado. Com IDP menor que 1, a obra está atrasada. O IDC, índice de desempenho de custo, é VA dividido por CR, o que eu agreguei sobre o que eu gastei. Com IDC menor que 1, cada real gasto está comprando menos de um real de obra. E dá para olhar para a frente com a estimativa no término, a ENT, que é aproximadamente o orçamento dividido pelo IDC. Ela indica quanto a obra vai custar se o desempenho de custo continuar igual."

> "O VA liga essa análise à nossa disciplina, porque depende inteiramente da medição do executado. Se a medição é ruim, o IDP e o IDC saem ruins, e a decisão também. O drone entra aí, medindo volumes de terraplenagem, áreas de pavimentação, número de pavimentos e frentes de fachada de forma rápida, frequente e rastreável. Isso quer dizer que o drone resolve tudo?"

### 7. O que drones e sensores resolvem — e o que não resolvem (13:00 – 13:50)

**[TELA]** Slide 13 — o que resolve e o que não resolve, com a foto da estação total robótica e do prisma.

> "Drones e sensores resolvem quatro coisas. Dão cobertura, porque o canteiro inteiro sai num voo, e frequência, com medições semanais em vez de mensais. Dão acesso a fachadas e taludes sem expor ninguém. E dão rastreabilidade, já que o dado fica datado e georreferenciado e serve até como prova numa disputa contratual sobre medição."

> "Mas eles não resolvem cronograma mal feito, nem orçamento sem estrutura analítica, porque, se eu não sei quanto custa cada serviço, não tenho os pesos. Também não resolvem a falta de alguém com autoridade para decidir. E a topografia não desaparece. Na foto está uma estação total com prisma. É a topografia, com estação total e GNSS, o posicionamento por satélite, que fornece os pontos de controle e valida o levantamento com drone. Uma tecnologia complementa a outra."

### 8. Exemplo numérico: respondendo ao cliente (13:50 – 16:20)

**[TELA]** Slide 14 — calculadora do avanço ponderado e do valor agregado (valores iniciais do exemplo).

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: eles já abrem com os valores do exemplo, "Terraplenagem executada (peso 0,30)" em 65 %, "Contenção executada (peso 0,20)" em 40 %, "Fundações executadas (peso 0,25)" em 20 % e "Custo real CR" em 1.450 mil reais.
2. Na fala do avanço físico ("Dá 0,195 mais 0,08 mais 0,05"): apontar "Avanço físico %AF: 32,5 %" e "VA = %AF × ONT: R$ 1.300.000".
3. Na fala "O IDP é 1,3 dividido por 1,5": apontar "IDP = VA / VP: 0,87", "IDC = VA / CR: 0,90" e o número em destaque "ENT ≈ ONT / IDC: R$ 4.461.538"; apontar as barras "VP (planejado)", "VA (agregado)" e "CR (gasto)".
4. Na resposta ao cliente: apontar "Diagnóstico: atrasada e acima do custo".

> "Agora eu respondo ao cliente da abertura, com valores ilustrativos. É uma obra industrial com orçamento de 4 milhões de reais e quatro serviços. A terraplenagem custa 1 milhão e 200 mil, peso 0,30. A contenção, 800 mil, peso 0,20. As fundações, 1 milhão, peso 0,25, e a estrutura, 1 milhão, peso 0,25. Somando os pesos dá 1, como tem que dar."

> "Na medição do mês 5, o drone mediu 39 mil metros cúbicos escavados, de um total de 60 mil, 65% da terraplenagem. A medição de campo indicou 40% da contenção e 20% das fundações, e a estrutura ainda não começou. O avanço físico, passo a passo, é 0,30 vezes 0,65, mais 0,20 vezes 0,40, mais 0,25 vezes 0,20, mais zero. Dá 0,195 mais 0,08 mais 0,05, que somam 0,325, ou 32 e meio por cento. E o VA é 0,325 vezes 4 milhões, 1 milhão e 300 mil reais."

> "O cronograma previa 37 e meio por cento, um VP de 1 milhão e 500 mil, e o financeiro informou CR de 1 milhão e 450 mil. O IDP é 1,3 dividido por 1,5, aproximadamente 0,87. O IDC é 1,3 dividido por 1,45, aproximadamente 0,90. E a ENT é 4 milhões dividido pelo IDC, que sem arredondar é 0,897, e dá cerca de 4 milhões e 460 mil."

> "A resposta ao cliente cabe em duas frases. 'A obra está atrasada, porque agregamos 87% do valor que deveríamos ter agregado até hoje. E estamos acima do custo, já que cada real gasto agregou 90 centavos de obra. Mantido esse desempenho, o custo final ficaria cerca de 460 mil reais acima do orçamento.'"

**[TELA]** Slide 15 — sensibilidade: arraste o controle do volume medido de 39.000 para 36.000 m³.

Na tela (passo a passo do que clicar, na ordem):
1. O controle "Volume escavado medido (de 60.000 m³)" abre em 39.000 m³: "Terraplenagem executada: 65,0 %", "Avanço físico %AF: 32,5 %", "VA: R$ 1.300.000" e, em destaque, "Diferença de VA em relação a 39.000 m³: R$ 0".
2. Na fala "Vou arrastar o volume medido de 39 mil para 36 mil": arrastar o controle até 36.000 m³ (passo de 500). A terraplenagem cai para 60,0 %, o %AF para 31,0 %, o VA para R$ 1.240.000, a diferença em destaque vai a R$ -60.000 e o "IDP" cai de 0,87 para 0,83; a barra "VA com o volume medido" fica menor que "VA com 39.000 m³".

> "Para ver por que a exatidão importa, vou arrastar o volume medido de 39 mil para 36 mil metros cúbicos. É um erro de 3 mil, 5% do total. O avanço da terraplenagem cai 5 pontos, e o VA cai 60 mil reais. É uma diferença que pode virar pagamento a mais ou a menos para o empreiteiro. Por isso, na Unidade 2, a gente vai se preocupar tanto com pontos de controle e com a precisão do levantamento."

### 9. Laboratório: a Torre A no simulador da disciplina (16:20 – 18:00)

**[TELA]** Slide 16 — laboratório no simulador da obra Torre A, aberto na aba Canteiro (planta com os onze sensores, a grua com o gateway GW-01 e o prédio vizinho).

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Canteiro", com o relógio em "07:00" e a velocidade em "1 s = 5 min" (não mudar). Na fala "Clico em Iniciar": clicar em "Iniciar" (o botão passa a "Pausar"); os pontos azuis ("pacote no ar") saem dos sensores rumo ao GW-01, no topo da grua.
2. Na fala "Clico no I-2": clicar no ponto "I-2" da planta, na cortina, do lado do prédio vizinho. No painel "Sensor Inclinômetro I-2", esperar a "Última leitura" aparecer (cerca de 8,6 mm, nível "normal") e apontar a linha "Limites: 10,0 · 14,0 · 18,0 mm" e a linha "Ação (TARP)" (hoje, a rotina).
3. Na fala "Na aba Leituras": clicar na aba "Leituras"; no filtro "Sensor", escolher "I-2"; apontar as colunas "Medição (UTC)", "Bruto" e "Engenharia" da linha mais recente, no topo.
4. Na fala "E na aba Drone e BIM": clicar na aba "Drone e BIM"; apontar os indicadores "Avanço medido: 38,7%", "Previsto (curva S): 45,0%", "Dito na reunião: 62%" e "IDP = VA/VP: 0,86"; descer até "Avanço físico ponderado" e mostrar as barras de Fundações, Estrutura, Alvenaria e Instalações (executado / previsto).
5. Clicar em "Pausar" antes de passar para o slide 17.

Atenção: não clicar em "Voar e processar o voo desta semana": é o laboratório da Aula 8 e muda o avanço medido para 40,8%. Ao sair e voltar a este slide, o simulador reinicia sozinho (relógio de novo em 07:00).

> "Tudo isso aparece na Torre A, a obra fictícia que acompanha a disciplina inteira, com três subsolos escavados colados a um prédio antigo, de 1968, com fundação rasa. Dá para imaginar a preocupação do vizinho, né? Clico em Iniciar, e o relógio da obra começa a andar. Os pontinhos azuis saindo dos sensores são leituras viajando até o gateway, o aparelho que recebe os dados dos sensores e fica no topo da grua."

> "Clico no I-2, o inclinômetro da cortina junto ao prédio antigo. Ele mede quanto o topo da cortina se deslocou, uns 8,6 milímetros. Os limites são 10, 14 e 18 milímetros, para atenção, alerta e alarme, e cada nível tem uma ação combinada antes. Com 10, a obra avisa o projetista, com 14 inicia o reforço previsto e com 18 paralisa a escavação naquela frente. É a malha fechada, com a ação já escrita antes de o problema acontecer."

> "Na aba Leituras, cada linha é uma medição, com a hora, o valor bruto do sensor e o valor já convertido em milímetros. É o dado datado e rastreável."

> "E na aba Drone e BIM, o drone mediu 38,7% de avanço, e o cronograma previa 45%. O IDP fica em 0,86, obra atrasada, como na resposta ao cliente. Nos dois casos, a medida só teve valor porque foi comparada com um limite ou com um plano e virou decisão."

### 10. Atividade prática + encerramento (18:00 – 19:20)

**[TELA]** Slide 17 — Atividade prática.

> "Para a próxima aula, escolha uma obra que você conhece e liste quatro serviços principais, com um custo estimado e um avanço executado para cada um. Calcule o avanço físico ponderado e o VA, arbitre um VP e um CR plausíveis, calcule IDP e IDC e escreva o diagnóstico em duas frases, como a gente fez para o cliente. Depois indique quais avanços poderiam ser medidos por drone, quais por sensor e quais exigem medição convencional."

**[TELA]** Slide 18 — Pontos-chave; Slide 19 — encerramento e gancho para a Aula 2.

> "Para fechar. Monitorar é medir de forma sistemática se a obra se comporta como previsto. O valor está na malha fechada, que é medir, comparar, decidir, agir e medir de novo. O avanço físico pondera cada serviço pelo orçamento e forma a curva S. O IDP é VA sobre VP, e o IDC é VA sobre CR. E o drone torna a medição do executado frequente e rastreável."

> "Falta saber qual drone faz essa medição e com qual sensor, se é câmera comum, térmica, LiDAR ou multiespectral. É o assunto da próxima aula, os tipos de drone e os sensores embarcados. Espero você na Aula 2. Um abraço!"

---

## Roteiro da Videoaula 2 — "Um drone serve para tudo? O sensor certo para cada pergunta da obra"

**Duração-alvo:** cerca de 17:10 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:20)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Olá, seja bem-vinda, seja bem-vindo. A gente continua a disciplina com a aula de tipos de drones e sensores embarcados. Na aula passada, a gente viu que o drone entra no controle da obra medindo o executado. Hoje eu quero abrir o drone e olhar para o que ele carrega, porque nem todo drone serve para tudo. Pelo sumário, a gente sai de um problema, conhece as aeronaves e os sensores, faz duas contas e fecha com a atividade. O problema de hoje é este."

**[TELA]** Slide 3 — os dois pedidos: loteamento de 120 ha e fachada com placas descolando.

> "Dois pedidos chegam no mesmo dia. O primeiro vem da gerência, que quer o volume escavado de um loteamento de 120 hectares, mais de cem campos de futebol. O segundo vem do síndico de um condomínio de 15 anos, que quer saber onde as placas cerâmicas da fachada estão descolando, antes que uma caia na calçada. A construtora tem um único drone, pequeno, com câmera comum. Ele serve para os dois? A resposta é não. No fim desta aula, você vai saber explicar por quê, e o que comprar ou contratar para cada caso. Para chegar lá, a gente passa pelas famílias de drones, pelos componentes e pelos sensores embarcados."

### 2. Drone, UA, UAS e RPA: os termos (1:20 – 2:10)

**[TELA]** Slide 4 — os termos UA, UAS e RPA, com o esquema aeronave + estação + enlace.

Na tela (passo a passo do que clicar, na ordem):
1. O esquema abre com o botão "Enlace normal" aceso: dentro da moldura "UAS = sistema de aeronave não tripulada", a caixa "UA · aeronave" ("executa e transmite") e a "Estação de pilotagem remota" ("piloto + controle + tela"), ligadas pelo "enlace de comando (C2)", com pacotes amarelos subindo (comandos) e azuis descendo (telemetria e vídeo).
2. Na fala "Se o rádio falha, o sistema falha": clicar em "⚡ Falha no enlace". A linha fica vermelha e tracejada, com um ✕ e o aviso "enlace perdido: o sistema falhou"; a aeronave mostra "sem comando…" e, cerca de um segundo depois, "retorno automático (RTH)", voltando para o lado da estação.
3. Na fala "A literatura técnica também usa RPA": clicar em "Enlace normal" para religar o enlace.

> "Eu começo pelos nomes, para ninguém se perder. Drone é o nome popular, o que a gente fala no canteiro. A regulamentação fala em aeronave não tripulada, a UA, e em sistema de aeronave não tripulada, o UAS. É sistema porque o UAS é a aeronave mais a estação de pilotagem remota e o enlace de comando entre elas, que é a ligação por rádio. Se o rádio falha, o sistema falha, mesmo com a aeronave perfeita, e aqui na tela dá para ver o que acontece quando o enlace cai. A literatura técnica também usa RPA, a aeronave remotamente pilotada. Lembre também que drone sobre obra, para uma construtora, é uso profissional e segue as regras que você vai ver na Aula 3."

### 3. As três famílias: multirrotor, asa fixa e VTOL (2:10 – 4:00)

**[TELA]** Slide 5 — as três famílias lado a lado.

> "Existem três grandes famílias. A primeira é o multirrotor, que pode ser quadricóptero, hexacóptero ou octocóptero, conforme o número de hélices. Ele decola na vertical, paira parado no ar e manobra com precisão, quase como um beija-flor. Por isso é o mais indicado para inspeção de fachadas e estruturas e para áreas pequenas, como o canteiro urbano. A limitação é a autonomia, tipicamente de 20 a 45 minutos. A razão é que ficar parado no ar é caro, porque os rotores sustentam todo o peso o tempo todo."

> "A segunda é a asa fixa, que voa como um avião. A asa gera a sustentação, e o motor só empurra para a frente. Isso é muito mais eficiente, e ela cobre centenas de hectares por voo, então é a preferida em rodovias, ferrovias e grandes terraplenagens. Em compensação, ela precisa de área para pousar, às vezes de barriga, no capim, e não paira em frente a uma trinca."

**[TELA]** Slide 6 — foto do VTOL tail-sitter pousado na vertical.

> "E a terceira é o VTOL, da sigla em inglês para decolagem e pouso vertical. É um híbrido, que decola e pousa na vertical, como o multirrotor, e voa em cruzeiro como asa fixa. A foto na tela é um VTOL do tipo tail-sitter, que fica 'sentado' na cauda antes de decolar. Ele junta as vantagens dos dois para mapear grandes áreas sem pista. Já temos a primeira resposta à nossa cena. O loteamento de 120 hectares pede asa fixa ou VTOL, e a fachada pede multirrotor. O passo seguinte é ver o que tem dentro de um drone desses."

### 4. Componentes de um drone (4:00 – 6:20)

**[TELA]** Slide 7 — drone em 3D, montado, com as hélices girando. Clique em Vista explodida quando a fala pedir; as peças se separam em cerca de 1 segundo.

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com o drone montado, pairando, e a dica "Clique em Vista explodida para ver o nome de cada peça" (no rodapé, "Arraste para girar · role para aproximar"). Montado, nenhum rótulo aparece.
2. Na fala "Clico em vista explodida": clicar em "Vista explodida". As peças se separam e aparecem os rótulos "Estrutura (frame) + controladora de voo", "Bateria LiPo", "Antena GNSS / RTK", "IMU (acelerômetros + giroscópios)", "Rádio de telemetria / vídeo", "Motor sem escovas + ESC", "Hélices (pares em sentidos opostos)" e "Gimbal + câmera (carga útil)".
3. Ao longo das três falas seguintes, arrastar a cena devagar para pôr de frente a peça citada: primeiro "Estrutura (frame) + controladora de voo" e "Motor sem escovas + ESC"; depois "Antena GNSS / RTK"; por fim "IMU (acelerômetros + giroscópios)", "Bateria LiPo", "Gimbal + câmera (carga útil)" e "Rádio de telemetria / vídeo".
4. Ao terminar, clicar de novo em "Vista explodida" para remontar o drone antes de passar para o slide 8.

> "Clico em vista explodida, e as peças se separam. Começo pela estrutura, o frame, de fibra de carbono ou compósitos, leve e rígida. Depois vêm os motores e o ESC. Os motores são elétricos do tipo brushless, sem escovas, e cada um é acionado por um controlador eletrônico de velocidade, o ESC. É o ESC que varia a rotação de cada hélice centenas de vezes por segundo para manter o drone estável. É como um equilibrista que corrige o corpo o tempo todo, sem você perceber."

> "No centro fica a controladora de voo, que é o cérebro do drone. Ela estabiliza a aeronave e executa as missões automáticas, aquele voo em linhas paralelas que você vai planejar na Aula 4. Para saber onde está, a controladora usa o receptor GNSS, de navegação por satélite, e aqui tem um detalhe que pesa muito na engenharia. Com RTK, a correção cinemática em tempo real, a posição de cada foto chega ao nível de centímetros, o que reduz a necessidade de pontos de controle em campo. Reduz, mas não elimina, e na Unidade 2 você vai ver por quê."

> "Para saber como está inclinada e para onde aponta, a controladora usa a IMU, a unidade inercial, com acelerômetros e giroscópios, e a bússola. A energia vem da bateria LiPo, de polímero de lítio, que tem alta densidade de energia mas é sensível a frio, calor e armazenamento, tema da Aula 4. O gimbal é o suporte estabilizado que mantém o sensor firme mesmo com vento. E o rádio faz o enlace de comando e de vídeo com a estação de pilotagem. Esse rádio precisa de homologação da Anatel, como você vai ver na próxima aula."

**[TELA]** Slide 8 — os componentes de verdade: motor brushless, bateria e plataforma profissional com gimbal de câmeras de zoom e térmica.

> "Aqui estão esses componentes de verdade. São o motor sem escovas, a bateria e uma plataforma profissional, com braços de fibra de carbono e, embaixo, um gimbal com câmera de zoom e câmera térmica. O drone é uma plataforma, como um caminhão. O que define o trabalho que ele faz é a carga que ele leva, ou seja, o sensor."

### 5. Câmera RGB: a carga útil da fotogrametria (6:20 – 7:50)

**[TELA]** Slide 9 — a câmera RGB: tamanho do sensor, distância focal e obturador (alterne global × rolling shutter na simulação).

Na tela (passo a passo do que clicar, na ordem):
1. A simulação abre com o botão "Mecânico ou global" aceso: à esquerda, "Cena real (drone indo para a direita →)"; à direita, "Foto: quadro inteiro de uma vez", com os postes retos e a legenda "Global: todos os pixels expostos no mesmo instante. Postes retos, geometria fiel." Apontar essa foto na fala "Na simulação, com obturador mecânico".
2. Na fala "Agora eu troco para o rolling shutter": clicar em "Rolling shutter (eletrônico)". Uma linha vermelha desce pela foto ("Foto: linhas lidas em sequência") e os postes saem inclinados; a legenda passa a "Rolling shutter: enquanto as linhas são lidas, o drone anda. Postes saem inclinados." (embaixo, "Efeito exagerado para ficar visível.").
3. Na fala "o obturador mecânico é o preferido": clicar de novo em "Mecânico ou global".

> "A carga útil, o payload, é o que o drone leva para trabalhar. A mais usada, de longe, é a câmera RGB, de red, green e blue, a câmera comum. Com ela se faz a fotogrametria, a técnica de medir a partir de fotos, que gera o ortomosaico, o modelo 3D e o cálculo de volumes. Foi um volume de terraplenagem desses que alimentou o valor agregado da Aula 1."

> "Na hora de escolher a câmera, megapixel não é tudo, e eu já vi muita compra errada por causa disso. Três características pesam mais. A primeira é o tamanho do sensor, porque sensores maiores captam mais luz e têm pixels maiores, com menos ruído. A segunda é a distância focal, que, junto com a altura de voo, define o tamanho de cada pixel no terreno, o GSD, que a gente calcula na Aula 4. E a terceira é o obturador. Na simulação, com obturador mecânico, ou eletrônico global, o quadro inteiro é exposto ao mesmo tempo, e os postes saem retos. Agora eu troco para o rolling shutter, que também é eletrônico. As linhas são lidas em sequência e, com o drone em movimento, a imagem sai levemente torta. Para fotogrametria de precisão, o obturador mecânico é o preferido, e com rolling shutter voa-se mais devagar ou o software corrige."

### 6. Multiespectral e térmica (7:50 – 10:30)

**[TELA]** Slide 10 — mapa NDVI de imagens multiespectrais.

> "A segunda carga útil é a câmera multiespectral. Ela registra bandas estreitas da luz, inclusive o infravermelho próximo, que o nosso olho não vê. Isso interessa porque a vegetação saudável reflete muito infravermelho próximo e absorve o vermelho. Combinando as duas bandas, calcula-se um índice como o NDVI, o índice de vegetação por diferença normalizada. O mapa na tela vai do roxo, vegetação fraca, ao verde, vegetação vigorosa. Na obra, o NDVI serve para verificar se a hidrossemeadura de um talude pegou, ou para acompanhar a recuperação de uma área degradada exigida no licenciamento ambiental."

**[TELA]** Slide 11 — termograma da torre com as varandas: pontes térmicas em amarelo e laranja.

> "A terceira é a câmera térmica. Todo corpo acima do zero absoluto emite radiação infravermelha, no infravermelho térmico, bem diferente do próximo. A câmera térmica, em geral com um sensor chamado microbolômetro, na faixa de 8 a 14 micrômetros, mede essa radiação e a converte em temperatura aparente. O resultado aparece em cores falsas, numa imagem chamada termograma. Esta torre foi fotografada num dia frio, e as bordas das lajes das varandas aparecem em amarelo e laranja. É calor escapando pelas pontes térmicas, os pontos por onde o calor atravessa a construção com mais facilidade."

> "A palavra que pede cuidado aí é aparente. A conversão depende da emissividade do material, que é quanto ele emite em relação a um emissor ideal, e da temperatura refletida do entorno. Concreto, reboco e cerâmica fosca têm emissividade alta e se comportam bem. Já vidro e metal polido têm emissividade baixa e funcionam como espelho, refletindo o calor de outras coisas, do céu, do prédio da frente, do próprio piloto. Ou seja, o termograma pode 'mentir'."

**[TELA]** Slide 12 — as três aplicações em fachada: descolamento, umidade e pontes térmicas.

> "Por isso, em obra, o que interessa é a diferença de temperatura entre regiões, e não o valor absoluto. São três aplicações clássicas. A primeira é o descolamento de revestimento. A placa solta tem uma camada de ar atrás, que isola, então sob sol ela aquece mais rápido que a placa aderida e aparece mais quente. A segunda é umidade e infiltração, em que a água evaporando resfria a superfície e aparecem manchas frias. A terceira são as pontes térmicas e as instalações, ou seja, perdas de calor em vigas e lajes, painéis elétricos e conexões aquecidos. Essa é a segunda resposta à nossa cena. A fachada do condomínio pede um multirrotor com câmera térmica. Só que o termograma diz onde olhar, e a confirmação vem do ensaio de percussão no local, batendo na placa e ouvindo o som."

### 7. LiDAR embarcado (10:30 – 12:20)

**[TELA]** Slide 13 — drone com LiDAR e a animação dos múltiplos retornos (clique em Disparar pulso).

Na tela (passo a passo do que clicar, na ordem):
1. A animação abre com o botão "Sobre uma árvore" aceso e o "drone a 80 m"; um primeiro pulso sai sozinho ao entrar no slide.
2. Na fala "A distância é a velocidade da luz vezes esse tempo, dividido por 2": clicar em "Sobre solo exposto". O pulso vermelho desce em câmera lenta e volta um único eco: no gráfico "Intensidade do eco × tempo de ida e volta", o pico "chão" com "533 ns → 80 m" e, embaixo, "1 retorno: R = c·Δt/2 = 3×10⁸ × 533 ns / 2 ≈ 80 m".
3. Na fala "Sobre uma árvore, o pulso se comporta": clicar em "Sobre uma árvore" (a árvore aparece sob o drone).
4. Na fala "Clico em disparar pulso": clicar em "▶ Disparar pulso". Em cerca de 2,4 s o gráfico mostra três picos: "1º retorno: copa" ("413 ns → 62 m"), "galho" ("467 ns → 70 m") e "último: chão" ("533 ns → 80 m"); embaixo, "3 retornos: o 1º descreve a copa; o último, o chão".
5. Na fala "Classificando o último retorno": apontar o pico "último: chão". Se precisar repetir, clicar de novo em "▶ Disparar pulso".

> "A quarta carga útil é o LiDAR, de light detection and ranging, detecção e medição de distância por luz. Ele emite pulsos de laser, centenas de milhares por segundo, e mede o tempo de ida e volta de cada um. É como gritar num vale e contar o tempo do eco, só que com luz. A distância é a velocidade da luz vezes esse tempo, dividido por 2, porque o pulso vai e volta. Combinando a distância com a posição do drone, dada pelo GNSS, e com a atitude, dada pela IMU, cada pulso vira um ponto 3D."

> "Sobre uma árvore, o pulso se comporta de outro jeito. Clico em disparar pulso. O feixe tem alguns centímetros de diâmetro quando chega à árvore. Parte da energia volta da copa, parte de um galho e parte do chão, passando pelas frestas. São os múltiplos retornos. Classificando o último retorno, eu obtenho o terreno mesmo sob a vegetação, onde a fotogrametria só vê as copas. Só tome cuidado com a frase popular de que 'o laser atravessa as folhas'. O laser não atravessa, ele passa pelos vãos, e mata muito fechada ainda deixa poucos pontos no solo."

> "O LiDAR também mede superfícies sem textura, como uma laje lisa, onde a fotogrametria falha, e funciona sem luz. Em compensação, o preço é alto, e o sistema exige GNSS e IMU de excelente qualidade, porque um pequeno erro de atitude desloca o ponto lá embaixo. Os produtos do LiDAR, como as nuvens de pontos e os modelos do terreno, você vai aprofundar na Aula 7. Com tanta opção, como escolher?"

### 8. Como escolher + exemplo numérico (12:20 – 15:40)

**[TELA]** Slide 14 — tabela: pergunta da obra × aeronave × sensor.

> "A tabela na tela organiza a escolha, e eu destaco a lógica. Volume e avanço de um canteiro urbano pedem multirrotor com RGB e RTK ou pontos de controle. Terraplenagem ou rodovia de centenas de hectares pede asa fixa ou VTOL com RGB. Para terreno natural sob mata, o sensor é o LiDAR. Descolamento e infiltração em fachada se resolvem com multirrotor com térmica e, de preferência, uma câmera de zoom junto. E a recuperação vegetal de taludes é caso de multiespectral. A regra é que a pergunta define o sensor e a geometria da obra define a aeronave."

> "Do lado da gestão, nem sempre vale a pena comprar. Uma construtora que mede volume toda semana em vários canteiros urbanos justifica ter o seu multirrotor com RGB. Já o LiDAR, a térmica de alta resolução ou o VTOL para uma rodovia costumam ser contratados de empresas especializadas, por campanha. É como a betoneira e o guindaste, uma você compra e o outro você aluga. A decisão de comprar ou contratar segue a frequência de uso e, como você vai ver na próxima aula, a capacidade de cumprir as exigências regulatórias."

**[TELA]** Slide 15 — calculadora do tempo de voo do pulso LiDAR (alvo inicial em 80 m).

Na tela (passo a passo do que clicar, na ordem):
1. Os controles abrem em "Distância ao alvo R": 80 m e "Erro na medição do tempo δt": 1,0 ns. Na fala "533 nanossegundos": apontar o número em destaque "Δt = 2R / c: 533 ns", a linha "Em microssegundos: 0,53 µs" e as barras "Δt do alvo" (533 ns) e "Δt a 120 m (teto)" (800 ns).
2. Na fala "dividido por 2, o que dá 15 centímetros": apontar "Erro de distância c · δt / 2: 15,0 cm".
3. Na fala "Se forem 2 nanossegundos": arrastar "Erro na medição do tempo δt" até 2,0 ns (passo de 0,1): o erro vai a "30,0 cm". Voltar a 1,0 ns.

> "Duas contas mostram que esses sensores são instrumentos de medição, com limites. A primeira é a do LiDAR, com um alvo no solo a 80 metros. O tempo de ida e volta é 2 vezes 80, dividido por 3 vezes 10 elevado a 8 metros por segundo. Dá cerca de 5,3 vezes 10 elevado a menos 7 segundos, ou seja, 533 nanossegundos, meio microssegundo. E se a eletrônica errar 1 nanossegundo na medição do tempo? A distância erra a velocidade da luz vezes 1 nanossegundo, dividido por 2, o que dá 15 centímetros. Se forem 2 nanossegundos, a calculadora mostra 30 centímetros de erro. Por isso o LiDAR exige eletrônica de altíssima precisão, e isso aparece no preço."

**[TELA]** Slide 16 — calculadora do pixel térmico na fachada (distância inicial de 10 m; leve a 30 m quando a fala pedir).

Na tela (passo a passo do que clicar, na ordem):
1. Os controles abrem em "Distância à fachada": 10 m, "Pixel do sensor térmico": 12 µm e "Distância focal": 13 mm (não mexer nos dois últimos). Na fala do IFOV e dos 10 metros: apontar "IFOV = p / f: 0,92 mrad", "Cada pixel cobre D · IFOV: 9,2 mm", o número em destaque "Menor defeito confiável (3 × 3 pixels): 2,8 cm" e "Largura do quadro (640 px): 5,9 m".
2. Na fala "Agora eu levo o drone a 30 metros da fachada": arrastar "Distância à fachada" até 30 m (passo de 1 m). "Cada pixel cobre D · IFOV" vai a 27,7 mm, o destaque vai a 8,3 cm e a "Largura do quadro (640 px)" a 17,7 m; as barras "Pixel na fachada" e "Menor defeito" crescem para 27,7 mm e 83 mm.

> "A segunda conta é a da térmica. É uma câmera de 640 por 512 pixels, com pixel de 12 micrômetros e focal de 13 milímetros. O campo de visão instantâneo de um pixel, o IFOV, é o pixel dividido pela focal, 12 micrômetros sobre 13 milímetros, cerca de 0,92 miliradiano. A 10 metros da fachada, cada pixel cobre 10 vezes 0,92, uns 9,2 milímetros. Para medir um defeito com confiança, a regra prática é que ele ocupe pelo menos 3 por 3 pixels. Então o menor defeito confiável a 10 metros tem cerca de 2,8 centímetros."

> "Agora eu levo o drone a 30 metros da fachada. Cada pixel passa a cobrir 2,8 centímetros, e o menor defeito confiável passa a uns 8,3 centímetros. Quanto mais longe, mais grosso o olhar. E por que eu voaria a 30 metros? Porque, como você vai descobrir na próxima aula, 30 metros é a distância mínima de pessoas não envolvidas na categoria aberta. Ou seja, a distância de voo é ao mesmo tempo uma decisão de resolução e de segurança."

### 9. Atividade prática + encerramento (15:40 – 17:10)

**[TELA]** Slide 17 — Atividade prática.

> "A atividade desta aula é escolher duas obras bem diferentes, por exemplo a reforma de fachada de um prédio e a duplicação de uma rodovia. Para cada uma, escreva a pergunta que o levantamento deve responder, escolha a aeronave e o sensor e justifique pela geometria e pelo objetivo. Depois, pegue a ficha técnica de um drone comercial e identifique a autonomia, o tipo de obturador, o tamanho do sensor, se tem RTK e qual o grau de proteção contra água e poeira."

**[TELA]** Slide 18 — Pontos-chave; Slide 19 — encerramento e gancho para a Aula 3.

> "Para fechar, os pontos da aula. O multirrotor paira e inspeciona, a asa fixa cobre grandes áreas e o VTOL junta os dois. Por dentro, o drone tem frame, motores e ESC, controladora, GNSS e RTK, IMU, bateria LiPo, gimbal e rádio. Nos sensores, a RGB serve para fotogrametria, a multiespectral para vegetação, a térmica para diferenças de temperatura e o LiDAR para o terreno sob a mata. A pergunta define o sensor, e a geometria define a aeronave."

> "Você já sabe escolher o drone e o sensor. Falta saber se pode voar, e essa pergunta pode custar caro. É preciso ver se a aeronave está cadastrada, se o piloto está habilitado e quem autoriza o uso do espaço aéreo sobre a obra, além daqueles 30 metros. Na próxima aula eu mostro as regras do jogo no Brasil, com ANAC, DECEA e Anatel. Espero você na Aula 3. Um abraço!"

---

## Roteiro da Videoaula 3 — "Pode voar aqui? O que ANAC, DECEA e Anatel exigem antes da decolagem"

**Duração-alvo:** cerca de 17:10 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:20)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Olá, seja bem-vinda, seja bem-vindo. A gente continua a disciplina com a aula de regulamentação brasileira de aeronaves não tripuladas. Pelo sumário, a gente sai de um problema, conhece os órgãos e as regras, faz uma conta no canteiro e termina com um checklist e a atividade. O problema é uma cena muito comum. A construtora comprou um drone, a caixa chegou no escritório da obra, e o gerente fala: 'Amanhã cedo, quero o canteiro voado'. É só tirar da caixa, carregar a bateria e decolar, certo?"

**[TELA]** Slide 3 — foto do piloto remoto com o controle na mão: "Antes de tudo: pode voar?"

> "Errado. Antes de decolar, tem uma lista de perguntas. É preciso saber se a aeronave está cadastrada, se o piloto está habilitado e se tem seguro. Também se o voo foi solicitado ao controle do espaço aéreo e se o rádio do equipamento é homologado. E, se o voo for para gerar ortomosaico, precisa de autorização do Ministério da Defesa? A gente responde uma por uma, com calma. Nesta aula, você vai conhecer quem regula o quê no Brasil, num arcabouço que acabou de mudar, e vai sair com um checklist regulatório na mão."

### 2. Três órgãos, três perguntas (1:20 – 2:20)

**[TELA]** Slide 4 — os três órgãos: ANAC, DECEA e Anatel, cada um com a sua pergunta.

> "A operação de um drone no Brasil responde a três perguntas, e cada uma tem um 'dono'. A primeira é se a aeronave, o operador e o piloto podem voar. Quem responde é a ANAC, a Agência Nacional de Aviação Civil, que cuida de cadastro, categorias de operação, habilitação e seguro. A segunda é se o espaço aéreo pode ser usado ali, naquela hora, e quem responde é o DECEA, o Departamento de Controle do Espaço Aéreo, do Comando da Aeronáutica. A terceira é se o rádio do equipamento pode transmitir, e isso é com a Anatel, a agência de telecomunicações. Somam-se a elas o Ministério da Defesa, quando o voo é aerolevantamento, e a LGPD, porque imagem de pessoa é dado pessoal. Uma confusão comum é achar que 'tirar a autorização da ANAC' resolve tudo. Não resolve, porque são portas diferentes, e todas precisam estar abertas. Eu passo por elas uma de cada vez."

### 3. ANAC: do RBAC-E nº 94 ao RBAC nº 100 (2:20 – 7:20)

**[TELA]** Slide 5 — do RBAC-E nº 94 (classes por peso) ao RBAC nº 100 (categorias por risco).

> "A primeira porta é a ANAC. Por quase uma década, a referência foi o RBAC-E número 94, de 2017, que, aliás, está na bibliografia da nossa disciplina. RBAC é a sigla de Regulamento Brasileiro da Aviação Civil. Esse regulamento classificava as aeronaves pelo peso máximo de decolagem, em três classes. A Classe 1 ficava acima de 150 quilos, a Classe 2 ia de 25 a 150 e a Classe 3 ia até 25 quilos. Essas classes ainda aparecem em contratos e editais, então você vai encontrá-las por aí."

> "Em junho de 2026, a ANAC aprovou o RBAC número 100, pela Resolução número 805, de 15 de junho de 2026, e ele substituiu o RBAC-E 94. A mudança de filosofia é grande, porque, em vez de classificar a aeronave pelo peso, o regulamento passa a classificar a operação pelo risco. Faz sentido, já que um drone de 5 quilos sobre uma multidão é mais perigoso que um de 20 quilos sobre um descampado. Para quem já operava, os atos emitidos sob o RBAC-E 94 continuam válidos até serem revistos, e quem já tinha autorização que não cabe na categoria aberta tem 2 anos para obter uma nova."

**[TELA]** Slide 6 — as três categorias de operação: aberta, específica e certificada.

> "São três categorias. A categoria aberta vale para peso em voo até 25 quilos, em linha de visada visual, o VLOS, com o piloto vendo o drone, ou estendida, o EVLOS, com a ajuda de um observador. Vale até 120 metros, ou 400 pés, acima do solo, em áreas distantes de terceiros. E tem um número que você precisa decorar. Em nenhuma hipótese o voo fica a menos de 30 metros horizontais de pessoas não envolvidas e não anuentes, a não ser que exista uma barreira mecânica capaz de protegê-las. Além disso, a categoria aberta exige uma avaliação de risco operacional atualizada, que só fica facultativa se a operação estiver a mais de 150 metros dessas pessoas ou protegida por barreira."

> "A categoria específica entra quando algum critério da aberta não é atendido, como voo além da linha de visada, o BVLOS, voo acima de 120 metros ou aeronave acima de 25 quilos. Aí o operador precisa demonstrar a segurança por uma avaliação de risco, num método aceito pela ANAC, como o SORA, criado pelo grupo internacional de autoridades JARUS, ou por um cenário padrão. Conforme a complexidade, ele ainda obtém o COE, o Cadastro de Operador na categoria específica. E a categoria certificada é para operações de alto risco, como transporte de artigos perigosos, com certificação da aeronave, do operador e do piloto. Em obra, você vai trabalhar entre a aberta e a específica. Na próxima tela esses números aparecem em tamanho real."

**[TELA]** Slide 7 — escala real em 3D: o prédio de 40 pavimentos (120 m), o círculo de 30 m e o de 150 m.

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre parada (não gira sozinha), com "Altura do drone acima do solo" em 100 m e "Distância horizontal às pessoas" em 45 m; o quadro mostra "Altura 100 m · pessoas a 45 m" e "Dentro da categoria aberta (altura e distância)", e o halo do drone está verde. Na fala "A cena está em escala real": apontar os rótulos "Prédio de 40 pavimentos ≈ 120 m" e "Teto da categoria aberta: 120 m (400 pés)".
2. Na fala "Eu levo o drone até o limite": arrastar a altura até 120 m (passo de 5 m); continua "Dentro da categoria aberta". Na fala "um passo acima": levar a 125 m; o quadro passa a "Acima de 120 m → categoria específica" e o halo fica vermelho. Voltar a 120 m.
3. Na fala "Agora aproximo das pessoas": arrastar a distância de 45 m até 30 m (ainda dentro, na borda do "raio de 30 m") e, na fala "e passo para dentro", até 25 m: "A menos de 30 m, sem barreira → categoria específica".
4. Na fala "Com a barreira ligada, a regra muda": clicar em "Barreira de proteção". Aparece o muro azul entre o drone e as "Pessoas não envolvidas e não anuentes", o quadro ganha "· barreira" e volta a "Dentro da categoria aberta (altura e distância)". Clicar de novo para desligar.
5. Se o prédio sair de quadro, arrastar a cena para girar ("Arraste para girar · role para aproximar").

> "A cena está em escala real, e um prédio de 40 pavimentos de 3 metros é o teto da categoria aberta. Eu levo o drone até o limite, 120 metros, e com um passo acima a operação já é de categoria específica. Agora aproximo das pessoas até o círculo vermelho de 30 metros e passo para dentro, o que dá categoria específica de novo. Com a barreira ligada, a regra muda. No canteiro urbano, pessoas não envolvidas e não anuentes são o pedestre, o vizinho, o motorista, e os seus operários, informados e de acordo, são outra situação. Os 30 metros da câmera térmica da aula passada, que a essa distância enxergava defeitos de 8 centímetros, vêm dessa regra."

**[TELA]** Slide 8 — os números do RBAC nº 100 e os cartões SISANT, Piloto e Seguro.

> "Além das categorias, o RBAC 100 traz outros requisitos. As aeronaves das categorias aberta e específica são cadastradas no SISANT, o sistema de aeronaves não tripuladas da ANAC, com cadastro válido por 24 meses e identificação na própria aeronave. É como a placa do carro, só que do drone. O piloto remoto precisa ser aprovado em exame de conhecimento teórico da ANAC, e aqui existe uma transição, porque o exame passa a ser exigível a partir de 1º de janeiro de 2027. E as operações devem ter seguro com cobertura de danos a terceiros, o seguro que o setor chama de RETA, com poucas exceções."

> "Os drones bem pequenos, de até 250 gramas, ficam fora do RBAC 100, com regras simplificadas da Resolução 806, desde que voem até 120 metros e em linha de visada. Dois detalhes pedem atenção. O limite é 250 gramas, não 25 quilos, e esses drones continuam sujeitos às regras do DECEA."

### 4. DECEA: o espaço aéreo tem dono (7:20 – 9:50)

**[TELA]** Slide 9 — foto da placa de zona proibida para drones: "O espaço aéreo tem dono".

> "Isso leva à segunda porta. A ANAC cuida da aeronave e do operador, mas o espaço aéreo, inclusive o que está sobre o seu canteiro, é do DECEA. A ICA 100-40, a instrução do Comando da Aeronáutica para aeronaves não tripuladas, na edição de 2026, determina que o acesso ao espaço aéreo seja solicitado pelo SARPAS, o sistema de solicitação de acesso. Mesmo que o drone seja pequeno e o voo seja baixo, o pedido passa pelo SARPAS, inclusive para o drone de 250 gramas. O terreno é seu, mas o ar em cima dele não é."

> "A antecedência do pedido cresce com o risco. Um voo além da linha de visada, por exemplo, pede a solicitação com 8 dias de antecedência. A localização também pesa muito, porque muitas obras urbanas ficam perto de aeroportos, de helipontos de hospitais e de prédios, ou de áreas restritas. Nesses casos, a análise é específica, e o pedido pode ser negado ou exigir condições. Então, antes de prometer um voo ao cliente, abra o mapa e veja o que existe em volta."

**[TELA]** Slide 10 — calendário do SARPAS: a sexta-feira do voo e a segunda-feira do pedido.

Na tela (passo a passo do que clicar, na ordem):
1. O calendário "Novembro de 2026" abre com o botão "Aerolevantamento: 4 dias" aceso: "VOO" no dia 20, "PEDIDO" no dia 16 e a seta entre os dois; embaixo, "Voo: sexta-feira, dia 20 → pedido no SARPAS até segunda-feira, dia 16" e "4 dias corridos de antecedência (aerolevantamento) · fim de semana conta".
2. Na fala "Para voar na sexta-feira, dia 20": apontar a seta e a legenda.
3. Na fala "E se fosse um voo além da linha de visada": clicar em "BVLOS: 8 dias". O "PEDIDO" recua para o dia 12: "pedido no SARPAS até quinta-feira, dia 12" e "8 dias corridos de antecedência (voo além da linha de visada)". Clicar em "Aerolevantamento: 4 dias" para voltar.

> "O aerolevantamento é um ponto que pega muita obra de surpresa. Se você voa em faixas sobrepostas para gerar ortomosaico, modelo do terreno ou planta planialtimétrica, isso é aerolevantamento, pelo artigo 8º da Portaria 3.703 do Ministério da Defesa. É o caso do levantamento que mediu os 39 mil metros cúbicos da Aula 1. O aerolevantamento só pode ser executado por entidade inscrita no ministério. Pelo artigo 38, áreas pequenas ficam pré-autorizadas, ou seja, as que ficam dentro de um círculo de até 2,2 quilômetros de raio ou têm menos de 15 quilômetros quadrados. Essa pré-autorização depende de condições cumulativas, como não tocar áreas sujeitas a restrição. E ela não dispensa a inscrição, nem o pedido no SARPAS, que sai com 4 dias corridos de antecedência. No calendário, para voar na sexta-feira, dia 20, o pedido sai até a segunda-feira, dia 16. E se fosse um voo além da linha de visada, com 8 dias? Clico em BVLOS, e o pedido recua para a quinta-feira, dia 12. Já a foto de inspeção ou o vídeo de avanço, sem faixas sobrepostas, não é aerolevantamento."

### 5. Anatel e LGPD (9:50 – 11:20)

**[TELA]** Slide 11 — o selo de homologação Anatel e as faixas de 2,4 GHz e 5,8 GHz.

Na tela (passo a passo do que clicar, na ordem):
1. A animação abre com o botão "Rádios do drone" aceso: ondas indo do "controle" ao "drone" e, no "Espectro de rádio (frequência)", acesas as faixas "2,4 GHz: comando, telemetria, Wi-Fi", "5,8 GHz: vídeo, Wi-Fi" e "celular 4G/5G (várias faixas)". Na fala "as faixas de 2,4 e de 5,8 gigahertz": apontar as duas barras.
2. Na fala "confira o selo e o código de homologação": apontar a "ETIQUETA DO PRODUTO", com "Homologação Anatel" e o número "01234-26-05678" ("exemplo: número fictício").
3. Na fala "Isso volta na Unidade 3": clicar em "Sensores IoT (Unidade 3)". Acende também a faixa "LoRaWAN 915 MHz", e a nota embaixo passa a "Unidade 3: os rádios dos sensores IoT também precisam de homologação.".

> "A terceira porta é a Anatel. O drone transmite o tempo todo, pelo enlace de comando, pelo vídeo e, às vezes, pelas correções RTK na rede celular. Todo transmissor comercializado e usado no Brasil precisa ser homologado pela Anatel, que verifica se o equipamento opera nas faixas e potências permitidas. Os drones costumam usar as faixas de 2,4 e de 5,8 gigahertz. Então confira o selo e o código de homologação no equipamento ou na embalagem, e desconfie do importado 'sem selo', comprado barato no exterior. Isso volta na Unidade 3, porque a mesma exigência vale para os rádios dos sensores IoT, sejam LoRaWAN, Wi-Fi ou celular."

**[TELA]** Slide 12 — LGPD: imagem de pessoa é dado pessoal.

> "Existe ainda uma porta que não é aeronáutica, mas é lei. É a LGPD, a Lei Geral de Proteção de Dados, a Lei 13.709 de 2018. Imagens que identificam trabalhadores, vizinhos e placas de veículos são dados pessoais. Então defina a finalidade do voo, capture só o necessário e controle quem acessa as imagens e por quanto tempo elas ficam guardadas. A gente aprofunda isso na Aula 16, que fecha a disciplina. Por fim, a responsabilidade pelo cumprimento das regras é do operador e do piloto remoto. Voo irregular gera sanções e pode invalidar a cobertura do seguro, justamente quando você mais precisaria dele."

### 6. Exemplo numérico: quanto do canteiro dá para voar? (11:20 – 13:00)

**[TELA]** Slide 13 — planta do canteiro de 80 × 50 m com a calçada e a faixa de 30 m (arraste a linha de pedestres).

Na tela (passo a passo do que clicar, na ordem):
1. A planta abre com o controle "Pedestres afastados da divisa" em 0 m ("pedestres (arraste) · na calçada"), a faixa vermelha "não sobrevoar: 30 m", "área voável: 80 × 20 = 1.600 m²" e, embaixo, "40% do canteiro pode ser sobrevoado" e "1.600 ÷ 4.000 m²". Na fala do cálculo ("A largura dessa faixa é 50 menos 30"): apontar esses números, sem mexer.
2. Na fala "A primeira é interditar a calçada": arrastar a linha amarela dos pedestres (ou o controle, passo de 1 m) até 10 m: "não sobrevoar: 20 m", "área voável: 80 × 30 = 2.400 m²" e "60% do canteiro pode ser sobrevoado". Voltar a 0 m.
3. Na fala "A segunda é uma barreira capaz de proteger as pessoas": clicar em "Barreira de proteção". A faixa vermelha some, aparece "barreira capaz de proteger os pedestres", "área voável: 80 × 50 = 4.000 m²" e "100% do canteiro pode ser sobrevoado". Clicar de novo para desligar na fala "um tapume comum não foi pensado".

> "Agora eu aplico tudo isso num canteiro, com valores ilustrativos. É um terreno urbano retangular de 80 por 50 metros, 4 mil metros quadrados. Ao longo do lado de 80 metros passa uma calçada movimentada, e nos outros lados há muros de lotes vazios. A construtora quer voar em categoria aberta, sem barreira mecânica, a 60 metros de altura. Quanto desse canteiro dá para sobrevoar?"

> "Para manter 30 metros horizontais dos pedestres, eu só posso sobrevoar a faixa do terreno que está a mais de 30 metros da calçada. A largura dessa faixa é 50 menos 30, 20 metros. A área voável é 80 vezes 20, 1.600 metros quadrados, e dividindo por 4 mil dá 40%. Só 40% do canteiro pode ser sobrevoado diretamente, menos da metade."

> "Isso não é motivo para desistir do voo, porque a conta abre alternativas de engenharia. A primeira é interditar a calçada durante o voo, com autorização da prefeitura, num horário de pouco movimento. Aqui na planta, com os pedestres a 10 metros da divisa, a área voável já sobe para 60%. A segunda é uma barreira capaz de proteger as pessoas, e é preciso cuidado, porque um tapume comum não foi pensado para segurar um drone caindo. A terceira é enquadrar a operação na categoria específica, com avaliação de risco. E, como é um mapeamento em faixas sobrepostas, entra o aerolevantamento, com empresa inscrita e pedido no SARPAS com 4 dias corridos. Ou seja, o planejamento regulatório faz parte do cronograma do levantamento."

### 7. Pausa para reflexão: o voo que 'ninguém vai notar' (13:00 – 14:40)

**[TELA]** Slide 14 — Pausa para reflexão: "Quinta-feira, 17h".

> "Agora, a pausa para reflexão. É quinta-feira, cinco da tarde, e o gerente do contrato liga: 'Preciso do ortomosaico do canteiro amanhã às nove para a reunião com o cliente. É um voo de 15 minutos, ninguém vai notar'. Você sabe que o pedido no SARPAS para aerolevantamento exige 4 dias, que às oito da manhã a calçada estará cheia de pedestres e que o piloto ainda não fez o exame teórico. O que você faz?"

> "Pause o vídeo e pense um pouco antes de continuar, pesando os dois lados. O custo de chegar à reunião sem o produto é real, e o cliente vai cobrar. No outro prato da balança estão o custo de um drone caindo sobre um pedestre, de um seguro que não cobre um voo irregular e de uma autuação para a empresa, e para você."

> "Resta saber se existe uma alternativa legal que atenda parcialmente ao cliente. Talvez fotos de inspeção, sem faixas sobrepostas, voadas dentro da área voável, mostrando o avanço visual. Talvez o último ortomosaico regular, combinado com a medição de campo da semana. E falta decidir como comunicar isso ao gerente. A resposta é comunicar com a mesma clareza com que você respondeu ao cliente na Aula 1, com números e alternativas. Segurança em primeiro lugar é uma decisão que o engenheiro toma e assina."

### 8. O checklist regulatório (14:40 – 15:40)

**[TELA]** Slide 15 — checklist interativo com nove itens; marque-os enquanto fala, sem ler cada um.

Na tela (passo a passo do que clicar, na ordem):
1. O checklist abre com os nove itens desmarcados, a barra vazia e o status "0 de 9 itens conferidos · ainda não decole"; três itens têm a borda magenta (SARPAS, aerolevantamento e LGPD).
2. Na fala "Eu vou marcando": clicar em cada item quando ele for dito, na ordem da tela: "Categoria no RBAC nº 100, com a verificação dos 30 m (ou barreira)", "Aeronave cadastrada no SISANT (24 meses) e identificada", "Piloto remoto aprovado no exame teórico da ANAC (a partir de 1º/01/2027)", "Seguro com cobertura de danos a terceiros", "Avaliação de risco operacional atualizada", "Pedido no SARPAS (DECEA, ICA 100-40), com a antecedência certa", "Aerolevantamento: sim ou não, e por quê (Portaria 3.703)", "Rádios com homologação da Anatel" e "LGPD: finalidade, necessidade, acesso e retenção das imagens". A cada clique aparece o ✓, o status conta ("1 de 9 itens conferidos…", "2 de 9…") e a barra enche.
3. No nono clique ("E LGPD"): o status muda para "Pronto para voar: todos os itens conferidos.".
4. Na fala "Três deles pegam mais gente": apontar os três itens com a borda magenta.

> "Tudo isso cabe num checklist de nove itens, que está na tela. Eu vou marcando enquanto falo. Categoria no RBAC 100, com a verificação dos 30 metros. Cadastro no SISANT. Piloto habilitado. Seguro contra terceiros. Avaliação de risco. Pedido no SARPAS, com a antecedência certa. Aerolevantamento, sim ou não, e por quê. Homologação Anatel. E LGPD. Com os nove marcados, a tela mostra pronto para voar. Três deles pegam mais gente, que são o SARPAS, o aerolevantamento quando é mapeamento e a LGPD. Minha sugestão é imprimir a lista e colar na tampa da maleta do drone."

> "Um último caso, para treinar. É um multirrotor de 9 quilos, em linha de visada, a 80 metros, sobre um canteiro urbano, com a área sob o voo isolada e os 30 metros respeitados, fazendo mapeamento. Cabe na categoria aberta? Cabe. Só que categoria aberta não quer dizer liberado, e continuam valendo SISANT, piloto, seguro, SARPAS e Anatel. E, por ser mapeamento, também o aerolevantamento."

### 9. Atividade prática + encerramento (15:40 – 17:10)

**[TELA]** Slide 16 — Atividade prática.

> "A atividade desta aula é escolher uma obra da sua cidade e montar o checklist regulatório para voar sobre ela. Comece pelo enquadramento no RBAC 100, verificando os 30 metros com uma planta ou uma imagem de satélite. Depois passe por SISANT, piloto, seguro, avaliação de risco, SARPAS com a antecedência, aerolevantamento, sim ou não e por quê, Anatel e LGPD. E abra um mapa para ver se há aeródromo ou heliponto por perto. Você vai se surpreender com quantas obras estão perto de um heliponto."

**[TELA]** Slide 17 — Pontos-chave; Slide 18 — encerramento e gancho para a Aula 4.

> "Para fechar, os pontos da aula. A ANAC regula aeronave, operador e piloto, o DECEA regula o espaço aéreo, pela ICA 100-40 e pelo SARPAS, e a Anatel homologa os rádios. O RBAC 100, de 2026, substituiu o RBAC-E 94 e classifica operações por risco, em aberta, específica e certificada. Na aberta, o limite é de até 25 quilos, linha de visada, até 120 metros e nunca a menos de 30 metros de pessoas não envolvidas e não anuentes. Mapeamento em faixas sobrepostas é aerolevantamento, e imagem de pessoa é dado pessoal."

> "Agora você já sabe se pode voar, e falta saber como voar. A que altura, com quanta sobreposição entre fotos e em qual aplicativo se desenha a missão? Tem ainda o vento, a chuva e a bateria no frio. Na próxima aula, que fecha a Unidade 1, a gente planeja a missão completa e monta os procedimentos de segurança. Espero você na Aula 4. Um abraço!"

---

## Roteiro da Videoaula 4 — "Vento fraco no chão, rajada a 70 metros: o voo seguro começa antes da decolagem"

**Duração-alvo:** cerca de 17:40 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:30)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Olá, seja bem-vinda, seja bem-vindo. A gente continua a disciplina com a aula de planejamento de missão, condições meteorológicas e procedimentos de segurança, que fecha a Unidade 1. Até aqui, você viu por que medir a obra, qual drone e qual sensor usar e o que a lei exige. Hoje a gente coloca o drone no ar, do jeito profissional, que começa no chão. Pelo sumário, a gente sai do problema, passa pelo plano de voo, pelo tempo e pela segurança, e termina com as contas e a atividade. O problema é uma história que acontece mais do que se imagina."

**[TELA]** Slide 3 — o voo que voltou com 8% de bateria e as fotos tremidas.

> "O levantamento do canteiro de 12 hectares está autorizado, e o pedido no SARPAS foi aceito. Às sete da manhã, o piloto decola com vento fraco no chão. A 70 metros, o drone luta contra rajadas, gasta bateria na volta contra o vento e pousa com 8% de carga, a 200 metros do ponto previsto. No escritório vem mais notícia ruim, porque metade das fotos saiu tremida e o modelo tem buracos. Ninguém quebrou regra nenhuma da aula passada. O que faltou foi planejamento. Nesta aula, você vai aprender a planejar a missão, a ler o tempo antes de decolar e a seguir os procedimentos de segurança de um voo profissional."

### 2. Tipos de missão (1:30 – 2:20)

**[TELA]** Slide 4 — os tipos de missão: grade, grade dupla/oblíqua, corredor, órbita e manual (animação de cada trajetória).

Na tela (passo a passo do que clicar, na ordem):
1. A animação abre com o botão "Grade" aceso: o drone desenha em amarelo as faixas paralelas (uma trajetória a cada 7 a 9 s) e, à direita, aparece "Grade — Faixas paralelas, como um cortador de grama. Câmera: para baixo (nadir). Ortomosaico, terreno, volume.".
2. Na fala "Grade dupla e oblíqua": clicar em "Grade dupla / oblíqua" (faixas cruzadas sobre o "prédio", com o cone azul da câmera inclinada).
3. Na fala "Corredor, ou linear": clicar em "Corredor" (três faixas ao longo da rodovia cinza).
4. Na fala "Órbita e pontos de passagem": clicar em "Órbita / waypoints" (círculo em volta do prédio, com os pontos de passagem em azul).
5. Na fala "E o voo manual": clicar em "Manual" (trajetória livre junto à "fachada", dentro do arco "piloto: linha de visada").

> "O tipo de missão segue o objetivo. O mapeamento em área é feito em grade, com faixas paralelas, como um cortador de grama, e a câmera apontada para baixo. É o voo do ortomosaico, do modelo de terreno e do volume. Grade dupla e oblíqua são faixas cruzadas e câmera inclinada, para modelos 3D de edificações, com as fachadas. Corredor, ou linear, são faixas ao longo de um eixo, seja rodovia, ferrovia, adutora ou linha de transmissão. Órbita e pontos de passagem, os waypoints, são o voo ao redor de uma estrutura ou por pontos definidos, ótimo para registrar o avanço sempre do mesmo ângulo, mês após mês. E o voo manual serve para inspecionar detalhes, sempre com o piloto em linha de visada. Escolhido o tipo, quais números eu preciso definir?"

### 3. Os parâmetros do plano: GSD, altura e sobreposição (2:20 – 4:50)

**[TELA]** Slide 5 — GSD: o tamanho do pixel no terreno (arraste a altura e veja o pixel crescer).

Na tela (passo a passo do que clicar, na ordem):
1. O controle "Altura sobre o terreno H" abre em 50 m: "GSD = 50 × 0,00241 / 8,8", "GSD: 1,37 cm" e "Faixa W = 5.472 × GSD ≈ 75 m"; à direita, o "Alvo xadrez de 60 cm visto pela câmera", com "43,8 pixels de lado".
2. Na fala "eu arrasto a altura de 50 para 100 metros": arrastar até 100 m (passo de 1 m). O GSD vai a "2,74 cm", a faixa a "≈ 150 m", o cone da câmera se abre e o alvo fica mais grosso, com "21,9 pixels de lado".

> "O primeiro parâmetro é o GSD, de ground sample distance, a distância de amostragem no solo. É o tamanho, no terreno, de um pixel da imagem. Ele sai da semelhança de triângulos entre o sensor e o terreno, e por isso o GSD é a altura acima do terreno vezes o tamanho do pixel no sensor, dividido pela distância focal. Um GSD de 2 centímetros quer dizer que cada pixel 'enxerga' um quadrado de 2 por 2 centímetros no chão. Na simulação, eu arrasto a altura de 50 para 100 metros, e o pixel dobra, porque dobrar a altura dobra o GSD. É como se afastar de um quadro, você vê mais parede e menos detalhe. Por isso o 'quanto mais alto, mais rápido' do nosso piloto cobra um preço em resolução."

**[TELA]** Slide 6 — a faixa imageada e a sobreposição lateral entre faixas vizinhas.

Na tela (passo a passo do que clicar, na ordem):
1. Os controles abrem em "Sobreposição frontal sf" 80 % e "Sobreposição lateral sl" 70 %: "d = 105 × (1 − 0,70) = 31,5 m" e "Cada ponto aparece, em média, em 16 fotos"; o mapa de cores ("fotos que veem o ponto") fica em verde, azul e roxo, e a foto atual, em branco, percorre as faixas.
2. Na fala "No mapa de cores, com 80 e 70%": arrastar a lateral até 30 % e a frontal até 40 % (passo de 5 %): "d = 105 × (1 − 0,30) = 73,5 m", a média cai para 3 fotos e aparecem manchas vermelhas (pontos vistos por 1 foto só).
3. Voltar a frontal para 80 % e a lateral para 70 % antes da fala "E com o espaçamento entre faixas".

> "A largura da faixa que cada foto cobre no terreno é o número de pixels no sentido transversal ao voo vezes o GSD. As faixas vizinhas precisam se sobrepor, e o espaçamento entre faixas é a largura da faixa vezes 1 menos a sobreposição lateral. Para fotogrametria de obra, usam-se em geral 75 a 80% de sobreposição frontal, entre fotos da mesma faixa, e 65 a 75% lateral, entre faixas. Por que tanto? Porque a fotogrametria precisa ver cada ponto do terreno em várias fotos, de posições diferentes. No mapa de cores, com 80 e 70%, cada ponto aparece, em média, em 16 fotos. Se eu baixo para 40 e 30%, a média cai para 3, e aparecem pontos vistos por uma foto só, que o processamento não consegue reconstruir. A teoria fica para a Aula 5, e aqui você só precisa saber escolher os números."

> "E com o espaçamento entre faixas você calcula quanto um voo cobre, que é a velocidade, vezes o tempo útil, vezes o espaçamento. No cortador de grama é a mesma conta, velocidade vezes tempo vezes a largura que avança a cada passada. Por fim, a velocidade tem limite. Durante a exposição da foto o drone anda, e esse arrasto deve ficar abaixo de meio pixel, senão a foto sai tremida, como as fotos do nosso piloto."

### 4. Aplicativos de missão: DJI Pilot e Pix4Dcapture (4:50 – 6:30)

**[TELA]** Slide 7 — tela de um aplicativo de planejamento: o polígono, as faixas e os parâmetros calculados.

> "Ninguém calcula essas faixas na mão no campo. Os aplicativos de planejamento transformam os parâmetros numa rota automática. No DJI Pilot, o aplicativo das aeronaves corporativas da DJI, você escolhe o tipo de missão, que pode ser mapeamento de área, oblíqua, linear ou waypoints, e desenha o polígono sobre o mapa. Depois define o GSD ou a altura, as sobreposições, a velocidade e o que o drone faz ao terminar. O Pix4Dcapture, hoje chamado PIX4Dcapture Pro, faz o mesmo para drones de vários fabricantes, com grades simples, duplas e órbitas, e ainda envia as fotos direto para o processamento. E existem opções abertas, como o Mission Planner, que está na tela, e o QGroundControl."

> "O aplicativo calcula, mas quem responde pelo plano é o engenheiro, e há quatro conferências que o aplicativo não faz por você. A primeira é que a altura é sobre o terreno, e não sobre a decolagem. Se o canteiro tem um morro de 20 metros, ali o drone voa mais baixo, o GSD melhora, a faixa encolhe e a sobreposição cai, e aparecem os buracos no modelo. A saída é usar o voo acompanhando o relevo, ou planejar pelo ponto mais alto. A segunda são os obstáculos, como grua, torre e fios. A terceira é que o polígono tem que caber no que foi autorizado no SARPAS. E a quarta é a altura de retorno automático, que a gente vê daqui a pouco."

### 5. Condições meteorológicas (6:30 – 8:30)

**[TELA]** Slide 8 — o vento cresce com a altura: perfil de vento animado de 10 m a 120 m.

Na tela (passo a passo do que clicar, na ordem):
1. Os controles abrem em "Vento medido a 10 m": 6,0 m/s e "Expoente α": 0,20; no alto, "Referência (10 m): 6,0 m/s · velocidade do vento (m/s) em cada altura". Não mexer: a conta volta no slide 17.
2. Na fala "no perfil aqui da tela a seta cresce": apontar as setas, de 6,0 m/s a 10 m até 9,9 m/s a 120 m; de 50 m para cima elas ficam laranja, além da linha "limite prático: 8 m/s", e o drone mostra "a 70 m: 8,9 m/s".

> "Agora, o tempo. O vento é o principal limitador do voo, e três coisas sobre ele precisam ficar claras. A primeira é que o vento aumenta com a altura. O que você sente no chão, junto ao tapume, subestima o que o drone enfrenta a 70 metros, e no perfil aqui da tela a seta cresce à medida que sobe. A segunda é que as rajadas mandam mais do que a média, porque um vento médio aceitável com rajadas fortes derruba a qualidade das fotos e a margem de segurança. A terceira é que o voo contra o vento consome mais bateria, e a volta para casa, se for contra o vento, pode ser a parte mais cara da missão. É como pedalar, ir com o vento nas costas é fácil e voltar contra ele é que cansa. Foi o que aconteceu com o nosso piloto."

**[TELA]** Slide 9 — a biruta e o anemômetro portátil.

> "Para decidir, respeite o limite de resistência ao vento do fabricante, com folga. Uma regra prática é não passar de uns dois terços dele. Meça no local, com um anemômetro portátil como este da tela, e observe uma biruta ou qualquer referência de vento. Essa biruta está quase toda inflada, o que indica vento considerável. E consulte as fontes oficiais. A REDEMET, do DECEA, traz o METAR e o TAF, que são o boletim e a previsão dos aeródromos próximos, e o INMET traz a previsão do tempo."

**[TELA]** Slide 10 — chuva, visibilidade e luz: as condições para uma boa fotogrametria.

> "O vento não é a única condição. Chuva e umidade danificam motores e eletrônica, e mesmo aeronaves com grau de proteção IP toleram chuva leve, não temporal. Visibilidade e teto de nuvens condicionam a linha de visada. E a luz conta para a qualidade. Para fotogrametria, prefira sol alto, com sombras curtas, ou céu uniformemente nublado, porque manhã cedo e fim de tarde dão sombras longas, que confundem o processamento e escondem detalhes."

### 6. Temperatura, bateria e clima espacial (8:30 – 10:00)

**[TELA]** Slide 11 — a bateria LiPo e a curva de tensão no frio e no calor.

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico "Tensão por célula sob carga" abre com o botão "25 °C" aceso, a linha "alarme de bateria baixa (3,5 V/célula)" e o título "25 °C: alarme com 87% da carga usada"; um marcador percorre a curva.
2. Na fala "No frio, a resistência interna aumenta": clicar em "Frio (0 °C)": "frio (0 °C): alarme com 63% da carga usada" e, embaixo, "No frio, a mesma bateria entrega bem menos energia útil antes do alarme.".
3. Na fala "No calor, ela se degrada": clicar em "Calor (40 °C)": "calor (40 °C): alarme com 88% da carga usada" e "No calor a curva é parecida, mas a bateria envelhece mais rápido e os motores esquentam.".

> "A bateria LiPo pede atenção especial. No frio, a resistência interna aumenta, a tensão cai sob carga e a bateria entrega menos energia útil, então o alarme de bateria baixa pode tocar bem antes do esperado. É o celular que desliga na serra com carga ainda sobrando. Na curva, a 25 graus, o alarme toca com 87% da carga usada, e no frio, com 63%. No calor, ela se degrada. Em dias acima de 35 graus, comuns no verão brasileiro, motores, eletrônica e bateria aquecem, e o ar menos denso exige mais potência dos motores. Por isso, consulte a faixa de operação do fabricante, aqueça as baterias antes de voar em dias frios e reduza o tempo útil planejado nas condições extremas."

**[TELA]** Slide 12 — o índice Kp e a cintilação ionosférica sobre o Brasil.

Na tela (passo a passo do que clicar, na ordem):
1. O gráfico abre com o botão "Período calmo" aceso: barras verdes do "Índice Kp a cada 3 horas, em 3 dias", todas abaixo da linha "Kp 5: tempestade geomagnética". Embaixo, a faixa "Um dia no Brasil, perto do equador magnético (alta atividade solar)", com o cursor amarelo correndo as 24 horas (um dia a cada 12 s) e a linha "…h · RTK: FIX".
2. Na fala "a partir de 5 temos tempestade geomagnética": clicar em "Tempestade geomagnética". Nos dias 1 e 2 as barras sobem até Kp 7 e ficam vermelhas acima da linha de Kp 5; embaixo, fora da faixa "cintilação", a linha passa a "…h · RTK: instável (Kp alto)".
3. Na fala "como o Brasil está perto do equador magnético": clicar em "Período calmo" e esperar o cursor passar de "18h · pôr do sol" e entrar na faixa "cintilação": das 19h à 1h a linha muda para "RTK: FLOAT (sem fixar)", com o Kp baixo.

> "Existe ainda um 'tempo' que pouca gente olha, o clima espacial. O índice Kp, de 0 a 9, mede a atividade geomagnética, e a partir de 5 temos tempestade geomagnética, que pode degradar o GNSS. O Brasil tem uma particularidade nesse ponto. A cintilação ionosférica é uma perturbação nos sinais dos satélites, comum depois do pôr do sol em períodos de alta atividade solar. E, como o Brasil está perto do equador magnético, essa cintilação pode prejudicar o RTK mesmo com Kp baixo. Então, se o seu RTK não fixa no fim da tarde, essa pode ser a explicação."

### 7. Procedimentos de segurança (10:00 – 13:00)

**[TELA]** Slide 13 — checklist antes, durante e depois do voo.

> "Os procedimentos de segurança se dividem em três momentos. Antes do voo, a lista é longa, e é para ser. Entram os documentos, que são SISANT, habilitação, seguro, autorização no SARPAS e avaliação de risco, e a consulta à meteorologia e ao Kp. Entra a inspeção da aeronave, com hélices, braços, baterias carregadas e equilibradas e firmware, e a calibração de bússola e IMU quando o aplicativo pedir. Você confere a altura de retorno automático e prepara a área de segurança, com decolagem e pouso isolados, sem circulação de pessoas, e um briefing rápido com o observador."

> "Durante o voo, o piloto mantém a linha de visada, monitora bateria, sinal e GNSS e guarda reserva de bateria para o retorno com vento contrário. Se uma pessoa não anuente entrar na área, ele interrompe o voo. Depois do voo, registre data, local, duração e ocorrências, inspecione a aeronave e confira as fotos ainda em campo, porque descobrir o buraco no modelo no escritório custa um novo voo. Por último, armazene as baterias com carga de armazenamento, nunca totalmente cheias por semanas."

**[TELA]** Slide 14 — simulação de emergências: clique em Perda de enlace com a grua no caminho.

Na tela (passo a passo do que clicar, na ordem):
1. A simulação abre com "Altura de RTH configurada" em 30 m (linha vermelha tracejada "RTH: 30 m"), a "grua: 55 m" no meio, "H (decolagem)" à esquerda, o "pouso alternativo" e a mensagem "Drone trabalhando a 20 m. Escolha uma emergência.".
2. Na fala "Clico em perda de enlace": clicar em "⚡ Perda de enlace". Aparecem "Sem enlace: RTH sobe a 30 m…" e "Volta em linha reta para casa a 30 m…" e, em uns 3 s, "Colisão com a grua! RTH abaixo do obstáculo.", com um ✕ na grua.
3. Na fala "coloco 70 metros": arrastar o controle até 70 m (passo de 5 m; a linha fica verde, "RTH: 70 m") e clicar de novo em "⚡ Perda de enlace". O drone sobe, passa por cima da grua ("Passou por cima da grua; descendo em H.") e, uns 12 s depois do clique, "Pousou em H: RTH acima da grua, com margem." (seguir falando enquanto ele volta).
4. Na fala "Perda de GNSS": clicar em "Perda de GNSS": "Modo atitude: deriva com o vento. Assuma no manual.", com as setas do "vento".
5. Na fala "Bateria crítica": clicar em "Bateria crítica": "Bateria crítica: pouso no local seguro." (o drone pousa no "pouso alternativo").
6. Na fala "E aeronave tripulada à vista": clicar em "Aeronave tripulada": passa o "helicóptero" e aparece "Aeronave tripulada: descer e se afastar.".
7. Clicar em "↺ Reiniciar" antes de passar para o slide 15.

> "Nas emergências, a primeira é a perda de enlace. O drone entra em retorno automático, o RTH, sobe até a altura configurada e volta em linha reta para casa. Na simulação, o RTH está configurado em 30 metros, e há uma grua de 55 metros no caminho. Clico em perda de enlace, o drone sobe a 30 metros e vai direto na grua. Por isso a altura de RTH tem que ficar acima do maior obstáculo, com margem. Eu coloco 70 metros, repito a perda de enlace, e agora ele passa por cima da grua e volta para casa. Na perda de GNSS, o drone passa a modo de atitude e deriva com o vento, e o piloto assume no manual. Com bateria crítica, o piloto pousa no local seguro mais próximo. E aeronave tripulada à vista, um helicóptero, por exemplo, pede descer e se afastar, porque ela tem prioridade, sempre."

> "Nenhuma dessas respostas pode ser inventada na hora. Num voo, as emergências se resolvem em segundos, e decide bem quem já decidiu antes. A altura de retorno foi configurada no planejamento, o local alternativo de pouso foi escolhido na vistoria, e o observador sabe o que gritar e para quem. É por isso que as grandes operadoras treinam as emergências no simulador e repetem o briefing antes de cada voo, mesmo quando a equipe é a mesma da semana passada. E, se algo der errado, registre. O relatório de ocorrência, com o log de voo do aplicativo, é a matéria-prima para melhorar o procedimento da próxima vez. É a malha fechada da Aula 1, agora aplicada à segurança da própria operação."

### 8. Exemplo numérico: altura, cobertura e vento (13:00 – 16:10)

**[TELA]** Slide 15 — calculadora: altura máxima para o GSD, faixa e espaçamento.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: eles abrem com os valores do exemplo, "GSD exigido no contrato" em 2,0 cm, "Altura adotada H" em 70 m e "Sobreposição lateral" em 70 %.
2. Na fala "dá cerca de 73 metros": apontar o número em destaque "Altura máxima = GSD · f / p: 73 m" e as barras "Altura máxima" (73 m) e "Altura adotada" (70 m).
3. Na fala "O GSD fica em 1,92 centímetro": apontar "GSD real na altura adotada: 1,92 cm", "Faixa W = 5.472 × GSD: 105 m", "Espaçamento d = W · (1 − sl): 31,5 m" e "Contrato: atende".

> "Agora as contas, com valores ilustrativos. É uma câmera de 20 megapixels, com 5.472 por 3.648 pixels, pixel de 2,41 micrômetros e focal de 8,8 milímetros. O contrato pede GSD de no máximo 2 centímetros, e eu quero saber a altura máxima. Ela é o GSD vezes a focal, dividido pelo pixel, ou seja, 0,02 vezes 8,8, dividido por 0,00241, e dá cerca de 73 metros. Adoto 70 metros, com folga para o relevo, e o GSD fica em 1,92 centímetro. A faixa é de 5.472 pixels vezes 1,92 centímetro, uns 105 metros. Com 70% de sobreposição lateral, o espaçamento entre faixas é 105 vezes 0,3, que dá 31,5 metros."

**[TELA]** Slide 16 — o canteiro de 12 ha voado em faixas; a área por voo do multirrotor e do VTOL.

Na tela (passo a passo do que clicar, na ordem):
1. Não mexer nos controles: "Espaçamento entre faixas d" em 31,5 m, "Autonomia do multirrotor" em 30 min, "Fração útil do voo" em 70 % e "Velocidade do multirrotor" em 6,0 m/s.
2. Na fala "21 minutos, 1.260 segundos": apontar "Tempo útil: 1.260 s".
3. Na fala "uns 23,8 hectares": apontar o número em destaque "Multirrotor: A = v · t · d: 23,8 ha", a linha "Voos para o canteiro de 12 ha: 1" e as barras "Multirrotor" (23,8 ha) e "Canteiro" (12 ha).
4. Na fala do VTOL: apontar "VTOL (16 m/s, 41 min úteis): 124 ha" e a barra "VTOL".

> "E quanto um voo cobre? Pego um multirrotor com 30 minutos de autonomia, dos quais 70% são úteis, tirando reserva, decolagem, pouso e curvas. São 21 minutos, 1.260 segundos, a 6 metros por segundo. A área é 6 vezes 1.260 vezes 31,5, cerca de 238 mil metros quadrados, uns 23,8 hectares. O canteiro de 12 hectares do início desta aula cabe num voo, com folga. Já um VTOL a 16 metros por segundo, com 41 minutos úteis, cobriria uns 124 hectares, e por isso ele é a escolha da Aula 2 para rodovias."

**[TELA]** Slide 17 — calculadora do vento na altura de voo (vento no solo inicial de 6 m/s).

Na tela (passo a passo do que clicar, na ordem):
1. Os controles abrem em "Vento medido a 10 m": 6,0 m/s, "Altura de voo": 70 m, "Expoente α do terreno": 0,20 e "Resistência ao vento (fabricante)": 12,0 m/s. Na fala "Sete elevado a 0,2 dá cerca de 1,48": apontar "Fator (H/10)^α: 1,48" e o número em destaque "Vento na altura de voo: 8,9 m/s".
2. Na fala "o limite prático de dois terços é 8": apontar "Limite prático (⅔ da resistência): 8,0 m/s", "Decisão: ADIAR ou voar mais baixo" e as barras "Vento a 10 m" (6,0), "Vento na altura" (8,9) e "Limite" (8,0).
3. Na fala "digamos a 50 metros": arrastar "Altura de voo" até 50 m (passo de 5 m): fator 1,38, vento 8,3 m/s, e a decisão continua "ADIAR ou voar mais baixo". Na fala "só a 40 metros": levar a 40 m: fator 1,32, vento 7,9 m/s e "Decisão: voar".

> "Esta é a conta que teria salvado o nosso piloto. O vento de referência é de 6 metros por segundo a 10 metros de altura, tirado do METAR do aeródromo próximo ou de um anemômetro num mastro. O anemômetro de mão, perto do chão, lê menos. Pela lei de potência do perfil de vento, com expoente ilustrativo de 0,2, típico de terreno com obstáculos, o vento a 70 metros é 6 vezes 7 elevado a 0,2. Sete elevado a 0,2 dá cerca de 1,48, e o vento a 70 metros fica perto de 8,9 metros por segundo. Se o fabricante indica resistência de 12 metros por segundo, o limite prático de dois terços é 8. O vento na altura de voo passa do limite, então o voo deve ser adiado, ou feito mais baixo, com mais faixas. O vento 'fraco' do chão era forte lá em cima, e a decisão saía de uma conta de um minuto."

> "As três contas dependem uma da outra. Se eu decido voar mais baixo para fugir do vento, digamos a 50 metros, a calculadora mostra que o vento ainda fica em 8,3 metros por segundo, acima do limite. Só a 40 metros ele cai para 7,9, e a decisão vira voar. Só que descer tem preço. A 50 metros, o GSD melhora para uns 1,4 centímetro, mas a faixa encolhe para uns 75 metros, o espaçamento cai para uns 22 metros e a área por voo cai junto. Talvez eu precise de uma segunda bateria. O planejamento é um cobertor curto, em que cada escolha mexe nas outras, e o engenheiro fecha o conjunto antes de decolar."

### 9. Atividade prática, síntese da unidade e prévia da Unidade 2 (16:10 – 17:40)

**[TELA]** Slide 18 — Atividade prática e pontos-chave.

> "A atividade é instalar um aplicativo de planejamento, o DJI Pilot, o Pix4Dcapture ou o Mission Planner, que é gratuito, ou usar as fórmulas da aula, se você não tiver drone. Para uma obra de sua escolha, desenhe o polígono, defina GSD, altura, sobreposições e velocidade, e anote o número de faixas, de fotos e o tempo de voo. Depois, consulte a REDEMET ou o INMET e o índice Kp do dia, e escreva a decisão, voa ou não voa, com justificativa. E feche com o seu checklist pré-voo, em uma página."

**[TELA]** Slide 19 — prévia da Unidade 2: fotogrametria, GNSS, ortomosaico, nuvem de pontos e volumes.

> "Com isso a gente fecha a Unidade 1. Você sabe por que e como medir o avanço da obra, com curva S e valor agregado, e qual drone e qual sensor usar para cada pergunta. Sabe também o que ANAC, DECEA e Anatel exigem e como planejar um voo seguro. Na Unidade 2, as fotos desse voo viram produto de engenharia. Entram a fotogrametria e os pontos de controle, o GNSS e a precisão, o ortomosaico, os modelos de superfície e as nuvens de pontos. E entra o cálculo de volumes, que volta direto para a curva S e para o valor agregado."

**[TELA]** Slide 20 — encerramento: "Unidade 1 concluída".

> "Foi um prazer construir esses fundamentos com você. Espero você na Unidade 2. Um abraço!"
