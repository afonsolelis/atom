"""Ações de tela da Videoaula 2 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
ROTULO = ".rotulo3d:has-text('{}')".format
CANVAS = ".viz canvas"


def ponto(fx, fy):
    return ["apontar", CANVAS, {"caixa": False, "fx": fx, "fy": fy}]


AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 4 — UA, UAS e RPA: o enlace cai e volta
    {"slide": 4, "fala": "Se o rádio falha, o sistema falha", "rotulo": "clica Falha no enlace",
     "faz": [["clicar", BOTAO("Falha no enlace")]]},
    {"slide": 4, "fala": "A literatura técnica também usa RPA", "rotulo": "clica Enlace normal",
     "faz": [["clicar", BOTAO("Enlace normal")]]},
    {"slide": 4, "t": -3, "faz": [["sumir"]]},

    # Slide 7 — drone em 3D, vista explodida
    {"slide": 7, "fala": "Clico em vista explodida", "mais": 2.0, "rotulo": "clica Vista explodida",
     "faz": [["clicar", BOTAO("Vista explodida")]]},
    {"slide": 7, "fala": "Começo pela estrutura", "rotulo": "gira e aponta a estrutura",
     "faz": [["arrastar", CANVAS, -90, 0, {"dur": 2.5, "fy": 0.8}], ["apontar", ROTULO("Estrutura (frame)"), {"ms": 2500}]]},
    {"slide": 7, "fala": "Depois vêm os motores e o ESC", "rotulo": "aponta Motor + ESC",
     "faz": [["apontar", ROTULO("Motor sem escovas"), {"caixa": False}]]},
    {"slide": 7, "fala": "No centro fica a controladora de voo", "rotulo": "gira e aponta a controladora",
     "faz": [["arrastar", CANVAS, -90, 0, {"dur": 2.5, "fy": 0.8}], ["apontar", ROTULO("Estrutura (frame)"), {"ms": 2500}]]},
    {"slide": 7, "fala": "a controladora usa o receptor GNSS", "rotulo": "aponta Antena GNSS / RTK",
     "faz": [["apontar", ROTULO("Antena GNSS"), {"ms": 3000}]]},
    {"slide": 7, "fala": "a controladora usa a IMU", "rotulo": "gira e aponta a IMU",
     "faz": [["arrastar", CANVAS, -90, 0, {"dur": 2.0, "fy": 0.8}], ["apontar", ROTULO("IMU"), {"caixa": False}]]},
    {"slide": 7, "fala": "A energia vem da bateria LiPo", "rotulo": "aponta Bateria LiPo",
     "faz": [["apontar", ROTULO("Bateria LiPo"), {"ms": 2500}]]},
    {"slide": 7, "fala": "O gimbal é o suporte estabilizado", "rotulo": "aponta Gimbal + câmera",
     "faz": [["apontar", ROTULO("Gimbal"), {"caixa": False}]]},
    {"slide": 7, "fala": "E o rádio faz o enlace", "rotulo": "aponta Rádio",
     "faz": [["apontar", ROTULO("Rádio de telemetria"), {"caixa": False}]]},
    {"slide": 7, "t": -4, "rotulo": "clica Vista explodida (remonta)",
     "faz": [["clicar", BOTAO("Vista explodida")], ["esperar", 0.6], ["passar", CANVAS, 0.6, 0.62, {"fy": 0.85, "dur": 0.3}], ["sumir"]]},

    # Slide 9 — obturador global × rolling shutter
    {"slide": 9, "fala": "Na simulação, com obturador mecânico", "rotulo": "aponta a foto com os postes retos",
     "faz": [ponto(0.75, 0.5)]},
    {"slide": 9, "fala": "Agora eu troco para o rolling shutter", "rotulo": "clica Rolling shutter",
     "faz": [["clicar", BOTAO("Rolling shutter")]]},
    {"slide": 9, "fala": "o obturador mecânico é o preferido", "rotulo": "clica Mecânico ou global",
     "faz": [["clicar", BOTAO("Mecânico ou global")]]},
    {"slide": 9, "t": -3, "faz": [["sumir"]]},

    # Slide 13 — LiDAR: múltiplos retornos
    {"slide": 13, "fala": "A distância é a velocidade da luz vezes esse tempo", "rotulo": "clica Sobre solo exposto",
     "faz": [["clicar", BOTAO("Sobre solo exposto")]]},
    {"slide": 13, "fala": "Sobre uma árvore, o pulso se comporta", "rotulo": "clica Sobre uma árvore",
     "faz": [["clicar", BOTAO("Sobre uma árvore")]]},
    {"slide": 13, "fala": "Clico em disparar pulso", "rotulo": "clica Disparar pulso",
     "faz": [["clicar", BOTAO("Disparar pulso")]]},
    {"slide": 13, "fala": "Classificando o último retorno", "rotulo": "aponta o pico do chão",
     "faz": [ponto(0.846, 0.6)]},
    {"slide": 13, "t": -3, "faz": [["sumir"]]},

    # Slide 15 — calculadora do tempo de voo do pulso
    {"slide": 15, "fala": "533 nanossegundos", "rotulo": "aponta Δt = 533 ns",
     "faz": [["apontar", "LINHA:Δt = 2R / c", {"ms": 2600}], ["esperar", 2.2],
             ["apontar", "LINHA:Em microssegundos", {"ms": 2200}], ["esperar", 1.8],
             ponto(0.405, 0.42), ["esperar", 1.2], ponto(0.595, 0.14)]},
    {"slide": 15, "fala": "dividido por 2, o que dá 15 centímetros", "rotulo": "aponta o erro de 15 cm",
     "faz": [["apontar", "LINHA:Erro de distância", {"ms": 3000}]]},
    {"slide": 15, "fala": "Se forem 2 nanossegundos", "rotulo": "arrasta δt para 2,0 ns",
     "faz": [["slider", "input[data-id='e']", 2, {"dur": 1.8}], ["apontar", "LINHA:Erro de distância", {"ms": 3000}]]},
    {"slide": 15, "t": -3.5, "rotulo": "volta δt para 1,0 ns",
     "faz": [["slider", "input[data-id='e']", 1, {"dur": 1.5}], ["sumir"]]},

    # Slide 16 — calculadora do pixel térmico
    {"slide": 16, "fala": "é o pixel dividido pela focal", "rotulo": "aponta IFOV",
     "faz": [["apontar", "LINHA:IFOV = p / f", {"ms": 4500}]]},
    {"slide": 16, "fala": "cada pixel cobre 10 vezes 0,92", "rotulo": "aponta Cada pixel cobre",
     "faz": [["apontar", "LINHA:Cada pixel cobre", {"ms": 4000}]]},
    {"slide": 16, "fala": "Então o menor defeito confiável a 10 metros", "rotulo": "aponta Menor defeito e Largura do quadro",
     "faz": [["apontar", "LINHA:Menor defeito confiável", {"ms": 3000}], ["esperar", 2.8],
             ["apontar", "LINHA:Largura do quadro", {"ms": 2500}]]},
    {"slide": 16, "fala": "Agora eu levo o drone a 30 metros", "rotulo": "arrasta a distância para 30 m",
     "faz": [["slider", "input[data-id='D']", 30, {"dur": 2.4}]]},
    {"slide": 16, "fala": "Cada pixel passa a cobrir", "rotulo": "aponta Cada pixel cobre",
     "faz": [["apontar", "LINHA:Cada pixel cobre", {"ms": 3000}]]},
    {"slide": 16, "fala": "e o menor defeito confiável passa", "rotulo": "aponta Menor defeito e as barras",
     "faz": [["apontar", "LINHA:Menor defeito confiável", {"ms": 3500}], ["esperar", 3.5],
             ponto(0.405, 0.72), ["esperar", 1.5], ponto(0.595, 0.14)]},
    {"slide": 16, "t": -3, "faz": [["sumir"]]},
],
}
