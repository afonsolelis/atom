"""Ações de tela da Videoaula 8 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format


def _celula(col, lin):
    """Centro de uma das oito células da malha do slide 5 (4 colunas × 2 linhas)."""
    return ["apontar", ".viz canvas", {"caixa": False, "fx": (0.288, 0.428, 0.570, 0.712)[col], "fy": (0.147, 0.359)[lin]}]


_CELULAS = []
for _lin in (0, 1):
    for _col in range(4):
        _CELULAS += [_celula(_col, _lin), ["esperar", 0.5]]
_CELULAS.pop()

AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 5 — malha de oito células (o viés fica em 0 cm)
    {"slide": 5, "fala": "mais 1,40", "rotulo": "aponta as oito células, uma a uma",
     "faz": _CELULAS},
    {"slide": 5, "fala": "que vezes 100 dá 435 metros cúbicos", "rotulo": "aponta Corte: 435 m³",
     "faz": [["apontar", ".resultado", {"ms": 4500, "fx": 0.3, "fy": 0.17}]]},
    {"slide": 5, "fala": "que vezes 100 dá 145 metros cúbicos", "rotulo": "aponta Aterro: 145 m³",
     "faz": [["apontar", "LINHA:· Aterro:", {"ms": 4000}]]},
    {"slide": 5, "fala": "E o tamanho da célula importa", "mais": 1.5, "faz": [["sumir"]]},

    # Slide 7 — três cuidados e empolamento (não mexe nos controles)
    {"slide": 7, "fala": "O primeiro é usar o MDT", "rotulo": "aponta o cuidado 1",
     "faz": [["apontar", "ul.pontos li >> nth=0", {"ms": 5000}]]},
    {"slide": 7, "fala": "O segundo é que as duas superfícies", "rotulo": "aponta o cuidado 2",
     "faz": [["apontar", "ul.pontos li >> nth=1", {"ms": 6000}]]},
    {"slide": 7, "fala": "O terceiro é o empolamento", "rotulo": "aponta o cuidado 3",
     "faz": [["apontar", "ul.pontos li >> nth=2", {"ms": 6000}]]},
    {"slide": 7, "fala": "435 vezes 1,25", "rotulo": "aponta Volume solto 543,8 m³ e as barras",
     "faz": [["apontar", "LINHA:Volume solto", {"ms": 3000}], ["esperar", 2.6],
             ["apontar", ".viz canvas", {"caixa": False, "fx": 0.405, "fy": 0.60}], ["esperar", 1.0],
             ["apontar", ".viz canvas", {"caixa": False, "fx": 0.594, "fy": 0.55}]]},
    {"slide": 7, "fala": "ficam 46", "rotulo": "aponta 46 viagens",
     "faz": [["apontar", "LINHA:Viagens (para cima)", {"ms": 3500}], ["esperar", 3.2],
             ["apontar", "LINHA:435 × 1,25", {"ms": 4000}]]},
    {"slide": 7, "t": -2.5, "faz": [["sumir"]]},

    # Slide 8 — δV ≈ A · δz
    {"slide": 8, "fala": "se eu ponho um viés de 3 centímetros", "rotulo": "arrasta o viés para 3 cm",
     "faz": [["slider", "input[data-id='dz']", 3, {"dur": 2.5}], ["apontar", "LINHA:δV ≈ A · δz:", {"ms": 3000}],
             ["esperar", 2.8], ["apontar", "LINHA:Na malha de 8 células", {"ms": 3000}]]},
    {"slide": 8, "fala": "Num pátio de 2 hectares", "rotulo": "arrasta a área para 20.000 m²",
     "faz": [["slider", "input[data-id='A']", 20000, {"dur": 2.5}], ["apontar", "LINHA:δV ≈ A · δz:", {"ms": 2500}],
             ["esperar", 2.0], ["apontar", "LINHA:Em caminhões de 12", {"ms": 3500}]]},
    {"slide": 8, "t": -2.5, "faz": [["sumir"]]},

    # Slide 10 — curvas de nível: equidistância e suavização
    {"slide": 10, "fala": "com curvas de 20 centímetros, o relevo aparece limpo", "rotulo": "aponta Eq = 0,20 m",
     "faz": [["apontar", ".viz .chip >> nth=0", {"ms": 3000}]]},
    {"slide": 10, "fala": "Agora eu baixo para 10 centímetros", "rotulo": "clica 0,10 m",
     "faz": [["clicar", BOTAO("0,10 m")], ["esperar", 1.0], ["apontar", ".viz .chip >> nth=0", {"ms": 5000}]]},
    {"slide": 10, "fala": "Eu ligo a suavização", "rotulo": "clica Suavizar MDT",
     "faz": [["clicar", BOTAO("Suavizar MDT")], ["esperar", 1.0], ["apontar", ".viz .chip >> nth=1", {"ms": 4000}]]},
    {"slide": 10, "fala": "E como se lê uma planta com curvas", "rotulo": "desliga Suavizar MDT e clica 0,20 m",
     "faz": [["clicar", BOTAO("Suavizar MDT")], ["esperar", 0.5], ["clicar", BOTAO("0,20 m")], ["esperar", 1.5], ["sumir"]]},

    # Slide 11 — mapa de desvios (a tolerância fica em 5 cm)
    {"slide": 11, "fala": "Verde está dentro da tolerância", "rotulo": "aponta a área verde",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.171, "fy": 0.349}]]},
    {"slide": 11, "fala": "Vermelho está acima do greide", "rotulo": "aponta a área vermelha",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.83, "fy": 0.349}]]},
    {"slide": 11, "fala": "Azul está abaixo", "rotulo": "aponta a mancha azul",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.117, "fy": 0.646}]]},
    {"slide": 11, "fala": "Num relance", "mais": 2.5, "faz": [["sumir"]]},

    # Slide 12 — regra de decisão
    {"slide": 12, "fala": "o trecho está conforme", "mais": -1.5, "rotulo": "aponta a linha do trecho 1",
     "faz": [["apontar", "table.tab-mini tr >> nth=1", {"ms": 3500}]]},
    {"slide": 12, "fala": "está não conforme", "mais": -1.5, "rotulo": "aponta a linha do trecho 3",
     "faz": [["apontar", "table.tab-mini tr >> nth=3", {"ms": 2500}]]},
    {"slide": 12, "fala": "No meio fica o inconclusivo", "rotulo": "aponta a linha do trecho 2",
     "faz": [["apontar", "table.tab-mini tr >> nth=2", {"ms": 5000}]]},
    {"slide": 12, "fala": "No trecho 1, desvio médio de 2 centímetros", "rotulo": "arrasta o desvio para 2 cm",
     "faz": [["slider", "input[data-id='d']", 2, {"dur": 2.5}], ["apontar", "LINHA:Decisão:", {"ms": 3500}]]},
    {"slide": 12, "fala": "No trecho 2, 7 centímetros", "rotulo": "arrasta o desvio para 7 cm",
     "faz": [["slider", "input[data-id='d']", 7, {"dur": 2.5}]]},
    {"slide": 12, "fala": "e o resultado é inconclusivo", "mais": -1.0, "rotulo": "aponta Decisão: inconclusivo",
     "faz": [["apontar", "LINHA:Decisão:", {"ms": 5000}]]},
    {"slide": 12, "fala": "No trecho 3, 12 centímetros", "rotulo": "arrasta o desvio para 12 cm",
     "faz": [["slider", "input[data-id='d']", 12, {"dur": 2.5}]]},
    {"slide": 12, "fala": "Está não conforme, e a máquina volta", "mais": -1.5, "rotulo": "aponta Decisão: não conforme",
     "faz": [["apontar", "LINHA:Decisão:", {"ms": 3000}], ["esperar", 2.8], ["sumir"]]},

    # Slide 14 — quem está certo? (não mexe nos controles)
    {"slide": 14, "fala": "A diferença é de 1.300 metros cúbicos", "rotulo": "aponta Diferença relativa: 2,8 %",
     "faz": [["apontar", "LINHA:Diferença relativa", {"ms": 3500}]]},
    {"slide": 14, "fala": "ou seja, 1.200 metros cúbicos", "rotulo": "aponta Viés δz em A: 1.200 m³ e as barras",
     "faz": [["apontar", "LINHA:Viés δz em A", {"ms": 2500}], ["esperar", 2.0],
             ["apontar", ".viz canvas", {"caixa": False, "fx": 0.31, "fy": 0.55}], ["esperar", 0.9],
             ["apontar", ".viz canvas", {"caixa": False, "fx": 0.50, "fy": 0.55}]]},
    {"slide": 14, "fala": "a diferença pode chegar a uns 1.700", "rotulo": "aponta Dois voos: 1.697 m³",
     "faz": [["apontar", "LINHA:Dois voos (√2", {"ms": 2500}], ["esperar", 1.8],
             ["apontar", ".viz canvas", {"caixa": False, "fx": 0.688, "fy": 0.45}]]},
    {"slide": 14, "fala": "os dois números podem estar dentro da incerteza", "mais": -1.0, "rotulo": "aponta Leitura: cabe na incerteza",
     "faz": [["apontar", "LINHA:Leitura:", {"ms": 5000}]]},
    {"slide": 14, "fala": "O que exigir antes da primeira medição está na lista", "rotulo": "aponta a lista do contrato",
     "faz": [["apontar", "ul.lista-contrato", {"ms": 9000}]]},
    {"slide": 14, "fala": "Pede também data e hora do voo", "mais": 3.0, "faz": [["sumir"]]},

    # Slide 15 — laboratório no simulador da Torre A (aba Drone e BIM; não clica em Iniciar).
    # O simulador redesenha a aba 4 vezes por segundo: seletores CSS de indicadores e linhas da tabela
    # às vezes falham ("elemento sem caixa"); por isso tudo aqui é apontado por texto (sim:LINHA:).
    {"slide": 15, "fala": "Antes do voo desta semana", "rotulo": "aponta o voo de 09/11 na tabela",
     "faz": [["apontar", "sim:LINHA:44.600", {"ms": 5000}]]},
    {"slide": 15, "fala": "38,7% de avanço medido", "mais": -1.0, "rotulo": "aponta Avanço medido 38,7%",
     "faz": [["apontar", "sim:LINHA:38,7%", {"ms": 3000}]]},
    {"slide": 15, "fala": "previa 45%", "mais": -1.5, "rotulo": "aponta Previsto 45,0%",
     "faz": [["apontar", "sim:LINHA:45,0%", {"ms": 2200}]]},
    {"slide": 15, "fala": "O IDP está em 0,86", "rotulo": "aponta IDP 0,86",
     "faz": [["apontar", "sim:LINHA:0,86", {"ms": 6000}]]},
    {"slide": 15, "fala": "O indicador em vermelho mostra", "rotulo": "aponta Dito na reunião: 62%",
     "faz": [["apontar", "sim:LINHA:62%", {"ms": 5000}]]},
    {"slide": 15, "fala": "Clico em Voar e processar", "rotulo": "clica Voar e processar o voo desta semana",
     "faz": [["clicar", "sim:#btn-voar"], ["esperar", 1.0], ["sumir"], ["esperar", 6.0]]},
    {"slide": 15, "fala": "Volto à aba Drone e BIM", "rotulo": "clica na aba Drone e BIM",
     "faz": [["clicar", "sim:a[href='#drone']"]]},
    # sai logo de cima da aba, para a dica dela não cobrir o texto
    {"slide": 15, "fala": "Apareceu uma linha nova no topo", "mais": -1.0, "rotulo": "aponta a linha de 16/11 (GSD e GCPs)",
     "faz": [["apontar", "sim:LINHA:2,1 cm/px", {"ms": 7000}]]},
    {"slide": 15, "fala": "RMSE de 2,3 centímetros", "mais": -0.5, "rotulo": "aponta RMSE 2,3 cm e 46.900 m³",
     "faz": [["apontar", "sim:LINHA:2,3 cm", {"ms": 7000}]]},
    {"slide": 15, "fala": "vieram da planilha da obra", "mais": -2.5, "rotulo": "aponta o aviso do voo processado",
     "faz": [["apontar", "sim:LINHA:Voo de 16/11 processado", {"ms": 5000}]]},
    {"slide": 15, "fala": "o avanço medido sobe para 40,8%", "rotulo": "aponta Avanço medido 40,8%",
     "faz": [["apontar", "sim:LINHA:40,8%", {"ms": 3000}]]},
    {"slide": 15, "fala": "vai a 8,15 milhões de reais", "mais": -1.5, "rotulo": "aponta VP · VA · CR",
     "faz": [["apontar", "sim:LINHA:8,15", {"ms": 3000}]]},
    {"slide": 15, "fala": "e o IDP melhora para 0,91", "rotulo": "aponta IDP 0,91",
     "faz": [["apontar", "sim:LINHA:0,91", {"ms": 5000}]]},
    {"slide": 15, "fala": "O IDC, o índice de desempenho de custo", "rotulo": "aponta IDC 0,95",
     "faz": [["apontar", "sim:LINHA:0,95", {"ms": 6000}]]},
    {"slide": 15, "fala": "Nas barras, cada serviço", "mais": -1.0, "rotulo": "desce até o avanço físico ponderado",
     "faz": [["apontar", "sim:LINHA:Avanço físico ponderado", {"ms": 3500}]]},
    {"slide": 15, "fala": "e a estrutura está em 50%", "rotulo": "aponta Estrutura 50% / 55%",
     "faz": [["apontar", "sim:LINHA:50% / 55%", {"ms": 4000}]]},
    {"slide": 15, "t": -2.5, "faz": [["sumir"]]},
],
}
