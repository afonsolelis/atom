"""Ações de tela da Videoaula 7 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
BOTAO_SO = "button.btn-viz:text-is('{}')".format
CHIP = ".viz .chip:has-text('{}')".format
ROT = ".viz .rotulo3d:text-is('{}')".format

AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 6 — deslocamento devido ao relevo
    {"slide": 6, "fala": "A fórmula desse deslocamento está na tela", "rotulo": "aponta a fórmula",
     "faz": [["apontar", "LINHA:(100 − 30)", {"ms": 6000}]]},
    {"slide": 6, "fala": "dá uns 17 metros no terreno", "rotulo": "aponta Topo projetado 17,1 m",
     "faz": [["apontar", "LINHA:Topo projetado", {"ms": 4000}]]},
    {"slide": 6, "fala": "Se eu levo o prédio para o nadir", "rotulo": "arrasta a distância para 0 m",
     "faz": [["slider", "input[data-id='x']", 0, {"dur": 2.5}]]},
    {"slide": 6, "fala": "Se eu afasto e aumento a altura do prédio", "rotulo": "arrasta a distância para 60 m e a altura para 40 m",
     "faz": [["slider", "input[data-id='x']", 60, {"dur": 2.5}], ["slider", "input[data-id='h']", 40, {"dur": 2.0}],
             ["esperar", 2.5], ["apontar", "LINHA:Topo projetado", {"ms": 3500}]]},
    {"slide": 6, "fala": "Volto para o nosso prédio", "rotulo": "volta a altura para 30 m e a distância para 40 m",
     "faz": [["slider", "input[data-id='h']", 30, {"dur": 1.8}], ["slider", "input[data-id='x']", 40, {"dur": 1.8}]]},
    {"slide": 6, "fala": "agora eu clico em Ortorretificar", "rotulo": "clica Ortorretificar",
     "faz": [["clicar", BOTAO("Ortorretificar")]]},
    {"slide": 6, "fala": "O raio verde desce reto", "rotulo": "aponta Topo projetado 0,0 m",
     "faz": [["apontar", "LINHA:Topo projetado", {"ms": 3000}]]},
    {"slide": 6, "t": -1.5, "faz": [["sumir"]]},

    # Slide 9 — cena real, nuvem, MDS, MDT e MDS − MDT
    # (a cena gira sozinha: os arrastes deste slide e do 11 foram medidos no tempo real da gravação, não no ensaio)
    {"slide": 9, "fala": "com terreno ondulado", "rotulo": "aponta edifício, árvores, pilha e máquina",
     "faz": [["apontar", ROT("Edifício"), {"ms": 1300}], ["esperar", 0.6], ["apontar", ROT("Árvores"), {"ms": 1300}], ["esperar", 0.6],
             ["apontar", ROT("Pilha de material"), {"ms": 1300}], ["esperar", 0.6], ["apontar", ROT("Máquina"), {"ms": 1200}]]},
    {"slide": 9, "fala": "Clico em Nuvem de pontos", "rotulo": "clica Nuvem de pontos",
     "faz": [["clicar", BOTAO("Nuvem de pontos")]]},
    {"slide": 9, "fala": "Agora MDS", "rotulo": "clica MDS",
     "faz": [["clicar", BOTAO_SO("MDS")]]},
    {"slide": 9, "fala": "Clico em MDT", "rotulo": "clica MDT",
     "faz": [["clicar", BOTAO_SO("MDT")]]},
    {"slide": 9, "fala": "Mas a pilha ficou", "rotulo": "gira a cena até a pilha ficar de frente",
     "faz": [["arrastar", ".viz canvas", 140, 20, {"dur": 3.0, "fy": 0.62}]]},
    {"slide": 9, "fala": "E agora MDS menos MDT", "rotulo": "clica MDS − MDT",
     "faz": [["clicar", BOTAO("MDS − MDT")], ["esperar", 1.0], ["apontar", ".viz .chip", {"ms": 4500}]]},
    {"slide": 9, "fala": "Em terraplenagem com solo exposto", "faz": [["sumir"]]},

    # Slide 10 — um pulso, vários retornos
    {"slide": 10, "fala": "Na animação, o pulso desce do drone", "rotulo": "aponta o drone a 80 m",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.198, "fy": 0.075}]]},
    {"slide": 10, "fala": "esse é o primeiro eco", "rotulo": "aponta o eco da copa",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.552, "fy": 0.43}]]},
    {"slide": 10, "fala": "bate num galho", "rotulo": "aponta o eco do galho",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.682, "fy": 0.605}]]},
    {"slide": 10, "fala": "no último eco, a 80 metros", "rotulo": "aponta o eco do chão",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.845, "fy": 0.50}]]},
    {"slide": 10, "fala": "Sobre solo exposto, volta um eco só", "rotulo": "clica Sobre solo exposto",
     "faz": [["clicar", BOTAO("Sobre solo exposto")]]},
    {"slide": 10, "fala": "O primeiro retorno descreve a superfície", "mais": 1.5, "rotulo": "clica Sobre uma árvore e aponta o primeiro eco",
     "faz": [["clicar", BOTAO("Sobre uma árvore")], ["apontar", ".viz canvas", {"caixa": False, "fx": 0.552, "fy": 0.43}]]},
    {"slide": 10, "fala": "O último, quando classificado como solo", "rotulo": "aponta o último eco",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.845, "fy": 0.50}]]},
    {"slide": 10, "fala": "Há um cuidado de vocabulário", "faz": [["sumir"]]},

    # Slide 11 — encosta varrida pelo laser
    {"slide": 11, "t": 0.8, "rotulo": "clica Recomeçar voo",
     "faz": [["clicar", BOTAO("Recomeçar voo")]]},
    {"slide": 11, "fala": "No modo último retorno", "rotulo": "gira a cena até a clareira",
     "faz": [["apontar", CHIP("Último retorno"), {"ms": 2500}], ["esperar", 1.5],
             ["arrastar", ".viz canvas", -120, 25, {"dur": 3.0, "fy": 0.7}]]},
    {"slide": 11, "fala": "O contador de pontos, no canto", "rotulo": "aponta o contador Pontos",
     "faz": [["apontar", CHIP("Pontos"), {"ms": 5000}]]},
    {"slide": 11, "fala": "Agora, primeiro retorno", "rotulo": "clica Primeiro retorno (MDS)",
     "faz": [["clicar", BOTAO("Primeiro retorno")], ["esperar", 1.5], ["apontar", CHIP("Pontos"), {"ms": 3500}]]},
    {"slide": 11, "t": -3, "faz": [["sumir"]]},

    # Slide 12 — calculadora do LiDAR (não mexe nos controles)
    {"slide": 12, "fala": "a faixa dá uns 112 metros", "rotulo": "aponta Faixa 112 m e Densidade 268 pontos/m²",
     "faz": [["apontar", "LINHA:Faixa W", {"ms": 2300}], ["esperar", 2.0], ["apontar", "LINHA:Densidade", {"ms": 4000}]]},
    {"slide": 12, "fala": "Na borda da faixa, a uns 97,7 metros", "rotulo": "aponta Distância na borda 97,7 m",
     "faz": [["apontar", "LINHA:Distância na borda", {"ms": 4000}]]},
    {"slide": 12, "fala": "desloca o ponto em 8,5 centímetros", "rotulo": "aponta Erro na borda 8,5 cm e as barras",
     "faz": [["apontar", "LINHA:Erro na borda R", {"ms": 3000}], ["esperar", 2.6],
             ["apontar", ".viz canvas", {"caixa": False, "fx": 0.405, "fy": 0.55}], ["esperar", 1.3],
             ["apontar", ".viz canvas", {"caixa": False, "fx": 0.594, "fy": 0.50}]]},
    {"slide": 12, "fala": "Depois do voo, a nuvem LiDAR também precisa", "rotulo": "aponta a nuvem LiDAR real",
     "faz": [["apontar", "img", {"ms": 6000}]]},
    {"slide": 12, "fala": "Depois, as faixas sobrepostas", "faz": [["sumir"]]},
],
}
