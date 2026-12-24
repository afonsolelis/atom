"""Ações de tela da Videoaula 9 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
CTRL = ".ctrl:has-text('{}') input[type=range]".format
ABA = "sim:a[href='#{}']".format
TH = "sim:#v-leituras th:text-is('{}')".format


def VER(sel):
    """Leva o cursor ao alvo e rola o simulador até ele, sem clicar nem marcar (a moldura e o clique vêm no passo seguinte)."""
    return ["roda", sel, 0, {"vezes": 1}]


AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 7 — inclinômetro: do ângulo ao milímetro
    {"slide": 7, "fala": "em relação à leitura zero", "rotulo": "clica Leitura zero",
     "faz": [["clicar", BOTAO("Leitura zero")]]},
    {"slide": 7, "fala": "Somando as variações", "rotulo": "clica Hoje",
     "faz": [["clicar", BOTAO("Hoje")]]},
    {"slide": 7, "fala": "que são dez milímetros no topo", "rotulo": "aponta 10,0 mm no topo",
     "faz": [["apontar", ".hud .chip:has-text('Topo')", {"ms": 4000}]]},
    {"slide": 7, "fala": "Se os trechos de baixo também tivessem mexido", "rotulo": "clica E se o pé tivesse andado?",
     "faz": [["clicar", BOTAO("E se o pé tivesse andado?")], ["esperar", 0.8],
             ["apontar", ".hud .chip:has-text('Fundo')", {"ms": 3000}]]},
    {"slide": 7, "t": -1.2, "rotulo": "clica Hoje",
     "faz": [["clicar", BOTAO("Hoje")], ["sumir"]]},

    # Slide 9 — a escora no sol
    {"slide": 9, "fala": "Duzentos mil megapascals vezes", "rotulo": "aponta σ = 50 MPa",
     "faz": [["apontar", "LINHA:σ = 200 GPa", {"ms": 5000}]]},
    {"slide": 9, "fala": "Força é tensão vezes área", "rotulo": "aponta N = 600 kN",
     "faz": [["apontar", "LINHA:σ · A =", {"ms": 4500}]]},
    {"slide": 9, "fala": "a escora está a sessenta e sete por cento", "rotulo": "aponta a barra de utilização (67%)",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.542, "fy": 0.946}]]},
    {"slide": 9, "fala": "Agora eu vou esquentar a escora", "rotulo": "arrasta ΔT até 15 °C",
     "faz": [["slider", CTRL("ΔT desde a leitura zero"), 15, {"dur": 3.5}]]},
    {"slide": 9, "fala": "e a leitura bruta vai a quatrocentas e trinta", "rotulo": "aponta Leitura bruta",
     "faz": [["apontar", "LINHA:Leitura bruta", {"ms": 5000}]]},
    {"slide": 9, "fala": "Eu desligo a correção térmica", "rotulo": "desmarca Correção térmica",
     "faz": [["clicar", "label.chk input"], ["esperar", 0.8], ["apontar", "LINHA:σ · A =", {"ms": 4500}]]},
    {"slide": 9, "fala": "Se ninguém separa a parcela térmica", "rotulo": "aponta a barra acima de 100%",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.753, "fy": 0.946}]]},
    {"slide": 9, "fala": "Ligo a correção, e a força volta", "rotulo": "marca Correção térmica",
     "faz": [["clicar", "label.chk input"], ["esperar", 0.8], ["apontar", "LINHA:σ · A =", {"ms": 3000}]]},
    {"slide": 9, "t": -1.0, "faz": [["sumir"]]},

    # Slide 12 — calculadora do ponto de orvalho
    {"slide": 12, "fala": "Pela aproximação de Magnus", "rotulo": "aponta Ponto de orvalho",
     "faz": [["apontar", "LINHA:Ponto de orvalho", {"ms": 5500}]]},
    {"slide": 12, "fala": "A laje está a dezoito graus", "rotulo": "aponta Margem da laje e esperar",
     "faz": [["apontar", "LINHA:Margem da laje", {"ms": 6000}], ["esperar", 7.0],
             ["apontar", "LINHA:esperar", {"ms": 3000}]]},
    {"slide": 12, "fala": "Se a laje subir para vinte e um graus", "rotulo": "arrasta a Temperatura da laje até 21 °C",
     "faz": [["slider", CTRL("Temperatura da laje"), 21, {"dur": 2.5}],
             ["apontar", "LINHA:Margem da laje", {"ms": 2500}], ["esperar", 1.6],
             ["apontar", "LINHA:pode aplicar", {"ms": 3500}]]},
    {"slide": 12, "fala": "A umidade também se mede dentro dos materiais", "mais": 1.5, "faz": [["sumir"]]},

    # Slide 15 — laboratório: a escora no sol no simulador da Torre A
    {"slide": 15, "fala": "Clico em Iniciar cenário", "rotulo": "clica Iniciar cenário (Escora no sol)",
     "faz": [["clicar", "sim:button[data-cen='escora']"]]},
    {"slide": 15, "fala": "Abro Séries temporais", "rotulo": "abre Séries temporais e escolhe E-01",
     "faz": [["clicar", ABA("series")], ["escolher", "sim:#s-sensor", "Extensômetro E-01 (escora)"]]},
    {"slide": 15, "fala": "Por volta da uma da tarde", "rotulo": "aponta a curva",
     "faz": [["apontar", "sim:#grafico", {"ms": 6000}], ["esperar", 3.0]]},
    {"slide": 15, "fala": "Na aba Alarmes", "rotulo": "abre Alarmes e aponta as notificações do E-01",
     "faz": [["clicar", ABA("alarmes")], VER("sim:LINHA:Inspecionar a escora"),
             ["apontar", "sim:LINHA:Inspecionar a escora", {"ms": 6000}]]},
    {"slide": 15, "fala": "Então ligo a Compensação térmica da escora", "mais": -1.0, "rotulo": "liga Compensação térmica da escora",
     "faz": [VER("sim:#rg-termica"), ["clicar", "sim:#rg-termica"]]},
    {"slide": 15, "fala": "Repito o cenário", "rotulo": "Cenários, Repetir este cenário, Séries temporais",
     "faz": [["clicar", ABA("cenarios")], VER("sim:#btn-repetir"), ["clicar", "sim:#btn-repetir"], ["esperar", 0.5],
             ["clicar", ABA("series")], VER("sim:#grafico")]},
    {"slide": 15, "fala": "A leitura bruta continua subindo", "rotulo": "abre Leituras e filtra E-01",
     "faz": [["clicar", ABA("leituras")], ["escolher", "sim:#f-sensor", "E-01"], VER(TH("Bruto"))]},
    {"slide": 15, "fala": "chega perto de quatrocentas e trinta", "mais": 2.0, "rotulo": "aponta Bruto",
     "faz": [["apontar", TH("Bruto"), {"ms": 4500}]]},
    {"slide": 15, "fala": "A temperatura medida separou", "mais": 1.0, "rotulo": "aponta Engenharia",
     "faz": [["apontar", TH("Engenharia"), {"ms": 5000}]]},
    {"slide": 15, "t": -3, "faz": [["sumir"]]},
],
}
