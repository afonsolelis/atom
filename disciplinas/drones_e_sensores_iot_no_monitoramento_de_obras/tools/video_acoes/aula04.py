"""Ações de tela da Videoaula 4 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
CANVAS = ".viz canvas"
ID = "input[data-id='{}']".format


def ponto(fx, fy):
    return ["apontar", CANVAS, {"caixa": False, "fx": fx, "fy": fy}]


# tira o cursor de cima do botão: com o mouse em cima, o botão desligado parece aceso
SAI_DO_BOTAO = ["passar", CANVAS, 0.6, 0.62, {"fy": 0.6, "dur": 0.3}]


AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 4 — tipos de missão
    {"slide": 4, "fala": "Grade dupla e oblíqua", "rotulo": "clica Grade dupla / oblíqua",
     "faz": [["clicar", BOTAO("Grade dupla")]]},
    {"slide": 4, "fala": "Corredor, ou linear", "rotulo": "clica Corredor",
     "faz": [["clicar", BOTAO("Corredor")]]},
    {"slide": 4, "fala": "Órbita e pontos de passagem", "rotulo": "clica Órbita / waypoints",
     "faz": [["clicar", BOTAO("Órbita")]]},
    {"slide": 4, "fala": "E o voo manual", "rotulo": "clica Manual",
     "faz": [["clicar", BOTAO("Manual")]]},
    {"slide": 4, "t": -3, "faz": [["sumir"]]},

    # Slide 5 — GSD × altura
    {"slide": 5, "fala": "eu arrasto a altura de 50 para 100 metros", "rotulo": "arrasta a altura para 100 m",
     "faz": [["slider", ID("H"), 100, {"dur": 3.5}]]},
    {"slide": 5, "t": -3, "faz": [["sumir"]]},

    # Slide 6 — sobreposição (a tela segue a fala: primeiro 80/70, depois 40/30)
    {"slide": 6, "fala": "No mapa de cores, com 80 e 70%", "rotulo": "aponta o mapa de cores",
     "faz": [ponto(0.5, 0.55)]},
    {"slide": 6, "fala": "cada ponto aparece, em média, em 16 fotos", "rotulo": "aponta a média de 16 fotos",
     "faz": [["apontar", "LINHA:Cada ponto aparece", {"ms": 3000}]]},
    {"slide": 6, "fala": "Se eu baixo para 40 e 30%", "rotulo": "arrasta a frontal para 40% e a lateral para 30%; aponta a média 3",
     "faz": [["slider", ID("sf"), 40, {"dur": 0.9}], ["slider", ID("sl"), 30, {"dur": 0.9}],
             ["apontar", "LINHA:Cada ponto aparece", {"ms": 2000}]]},
    {"slide": 6, "fala": "e aparecem pontos vistos por uma foto só", "rotulo": "aponta uma faixa vermelha (1 foto só)",
     "faz": [ponto(0.426, 0.47)]},
    {"slide": 6, "fala": "A teoria fica para a Aula 5", "mais": 1.5, "rotulo": "volta para 80% e 70%",
     "faz": [["slider", ID("sf"), 80, {"dur": 1.4}], ["slider", ID("sl"), 70, {"dur": 1.4}], ["sumir"]]},

    # Slide 8 — perfil de vento
    {"slide": 8, "fala": "no perfil aqui da tela a seta cresce", "rotulo": "sobe o cursor pelas setas do perfil",
     "faz": [ponto(0.36, 0.88), ["esperar", 0.7], ponto(0.445, 0.675), ["esperar", 0.7], ponto(0.49, 0.467), ["esperar", 0.7], ponto(0.54, 0.125)]},
    {"slide": 8, "t": -3, "faz": [["sumir"]]},

    # Slide 11 — bateria LiPo (a tela segue a fala: 25 °C, depois frio, depois calor)
    {"slide": 11, "fala": "Na curva, a 25 graus", "rotulo": "aponta a curva de 25 °C e o alarme (87%)",
     "faz": [ponto(0.21, 0.085), ["esperar", 1.2], ponto(0.855, 0.58)]},
    {"slide": 11, "fala": "e no frio, com 63%", "mais": -0.5, "rotulo": "clica Frio (0 °C)",
     "faz": [["clicar", BOTAO("Frio (0 °C)")]]},
    # a fala passa do frio ao calor em 2 s: o clique no calor espera a frase seguinte, para o frio ficar na tela
    {"slide": 11, "fala": "Em dias acima de 35 graus", "rotulo": "clica Calor (40 °C)",
     "faz": [["clicar", BOTAO("Calor (40 °C)")]]},
    {"slide": 11, "t": -3, "faz": [["sumir"]]},

    # Slide 12 — índice Kp e cintilação
    {"slide": 12, "fala": "a partir de 5 temos tempestade geomagnética", "rotulo": "clica Tempestade geomagnética",
     "faz": [["clicar", BOTAO("Tempestade geomagnética")]]},
    {"slide": 12, "fala": "como o Brasil está perto do equador magnético", "rotulo": "clica Período calmo e aponta a cintilação",
     "faz": [["clicar", BOTAO("Período calmo")], ["esperar", 0.6], ponto(0.88, 0.67)]},
    {"slide": 12, "t": -3, "faz": [["sumir"]]},

    # Slide 14 — emergências e altura de RTH
    {"slide": 14, "fala": "Clico em perda de enlace", "rotulo": "clica Perda de enlace",
     "faz": [["clicar", BOTAO("Perda de enlace")]]},
    {"slide": 14, "fala": "Eu coloco 70 metros", "rotulo": "arrasta o RTH para 70 m e clica Perda de enlace",
     "faz": [["slider", ID("rth"), 70, {"dur": 1.2}], ["clicar", BOTAO("Perda de enlace")]]},
    {"slide": 14, "fala": "Na perda de GNSS", "mais": 2.0, "rotulo": "clica Perda de GNSS",
     "faz": [["clicar", BOTAO("Perda de GNSS")]]},
    {"slide": 14, "fala": "Com bateria crítica", "rotulo": "clica Bateria crítica",
     "faz": [["clicar", BOTAO("Bateria crítica")]]},
    {"slide": 14, "fala": "E aeronave tripulada à vista", "rotulo": "clica Aeronave tripulada",
     "faz": [["clicar", BOTAO("Aeronave tripulada")]]},
    {"slide": 14, "fala": "Nenhuma dessas respostas pode ser inventada", "mais": 3.0, "faz": [["sumir"]]},
    {"slide": 14, "t": -4, "rotulo": "clica Reiniciar",
     "faz": [["clicar", BOTAO("Reiniciar")], ["esperar", 0.6], SAI_DO_BOTAO, ["sumir"]]},

    # Slide 15 — altura máxima para o GSD, faixa e espaçamento
    {"slide": 15, "fala": "e dá cerca de 73 metros", "rotulo": "aponta Altura máxima e as barras",
     "faz": [["apontar", "LINHA:Altura máxima = GSD", {"ms": 2000}], ["esperar", 1.6], ponto(0.405, 0.25), ["esperar", 0.9], ponto(0.595, 0.25)]},
    {"slide": 15, "fala": "e o GSD fica em 1,92 centímetro", "rotulo": "aponta GSD real",
     "faz": [["apontar", "LINHA:GSD real na altura adotada", {"ms": 3000}]]},
    {"slide": 15, "fala": "A faixa é de 5.472 pixels", "rotulo": "aponta Faixa W",
     "faz": [["apontar", "LINHA:Faixa W", {"ms": 4000}]]},
    {"slide": 15, "fala": "o espaçamento entre faixas é 105", "rotulo": "aponta Espaçamento d e Contrato",
     "faz": [["apontar", "LINHA:Espaçamento d", {"ms": 2200}], ["esperar", 2.0], ["apontar", "LINHA:Contrato", {"ms": 2200}]]},
    {"slide": 15, "t": -2, "faz": [["sumir"]]},

    # Slide 16 — área por voo
    {"slide": 16, "fala": "São 21 minutos, 1.260 segundos", "rotulo": "aponta Tempo útil",
     "faz": [["apontar", "LINHA:Tempo útil", {"ms": 4000}]]},
    {"slide": 16, "fala": "uns 23,8 hectares", "rotulo": "aponta Multirrotor: 23,8 ha",
     "faz": [["apontar", "LINHA:Multirrotor: A", {"ms": 2000}]]},
    {"slide": 16, "fala": "O canteiro de 12 hectares do início", "rotulo": "aponta Voos para o canteiro e as barras",
     "faz": [["apontar", "LINHA:Voos para o canteiro", {"ms": 1800}], ["esperar", 1.5], ponto(0.311, 0.83), ["esperar", 0.8], ponto(0.689, 0.90)]},
    {"slide": 16, "fala": "Já um VTOL a 16 metros por segundo", "mais": 0.8, "rotulo": "aponta VTOL: 124 ha",
     "faz": [["apontar", "LINHA:VTOL (16 m/s", {"ms": 4000}], ["esperar", 4.0], ponto(0.5, 0.3)]},
    {"slide": 16, "t": -2.5, "faz": [["sumir"]]},

    # Slide 17 — vento na altura de voo
    {"slide": 17, "fala": "Sete elevado a 0,2 dá cerca de 1,48", "rotulo": "aponta Fator e Vento na altura de voo",
     "faz": [["apontar", "LINHA:Fator (H/10)", {"ms": 3000}], ["esperar", 3.0], ["apontar", "LINHA:Vento na altura de voo", {"ms": 4000}]]},
    {"slide": 17, "fala": "o limite prático de dois terços é 8", "rotulo": "aponta Limite prático",
     "faz": [["apontar", "LINHA:Limite prático", {"ms": 2600}]]},
    {"slide": 17, "fala": "O vento na altura de voo passa do limite", "rotulo": "aponta as barras Vento na altura e Limite",
     "faz": [ponto(0.5, 0.2), ["esperar", 1.0], ponto(0.689, 0.3)]},
    {"slide": 17, "fala": "então o voo deve ser adiado", "rotulo": "aponta Decisão",
     "faz": [["apontar", "LINHA:Decisão", {"ms": 5000}]]},
    {"slide": 17, "fala": "digamos a 50 metros", "rotulo": "arrasta a altura de voo para 50 m",
     "faz": [["slider", ID("H"), 50, {"dur": 2.0}], ["apontar", "LINHA:Vento na altura de voo", {"ms": 3500}]]},
    {"slide": 17, "fala": "Só a 40 metros", "rotulo": "arrasta a altura de voo para 40 m",
     "faz": [["slider", ID("H"), 40, {"dur": 1.2}], ["apontar", "LINHA:Decisão", {"ms": 4000}]]},
    {"slide": 17, "fala": "Só que descer tem preço", "mais": 2.0, "faz": [["sumir"]]},
],
}
