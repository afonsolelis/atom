"""Ações de tela da Videoaula 5 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
CHIP = ".viz .chip:has-text('{}')".format

AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 5 — interseção de raios
    {"slide": 5, "fala": "os raios se cruzam no espaço", "rotulo": "aponta o ponto verdadeiro",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.499, "fy": 0.832}]]},
    {"slide": 5, "fala": "os quatro raios se encontram no ponto verde", "rotulo": "aponta o ponto verde",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.499, "fy": 0.832}]]},
    {"slide": 5, "fala": "Eu coloco erro na posição das câmeras", "rotulo": "arrasta o erro para 60 cm",
     "faz": [["slider", "input[data-id='e']", 60, {"dur": 3.5}]]},
    {"slide": 5, "fala": "o círculo vermelho, se afasta", "mais": -1.0, "rotulo": "aponta o aviso do erro aleatório",
     "faz": [["apontar", ".viz .chip", {"ms": 4000}]]},
    {"slide": 5, "fala": "Em seguida eu mudo para erro sistemático", "rotulo": "clica Erro sistemático (viés)",
     "faz": [["clicar", BOTAO("Erro sistemático")], ["esperar", 1.5], ["apontar", ".viz .chip", {"ms": 5000}]]},
    {"slide": 5, "t": -2.5, "faz": [["sumir"]]},

    # Slide 7 — multiplicidade: quantas fotos veem cada ponto
    {"slide": 7, "fala": "70 vezes 0,2 dá 14 metros", "rotulo": "aponta B = 14,0 m",
     "faz": [["apontar", "LINHA:14,0 m", {"ms": 4000}]]},
    {"slide": 7, "fala": "que são as 330 fotos", "mais": -1.0, "rotulo": "aponta as 330 fotos",
     "faz": [["apontar", "LINHA:Canteiro de 12 ha", {"ms": 4500}]]},
    {"slide": 7, "fala": "Dá umas 17 fotos", "rotulo": "aponta a média de 17 fotos",
     "faz": [["apontar", "LINHA:Cada ponto aparece, em média", {"ms": 5000}]]},
    {"slide": 7, "fala": "eu baixo para 50 e 40%", "rotulo": "arrasta sf para 50% e sl para 40%",
     "faz": [["slider", "input[data-id='sf']", 50, {"dur": 2.0}], ["slider", "input[data-id='sl']", 40, {"dur": 2.0}]]},
    {"slide": 7, "fala": "a média cai para 3 ou 4 fotos", "mais": 2.0, "rotulo": "aponta a média de 4 fotos",
     "faz": [["apontar", "LINHA:Cada ponto aparece, em média", {"ms": 5000}]]},
    # "Volto para 80 e 70" é a última frase do slide: começa antes para caber
    {"slide": 7, "t": -6.5, "rotulo": "volta para 80% e 70%",
     "faz": [["slider", "input[data-id='sf']", 80, {"dur": 1.6}], ["slider", "input[data-id='sl']", 70, {"dur": 1.6}],
             ["esperar", 0.6], ["sumir"]]},

    # Slide 8 — base efetiva
    {"slide": 8, "fala": "raios quase paralelos se cruzam mal", "rotulo": "aponta o cruzamento alto e estreito",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.50, "fy": 0.86}]]},
    {"slide": 8, "fala": "Um par de fotos vizinhas dá 5 vezes 1,92", "rotulo": "aponta H/B = 5,00 e 4,8 cm",
     "faz": [["apontar", ".viz .chip", {"ms": 6000}]]},
    {"slide": 8, "fala": "as duas mais distantes estão a quatro bases", "rotulo": "clica Fotos 1 e 5 (B = 56 m)",
     "faz": [["clicar", BOTAO("Fotos 1 e 5")]]},
    {"slide": 8, "fala": "H sobre B cai para 1,25", "rotulo": "aponta H/B = 1,25 e 1,2 cm",
     "faz": [["apontar", ".viz .chip", {"ms": 6000}]]},
    {"slide": 8, "fala": "Por isso a sobreposição alta compensa", "mais": 1.5, "rotulo": "aponta o cruzamento compacto",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.50, "fy": 0.86}]]},
    {"slide": 8, "t": -3, "faz": [["sumir"]]},

    # Slide 10 — as etapas do SfM (a etapa 1 já está na tela quando o slide entra)
    {"slide": 10, "fala": "Na etapa 2", "rotulo": "clica 2. Corresponder",
     "faz": [["clicar", BOTAO("2. Corresponder")]]},
    {"slide": 10, "fala": "Na etapa 3", "rotulo": "clica 3. Ajustar",
     "faz": [["clicar", BOTAO("3. Ajustar")]]},
    {"slide": 10, "fala": "Na etapa 4", "rotulo": "clica 4. Densificar",
     "faz": [["clicar", BOTAO("4. Densificar")]]},
    {"slide": 10, "fala": "O processo lembra um quebra-cabeça", "mais": 2.0, "faz": [["sumir"]]},

    # Slide 12 — efeito de domo em 3D
    {"slide": 12, "fala": "com 18 centímetros de desvio no marco central", "rotulo": "aponta o desvio de 18 cm",
     "faz": [["apontar", CHIP("Desvio no marco central"), {"ms": 5000}]]},
    {"slide": 12, "fala": "Clico em 'Com GCP'", "rotulo": "clica Com GCP",
     "faz": [["clicar", BOTAO("Com GCP")], ["esperar", 1.5], ["apontar", CHIP("Desvio no marco central"), {"ms": 3500}]]},
    {"slide": 12, "fala": "Depois clico em", "rotulo": "clica GCP + oblíquas",
     "faz": [["clicar", BOTAO("GCP + oblíquas")], ["esperar", 1.5], ["apontar", CHIP("Desvio no marco central"), {"ms": 4500}]]},
    {"slide": 12, "fala": "Para colocar fotos oblíquas no voo", "faz": [["sumir"]]},

    # Slide 14 — distribuição dos GCPs
    {"slide": 14, "fala": "o checkpoint do meio lê quase 19 centímetros", "rotulo": "aponta 18,8 cm no checkpoint do centro",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.499, "fy": 0.515}], ["esperar", 1.8],
             ["apontar", ".viz .chip", {"ms": 3500}]]},
    {"slide": 14, "fala": "Com os GCPs concentrados num lado", "rotulo": "clica Concentrados num lado",
     "faz": [["clicar", BOTAO("Concentrados num lado")], ["esperar", 1.0], ["apontar", ".viz .chip", {"ms": 3000}]]},
    {"slide": 14, "fala": "Com seis pontos no perímetro e no interior", "rotulo": "clica 6: perímetro + interior",
     "faz": [["clicar", BOTAO("6: perímetro + interior")], ["esperar", 1.5], ["apontar", ".viz .chip", {"ms": 5000}]]},
    {"slide": 14, "fala": "A regra, então, é colocar GCPs", "faz": [["sumir"]]},
],
}
