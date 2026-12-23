# Roteiros Estendidos (17–20 minutos) — Unidade 2: Aquisição e Processamento de Imagens

- **Disciplina:** Drones e Sensores IoT no Monitoramento de Obras
- **Conteudista:** Afonso Cesar Lelis Brandão
- **Videoaulas:** 5 a 8
- **Formato:** roteiro de narração **integral** — o texto em citação (>) é a fala completa. **Esta é a versão a gravar.** Duração-alvo: **17 a 20 minutos** por aula (cerca de 2.400 a 2.800 palavras faladas, a uns 140 palavras/min, já contando as pausas curtas das demonstrações). Os roteiros curtos de `unidade_2.md` são só um guia da sequência.

> **Como usar:** leia as falas em citação na ordem. As marcações **[TELA]** indicam o slide no ar naquele momento, pelo número no deck da aula (`slides/aulaN.html`), na mesma ordem dos slides. Quando a fala manda clicar, o efeito descrito aparece na tela em poucos segundos; tabelas e listas dos slides **não** são lidas item a item: a fala comenta o essencial e o aluno lê o resto na tela. Nos slides interativos, o trecho **Na tela (passo a passo do que clicar, na ordem)** diz qual controle operar, com o rótulo exato que aparece no slide, e em que ponto da fala.

---

## Roteiro da Videoaula 5 — "Como 330 fotos viram um modelo 3D — e por que ele pode estar 18 cm fora do lugar?"

**Aula 5 — Fotogrametria digital: sobreposição, pontos de controle e georreferenciamento**

**Duração-alvo:** cerca de 19:40 (17 a 20 minutos).

### 1. Abertura (0:00 – 3:00)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo. Esta aula de fotogrametria digital abre a Unidade 2. Na Unidade 1 a gente viu por que e como monitorar uma obra, que drones e que sensores existem e o que a ANAC, o DECEA e a Anatel exigem. Na Aula 4 você viu como planejar uma missão de voo, com GSD, altura, sobreposição e as condições de segurança. GSD é o tamanho que cada pixel da foto representa no chão. Pelo sumário, hoje a gente sai de um problema de obra, passa pelo princípio, pela sobreposição, pelo processamento e pelos pontos de controle, e fecha com a atividade prática. O drone já pousou, e agora começa a parte que transforma foto em número de engenharia."

**[TELA]** Slide 3 — "O que você verá nesta unidade": fotogrametria, GNSS e exatidão, produtos cartográficos, volumes e projetado × executado.

> "A unidade tem quatro aulas. Hoje, na fotogrametria digital, a gente vê como fotos sobrepostas viram um modelo 3D, o que são pontos de controle e como se georreferencia esse modelo, ou seja, como ele vai para o lugar certo do mundo. A Aula 6 trata do posicionamento por GNSS, os sistemas de navegação por satélite. Nela a gente vê de onde vêm os erros, o que são RTK e PPK e como provar a exatidão de um produto com o RMSE e com o padrão brasileiro, o PEC-PCD. Na Aula 7 entram os produtos, que são o ortomosaico, os modelos digitais de superfície e de terreno, as nuvens de pontos e o LiDAR. E a Aula 8 fica com volumes, curvas de nível e a comparação entre o projetado e o executado. A pergunta das quatro aulas é quanto eu posso confiar neste produto e que decisão ele sustenta."

**[TELA]** Slide 4 — foto do topógrafo com o receptor GNSS: "18 cm de diferença na cota de um marco".

> "A aula começa com um caso que acontece muito. As 330 fotos do plano da Aula 4 foram voadas com o RTK do drone, ainda sem pontos de controle, e viraram um modelo 3D muito bonito. RTK é o posicionamento de precisão embarcado no drone, assunto da próxima aula. As texturas saíram nítidas, dava para ler a placa da obra, os prédios vizinhos estavam perfeitos, e todo mundo na reunião adorou. Aí o topógrafo foi a campo conferir um marco de concreto no meio do terreno e achou 18 centímetros de diferença na cota. E agora, o modelo está certo ou errado? Por dentro o modelo é coerente, já que as distâncias entre os objetos batem, mas o conjunto está deslocado e levemente embarrigado. É como uma maquete bem-feita colocada no lugar errado da mesa. Hoje você vai entender como as fotos viram 3D, por que esse deslocamento acontece e como evitar, começando por de onde vem o 3D."

### 2. O princípio: interseção de raios e colinearidade (3:00 – 5:50)

**[TELA]** Slide 5 — interativo: câmeras no alto e raios até um ponto do terreno.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com "Fotos que veem o ponto" em 4, "Erro na posição das câmeras" em 0 cm e o botão "Erro aleatório" aceso. O chip diz "Sem erro: os raios se cruzam no ponto verdadeiro". Apontar o ponto verde ("ponto verdadeiro") durante o primeiro parágrafo.
2. Na fala "eu coloco erro na posição das câmeras, 60 centímetros", arrastar "Erro na posição das câmeras" até 60 cm, com "Erro aleatório" ainda aceso. O chip passa a "Aleatório: raios não se encontram (até 32 cm), ponto a 117 cm do verdadeiro" e o círculo vermelho ("ponto calculado") se afasta do ponto verde.
3. Na fala "Em seguida eu mudo para erro sistemático", clicar em "Erro sistemático (viés)". O chip passa a "Viés: raios se cruzam bem (dispersão 0 cm), mas deslocados 70 cm: preciso, inexato".

> "Fotogrametria é a ciência de obter medidas confiáveis a partir de fotografias. Essa é a definição do livro de Coelho e Brito, Fotogrametria Digital, bibliografia básica desta unidade. Cada pixel de uma foto define um raio, ou seja, uma reta que sai do centro da câmera e passa pelo ponto do terreno que aquele pixel enxerga. Uma foto só não basta, porque o ponto pode estar em qualquer lugar ao longo do raio. É como apontar o dedo para um poste, porque quem vê só a direção do seu dedo não sabe a que distância o poste está. Quando o mesmo ponto aparece em duas, três, quatro fotos, tiradas de posições diferentes, os raios se cruzam no espaço, e esse cruzamento é o ponto em 3D."

> "Na tela estão quatro câmeras ao longo da rota de voo, a 70 metros, e os quatro raios se encontram no ponto verde, o ponto verdadeiro. Eu coloco erro na posição das câmeras, 60 centímetros, como erro aleatório, em que cada câmera erra para um lado. Os raios já não se encontram num ponto só, e o ponto calculado, o círculo vermelho, se afasta do verdadeiro. Em seguida eu mudo para erro sistemático, com todas as câmeras deslocadas para o mesmo lado. Os raios voltam a se cruzar direitinho, só que num lugar errado, como no modelo do caso da abertura."

**[TELA]** Slide 6 — as equações de colinearidade e as duas orientações.

> "A matemática que liga o ponto do terreno, o centro da câmera e o pixel são as equações de colinearidade. Colinearidade quer dizer que os três estão na mesma reta. Você não precisa decorar, basta saber o que entra nelas. Para cada foto entram seis números. Três são a posição do centro da câmera, X zero, Y zero e Z zero, e três são os ângulos de atitude, ômega, fi e capa, que dizem para onde a câmera estava virada. Esse conjunto é a orientação exterior, ou seja, onde a câmera estava e para onde olhava. Para a câmera entram a distância focal, o ponto principal e a distorção da lente, que formam a orientação interior, a calibração, o jeito de ser da câmera por dentro. Guarde esses dois nomes, porque o efeito de domo, daqui a pouco, nasce de um erro na orientação interior. Antes disso, por que a gente tira tanta foto repetida do mesmo lugar?"

### 3. Por que tanta sobreposição (5:50 – 9:10)

**[TELA]** Slide 7 — interativo: o mapa de quantas fotos veem cada ponto; comece em 80% e 70% e, quando a fala pedir, baixe para 50% e 40%.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com "Sobreposição frontal sf" em 80% e "Sobreposição lateral sl" em 70%. Apontar no resultado "B = 70 × (1 − 0,80) = 14,0 m" e "Canteiro de 12 ha (400 × 300 m): 330 fotos" (as 330 fotos do gancho).
2. Na fala "Umas 17 fotos", apontar "≈ 1 / [(1 − sf)(1 − sl)] = 16,7"; o mapa conta "em média, em 17 fotos (mínimo 6)".
3. Na fala "baixo para 50 e 40%", arrastar "Sobreposição frontal sf" até 50% e "Sobreposição lateral sl" até 40%. O mapa fica amarelo e laranja; o resultado passa a "em média, em 4 fotos (mínimo 2)", com a fórmula dando 3,3, e o canteiro cai para 78 fotos.
4. Na fala "Volto para 80 e 70", levar os dois controles de volta a 80% e 70%.

> "Na Aula 4, você calculou o espaçamento entre faixas a partir da sobreposição lateral. Ao longo da faixa, a distância entre fotos, que a gente chama de base, é o lado da foto no sentido do voo vezes um menos a sobreposição frontal. No nosso voo, 70 vezes 0,2 dá 14 metros. No canteiro de 12 hectares, essa base dá umas 11 faixas de 30 fotos, que são as 330 fotos do caso da abertura. A fotogrametria explica por que a gente insiste em 75 a 80% de frontal e 65 a 75% de lateral. O primeiro motivo é a multiplicidade, ou seja, em quantas fotos cada ponto aparece. Em média, cada ponto aparece em um sobre o produto das partes que não se repetem, que aqui é um sobre 0,2 vezes 0,3. Dá umas 17 fotos. Na tela, cada cor diz em quantas fotos aquele ponto aparece."

> "Se eu quiser economizar, eu baixo para 50 e 40%. O mapa vira amarelo e laranja, a média cai para 3 ou 4 fotos e aparecem faixas de pontos vistos em apenas duas. Com uma foto não existe interseção. Com duas, qualquer erro passa despercebido, e basta uma foto borrada para abrir um buraco no modelo. Mais raios por ponto significam redundância. É como ouvir dezessete testemunhas em vez de duas, porque, se uma se engana, as outras desmentem. Volto para 80 e 70."

**[TELA]** Slide 8 — a base efetiva: o mesmo ponto visto pelas fotos 1 e 2 e pelas fotos 1 e 5.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com o botão "Fotos 1 e 2 (B = 14 m)" aceso. Durante o primeiro parágrafo, apontar o chip "H/B = 5,00 · σZ ≈ 5,00 × 1,92 × 0,5 = 4,8 cm" e a região de cruzamento alta e estreita.
2. Na fala "as duas mais distantes estão a quatro bases uma da outra", clicar em "Fotos 1 e 5 (B = 56 m)". O chip passa a "H/B = 1,25 · σZ ≈ 1,25 × 1,92 × 0,5 = 1,2 cm", a cota "B = 56 m" aparece acima das câmeras e a região de cruzamento fica baixa e compacta.

> "O segundo motivo é a geometria. A precisão vertical de um par de fotos depende da razão entre a altura de voo e a base. Quando duas pessoas apontam para o mesmo objeto estando lado a lado, os braços ficam quase paralelos, e é difícil dizer onde eles se cruzam. Do mesmo jeito, raios quase paralelos se cruzam mal, e um erro pequeno na imagem vira um erro grande na cota. A aproximação é sigma Z igual a H sobre B, vezes o GSD, vezes a precisão de medição em pixels. O nosso voo tem 70 metros de altura, base de 14, GSD de 1,92 centímetro e meio pixel de precisão. Um par de fotos vizinhas dá 5 vezes 1,92 vezes 0,5, ou seja, 4,8 centímetros. É um resultado ruim."

> "Só que, com 80% de frontal, cada ponto aparece em umas 5 fotos seguidas da faixa, e as duas mais distantes estão a quatro bases uma da outra, ou seja, 56 metros. H sobre B cai para 1,25, e a precisão vertical vai para 1,2 centímetro, quatro vezes melhor. Por isso a sobreposição alta compensa a bateria que gasta, já que é ela que dá base efetiva grande e, com isso, cota boa. O ajustamento ainda combina todos esses raios ao mesmo tempo. Os valores são ilustrativos. Mas quem acha o mesmo ponto em centenas de fotos?"

### 4. Structure from Motion (9:10 – 11:50)

**[TELA]** Slide 9 — os 4 passos do SfM.

> "Na fotogrametria clássica, de avião, a orientação das câmeras era conhecida com instrumentos caros. Nos drones, o processamento usa o Structure from Motion, o SfM, que quer dizer 'estrutura a partir do movimento'. O nome conta a ideia, porque a câmera se move e desse movimento sai a forma das coisas. O SfM resolve ao mesmo tempo onde estavam as câmeras e qual é a forma do terreno, e faz isso em quatro passos."

> "No primeiro passo, detectar, o algoritmo encontra em cada foto milhares de feições distintivas, como cantos, texturas e manchas, e descreve cada uma com uma espécie de assinatura, como no método SIFT. O segundo passo é corresponder, ou seja, reconhecer a mesma feição em fotos diferentes. Esses são os pontos homólogos. O terceiro passo é ajustar, com o ajustamento por feixes, o bundle adjustment, um grande ajuste de mínimos quadrados das equações de colinearidade. Ele calcula, de uma vez, a orientação exterior de cada foto, a orientação interior da câmera, que é a autocalibração, e as coordenadas dos pontos homólogos. O resultado é a nuvem esparsa, um primeiro esqueleto do modelo. O quarto passo é densificar. Com as câmeras orientadas, o software procura correspondências pixel a pixel e gera a nuvem densa, a matéria-prima de todos os produtos da Aula 7."

**[TELA]** Slide 10 — interativo: as etapas do SfM com duas fotos; clique em cada etapa quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com o botão "1. Detectar" aceso: duas fotos com as feições em azul (chip "Feições detectadas em cada foto"). Se a animação já tiver passado, clicar de novo em "1. Detectar" na fala "Etapa 1".
2. Na fala "Etapa 2", clicar em "2. Corresponder": linhas verdes e as vermelhas tracejadas, descartadas.
3. Na fala "Etapa 3", clicar em "3. Ajustar": câmeras orientadas e nuvem esparsa amarela.
4. Na fala "Etapa 4", clicar em "4. Densificar": nuvem densa colorida. O segundo parágrafo é dito com essa etapa na tela.

> "Na etapa 1 estão duas fotos do mesmo galpão e da mesma pilha, com as feições aparecendo em azul. Na etapa 2, as linhas verdes ligam as correspondências. As linhas vermelhas tracejadas são correspondências erradas, um canto confundido com outro, e o algoritmo descarta essas porque elas não combinam com a geometria das outras. Na etapa 3 aparecem as câmeras orientadas lá em cima e a nuvem esparsa em amarelo. Na etapa 4 vem a nuvem densa, com milhares de pontos coloridos. O processo lembra um quebra-cabeça que se monta sozinho."

> "E onde o SfM tropeça? Onde o quebra-cabeça não tem desenho. Isso acontece em superfícies sem textura, como água, telhado metálico liso ou uma laje novinha e uniforme. Acontece também em objetos em movimento, porque a escavadeira que mudou de lugar entre uma foto e outra vira um fantasma. E na vegetação densa a câmera só vê a copa. Em campo, voe com as máquinas paradas na área que importa e aumente a sobreposição em solo homogêneo."

### 5. Georreferenciamento e o efeito de domo (11:50 – 14:20)

**[TELA]** Slide 11 — georreferenciamento indireto × direto.

> "Só com as fotos, o SfM reconstrói a forma, mas não sabe onde essa forma está no mundo nem o tamanho exato dela. O GNSS de navegação do drone ajuda, só que tem exatidão de metros. Para amarrar o modelo ao sistema de referência, que no Brasil é o SIRGAS2000, existem dois caminhos. O primeiro é o georreferenciamento indireto, em que a gente mede em campo pontos de controle visíveis nas fotos e coloca no ajustamento. O segundo é o georreferenciamento direto, em que a gente conhece a posição de cada foto com exatidão de centímetros, usando GNSS RTK ou PPK embarcado no drone. Esse segundo caminho é o assunto da próxima aula. E se a gente não fizer nenhum dos dois?"

**[TELA]** Slide 12 — cena 3D: terreno real × modelo; troque o cenário quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com o botão "Sem GCP" aceso e gira sozinha; se quiser, arrastar para girar e rolar para aproximar. Apontar o chip "Desvio no marco central: 18 cm · nos cantos: 8 cm" na fala "18 centímetros de desvio no marco central".
2. Na fala "Clico em 'Com GCP'", clicar em "Com GCP": aparecem os alvos laranja, a malha desce e o chip passa a "Desvio no marco central: 4 cm · nos cantos: 0 cm": sobra um domo pequeno.
3. Na fala "Depois clico em 'GCP mais oblíquas'", clicar em "GCP + oblíquas": o chip passa a "Desvio no marco central: 1 cm · nos cantos: 0 cm" e a curvatura praticamente some.

> "Sem nenhum dos dois, além do deslocamento, aparece o efeito de domo. Pequenos erros na calibração da lente, que o ajustamento não consegue separar da forma do terreno, curvam o modelo como uma tigela virada. Esse efeito é típico de blocos com fotos todas verticais e paralelas, que é o voo em faixas que a gente planejou. James e Robson descreveram bem esse efeito num artigo de 2014 que está na lista de leituras."

> "Nesta cena em 3D, a superfície marrom é o terreno real e a malha azul é o modelo fotogramétrico, com os desvios verticais exagerados 60 vezes. Sem pontos de controle, mesmo com o RTK do drone, a malha fica acima do terreno e curvada no centro, com 18 centímetros de desvio no marco central e 8 nos cantos. Clico em 'Com GCP', e a malha desce e se aproxima do terreno, mas sobra um domo pequeno. Depois clico em 'GCP mais oblíquas', e as fotos inclinadas travam a calibração da lente, e o domo praticamente some."

> "Para colocar fotos oblíquas no voo, há duas formas comuns. Uma é a segunda passada em grade cruzada, com a câmera inclinada uns 20 a 30 graus, e a outra são algumas fotos inclinadas ao redor da área, no fim do voo. Isso custa alguns minutos de bateria e economiza muita dor de cabeça no processamento."

### 6. Pontos de controle e de verificação (14:20 – 16:30)

**[TELA]** Slide 13 — foto do alvo de controle na Islândia: "Um grupo amarra, o outro prova".

> "Os pontos de controle são os GCPs, do inglês ground control points. São alvos bem visíveis nas fotos, como placas em xadrez, cruzes pintadas no chão ou esse alvo laranja e branco da foto. As coordenadas deles são medidas em campo com GNSS RTK ou estação total. Eles funcionam como as tachinhas que prendem um mapa na parede, porque seguram o modelo no lugar. O alvo precisa ocupar dezenas de pixels. Um alvo de 60 centímetros, com o nosso GSD de 1,92, tem uns 31 pixels de lado, e assim dá para marcar o centro com precisão de fração de pixel."

> "Existe um segundo grupo, que muita gente esquece, o dos pontos de verificação, os checkpoints. Eles são medidos do mesmo jeito que os GCPs, mas não entram no processamento e servem só para conferir. Se eu uso os mesmos pontos para ajustar e para verificar, o modelo vai passar direitinho por eles e eu não aprendo nada. Seria como o aluno corrigindo a própria prova."

**[TELA]** Slide 14 — interativo: distribuição dos GCPs e o mapa de erro; troque a distribuição quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com o botão "Só nos 4 cantos" aceso. Na fala "o checkpoint do meio lê quase 19 centímetros", apontar o rótulo "18,8 cm" no checkpoint branco do centro e o chip "Só nos 4 cantos · pior checkpoint: 18,8 cm".
2. Na fala "Concentrados num lado", clicar em "Concentrados num lado": o lado oposto fica vermelho e o chip passa a "Concentrados num lado · pior checkpoint: 15,7 cm".
3. Na fala "Com seis pontos no perímetro e no interior", clicar em "6: perímetro + interior": quase tudo verde (sobra amarelo e laranja no meio dos lados), e o chip passa a "6: perímetro + interior · pior checkpoint: 4,7 cm".

> "E onde colocar os GCPs? Neste mapa de 20 hectares, a cor mostra o erro vertical esperado, e o modelo fica bem amarrado perto dos GCPs e solto longe deles. É um modelo de erro ilustrativo, só para comparar. Com quatro GCPs só nos cantos, o centro fica vermelho e o checkpoint do meio lê quase 19 centímetros. É como prender uma lona só pelas pontas, e o meio faz barriga. Com os GCPs concentrados num lado, o lado oposto fica solto. Com seis pontos no perímetro e no interior, quase tudo fica verde e o pior checkpoint cai para menos de 5 centímetros. Ainda sobra amarelo no meio dos lados, longe dos alvos, e é ali que entraria um sétimo ponto. A regra, então, é colocar GCPs no perímetro e no interior, cobrindo também os pontos altos e baixos, e espalhar checkpoints independentes pela área. Com georreferenciamento direto os GCPs podem ser poucos, mas os checkpoints nunca podem ser zero."

### 7. O processamento no OpenDroneMap e no Metashape (16:30 – 18:20)

**[TELA]** Slide 15 — o fluxo de processamento: importar, alinhar, marcar GCPs, gerar produtos, ler o relatório.

> "Para fazer tudo isso, a ementa sugere dois programas. Um é o OpenDroneMap, que é livre e tem uma interface web chamada WebODM. O outro é o Agisoft Metashape, comercial, muito usado em empresas de topografia. O fluxo é o mesmo nos dois. Primeiro você importa as fotos, que já vêm com a posição do GNSS do drone. Depois manda alinhar, que é o SfM com o ajustamento. O terceiro passo é marcar os pontos de controle nas fotos. No OpenDroneMap, essa marcação entra por um arquivo de texto com as coordenadas e os pixels onde cada alvo aparece, e no Metashape você clica no centro de cada alvo e reotimiza a câmera. O quarto passo é gerar nuvem densa, modelo de superfície e ortomosaico. O quinto, que muita gente pula, é ler o relatório de qualidade."

**[TELA]** Slide 16 — o relatório de qualidade: erro de reprojeção, erro nos GCPs e erro nos checkpoints.

> "No relatório, eu olho três números. O erro de reprojeção, que em geral fica abaixo de 1 pixel, diz se as fotos estão coerentes entre si. O erro nos GCPs diz se o modelo passou bem pelos alvos que você mandou ele respeitar. E o erro nos checkpoints é o único que mede a exatidão, porque esses pontos não participaram do ajuste. Um modelo pode ter erro de reprojeção de 0,4 pixel, GCPs com 1 centímetro e checkpoints com 9. Isso quer dizer que, entre os alvos, o modelo está solto, talvez pela distribuição dos GCPs, talvez por um domo residual. Quem olha só os dois primeiros números assina um levantamento ruim."

### 8. Atividade, síntese e prévia da Aula 6 (18:20 – 19:40)

**[TELA]** Slide 17 — atividade prática e pontos-chave.

> "Agora é a sua vez. Baixe um conjunto de dados de exemplo do OpenDroneMap que traga arquivo de pontos de controle. Processe esse conjunto duas vezes no WebODM, uma sem e outra com os GCPs, reservando dois ou três alvos como checkpoints. Depois compare os relatórios e veja se o erro de reprojeção mudou muito e o que aconteceu com os checkpoints. E o modelo sem GCPs, é coerente por dentro e está no lugar certo?"

> "Em resumo, a fotogrametria funciona por interseção de raios, com orientação exterior e interior. A sobreposição alta dá redundância e base efetiva. O SfM detecta, corresponde, ajusta e densifica. Sem georreferenciamento, o modelo fica deslocado e com domo. Os GCPs amarram, e os checkpoints provam."

**[TELA]** Slide 18 — encerramento.

> "Eu disse que o georreferenciamento direto usa RTK ou PPK, com exatidão de centímetros. Ficou faltando ver de onde vêm os metros de erro do GNSS comum, como o RTK chega ao centímetro e como se prova, com números, que um produto atende ao padrão brasileiro. Na próxima aula a gente abre a caixa-preta do GNSS. Obrigado pela companhia, e eu espero você na Aula 6."

---

## Roteiro da Videoaula 6 — "O drone dizia 'FIX', mas a obra inteira estava 1,5 metro ao lado: o que o GNSS não te conta"

**Aula 6 — Posicionamento por GNSS e precisão dos produtos cartográficos**

**Duração-alvo:** cerca de 18:30 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:50)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo. A gente continua a unidade com a aula de posicionamento por GNSS e precisão dos produtos cartográficos. Na aula passada, a gente viu que o modelo fotogramétrico precisa ser amarrado ao terreno, por pontos de controle ou pela posição exata de cada foto. Em todos os casos, quem mede essas posições é o GNSS, seja no bastão do topógrafo, na base do canteiro ou no próprio drone. Pelo sumário, a gente sai de um problema, entende como o GNSS mede, de onde vêm os erros e como o RTK e o PPK chegam ao centímetro. Depois a gente passa pelos referenciais e pelas altitudes e fecha provando a exatidão com números. A referência da aula é o livro do professor João Galera Monico, Posicionamento pelo GNSS, da bibliografia da disciplina."

**[TELA]** Slide 3 — ortomosaico perfeito sobre o projeto, deslocado: "FIX o voo inteiro".

> "O problema de hoje é um caso de obra. O drone com RTK mostrou FIX o voo inteiro. FIX é o aviso de que a solução está no centímetro, e daqui a pouco a gente vê de onde ele vem. O ortomosaico, aquela imagem única montada com as fotos do voo, ficou impecável, e as distâncias medidas nele batiam com a trena. Só que, quando a equipe sobrepôs o projeto, a obra inteira estava um metro e meio ao lado e quase três metros acima do lugar. O que aconteceu? A base GNSS tinha sido instalada num ponto cujas coordenadas vieram do próprio receptor, em modo autônomo. O levantamento era preciso e, ao mesmo tempo, inexato. Parece contradição, né? No fim da aula, você vai saber explicar esse resultado e também evitar que ele aconteça."

### 2. Como o GNSS mede posição (1:50 – 4:00)

**[TELA]** Slide 4 — as constelações: GPS, GLONASS, Galileo e BeiDou; foto da constelação GPS.

> "GNSS é o nome genérico dos sistemas de navegação por satélite. O GPS, americano, é o mais conhecido, mas hoje um receptor de obra usa também o GLONASS, russo, o Galileo, europeu, e o BeiDou, chinês. O receptor usa todos porque mais satélites no céu significam mais chance de boa geometria, o que faz muita diferença num canteiro cheio de obstruções."

**[TELA]** Slide 5 — pseudodistância: ρ = c · Δt e os 4 satélites.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre com "Erro do relógio do receptor δt" em 1,00 µs. Na fala "um erro de um microssegundo", apontar "Erro na distância c · δt: 300 m" e "Em quilômetros: 0,30 km" (a barra "c · δt" mostra 300 m). Não é preciso mexer no controle: o valor inicial já é o da fala.
2. Na fala "pelo menos quatro satélites", apontar a linha "Incógnitas: X, Y, Z e o relógio: 4 satélites, no mínimo".

> "E como o receptor mede posição? Cada satélite transmite a hora de um relógio atômico e a sua órbita. O receptor mede quanto tempo o sinal levou para chegar e multiplica pela velocidade da luz. É a mesma ideia de estimar a distância de uma tempestade pelo tempo que o trovão demora. O resultado se chama pseudodistância, e o pseudo vem do fato de que o relógio do receptor é barato e não está sincronizado com o dos satélites. Esse detalhe pesa, porque um erro de um microssegundo, um milionésimo de segundo, vezes 300 mil quilômetros por segundo, dá 300 metros. Por isso a gente precisa de pelo menos quatro satélites, já que são três incógnitas de posição, X, Y e Z, e uma quarta, o erro do relógio do receptor."

> "Existe uma segunda medida, que é a que leva ao centímetro, a fase da onda portadora. A portadora é a onda de rádio que carrega o sinal do satélite. O comprimento de onda dela é de uns 19 centímetros, e o receptor geodésico mede a fração de ciclo com resolução de milímetros. É como ter uma régua finíssima, mas sem os números marcados, porque o receptor não sabe quantos ciclos inteiros cabem entre o satélite e a antena. Esse número inteiro desconhecido é a ambiguidade. Guarde essa palavra, porque ela volta daqui a pouco. Antes, de onde vêm os erros?"

### 3. Fontes de erro e geometria (4:00 – 6:30)

**[TELA]** Slide 6 — as fontes de erro: órbita e relógio, ionosfera, troposfera, multicaminho, receptor e antena.

> "No posicionamento autônomo, que é um receptor sozinho, como o do celular e o de navegação do drone, vários erros se somam. Entram os erros de órbita e de relógio dos satélites. Entra o atraso na ionosfera, a camada ionizada da atmosfera, que em geral é o maior de todos, e o atraso na troposfera, por causa da umidade e da pressão. Há também o multicaminho, que é o sinal chegando refletido numa parede, numa estrutura metálica, numa máquina ou na água, depois de percorrer um caminho maior, como um eco. E, por fim, vêm o ruído e o centro de fase da antena do receptor."

**[TELA]** Slide 7 — interativo: o céu simulado com satélites e o PDOP; agrupe os satélites quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com o botão "Bem espalhados" aceso e "Erro de cada pseudodistância" em 2,0 m. Na fala "o PDOP fica perto de 2", apontar "PDOP = 2,0".
2. Na fala "Agora eu agrupo os satélites num canto", clicar em "Agrupados (ao lado de um prédio)": os satélites migram para um lado, metade do céu fica cinza ("céu bloqueado pelo prédio") e o resultado passa a "PDOP = 7,8" (σ ≈ 15,6 m).
3. Na fala "Com PDOP 2 e erro de 2 metros", clicar de volta em "Bem espalhados" e apontar "σposição ≈ 2,0 × 2,0 m = 4,0 m". O controle de erro fica em 2,0 m.

> "A geometria dos satélites multiplica todos esses erros. O desvio da posição é, aproximadamente, o PDOP vezes o erro de cada pseudodistância. PDOP é a diluição da precisão, um número que diz se os satélites estão bem ou mal distribuídos no céu. Neste céu simulado, com os satélites bem espalhados, o PDOP fica perto de 2. Agora eu agrupo os satélites num canto, como acontece ao lado de um prédio alto, e o PDOP vai a quase 8. É a mesma lógica dos raios da aula passada, em que referências todas do mesmo lado se cruzam mal. Com PDOP 2 e erro de 2 metros por pseudodistância, a posição autônoma erra uns 4 metros. Por isso o GNSS de navegação do drone serve para voar, mas não para medir."

**[TELA]** Slide 8 — dois cuidados brasileiros: a anomalia equatorial e o canteiro como ambiente de multicaminho.

> "Dois cuidados valem para o Brasil e para o canteiro. O primeiro é que o Brasil fica sob a chamada anomalia equatorial de ionização. Em períodos de alta atividade solar, a cintilação ionosférica, principalmente entre o pôr do sol e a madrugada, faz o receptor perder satélites e perder a solução RTK. Quem já tentou levantar à noite no Nordeste ou no Centro-Oeste conhece. O segundo cuidado é que o canteiro é um ambiente de multicaminho e de obstrução, com grua, fachada, fôrma metálica e contêiner. Para reduzir esse efeito, use máscara de elevação, de 10 a 15 graus, para descartar satélites muito baixos, e instale a base longe de superfícies refletoras, com céu aberto. Mas, com tanto erro, como alguém chega ao centímetro?"

### 4. Posicionamento relativo: RTK e PPK (6:30 – 11:00)

**[TELA]** Slide 9 — FIX × FLOAT e a calculadora 8 mm + 1 ppm (precisão do RTK × distância à base).

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre com "Distância do rover à base" em 12 km. O primeiro parágrafo é dito sem mexer no controle.
2. Na fala "8 milímetros mais 1 ppm na horizontal e 15 milímetros mais 1 ppm na vertical", arrastar "Distância do rover à base" até 0 km: "Horizontal: 8 mm + 1 ppm: 8 mm" e "Vertical: 15 mm + 1 ppm: 15 mm".
3. Na fala "A 12 quilômetros da base", arrastar de volta até 12 km: 20 mm na horizontal e 27 mm na vertical, como nas barras "Horizontal" e "Vertical".

> "Os erros de órbita, relógio e atmosfera são quase iguais para dois receptores próximos. Então eu coloco uma base em coordenadas conhecidas e um rover observando os mesmos satélites. O rover é o receptor móvel, que é o drone ou o bastão do topógrafo. Quando o software faz as diferenças entre as observações, a maior parte dos erros se cancela. É como pesar duas coisas numa balança com o mesmo defeito. Cada peso sai errado, mas a diferença entre eles sai certa. Com os erros cancelados, o software consegue resolver aquela ambiguidade da fase. Quando resolve, a solução é fixa, o FIX, de centímetros. Quando não resolve, a solução é flutuante, FLOAT, de decímetros. Levantamento de engenharia se faz com FIX."

> "A precisão piora com a distância à base, porque os erros vão ficando menos parecidos. As fichas técnicas expressam essa perda como, por exemplo, 8 milímetros mais 1 ppm na horizontal e 15 milímetros mais 1 ppm na vertical. Ppm é parte por milhão, ou seja, um ppm é um milímetro por quilômetro. A 12 quilômetros da base, a conta é 8 mais 12, que dá 20 milímetros na horizontal, e 15 mais 12, que dá 27 na vertical."

**[TELA]** Slide 10 — RTK × PPK: rádio e NTRIP, RBMC-IP, RBMC e reprocessamento.

> "Existem dois jeitos de usar o posicionamento relativo. No RTK, sigla em inglês para cinemático em tempo real, as correções chegam durante o voo, por rádio de uma base local ou pela internet, pelo protocolo NTRIP, de uma rede de estações. O IBGE oferece a RBMC-IP, que transmite dados de estações da Rede Brasileira de Monitoramento Contínuo em tempo real. A vantagem do RTK é saber na hora se está tudo certo, e a limitação é depender do enlace, a ligação de dados, funcionando o tempo todo."

> "No PPK, o cinemático pós-processado, o drone só grava os dados brutos, e a correção é calculada depois, no escritório, com os dados de uma base local ou de uma estação da RBMC. O PPK não depende de enlace durante o voo e permite reprocessar se algo der errado. O cuidado é que as estações da RBMC podem estar a dezenas de quilômetros da obra, e o erro cresce com a distância. Para drone, uma base no canteiro costuma ser a melhor opção, e é na base que está o problema do nosso caso."

**[TELA]** Slide 11 — interativo: o erro da base desloca todo o levantamento; mova a base quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com "Erro na coordenada da base" em 0,0 m: o chip diz "Base em coordenada correta: levantamento sobre o projeto" e "Distância interna: 20,00 m (não muda)".
2. Na fala "Se eu desloco a coordenada da base em um metro e meio", arrastar "Erro na coordenada da base" até 1,5 m. O levantamento inteiro (em azul) sai de cima do projeto, e o chip passa a "Todos os pontos deslocados 1,5 m, na mesma direção".
3. Na fala "as distâncias internas continuam perfeitas", apontar o chip "Distância interna: 20,00 m (não muda)". Deixar em 1,5 m até o fim do slide.

> "Agora dá para explicar o que aconteceu naquela obra. No posicionamento relativo, o rover é calculado em relação à base. Na tela estão a base, os pontos do levantamento e a distância entre eles. Se eu desloco a coordenada da base em um metro e meio, todos os pontos se deslocam junto, um metro e meio. A forma não muda, e as distâncias internas continuam perfeitas, por isso o ortomosaico batia com a trena. É como desenhar uma planta caprichada e colar no lugar errado da folha. O erro da base vira erro de todo o levantamento. Então a coordenada da base tem que vir de um vértice conhecido, de pós-processamento com a RBMC ou do IBGE-PPP. O IBGE-PPP é o serviço gratuito de posicionamento por ponto preciso do IBGE, que, com algumas horas de rastreio, entrega coordenadas de centímetros. A coordenada da base nunca pode vir do modo autônomo."

> "No drone, o RTK tem mais dois cuidados, e sem eles o georreferenciamento direto engana. O primeiro é o sincronismo, ou seja, a posição tem que ser a do instante exato da foto. Um atraso de 20 milissegundos, a 6 metros por segundo, desloca a foto 12 centímetros, mais de seis vezes o nosso GSD. O segundo é o braço de alavanca. A antena fica em cima do drone e a câmera, embaixo, e essa distância, combinada com a inclinação do drone, precisa ser descontada. Drones de mapeamento fazem esse desconto de fábrica, e adaptações caseiras nem sempre fazem. Por isso, mesmo com RTK, os checkpoints, aqueles pontos de verificação da aula passada, continuam obrigatórios."

### 5. Referenciais, projeção e altitudes (11:00 – 13:10)

**[TELA]** Slide 12 — SIRGAS2000, UTM e o fator de escala.

> "Coordenada certa também precisa estar no referencial certo. O sistema geodésico oficial do Brasil é o SIRGAS2000. Para trabalhar em planta, em metros, a gente usa em geral a projeção UTM, que representa a superfície curva da Terra num plano, e no Sudeste, por exemplo, o fuso é o 23 Sul. Um detalhe pega muito engenheiro, que é o fator de escala de 0,9996 da UTM no meridiano central. Um quilômetro medido no terreno aparece como 999,6 metros na planta, ou seja, quarenta centímetros de diferença por quilômetro. Por isso, em obras extensas, como rodovias e loteamentos grandes, a gente usa um sistema topográfico local, como o da norma NBR 14166."

**[TELA]** Slide 13 — altura elipsoidal × altitude: o elipsoide, o geoide e a ondulação N; mapa das ondulações do geoide.

> "A altitude é onde acontece a maior confusão. O GNSS entrega a altura elipsoidal, h, medida sobre o elipsoide, uma superfície matemática lisa. O projeto usa a altitude ligada ao nível médio do mar, H. A diferença entre as duas é a ondulação geoidal, N, de modo que H é aproximadamente h menos N. No mapa, você vê que o geoide, a superfície associada ao nível médio do mar, sobe e desce dezenas de metros em relação ao elipsoide. No Brasil, a ondulação é obtida dos modelos do IBGE, como o MAPGEO2015 e o hgeoHNOR2020."

> "Eu faço um exemplo, para a conta não ficar no ar. Um checkpoint tem altura elipsoidal de 742,35 metros, e a ondulação no local é de menos 5,20 metros, um valor ilustrativo. A altitude é 742,35 menos menos 5,20, e como menos com menos dá mais, o resultado é 747,55 metros. Se alguém comparar a altura elipsoidal com o projeto, vai achar um 'erro' de mais de 5 metros que não existe. Muitos aplicativos de drone gravam altura elipsoidal ou referida a um modelo global, então confira sempre o referencial vertical antes de comparar com o projeto. Com tudo no lugar, falta a pergunta final. Como provar que o produto é bom?"

### 6. Precisão, exatidão e RMSE (13:10 – 14:30)

**[TELA]** Slide 14 — precisão × exatidão; RMSE e média dos resíduos.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com "Viés somado a todos os pontos" em 0,0 cm: cinco barras (CP1 a CP5) dentro da faixa verde de ±5 cm, "Média dos Δz: 0,34 cm", "RMSEz: 2,56 cm" e "Especificação RMSEz ≤ 5 cm: atende". O primeiro parágrafo é dito sem mexer no controle.
2. Na fala "Mas não pare no RMSE, calcule também a média dos resíduos", arrastar "Viés somado a todos os pontos" até +5,0 cm. As barras sobem juntas, a linha amarela da média vai a 5,34 cm, o RMSEz a 5,91 cm e a especificação passa a "não atende".
3. Na fala "é a média que denuncia o viés", apontar a linha amarela "média" e mostrar que ela ficou quase do tamanho do RMSE (5,34 × 5,91 cm): é a "assinatura de erro sistemático" da fala. Deixar em +5,0 cm até o fim do slide.

> "Antes da conta, eu separo duas palavras que muita gente usa como sinônimos e que não são. Precisão é a dispersão de medidas repetidas, e exatidão é a proximidade do valor verdadeiro. Num alvo de dardos, precisão é acertar todos os dardos juntinhos, e exatidão é acertar perto do centro. A obra do nosso caso é o extremo, com dispersão de centímetros e erro de metros, ou seja, dardos juntinhos e longe do centro. Para avaliar a exatidão, a gente usa pontos de verificação independentes, medidos com um método várias vezes mais exato que o produto."

> "Com esses pontos a gente calcula o RMSE, a raiz do erro médio quadrático. Para cada ponto, eu faço modelo menos campo, elevo ao quadrado, tiro a média e depois a raiz. Na horizontal, combino x e y. Mas não pare no RMSE, calcule também a média dos resíduos. O RMSE soma a dispersão e o viés, que é o erro sempre para o mesmo lado, e é a média que denuncia o viés. Na obra do nosso caso, o RMSE seria de quase três metros, e a média, praticamente igual. Média quase igual ao RMSE é assinatura de erro sistemático."

### 7. PEC-PCD e o exemplo dos cinco checkpoints (14:30 – 17:10)

**[TELA]** Slide 15 — PEC-PCD: Decreto 89.817/1984, ET-CQDG, classes A a D, PEC e EP.

> "No Brasil, produtos cartográficos são classificados pelo PEC-PCD, o Padrão de Exatidão Cartográfica dos Produtos Cartográficos Digitais. A base legal é o Decreto 89.817, de 1984, e a especificação técnica de controle de qualidade do Exército, a ET-CQDG. Para cada escala e cada classe, de A a D, há dois limites. Noventa por cento dos pontos devem ter erro até o PEC, e o erro-padrão, que é o RMSE, deve ficar até o EP. Na planimetria, a Classe A tem PEC de 0,28 milímetro e EP de 0,17 milímetro na escala da carta. Na altimetria, a Classe A tem PEC de 0,27 e EP de um sexto da equidistância das curvas de nível, que é o desnível entre uma curva e a seguinte. Para comparar, o padrão americano, da ASPRS, na edição de 2023, reporta pelo próprio RMSE e pede no mínimo 30 checkpoints para a avaliação completa."

**[TELA]** Slide 16 — tabela dos cinco checkpoints e a classificação.

> "No exemplo, o voo da Aula 4, com GSD de 1,92 centímetro, RTK e 6 GCPs, foi conferido em 5 checkpoints independentes. Fazendo as contas, o RMSE em x dá 1,25 centímetro, e em y, 1,13. Na horizontal, a raiz de 1,25 ao quadrado mais 1,13 ao quadrado dá 1,69 centímetro, cerca de 0,9 GSD, menos de um pixel. Na vertical, os quadrados somam 32,65, e esse valor dividido por 5, com a raiz, dá 2,56 centímetros, cerca de 1,3 GSD. A média dos resíduos verticais é de mais 0,34 centímetro, praticamente zero, o que indica que não há viés."

> "Com esses resultados dá para classificar. Na escala 1 para 500, a Classe A planimétrica pede EP de 0,17 vezes 500, que dá 85 milímetros, e PEC de 140. Com 1,69 centímetro, o levantamento atende com folga. Na altimetria, a Classe A exige que o RMSE seja até um sexto da equidistância. Então eu faço a conta ao contrário, e a equidistância tem que ser pelo menos 6 vezes 2,56, ou seja, 15,4 centímetros. Arredondando para um valor usual, ficam curvas de nível de 20 centímetros. Com essas curvas, o EP é 3,3 e o PEC, 5,4 centímetros, e todos os resíduos ficam abaixo. Cinco pontos são ilustrativos, e a classificação formal segue o tamanho de amostra da especificação. Guarde esse número, 20 centímetros, porque ele volta na Aula 8, quando a gente gerar as curvas."

### 8. Atividade, síntese e prévia da Aula 7 (17:10 – 18:30)

**[TELA]** Slide 17 — atividade prática e pontos-chave.

> "Agora é com você. No portal do IBGE, baixe os dados de um dia de uma estação da RBMC próxima da sua cidade e submeta uma hora desses dados ao IBGE-PPP. Compare a coordenada que voltar com a coordenada oficial da estação. Depois, consulte a ondulação geoidal no MAPGEO2015 para o mesmo ponto e converta a altura elipsoidal em altitude. Você vai fazer, com dado real, a mesma conta do nosso exemplo."

> "Para levar da aula, o GNSS mede pseudodistâncias e fase. Os erros, multiplicados pelo PDOP, deixam o modo autônomo em metros. O posicionamento relativo, com RTK ou PPK e solução fixa, chega ao centímetro. O erro da base desloca tudo. Altitude não é altura elipsoidal. E a exatidão se prova com RMSE e média nos checkpoints, classificada pelo PEC-PCD."

**[TELA]** Slide 18 — encerramento.

> "Com o modelo no lugar certo e a exatidão provada, chegou a hora de colher os produtos. Na próxima aula a gente vê ortomosaico, MDS, MDT, nuvem de pontos e o laser que enxerga o chão debaixo da mata. Obrigado pela companhia, e eu espero você na Aula 7."

---

## Roteiro da Videoaula 7 — "Uma foto aérea não é um mapa: ortomosaico, MDS, MDT e o laser que enxerga o chão sob a mata"

**Aula 7 — Ortomosaicos, modelos digitais de superfície e nuvens de pontos**

**Duração-alvo:** cerca de 17:30 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:30)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo. A gente continua a unidade com a aula de ortomosaicos, modelos digitais de superfície e nuvens de pontos. Nas duas últimas aulas, a gente transformou centenas de fotos num modelo 3D, amarrado ao terreno, com a exatidão provada nos checkpoints, os pontos de verificação. Hoje a gente colhe os produtos desse trabalho. Pelo sumário, a gente sai de um problema, conhece os quatro produtos que saem do processamento e entende o que cada um representa. Depois passa pelo LiDAR e termina abrindo e analisando tudo isso num software livre, o QGIS."

**[TELA]** Slide 3 — os três pedidos: área executada, pilha de brita e encosta com mata.

> "O problema de hoje acontece numa segunda-feira na obra, quando três pedidos chegam ao mesmo tempo. O planejamento quer a área de laje e de pavimento executada no mês. A área de suprimentos quer o volume da pilha de brita. E a projetista do acesso quer o terreno natural de uma encosta coberta de mata, só que a fotogrametria da semana passada só viu a copa das árvores. Os três dizem a mesma frase: 'me manda o levantamento do drone'. Mas qual produto? É como chegar à farmácia pedindo 'um remédio', já que a resposta depende do que você quer tratar. No fim da aula, você vai ter a resposta para cada um dos três."

### 2. Os quatro produtos e a nuvem de pontos (1:30 – 3:30)

**[TELA]** Slide 4 — galeria: nuvem de pontos, ortomosaico, MDS e MDT.

> "Da nuvem densa da Aula 5 saem quatro produtos principais, que são a nuvem de pontos, o ortomosaico, o MDS e o MDT. Cada um responde a uma pergunta diferente. A nuvem responde 'onde está cada coisa, em 3D?'. O ortomosaico responde 'onde está e quanto mede, em planta?'. E o MDS e o MDT, que são os modelos de cotas, respondem 'qual é a cota, e a cota de quê?'. Essa última parte, a do 'de quê', é a que mais dá problema. Usar o produto errado é a fonte mais comum de erro de medição que eu conheço. Eu passo por um produto de cada vez."

**[TELA]** Slide 5 — nuvem de pontos: X, Y, Z e cor, formato LAS/LAZ e as classes.

> "A nuvem de pontos é um conjunto de milhões de pontos, cada um com coordenadas X, Y e Z e, na fotogrametria, com a cor do pixel de onde veio. Quando você gira a nuvem na tela, ela parece uma maquete fotográfica feita de grãos de areia coloridos. A densidade típica de uma nuvem fotogramétrica é de centenas de pontos por metro quadrado e depende do GSD, o tamanho do pixel no terreno, que você escolheu no planejamento."

> "O formato-padrão é o LAS, ou o LAZ, que é o mesmo arquivo compactado. Esse formato tem um campo com a classe de cada ponto, uma etiqueta que diz o que aquele ponto é. A classe 2 é solo, as classes de 3 a 5 são vegetação baixa, média e alta, a 6 é edificação, a 7 é ruído e a 9 é água. É essa classificação que vai permitir separar o terreno de tudo o que está em cima dele. Com a nuvem, você mede distâncias e alturas e extrai perfis e seções transversais. O segundo produto começa com uma pegadinha."

### 3. Por que a foto não é mapa: o ortomosaico (3:30 – 6:10)

**[TELA]** Slide 6 — simulação: vista lateral e vista de cima do deslocamento devido ao relevo; clique em Ortorretificar quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com "Altura do prédio" em 30 m e "Distância ao centro da foto" em 40 m. Na fala "uns 17 metros no terreno", apontar "Topo projetado 17,1 m para fora da base" e a linha "Δ = x · h / (H − h) = 40 × 30 / (100 − 30)".
2. Na fala "Se eu levo o prédio para o nadir", arrastar "Distância ao centro da foto" até 0 m: "Topo projetado 0,0 m".
3. Na fala "se eu afasto e aumento a altura do prédio", arrastar "Distância ao centro da foto" até 60 m e "Altura do prédio" até 40 m: "Topo projetado 40,0 m".
4. Na fala "Volto para o nosso prédio", voltar "Altura do prédio" a 30 m e "Distância ao centro da foto" a 40 m (17,1 m de novo).
5. Na fala "Agora eu clico em Ortorretificar", clicar em "Ortorretificar": o raio verde desce reto, o resultado cai a "0,0 m" e a linha de baixo acrescenta "ortorretificado: δ = 0".

> "Uma foto aérea vertical é um mapa? Não é. À esquerda está a vista lateral, com a câmera a 100 metros de altura e um prédio de 30 metros, a 40 metros do nadir, que é o ponto bem embaixo da câmera. A câmera fotografa em perspectiva central, ou seja, todos os raios passam pelo centro da lente. O raio azul vai até a base do prédio. O raio vermelho passa pelo topo e, prolongado até o chão, cai mais longe. Na foto, o telhado aparece deslocado para fora, como se o prédio estivesse tombando. A fórmula desse deslocamento está na tela, é R vezes h, dividido por H menos h. Quarenta vezes 30, dividido por 70, dá uns 17 metros no terreno. Esse é o deslocamento devido ao relevo."

> "Se eu levo o prédio para o nadir, o deslocamento vai a zero, porque, visto bem de cima, a gente só enxerga o telhado. Se eu afasto e aumento a altura do prédio, o deslocamento cresce, e com 40 metros de altura, a 60 metros do nadir, o topo vai parar 40 metros para fora da base. Volto para o nosso prédio, de 30 metros, a 40 do nadir. O efeito vale para morro, talude, pilha e tudo o que tem altura. Para corrigir, agora eu clico em Ortorretificar. O software usa o modelo de superfície para reprojetar cada ponto como se fosse visto na vertical. O raio verde desce reto, e o telhado volta para cima da base."

**[TELA]** Slide 7 — foto: ortofoto de uma obra ao redor de uma estação ferroviária: "A foto que vira mapa".

> "O ortomosaico é o mosaico das fotos ortorretificadas, costuradas numa imagem só, com escala constante. É a foto que virou mapa. Nele, você mede distâncias e áreas como mediria numa planta, confere a locação de uma fundação e sobrepõe o projeto em CAD ou BIM. Esta ortofoto é de uma obra ao redor de uma estação ferroviária, na Alemanha, e dá para ler as plataformas, os estacionamentos e as áreas de terra em execução. Para medir avanço físico, como metros de pavimento, lajes e fachada, o ortomosaico é o produto preferido. Feito sobre o MDS, como nos softwares de drone, ele se aproxima de uma ortofoto verdadeira, mas as bordas de prédios e as copas podem sair borradas, porque ali o modelo de superfície é imperfeito. Só que ortomosaico é planta e não dá cota."

### 4. MDS × MDT, em 3D (6:10 – 8:30)

**[TELA]** Slide 8 — MDS × MDT: esquema em perfil com a linha da superfície e a do terreno.

> "Para a cota entram os dois produtos que mais causam confusão. O MDS, modelo digital de superfície, é a cota do primeiro obstáculo visto de cima, como telhados, copas, máquinas e pilhas. No esquema, é a linha vermelha por cima das casas. O MDT, modelo digital do terreno, é o solo nu, depois de filtrar o que não é terreno, e no esquema é a linha azul, por baixo das casas. Para guardar, o MDS é um lençol jogado por cima de tudo, e o MDT é o chão da sala depois que a gente tira os móveis. MDS menos MDT dá a altura dos objetos, o modelo normalizado. Os dois são rasters, ou seja, grades de cotas, em geral em GeoTIFF, com resolução de duas a cinco vezes o GSD."

**[TELA]** Slide 9 — cena 3D: o mesmo canteiro como cena real, nuvem, MDS, MDT e MDS − MDT; use os botões na ordem da fala.

Na tela (passo a passo do que clicar, na ordem):
1. A cena abre com o botão "Cena real" aceso (chip "Cena real: terreno, edifício, árvores, pilha e máquina") e gira sozinha. Apontar o edifício, as árvores, a pilha e a máquina na fala da descrição.
2. Na fala "Clico em Nuvem de pontos", clicar em "Nuvem de pontos" (chip "Nuvem de pontos: X, Y, Z + cor (14 mil pontos aqui)"); os rótulos da cena real somem.
3. Na fala "Agora MDS", clicar em "MDS" (chip "MDS: a primeira superfície vista de cima (cor = cota)"): o lençol colorido pela cota cobre prédio, copas e máquina.
4. Na fala "Clico em MDT", clicar em "MDT" (chip "MDT: só o solo, com a pilha"). Na fala "Mas a pilha ficou", arrastar para girar a cena até a pilha ficar de frente.
5. Na fala "E agora MDS menos MDT", clicar em "MDS − MDT" (chip "MDS − MDT: em vermelho, o que viraria volume falso"): prédio, copas e máquina em vermelho.

> "Na cena em 3D está um canteiro ilustrativo de 120 por 120 metros, com terreno ondulado, um edifício, um grupo de árvores, uma pilha de material e uma máquina. Clico em Nuvem de pontos e vejo o mesmo canteiro como milhares de pontos coloridos. Agora MDS, e o lençol aparece estendido sobre tudo, por cima do prédio, das copas e da máquina. Clico em MDT, e o prédio, as árvores e a máquina somem. Mas a pilha ficou, porque a pilha é material, é o que eu quero medir. Filtrar é decidir o que é terreno para a pergunta que você está fazendo, e nem tudo o que é alto sai. O OpenDroneMap faz essa filtragem com um filtro morfológico, e o Metashape, com uma classificação por ângulo e distância. Nos dois casos, vale conferir o resultado."

> "E agora MDS menos MDT. Tudo o que está em vermelho viraria volume falso se você usasse o MDS. Uma escavadeira parada em cima do corte no dia do voo, por exemplo, vira no MDS terra que ninguém escavou. Em terraplenagem com solo exposto, filtrar é fácil. Debaixo de mata densa é impossível, porque a câmera não vê o chão. E aí, como atender a projetista da encosta?"

### 5. LiDAR: o chão debaixo da mata (8:30 – 13:00)

**[TELA]** Slide 10 — animação de um pulso: sobre solo exposto e sobre uma árvore. Comece em "Sobre uma árvore"; clique em "Sobre solo exposto" quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com o botão "Sobre uma árvore" aceso. Na fala "Na animação, o pulso desce do drone", acompanhar o pulso descendo de "drone a 80 m" e apontar os três ecos no gráfico "Intensidade do eco × tempo de ida e volta": "copa" (413 ns → 62 m), "galho" (467 ns → 70 m) e "chão" (533 ns → 80 m).
2. Na fala "Sobre solo exposto, volta um eco só", clicar em "Sobre solo exposto": um único eco, "chão", e a legenda "1 retorno: R = c·Δt/2 = 3×10⁸ × 533 ns / 2 ≈ 80 m".
3. Na fala "O primeiro retorno descreve a superfície", clicar de volta em "Sobre uma árvore" para mostrar de novo o primeiro e o último eco.

> "Aí entra o LiDAR, que você conheceu como sensor na Aula 2. O LiDAR emite pulsos de laser e mede o tempo de ida e volta, e a distância é a velocidade da luz vezes o tempo, dividido por dois, porque o pulso vai e volta. Com o GNSS RTK ou PPK e uma unidade inercial de alta qualidade, que mede a inclinação do drone, cada pulso vira um ponto 3D. O que resolve a encosta é que o feixe chega lá embaixo com alguns centímetros de diâmetro. Na animação, o pulso desce do drone, a 80 metros, e encontra uma árvore. Parte da energia bate na copa e volta, e esse é o primeiro eco, a 62 metros. Outra parte passa por um vão entre as folhas e bate num galho, que dá o segundo eco. E uma parte chega ao chão, no último eco, a 80 metros, em 533 nanossegundos. Um pulso só gerou três retornos. Sobre solo exposto, volta um eco só."

> "O primeiro retorno descreve a superfície, ou seja, o MDS. O último, quando classificado como solo, permite o MDT debaixo da vegetação. Há um cuidado de vocabulário que derruba muita gente em prova. O laser não atravessa as folhas, ele passa pelos vãos entre elas, como o sol que chega ao chão da floresta em pequenas manchas de luz. Por isso mata muito fechada deixa poucos pontos no chão."

**[TELA]** Slide 11 — cena 3D: a encosta com mata varrida pelo laser; alterne entre último e primeiro retorno.

Na tela (passo a passo do que clicar, na ordem):
1. Ao entrar no slide, clicar em "Recomeçar voo", para os pontos começarem a se acumular do zero durante a fala "os pontos vão se acumulando" (o chip "Pontos" volta perto de zero e sobe). O botão "Último retorno (MDT)" já vem aceso, com o chip "Último retorno: terreno (MDT)".
2. Na fala "No modo último retorno", deixar "Último retorno (MDT)" aceso: copas transparentes e o terreno colorido pela cota. Arrastar para girar até a clareira aparecer.
3. Na fala "Agora, primeiro retorno", clicar em "Primeiro retorno (MDS)": o chip passa a "Primeiro retorno: copa (MDS)", a nuvem desenha a copa em verde e o contador "Pontos" fica maior, porque todo pulso tem um primeiro eco.

> "Em três dimensões, a cena é uma encosta coberta de árvores, com uma clareira no meio. O drone emite um leque de feixes, uns 35 graus para cada lado, e os pontos vão se acumulando. No modo último retorno, as árvores ficam transparentes e aparece o terreno natural, colorido pela cota, com menos pontos sob as copas mais fechadas. O contador de pontos, no canto, cresce mais devagar no último retorno, porque só uma parte dos pulsos acha um vão até o chão. Agora, primeiro retorno, e a nuvem desenha a copa, em verde, que é o que a fotogrametria teria visto. O primeiro retorno mostra a mata, e o último mostra o chão onde a obra vai passar."

**[TELA]** Slide 12 — calculadora: largura da faixa, densidade e erro na borda; nuvem LiDAR real de edificações.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre já com os valores da fala: "Taxa de pulsos" 240 kHz, "Campo de visão" 70°, "Altura de voo" 80 m, "Velocidade" 8 m/s e "Erro de atitude da IMU" 0,05°. Não mexer nos controles.
2. Na fala "a faixa dá uns 112 metros e a densidade, uns 268 pontos por metro quadrado", apontar "Faixa W = 2H · tan(FOV/2): 112 m" e "Densidade ρ ≈ PRR / (v · W): 268 pontos/m²".
3. Na fala "na borda da faixa, a uns 97,7 metros", apontar "Distância na borda R = H / cos(FOV/2): 97,7 m" e "Erro na borda R · δθ: 8,5 cm", e as barras "Erro no nadir (H · δθ)" (7,0 cm) e "Erro na borda (R · δθ)" (8,5 cm).
4. No segundo parágrafo, apontar a foto da nuvem LiDAR real ao lado.

> "E quantos pontos por metro quadrado? A densidade é a taxa de pulsos dividida pela velocidade vezes a largura da faixa, e a largura é duas vezes a altura vezes a tangente da metade do campo de visão. Eu uso 240 quilohertz, ou seja, 240 mil pulsos por segundo, campo de 70 graus, 80 metros e 8 metros por segundo. Com esses valores, a faixa dá uns 112 metros e a densidade, uns 268 pontos por metro quadrado, numa passada. A exatidão depende da trajetória. Na borda da faixa, a uns 97,7 metros, um erro de atitude de só cinco centésimos de grau desloca o ponto em 8,5 centímetros. Por isso o LiDAR embarcado exige uma IMU, a unidade inercial, que é cara. A conferência é a mesma da Aula 6, com checkpoints e RMSE."

> "Depois do voo, a nuvem LiDAR também precisa ser processada. Primeiro, a trajetória é calculada com o GNSS em PPK e a IMU. Depois, as faixas sobrepostas são ajustadas entre si, para que um telhado medido em duas passadas não apareça duplicado, com alguns centímetros de diferença. Por fim vem a classificação, em que o software separa o solo, a vegetação e as edificações, usando aquelas classes do formato LAS. Debaixo da mata, vale conferir a classificação em alguns perfis, porque um tronco caído ou uma pedra grande pode ser confundido com o chão."

**[TELA]** Slide 13 — tabela LiDAR × fotogrametria.

> "Então LiDAR é sempre melhor? Não. Em solo sob vegetação e em superfície sem textura, o LiDAR leva vantagem. Cor e ortomosaico só a fotogrametria entrega, a menos que o LiDAR tenha uma câmera auxiliar. O custo do LiDAR é bem mais alto, e para terraplenagem em solo exposto a fotogrametria costuma bastar. A escolha sai do problema que você precisa resolver. Com os produtos na mão, falta um lugar para abrir tudo isso."

### 6. Abrindo os produtos no QGIS (13:00 – 15:10)

**[TELA]** Slide 14 — tela do QGIS com um MDT em tons de cinza (interface em alemão).

> "A ementa sugere o QGIS, que é livre e roda em qualquer computador. O QGIS abre, no mesmo projeto, o ortomosaico e o MDS ou MDT como camadas raster, e a nuvem LAS ou LAZ como camada de nuvem de pontos, inclusive em 3D. O fluxo básico tem cinco passos. O primeiro é definir o sistema de referência do projeto, por exemplo SIRGAS 2000, UTM 23 Sul. O segundo é aplicar o sombreamento, o hillshade, ao MDT. Na tela, o MDT está só em tons de cinza, mais claro onde é mais alto, e com o sombreamento, que simula a luz batendo de lado no terreno, o relevo fica fácil de ler. O terceiro é medir distâncias e áreas sobre o ortomosaico. O quarto é traçar perfis com a ferramenta de perfil de elevação. E o quinto é usar a calculadora raster para fazer o MDS menos o MDT."

> "Ortomosaico é arquivo grande. Os 12 hectares da Aula 4, com GSD de 1,92 centímetro, dão uns 325 milhões de pixels, cerca de 1 gigabyte sem compressão. Use GeoTIFF compactado e crie pirâmides, que são versões reduzidas da imagem para a navegação ficar leve. Senão o QGIS vai sofrer."

> "Antes de entregar qualquer produto, faça uma inspeção visual. No ortomosaico, procure as linhas de costura entre fotos que cortam um objeto ao meio, borrões nas bordas de prédios e manchas de reflexo em telhados e na água. No MDS, procure buracos e picos isolados, que são ruído. Na nuvem, gire a vista para o lado e veja se há uma 'camada fantasma' abaixo do terreno, sinal de pontos errados. Cinco minutos de inspeção evitam uma medição inteira contestada. Sobreponha sempre um ou dois checkpoints na tela, porque ver o alvo sobre a marca do ponto medido em campo é a confirmação mais simples de que o produto está no lugar."

### 7. Pausa para reflexão (15:10 – 16:20)

**[TELA]** Slide 15 — Pausa para reflexão: os três pedidos, que produto, que sensor e que cuidado.

> "Chegou a pausa para reflexão, e eu volto aos três pedidos do começo. Para cada um, decida qual produto entregar, com que sensor e qual cuidado de processamento é crítico. A área executada sai do ortomosaico, mas a de uma laje alta, na borda da foto, sofre o deslocamento devido ao relevo se a ortorretificação for ruim. O volume da pilha exige um MDT em que a pilha fica e a pá carregadeira sai. E na encosta, vale contratar um LiDAR, mais caro, ou basta a fotogrametria nas clareiras e uma topografia complementar?"

> "Pare o vídeo e responda, para cada caso, que erro custaria mais caro. Pode ser um erro de área de 2% na medição ou um volume de pilha superestimado por causa de uma máquina. Pode ser também um acesso projetado sobre um terreno que é, na verdade, a copa das árvores, com cortes e aterros completamente errados. O custo do erro define o produto e o sensor."

### 8. Atividade, síntese e prévia da Aula 8 (16:20 – 17:30)

**[TELA]** Slide 16 — atividade prática e pontos-chave.

> "Agora é com você. Baixe um conjunto de dados de exemplo já processado do OpenDroneMap, com ortomosaico, MDS e nuvem. No QGIS, defina o sistema de referência, meça a área de um telhado no ortomosaico, trace um perfil sobre o MDS e gere o MDS menos MDT com a calculadora raster. Que objetos aparecem no modelo normalizado? Compare com o que você viu em vermelho na nossa cena 3D."

> "Para levar da aula, nuvem, ortomosaico, MDS e MDT respondem a perguntas diferentes. O ortomosaico corrige o deslocamento devido ao relevo. MDS menos MDT dá a altura dos objetos, e filtrar depende da pergunta. O LiDAR, com múltiplos retornos, dá o MDT sob vegetação. E o QGIS junta tudo."

**[TELA]** Slide 17 — encerramento.

> "Hoje a gente foi das fotos aos produtos. Na próxima aula, esses produtos viram metros cúbicos, curvas de nível e a resposta à pergunta mais cara da obra, que é se o executado bate com o projeto. Obrigado pela companhia, e eu espero você na Aula 8."

---

## Roteiro da Videoaula 8 — "48.200 ou 46.900 m³? Quem tem razão na medição de terraplenagem por drone"

**Aula 8 — Cálculo de volumes, curvas de nível e comparação entre o projetado e o executado**

**Duração-alvo:** cerca de 18:40 (17 a 20 minutos).

### 1. Abertura (0:00 – 1:30)

**[TELA]** Slide 1 — capa; Slide 2 — sumário.

> "Bem-vinda e bem-vindo. Esta é a aula que fecha a Unidade 2, com cálculo de volumes, curvas de nível e comparação entre o projetado e o executado. Você já sabe transformar fotos num modelo georreferenciado, provar a exatidão com checkpoints e gerar ortomosaico, MDS, MDT e nuvem de pontos. Pelo sumário, hoje a gente sai de uma briga de medição, aprende a calcular volume, a ler curvas de nível e a comparar com o projeto, e fecha com o laboratório no simulador da Torre A. O volume é, de longe, o uso mais disputado do drone numa obra, e disputado no sentido literal, porque é com esse número que se paga a empreiteira."

**[TELA]** Slide 3 — foto aérea de grandes pilhas de material: "Empreiteira: 48.200 m³. Fiscalização: 46.900 m³. E a plataforma está no greide?"

> "O caso de hoje acontece no fim do mês, numa obra de terraplenagem. A empreiteira voa o drone e mede 48.200 metros cúbicos de corte. A fiscalização, com outro voo, encontra 46.900. São 1.300 metros cúbicos de diferença, algumas dezenas de milhares de reais na medição. Na mesma reunião, a projetista pergunta se a plataforma do galpão já está no greide, a cota final de projeto, dentro da tolerância. Fica a dúvida sobre quem errou. E como responder à projetista com segurança? No fim da aula, você vai ter argumentos de engenheiro para as duas perguntas. A gente começa pela conta do volume."

### 2. Volume entre duas superfícies (1:30 – 4:10)

**[TELA]** Slide 4 — volume como soma de prismas e as três superfícies de referência.

> "A ideia do cálculo de volume é dividir o terreno numa malha de células, como um tabuleiro, e, em cada célula, multiplicar a diferença de cota pela área. O volume é a soma de delta z vezes a área da célula. Na prática, o software faz essa soma com milhões de células, ou com prismas sobre uma triangulação. Contra o greide de projeto, onde o terreno está acima do greide, delta z é positivo e indica corte a executar. Onde o terreno está abaixo, indica aterro a executar. Contra o levantamento do mês anterior, a lógica se inverte. Onde o terreno baixou houve corte executado, e onde subiu, aterro executado. Corte e aterro se calculam separados, porque são serviços diferentes, com preços diferentes."

> "A conta é simples, e o que exige engenharia é escolher as duas superfícies. A referência pode ser o greide de projeto, quando você quer saber quanto ainda falta. Pode ser o levantamento anterior, quando você quer saber quanto se movimentou no mês, que é a base da medição de pagamento, e aí o delta z é anterior menos atual. Ou pode ser um plano de base, para o volume de uma pilha. Agora um exemplo com números."

**[TELA]** Slide 5 — malha interativa de oito células contra o greide.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com "Viés vertical do modelo" em 0 cm: as oito células em vermelho (corte) e azul (aterro), com o perfil de barras sobre a linha "greide de projeto", e o resultado "Corte: 435 m³ · Aterro: 145 m³" e "Variação do volume líquido: +0 m³". Na fala das oito diferenças, apontar as células uma a uma; na fala "435 metros cúbicos" e "145 metros cúbicos", apontar o resultado.
2. Deixar o controle em 0 cm durante todo o slide: o viés é demonstrado no slide 8.

> "Aqui está uma plataforma comparada ao greide numa malha de células de 10 por 10 metros, ou seja, 100 metros quadrados cada. São oito células, e as diferenças estão na tela: mais 1,40, mais 0,90, mais 0,35, menos 0,20, mais 1,10, mais 0,60, menos 0,45 e menos 0,80 metro. As células em vermelho são corte, e as azuis, aterro. O corte é a soma dos positivos, 4,35 metros, que vezes 100 dá 435 metros cúbicos. O aterro é a soma dos negativos, 1,45, que vezes 100 dá 145 metros cúbicos."

> "E o tamanho da célula importa? Importa. Célula grande demais suaviza o terreno e erra nas bordas de taludes e cristas. Célula pequena demais só multiplica o processamento sem ganhar exatidão, porque o modelo não é melhor do que o GSD e os checkpoints dizem. Na prática, os softwares usam a própria grade do MDT, com células de alguns centímetros, ou prismas sobre uma triangulação, que acompanham melhor as quebras do terreno. Para medição mensal, vale usar sempre o mesmo método, com a mesma resolução, nas duas superfícies. É como pesar sempre na mesma balança."

### 3. Pilhas, os três cuidados e o empolamento (4:10 – 5:50)

**[TELA]** Slide 6 — foto de pilhas num pátio de estocagem; três jeitos de definir a base da pilha.

> "Para uma pilha, a referência é a base, e a escolha da base muda o resultado. A base pode ser um plano horizontal pelo ponto mais baixo do pé da pilha, um plano inclinado ajustado aos pontos do pé ou uma superfície triangulada por esses pontos. Num pátio com caimento, cada escolha dá um volume diferente. Por isso a base da pilha também precisa ser combinada."

**[TELA]** Slide 7 — três cuidados: MDT, mesmo referencial e empolamento; calculadora de viagens.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre já com os valores da fala: "Volume de corte (in situ)" 435 m³, "Empolamento" 25% e "Capacidade do caminhão" 12 m³. O primeiro parágrafo é dito apontando a lista dos três cuidados.
2. Na fala "435 vezes 1,25, uns 543,8 metros cúbicos", apontar "Volume solto: 543,8 m³" e as barras "In situ (medido)" e "Solto (no caminhão)".
3. Na fala "número de viagens se arredonda para cima, ficam 46", apontar "Viagens (para cima): 46 viagens" e a nota "543,8 / 12 = 45,3 → 46 viagens". Não é preciso mexer nos controles.

> "Três cuidados valem para qualquer volume. O primeiro é usar o MDT, nunca o MDS, porque no MDS a máquina parada vira terra que ninguém escavou. O segundo é que as duas superfícies precisam estar no mesmo referencial, horizontal e vertical. Como a gente viu na Aula 6, se um levantamento usou altura elipsoidal e o outro altitude, a diferença inteira vira volume. O terceiro é o empolamento. O drone mede o volume no corte, in situ, com a terra ainda no lugar. Escavado, o solo se solta e ocupa mais espaço no caminhão. É como tirar a roupa bem dobrada da mala. A roupa é a mesma, mas solta ocupa mais espaço."

> "Na conta, se os 435 metros cúbicos de corte forem para o bota-fora, com 25% de empolamento, o volume solto é 435 vezes 1,25, uns 543,8 metros cúbicos. Com caminhões de 12, dá 45,3. Como número de viagens se arredonda para cima, ficam 46, porque ninguém manda um terço de caminhão. Quem orça o transporte pelo volume in situ erra o número de caminhões em quase um quarto."

### 4. Incerteza do volume (5:50 – 6:50)

**[TELA]** Slide 8 — calculadora δV ≈ A · δz; leve o viés a 3 cm na malha de oito células quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre com "Área" em 800 m² (a malha de oito células) e "Viés vertical do modelo δz" em 0 cm. O primeiro parágrafo é dito sem mexer nos controles.
2. Na fala "se eu ponho um viés de 3 centímetros", arrastar "Viés vertical do modelo δz" até 3 cm: "δV ≈ A · δz: 24 m³" e "Na malha de 8 células: 5,5 % do corte de 435 m³".
3. Na fala "Num pátio de 2 hectares", arrastar "Área" até 20.000 m², mantendo o viés em 3 cm: "δV ≈ A · δz: 600 m³" e "Em caminhões de 12 m³: 50 viagens".

> "Quem vai assinar uma medição precisa conhecer a incerteza do volume. Os erros aleatórios de cota, com uma célula um pouco mais alta e a vizinha um pouco mais baixa, tendem a se compensar numa área grande. Um viés, um erro sistemático que afeta o modelo inteiro, não se compensa. O viés vira volume diretamente, e delta V é aproximadamente a área vezes o viés. É uma camada fina de erro espalhada pelo terreno inteiro."

> "Na nossa malha, se eu ponho um viés de 3 centímetros, o volume líquido muda 800 metros quadrados vezes 0,03, ou seja, 24 metros cúbicos, uns 5,5% do corte. Parece pouco? Num pátio de 2 hectares, os mesmos 3 centímetros dão 600 metros cúbicos, uns 50 caminhões. Por isso, nos checkpoints, a média dos resíduos importa tanto quanto o RMSE."

### 5. Curvas de nível (6:50 – 9:20)

**[TELA]** Slide 9 — mapa topográfico com curvas de nível; curvas mestras e intermediárias.

> "O segundo produto da aula são as curvas de nível. Curva de nível é uma linha que une pontos de mesma altitude, como a marca que a água deixaria no terreno se o nível fosse subindo de degrau em degrau. As curvas são geradas a partir do MDT, com uma equidistância constante entre uma curva e a seguinte. A cada cinco curvas, uma é a mestra, mais grossa e cotada, para facilitar a leitura. A distância horizontal entre curvas diz a declividade, que é a equidistância dividida pela distância. Curvas próximas indicam terreno íngreme, e curvas afastadas, terreno suave. Por exemplo, duas curvas de meio metro separadas por 4 metros em planta dão 0,5 dividido por 4, ou seja, 12,5% de declividade."

**[TELA]** Slide 10 — interativo: o mesmo MDT com curvas de 0,10 m, 0,20 m e 0,50 m; ative a suavização quando a fala pedir.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com o botão "0,20 m" aceso: o chip diz "Eq = 0,20 m ≥ 15,4 cm: compatível com a Classe A" e "MDT bruto: ruído ≈ 2,6 cm". Apontar na fala "com curvas de 20 centímetros, o relevo aparece limpo".
2. Na fala "Agora eu baixo para 10 centímetros", clicar em "0,10 m": curvas serrilhadas e ilhas; o chip passa a "Eq = 0,10 m < 15,4 cm: desenha ruído".
3. Na fala "Eu ligo a suavização", clicar em "Suavizar MDT" (com "0,10 m" ainda aceso): as curvas ficam contínuas e o chip passa a "MDT suavizado: ruído ≈ 1,6 cm" (era 2,6 cm).
4. No último parágrafo (como se lê uma planta com curvas), clicar em "Suavizar MDT" de novo, para desligar, e em "0,20 m", voltando à leitura limpa.

> "E qual equidistância usar? A resposta vem da Aula 6. Na Classe A do PEC-PCD, o padrão brasileiro de exatidão, o RMSE vertical tem que ser no máximo um sexto da equidistância. Com o nosso RMSE de 2,56 centímetros, a equidistância precisa ser de pelo menos 15,4 centímetros, o que leva a curvas de 20. Na tela, com curvas de 20 centímetros, o relevo aparece limpo. Agora eu baixo para 10 centímetros. As curvas ficam serrilhadas, cheias de pequenas ilhas, e essas ilhas são ruído do modelo desenhado como se fosse terreno. Curva de nível com equidistância menor que a exatidão desenha ruído."

> "O segundo cuidado é que o MDT costuma ser suavizado antes de gerar as curvas. Eu ligo a suavização, e as curvas ficam contínuas, sem perder a forma do relevo. Só que suavizar demais apaga feições reais, como a crista de um talude, e esse ajuste é mais uma decisão de engenharia."

> "E como se lê uma planta com curvas? Curvas em V apontando para as cotas mais altas indicam um vale, por onde a água escoa, e curvas em V apontando para as mais baixas indicam uma crista. Curvas fechadas e concêntricas são um morro ou uma depressão. Para a obra, a drenagem provisória e o acesso das máquinas saem dessa leitura, e com o drone essa planta se atualiza todo mês. Com volume e curvas resolvidos, falta a pergunta da projetista."

### 6. Projetado × executado (9:20 – 11:30)

**[TELA]** Slide 11 — mapa de desvios: MDT − superfície de projeto, em cores divergentes.

Na tela (passo a passo do que clicar, na ordem):
1. O slide abre com "Tolerância" em 5,0 cm: a plataforma dividida em três trechos pelas linhas tracejadas e o resultado "Dentro: 36% · falta cortar: 64% · falta aterrar: 1%". Na fala "Verde… Vermelho… Azul", apontar uma área de cada cor (o azul é a mancha pequena à esquerda).
2. Não é preciso mexer no controle: a tolerância de 5 cm é a mesma do slide 12.

> "A plataforma está no greide? Para responder, eu subtraio a superfície de projeto do MDT levantado e obtenho o mapa de desvios, também chamado de mapa de corte e aterro. A leitura é pelas cores. Verde está dentro da tolerância. Vermelho está acima do greide, onde ainda falta cortar. Azul está abaixo, onde falta aterrar. Num relance, a equipe de campo sabe onde a motoniveladora precisa passar de novo."

> "Para estruturas, como um pilar, uma laje ou uma parede de contenção, a comparação é nuvem-modelo. Nela, a gente calcula a distância de cada ponto da nuvem à superfície do modelo de projeto, num programa como o CloudCompare, que é livre. Essa comparação leva à integração com o BIM, o modelo digital da construção, que você vai ver na Aula 14."

**[TELA]** Slide 12 — a regra de decisão: conforme, inconclusivo e não conforme; calculadora e tabela dos três trechos da plataforma.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre com "Desvio médio medido" em 7 cm, "Tolerância" em 5 cm e "Incerteza da medição" em 3 cm (é o trecho 2). O primeiro parágrafo é dito apontando a tabela ao lado; "Tolerância" e "Incerteza da medição" não mudam durante o slide.
2. Na fala "Trecho 1, desvio médio de 2 centímetros": arrastar "Desvio médio medido" até 2 cm (passo de 0,5). Aparecem "Desvio − incerteza: -1,0 cm", "Desvio + incerteza: 5,0 cm" e, em destaque, "Decisão: conforme"; a barra "Desvio + U" fica da altura da barra "Tolerância".
3. Na fala "Trecho 2, 7 centímetros": arrastar de volta até 7 cm: 4,0 cm e 10,0 cm, e "Decisão: inconclusivo: medir de novo".
4. Na fala "Trecho 3, 12 centímetros": arrastar até 12 cm: 9,0 cm e 15,0 cm, e "Decisão: não conforme: a máquina volta"; agora até a barra "Desvio − U" passa da "Tolerância".

> "O desvio medido tem incerteza. Por isso a regra de decisão defensável tem três saídas, e não duas. Se o desvio mais a incerteza fica dentro da tolerância, o trecho está conforme. Se o desvio menos a incerteza passa da tolerância, está não conforme. No meio fica o inconclusivo, e aí a gente mede de novo, com método mais exato. É o lance duvidoso do futebol, em que, em vez de decidir no grito, a gente pede para ver de novo."

> "Eu aplico a regra com tolerância da plataforma de 5 centímetros e incerteza de 3. São valores ilustrativos, porque a tolerância real vem do projeto, da especificação de serviço ou do contrato. No trecho 1, desvio médio de 2 centímetros, 2 mais 3 dá 5, que fica dentro, então está conforme. No trecho 2, 7 centímetros, 7 menos 3 dá 4, dentro, mas 7 mais 3 dá 10, fora, e o resultado é inconclusivo. Nesse caso a gente não aprova por pouco, mede de novo, com nivelamento ou estação total. No trecho 3, 12 centímetros, 12 menos 3 dá 9, fora mesmo descontando a incerteza. Está não conforme, e a máquina volta."

### 7. No QGIS e a medição de pagamento (11:30 – 14:10)

**[TELA]** Slide 13 — o fluxo no QGIS: calculadora raster, Volume de superfície raster, Contorno e perfil de elevação.

> "Tudo isso cabe no QGIS. A calculadora raster faz o delta z, que é MDT anterior menos MDT atual, para o que se movimentou no mês, ou MDT atual menos a superfície de projeto. Com uma rampa de cores divergente, esse delta z vira o mapa de desvios. O algoritmo Volume de superfície raster calcula corte e aterro em relação a um plano ou, somando as células do delta z, entre duas superfícies. O algoritmo Contorno, do GDAL, gera as curvas de nível, e o perfil de elevação traça as seções transversais. A superfície de projeto vem do software de projeto viário ou de terraplenagem, exportada como raster ou como triangulação."

> "Ficam três conselhos de quem já apanhou. O primeiro é manter as duas superfícies no mesmo sistema de referência e com a mesma resolução de célula, porque o QGIS reprojeta na tela, mas a calculadora raster precisa das grades alinhadas. O segundo é recortar as duas pelo mesmo polígono da frente de serviço, senão uma borda sem dados vira volume. O terceiro é guardar o polígono, as superfícies e os parâmetros junto com o relatório, para que qualquer pessoa consiga refazer a sua conta."

**[TELA]** Slide 14 — quem está certo? A diferença das duas medições comparada ao efeito do viés, e o que exigir no contrato.

Na tela (passo a passo do que clicar, na ordem):
1. A calculadora abre com os valores do gancho: "Área da frente" em 4 ha, "Viés vertical plausível" em 3 cm e "Diferença entre as medições" em 1.300 m³. Não é preciso mexer nos controles.
2. Na fala "A diferença é de 1.300 metros cúbicos, 2,8%": apontar "Diferença relativa: 2,8 %".
3. Na fala "ou seja, 1.200 metros cúbicos": apontar o número em destaque "Viés δz em A: 1.200 m³" e as barras "Diferença medida" (1.300 m³) e "Viés em um voo" (1.200 m³).
4. Na fala "uns 1.700 metros cúbicos": apontar "Dois voos (√2 · δV): 1.697 m³", a barra "Dois voos (√2)" e a linha "Leitura: cabe na incerteza: combine o método".
5. No segundo parágrafo, apontar a lista "O que exigir antes da 1ª medição", à esquerda.

> "Volto à briga do começo, de 48.200 contra 46.900, numa frente de 4 hectares. A diferença é de 1.300 metros cúbicos, 2,8%. Pela conta que você aprendeu, um viés de 3 centímetros em 4 hectares vale 40.000 vezes 0,03, ou seja, 1.200 metros cúbicos, praticamente toda a diferença. Além disso, são dois voos, cada um com o seu viés, e combinando os dois pela raiz da soma dos quadrados a diferença pode chegar a uns 1.700 metros cúbicos."

> "Então, quem está certo? Talvez ninguém esteja errado, porque os dois números podem estar dentro da incerteza. Nesse ponto a discussão deixa de ser técnica e vira contratual. O que exigir antes da primeira medição está na lista da tela. Ela começa pela mesma superfície de referência para as duas partes, que é o primitivo, levantado no início da obra. Pede MDT, e não MDS, e checkpoints independentes, com RMSE vertical e média dos resíduos no relatório. Pede também data e hora do voo, uma tolerância de volume acordada e um procedimento de arbitragem para quando a diferença passar dela. Pare o vídeo um minuto e pense em quem faria o voo de referência na sua obra. Sem método combinado, a medição acaba em discussão."

### 8. Laboratório: o voo desta semana no simulador da Torre A (14:10 – 16:40)

**[TELA]** Slide 15 — laboratório no simulador da obra Torre A, aberto na aba Drone e BIM (indicadores de avanço, tabela dos voos semanais e barras do avanço por serviço).

Na tela (passo a passo do que clicar, na ordem):
1. O simulador abre reiniciado na aba "Drone e BIM" (não é preciso clicar em "Iniciar": o voo não depende do relógio da obra). Na fala "Antes do voo desta semana", apontar os indicadores "Avanço medido: 38,7%", "Previsto (curva S): 45,0%", "Dito na reunião: 62%" e "IDP = VA/VP: 0,86", e, na tabela "Voos", a linha do topo: "09/11", "2,2 cm/px", "6", "2,9 cm", "44.600 m³", "38,7%" (ao lado do botão, o aviso "Último voo: 09/11.").
2. Na fala "Clico em Voar e processar o voo desta semana": clicar em "Voar e processar o voo desta semana". O simulador passa sozinho para a aba "Canteiro", e o ponto amarelo "drone" varre a planta em oito faixas, em cerca de 4 segundos. Esperar o ponto sumir.
3. Na fala "Volto à aba Drone e BIM": clicar na aba "Drone e BIM". A linha nova fica no topo da tabela: "16/11", "2,1 cm/px", "6", "2,3 cm", "46.900 m³", "40,8%"; o botão fica desabilitado e o aviso passa a "Voo de 16/11 processado: 46.900 m³ escavados (a planilha dizia 48.200)."
4. Na fala "o avanço medido sobe para 40,8%": apontar "Avanço medido: 40,8%", "VP · VA · CR (R$ mi): 9,00 · 8,15 · 8,60", "IDP = VA/VP: 0,91" e "IDC = VA/CR: 0,95"; descer até "Avanço físico ponderado" e mostrar as barras (executado / previsto): Fundações 100% / 100%, Estrutura 50% / 55%, Alvenaria 10% / 15% e Instalações 5% / 10%.

Atenção: o drone só avança enquanto a aba "Canteiro" está aberta; se voltar à aba "Drone e BIM" antes de ele sumir, o aviso fica em "Drone em voo (veja a aba Canteiro)…". O botão funciona uma vez: para repetir, clicar em "Reiniciar" ou sair do slide e voltar (o simulador reinicia sozinho, de novo com o último voo em 09/11).

> "A mesma conta aparece numa obra que acompanha a disciplina inteira, a Torre A, no simulador. Estou na aba Drone e BIM. Antes do voo desta semana, o último levantamento é o de 9 de novembro, com 44.600 metros cúbicos escavados e 38,7% de avanço medido. A curva S, aquela curva do avanço acumulado planejado que você viu na Aula 1, previa 45%. O IDP está em 0,86. O IDP é o índice de desempenho de prazo, o valor agregado dividido pelo valor planejado, e abaixo de 1 indica obra atrasada. O indicador em vermelho mostra que, na reunião, alguém disse que a obra estava com 62%."

> "Clico em Voar e processar o voo desta semana. O simulador me leva para a planta do canteiro, e o drone varre a obra em faixas paralelas, como no plano de voo da Aula 4. Volto à aba Drone e BIM. Apareceu uma linha nova no topo da tabela, a de 16 de novembro, com GSD de 2,1 centímetros por pixel, 6 pontos de controle e RMSE de 2,3 centímetros. O volume escavado é de 46.900 metros cúbicos. Os números coincidem com os do começo da aula, mas a situação aqui é outra. Na Torre A, os 48.200 não vieram de um segundo voo, vieram da planilha da obra."

> "Os dois números têm origens diferentes. Os 46.900 saem de um voo com data, GSD, pontos de controle e erro conhecidos, então dá para refazer a conta e auditar. A planilha preenchida de memória não tem nada disso. Com o voo, o avanço medido sobe para 40,8%. O valor agregado, que é o valor orçado do que já foi executado, vai a 8,15 milhões de reais, e o IDP melhora para 0,91. O índice ainda está abaixo de 1 e a obra continua atrasada, só que agora a gente sabe quanto, e com que exatidão. O IDC, o índice de desempenho de custo, que é o valor agregado dividido pelo custo real, está em 0,95, ou seja, cada real gasto agregou 95 centavos. Nas barras, cada serviço aparece com o executado contra o previsto, e a estrutura está em 50% para 55% previstos. É assim que o número do drone entra no controle da obra."

### 9. Atividade, fechamento da unidade e prévia da Unidade 3 (16:40 – 18:40)

**[TELA]** Slide 16 — atividade prática e pontos-chave.

> "Agora é com você. No QGIS, com um MDT de exemplo, gere curvas de nível de 0,5 e de 0,1 metro e decida qual é compatível com a exatidão do levantamento. Depois, crie um plano horizontal como greide de projeto, calcule o mapa de desvios e o volume de corte e aterro, e repita deslocando o plano 5 centímetros. Quanto mudou o volume? Compare com área vezes delta z, e você vai ver quanto o viés pesa no volume."

**[TELA]** Slide 17 — fechamento da Unidade 2: da foto ao número de engenharia.

> "Com isso a gente fecha a Unidade 2. Você aprendeu como fotos sobrepostas viram um modelo 3D com a fotogrametria. Viu como o GNSS posiciona esse modelo e como provar a exatidão com RMSE e PEC-PCD. Conheceu os produtos que saem do processamento, inclusive com o LiDAR, e a transformar esses produtos em volumes, curvas de nível e decisões de conformidade. Em todos os casos, a pergunta foi a mesma: quanto eu posso confiar neste produto, e que decisão ele sustenta?"

**[TELA]** Slide 18 — prévia da Unidade 3: sensores, plataformas embarcadas, redes e MQTT.

> "Na Unidade 3, o foco desce do céu para dentro do solo, da estrutura e do ar do canteiro. A gente vê os sensores para obras, que são inclinômetros, extensômetros, acelerômetros e sensores de temperatura, umidade e poeira. Depois vêm as plataformas embarcadas, como Arduino e ESP32, e a coleta de dados em campo. Vêm também as redes de comunicação, com LoRaWAN, Wi-Fi e redes celulares, e os protocolos e plataformas IoT, com o MQTT e o armazenamento de séries temporais. O drone mostra a obra por fora e em campanhas, e os sensores contam o que acontece entre um voo e outro."

**[TELA]** Slide 19 — encerramento: "Unidade 2 concluída".

> "Foi um prazer voar com você nesta unidade. Obrigado pela companhia, e eu espero você na Unidade 3, na Aula 9. Um abraço."

---
