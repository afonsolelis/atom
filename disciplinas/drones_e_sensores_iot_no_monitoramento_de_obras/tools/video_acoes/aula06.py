"""Ações de tela da Videoaula 6 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
CHIP = ".viz .chip:has-text('{}')".format

AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 5 — pseudodistância (o controle já abre em 1,00 µs)
    {"slide": 5, "fala": "um erro de um microssegundo", "rotulo": "aponta 300 m e 0,30 km",
     "faz": [["apontar", "LINHA:Erro na distância", {"ms": 4500}], ["esperar", 4.5],
             ["apontar", "LINHA:Em quilômetros", {"ms": 2500}]]},
    {"slide": 5, "fala": "pelo menos quatro satélites", "rotulo": "aponta Incógnitas: 4 satélites",
     "faz": [["apontar", "LINHA:Incógnitas", {"ms": 7000}]]},
    {"slide": 5, "fala": "Existe uma segunda medida", "faz": [["sumir"]]},

    # Slide 7 — PDOP
    {"slide": 7, "fala": "o PDOP fica perto de 2", "rotulo": "aponta PDOP = 2,0",
     "faz": [["apontar", "LINHA:PDOP =", {"ms": 2200}]]},
    {"slide": 7, "fala": "Agora eu agrupo os satélites num canto", "rotulo": "clica Agrupados (ao lado de um prédio)",
     "faz": [["clicar", BOTAO("Agrupados")]]},
    {"slide": 7, "fala": "e o PDOP vai a quase 8", "rotulo": "aponta PDOP = 7,8",
     "faz": [["apontar", "LINHA:PDOP =", {"ms": 4000}]]},
    {"slide": 7, "fala": "Com PDOP 2 e erro de 2 metros", "rotulo": "clica Bem espalhados e aponta 4,0 m",
     "faz": [["clicar", BOTAO("Bem espalhados")], ["esperar", 2.2], ["apontar", "LINHA:× 2,0 m", {"ms": 5000}]]},
    {"slide": 7, "t": -3, "faz": [["sumir"]]},

    # Slide 9 — 8 mm + 1 ppm
    {"slide": 9, "fala": "8 milímetros mais 1 ppm na horizontal", "rotulo": "arrasta a distância para 0 km",
     "faz": [["slider", "input[data-id='D']", 0, {"dur": 3.0}], ["apontar", "LINHA:Horizontal: 8 mm", {"ms": 2500}],
             ["esperar", 2.3], ["apontar", "LINHA:Vertical: 15 mm", {"ms": 2500}]]},
    {"slide": 9, "fala": "A 12 quilômetros da base", "rotulo": "arrasta de volta para 12 km",
     "faz": [["slider", "input[data-id='D']", 12, {"dur": 2.0}]]},
    {"slide": 9, "fala": "que dá 20 milímetros na horizontal", "mais": -0.5, "rotulo": "aponta 20 mm e 27 mm",
     "faz": [["apontar", "LINHA:Horizontal: 8 mm", {"ms": 2300}], ["esperar", 1.6],
             ["apontar", "LINHA:Vertical: 15 mm", {"ms": 2500}]]},
    {"slide": 9, "t": -1.2, "faz": [["sumir"]]},

    # Slide 11 — o erro da base desloca tudo
    {"slide": 11, "fala": "Se eu desloco a coordenada da base", "rotulo": "arrasta o erro da base para 1,5 m",
     "faz": [["slider", "input[data-id='e']", 1.5, {"dur": 3.0}], ["apontar", ".viz .chip >> nth=0", {"ms": 3000}]]},
    {"slide": 11, "fala": "as distâncias internas continuam perfeitas", "rotulo": "aponta Distância interna: 20,00 m",
     "faz": [["apontar", CHIP("Distância interna"), {"ms": 5000}]]},
    {"slide": 11, "fala": "O erro da base vira erro de todo o levantamento", "faz": [["sumir"]]},

    # Slide 14 — RMSE e média dos resíduos
    {"slide": 14, "fala": "Mas não pare no RMSE", "rotulo": "arrasta o viés para +5,0 cm",
     "faz": [["slider", "input[data-id='b']", 5, {"dur": 3.0}], ["esperar", 0.8],
             ["apontar", "LINHA:Especificação RMSE", {"ms": 3000}]]},
    {"slide": 14, "fala": "é a média que denuncia o viés", "rotulo": "aponta a linha amarela da média",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.93, "fy": 0.383}], ["esperar", 2.5],
             ["apontar", "LINHA:Média dos", {"ms": 3000}], ["esperar", 2.5], ["apontar", "LINHA:5,91 cm", {"ms": 3500}]]},
    {"slide": 14, "t": -3, "faz": [["sumir"]]},
],
}
