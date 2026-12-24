"""Ações de tela da Videoaula 14 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
ABA = "sim:#abas a[href='#{}']".format
ESTRUTURA = "input[type=range] >> nth=1"


def PONTO(fx, fy):
    """Só o cursor, num ponto do canvas (frações medidas na captura)."""
    return ["apontar", ".viz canvas", {"caixa": False, "fx": fx, "fy": fy}]


def KPI(texto, ms=3000, fy=2.6):
    """Indicador do simulador: moldura no rótulo e cursor no valor, logo abaixo. O simulador redesenha os
    indicadores e as tabelas 4 vezes por segundo; 'LINHA:' mede a caixa de uma vez só e não falha no meio do redesenho."""
    return ["apontar", "sim:LINHA:" + texto, {"ms": ms, "fy": fy}]


AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 10 — BIM 4D em 3D
    {"slide": 10, "fala": "Arrasto da semana 22 até a 32", "rotulo": "arrasta Semana da obra até 32",
     "faz": [["slider", "input[type=range]", 32, {"dur": 4.5}]]},
    {"slide": 10, "fala": "você vê onde está", "mais": -1.5, "rotulo": "gira o prédio",
     "faz": [["arrastar", ".viz canvas", -260, 25, {"dur": 3.5, "fy": 0.62}]]},
    {"slide": 10, "t": -2.5, "faz": [["sumir"]]},

    # Slide 12 — curva S prevista e realizada
    {"slide": 12, "fala": "que começa devagar, acelera no meio da obra", "rotulo": "Mês da medição em 4, depois 8",
     "faz": [["slider", "input[type=range]", 4, {"dur": 2.5}], ["esperar", 2.5], ["slider", "input[type=range]", 8, {"dur": 2.0}]]},
    {"slide": 12, "fala": "Se a realizada fica abaixo", "mais": -1.5, "rotulo": "volta ao mês 10 e aponta −4,2 p.p.",
     "faz": [["slider", "input[type=range]", 10, {"dur": 1.5}], PONTO(0.521, 0.564)]},
    {"slide": 12, "t": -3, "faz": [["sumir"]]},

    # Slide 14 — calculadora de avanço ponderado e valor agregado
    {"slide": 14, "fala": "As fundações têm peso de 15%", "rotulo": "aponta Fundações", "faz": [PONTO(0.287, 0.100)]},
    {"slide": 14, "fala": "A estrutura tem peso de 45%", "rotulo": "aponta Estrutura", "faz": [PONTO(0.107, 0.180)]},
    {"slide": 14, "fala": "A alvenaria tem peso de 25%", "rotulo": "aponta Alvenaria", "faz": [PONTO(0.392, 0.256)]},
    {"slide": 14, "fala": "As instalações têm peso de 15%", "rotulo": "aponta Instalações", "faz": [PONTO(0.270, 0.333)]},
    {"slide": 14, "fala": "Dá 0,4075", "rotulo": "aponta AF = 40,75% e previsto 45%",
     "faz": [PONTO(0.114, 0.423), ["esperar", 2.5], PONTO(0.283, 0.459)]},
    {"slide": 14, "fala": "O VP é 45% de 20 milhões", "rotulo": "aponta VP", "faz": [PONTO(0.620, 0.197)]},
    {"slide": 14, "fala": "O VA é 40,75% de 20 milhões", "rotulo": "aponta VA", "faz": [PONTO(0.791, 0.231)]},
    {"slide": 14, "fala": "O custo real apurado", "rotulo": "aponta CR", "faz": [PONTO(0.962, 0.212)]},
    {"slide": 14, "fala": "O IDP é 8,15 sobre 9", "rotulo": "aponta IDP 0,91", "faz": [PONTO(0.620, 0.650)]},
    {"slide": 14, "fala": "O IDC é 8,15 sobre 8,6", "rotulo": "aponta IDC 0,95", "faz": [PONTO(0.620, 0.722)]},
    {"slide": 14, "fala": "o custo final estimado é 20 milhões", "rotulo": "aponta Custo final estimado", "faz": [PONTO(0.781, 0.783)]},
    {"slide": 14, "fala": "E o 4D mostra onde está o problema", "faz": [["sumir"]]},
    {"slide": 14, "fala": "Mexo aqui no avanço da estrutura", "rotulo": "arrasta Estrutura executada até 70 %",
     "faz": [["slider", ESTRUTURA, 70, {"dur": 2.5}], PONTO(0.620, 0.650)]},
    {"slide": 14, "t": -1.6, "rotulo": "devolve Estrutura a 50 %",
     "faz": [["slider", ESTRUTURA, 50, {"dur": 0.8}], ["sumir"]]},

    # Slide 16 — sombra digital e gêmeo digital
    {"slide": 16, "fala": "o dado vai sozinho da obra para o modelo", "rotulo": "clica Malha aberta e Simular recalque",
     "faz": [["clicar", BOTAO("Malha aberta")], ["esperar", 0.5], ["clicar", BOTAO("Simular recalque")]]},
    {"slide": 16, "fala": "A sombra imita a obra", "rotulo": "clica Simular recalque (para)",
     "faz": [["clicar", BOTAO("Simular recalque")]]},
    {"slide": 16, "fala": "Quando a decisão também volta", "mais": -1.5, "rotulo": "Reiniciar, Malha fechada e Simular recalque",
     "faz": [["clicar", BOTAO("Reiniciar")], ["esperar", 0.4], ["clicar", BOTAO("Malha fechada")], ["esperar", 0.4],
             ["clicar", BOTAO("Simular recalque")]]},
    {"slide": 16, "fala": "Em malha fechada, a ação chega antes", "rotulo": "aponta Situação",
     "faz": [["apontar", ".viz .hud .chip >> nth=1", {"ms": 4500}]]},
    {"slide": 16, "fala": "Na prática da construção", "faz": [["sumir"]]},

    # Slide 17 — laboratório: o sensor pinta o elemento do modelo
    {"slide": 17, "fala": "Olha a linha do I-2", "rotulo": "aponta a linha do I-2",
     "faz": [["apontar", "sim:LINHA:Cortina de estacas — painel P05", {"ms": 9000}]]},
    {"slide": 17, "fala": "a velocidade fica calculável", "rotulo": "aponta o nível do I-2",
     "faz": [["apontar", "sim:LINHA:0Fh3Wd8Lp1QsY6uRz9KcB2", {"ms": 8000, "fx": 0.93}]]},
    {"slide": 17, "fala": "Antes do voo", "rotulo": "aponta Avanço medido, Previsto e Dito na reunião",
     "faz": [KPI("Avanço medido", 3500), ["esperar", 3.8],
             KPI("Previsto (curva S)", 2000), ["esperar", 1.6],
             KPI("Dito na reunião", 2200)]},
    {"slide": 17, "fala": "Clico em Voar e processar", "rotulo": "clica Voar e processar o voo desta semana",
     "faz": [["clicar", "sim:#btn-voar"], ["esperar", 5.0], ["apontar", "sim:g.sen[data-id='I-2'] circle", {"ms": 3000}]]},
    {"slide": 17, "fala": "Volto à aba Drone e BIM", "rotulo": "abre Drone e BIM e aponta Voo de 16/11 processado",
     "faz": [["clicar", ABA("drone")], ["apontar", "sim:LINHA:Voo de 16/11 processado", {"ms": 6000}]]},
    {"slide": 17, "fala": "O avanço ponderado sobe para 40,8%", "rotulo": "aponta Avanço medido e VP · VA · CR",
     "faz": [KPI("Avanço medido", 2600), ["esperar", 2.4], KPI("VP · VA · CR", 4500)]},
    {"slide": 17, "fala": "O IDP fica em 0,91", "rotulo": "aponta IDP e IDC",
     "faz": [KPI("IDP = VA/VP", 2200), ["esperar", 1.6], KPI("IDC = VA/CR", 3500)]},
    {"slide": 17, "fala": "Então o GUID leva a leitura", "mais": 2.0, "rotulo": "desce até o avanço físico ponderado",
     "faz": [["apontar", "sim:#bars-avanco", {"ms": 6000}]]},
    {"slide": 17, "t": -3, "faz": [["sumir"]]},
],
}
