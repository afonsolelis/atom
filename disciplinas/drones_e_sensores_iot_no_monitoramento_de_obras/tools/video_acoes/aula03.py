"""Ações de tela da Videoaula 3 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
ROTULO = ".rotulo3d:has-text('{}')".format
ITEM = "button.item:has-text('{}')".format
CANVAS = ".viz canvas"
ALTURA, DISTANCIA, PEDESTRES = "input[data-id='h']", "input[data-id='d']", "input[data-id='off']"


def ponto(fx, fy):
    return ["apontar", CANVAS, {"caixa": False, "fx": fx, "fy": fy}]


# tira o cursor de cima do botão: com o mouse em cima, o botão desligado parece aceso
SAI_DO_BOTAO = ["passar", CANVAS, 0.6, 0.62, {"fy": 0.6, "dur": 0.3}]


AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 7 — escala real em 3D: 120 m, 30 m e a barreira
    {"slide": 7, "fala": "A cena está em escala real", "mais": 1.5, "rotulo": "aponta o prédio e o teto de 120 m",
     "faz": [["apontar", ROTULO("Prédio de 40 pavimentos"), {"ms": 2500}], ["esperar", 2.2],
             ["apontar", ROTULO("Teto da categoria aberta"), {"ms": 2500}]]},
    {"slide": 7, "fala": "Eu levo o drone até o limite", "rotulo": "arrasta a altura para 120 m",
     "faz": [["slider", ALTURA, 120, {"dur": 1.6}]]},
    {"slide": 7, "fala": "e com um passo acima", "rotulo": "sobe para 125 m e volta a 120 m",
     "faz": [["slider", ALTURA, 125, {"dur": 0.6}], ["esperar", 1.3], ["slider", ALTURA, 120, {"dur": 0.6}]]},
    {"slide": 7, "fala": "Agora aproximo das pessoas", "rotulo": "arrasta a distância para 30 m",
     "faz": [["slider", DISTANCIA, 30, {"dur": 1.8}]]},
    {"slide": 7, "fala": "e passo para dentro", "rotulo": "arrasta a distância para 25 m",
     "faz": [["slider", DISTANCIA, 25, {"dur": 0.8}]]},
    {"slide": 7, "fala": "Com a barreira ligada, a regra muda", "rotulo": "clica Barreira de proteção",
     "faz": [["clicar", BOTAO("Barreira de proteção")]]},
    {"slide": 7, "t": -4.5, "rotulo": "clica Barreira de proteção (desliga)",
     "faz": [["clicar", BOTAO("Barreira de proteção")], ["esperar", 0.6], SAI_DO_BOTAO, ["sumir"]]},

    # Slide 10 — calendário do SARPAS
    {"slide": 10, "fala": "para voar na sexta-feira, dia 20", "rotulo": "aponta o voo (20), o pedido (16) e a legenda",
     "faz": [ponto(0.77, 0.36), ["esperar", 2.0], ponto(0.23, 0.36), ["esperar", 2.4], ponto(0.27, 0.60)]},
    {"slide": 10, "fala": "Clico em BVLOS", "rotulo": "clica BVLOS: 8 dias",
     "faz": [["clicar", BOTAO("BVLOS: 8 dias")]]},
    {"slide": 10, "fala": "Já a foto de inspeção", "rotulo": "clica Aerolevantamento: 4 dias",
     "faz": [["clicar", BOTAO("Aerolevantamento: 4 dias")]]},
    {"slide": 10, "t": -3, "faz": [["sumir"]]},

    # Slide 11 — Anatel: faixas e selo de homologação
    {"slide": 11, "fala": "as faixas de 2,4 e de 5,8 gigahertz", "rotulo": "aponta as faixas de 2,4 e 5,8 GHz",
     "faz": [ponto(0.312, 0.80), ["esperar", 1.4], ponto(0.792, 0.80)]},
    {"slide": 11, "fala": "confira o selo e o código de homologação", "rotulo": "aponta a etiqueta do produto",
     "faz": [ponto(0.90, 0.19)]},
    {"slide": 11, "fala": "Isso volta na Unidade 3", "rotulo": "clica Sensores IoT (Unidade 3)",
     "faz": [["clicar", BOTAO("Sensores IoT")]]},
    {"slide": 11, "t": -3, "faz": [["sumir"]]},

    # Slide 13 — quanto do canteiro dá para voar
    {"slide": 13, "fala": "A largura dessa faixa é 50 menos 30", "rotulo": "aponta a área voável",
     "faz": [ponto(0.5, 0.19)]},
    {"slide": 13, "fala": "e dividindo por 4 mil dá 40%", "rotulo": "aponta os 40%",
     "faz": [ponto(0.94, 0.955), ["esperar", 1.6], ponto(0.18, 0.955)]},
    {"slide": 13, "fala": "A primeira é interditar a calçada", "mais": 5.0, "rotulo": "arrasta os pedestres para 10 m",
     "faz": [["slider", PEDESTRES, 10, {"dur": 3.0}]]},
    {"slide": 13, "fala": "A segunda é uma barreira capaz", "mais": -3.0, "rotulo": "volta a 0 m e clica Barreira de proteção",
     "faz": [["slider", PEDESTRES, 0, {"dur": 1.5}], ["clicar", BOTAO("Barreira de proteção")]]},
    {"slide": 13, "fala": "um tapume comum não foi pensado", "rotulo": "clica Barreira de proteção (desliga)",
     "faz": [["clicar", BOTAO("Barreira de proteção")], ["esperar", 0.6], SAI_DO_BOTAO]},
    {"slide": 13, "t": -3, "faz": [["sumir"]]},

    # Slide 15 — checklist regulatório
    {"slide": 15, "fala": "Categoria no RBAC 100", "rotulo": "marca Categoria",
     "faz": [["clicar", ITEM("Categoria no RBAC"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "Cadastro no SISANT", "rotulo": "marca SISANT",
     "faz": [["clicar", ITEM("SISANT"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "Piloto habilitado", "rotulo": "marca Piloto",
     "faz": [["clicar", ITEM("Piloto remoto"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "Seguro contra terceiros", "rotulo": "marca Seguro",
     "faz": [["clicar", ITEM("Seguro com cobertura"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "Avaliação de risco.", "rotulo": "marca Avaliação de risco",
     "faz": [["clicar", ITEM("Avaliação de risco"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "Pedido no SARPAS", "rotulo": "marca SARPAS",
     "faz": [["clicar", ITEM("Pedido no SARPAS"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "Aerolevantamento, sim ou não", "rotulo": "marca Aerolevantamento",
     "faz": [["clicar", ITEM("Aerolevantamento"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "Homologação Anatel", "rotulo": "marca Anatel",
     "faz": [["clicar", ITEM("homologação da Anatel"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "E LGPD", "rotulo": "marca LGPD",
     "faz": [["clicar", ITEM("LGPD"), {"fx": 0.06}]]},
    {"slide": 15, "fala": "a tela mostra pronto para voar", "rotulo": "aponta Pronto para voar",
     "faz": [["apontar", "LINHA:Pronto para voar", {"ms": 2500}]]},
    {"slide": 15, "fala": "Três deles pegam mais gente", "rotulo": "aponta SARPAS, aerolevantamento e LGPD",
     "faz": [["apontar", ITEM("Pedido no SARPAS"), {"ms": 2200}], ["esperar", 1.4],
             ["apontar", ITEM("Aerolevantamento"), {"ms": 2600}], ["esperar", 2.0],
             ["apontar", ITEM("LGPD"), {"ms": 2500}]]},
    {"slide": 15, "fala": "Minha sugestão é imprimir", "mais": 2.0, "faz": [["sumir"]]},
],
}
