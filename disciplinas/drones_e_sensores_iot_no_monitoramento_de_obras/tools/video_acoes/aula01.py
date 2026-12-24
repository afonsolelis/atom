"""Ações de tela da Videoaula 1 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format

AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 6 — canteiro conectado em 3D
    {"slide": 6, "fala": "Um drone sobrevoa o canteiro inteiro", "rotulo": "gira e aproxima a cena",
     "faz": [["arrastar", ".viz canvas", 310, 30, {"dur": 3.5, "fx": 0.2}], ["roda", ".viz canvas", -90, {"vezes": 3}]]},
    {"slide": 6, "fala": "Sensores em contenções e estruturas", "rotulo": "aponta Leituras recebidas",
     "faz": [["apontar", ".viz :text('Leituras recebidas')", {"ms": 4000}]]},
    {"slide": 6, "t": -4, "faz": [["sumir"]]},

    # Slide 8 — malha aberta × malha fechada
    {"slide": 8, "fala": "Em malha aberta, você mede e arquiva", "rotulo": "clica Malha aberta",
     "faz": [["clicar", BOTAO("Malha aberta")]]},
    {"slide": 8, "fala": "Em malha fechada, a medição realimenta", "rotulo": "clica Malha fechada",
     "faz": [["clicar", BOTAO("Malha fechada")]]},
    # o fim da fala descreve o gráfico em tempo fixo: volta para a malha aberta
    {"slide": 8, "fala": "só por tempo fixo", "mais": -1.5, "rotulo": "clica Malha aberta",
     "faz": [["clicar", BOTAO("Malha aberta")]]},
    {"slide": 8, "t": -3, "faz": [["sumir"]]},

    # Slide 10 — curva S
    {"slide": 10, "fala": "No começo, ela é suave", "rotulo": "passa o mouse do mês 0 ao 12",
     "faz": [["passar", ".viz canvas", 0.053, 0.919, {"fy": 0.47, "dur": 13}]]},
    {"slide": 10, "fala": "A curva S pode ser física", "mais": 2.0, "rotulo": "clica Físico-financeira",
     "faz": [["clicar", BOTAO("Físico-financeira")]]},
    {"slide": 10, "fala": "Se o realizado está abaixo do previsto", "rotulo": "clica Física (%) e para no mês 5",
     "faz": [["clicar", BOTAO("Física (%)")], ["apontar", ".viz canvas", {"caixa": False, "fx": 0.414, "fy": 0.47}]]},
    {"slide": 10, "t": -3, "faz": [["sumir"]]},

    # Slide 14 — calculadora do avanço ponderado e do valor agregado
    {"slide": 14, "fala": "Dá 0,195 mais 0,08 mais 0,05", "rotulo": "aponta %AF e VA",
     "faz": [["apontar", "LINHA:Avanço físico %AF", {"ms": 4500}], ["esperar", 4.5], ["apontar", "LINHA:VA = %AF", {"ms": 4000}]]},
    {"slide": 14, "fala": "O cronograma previa 37 e meio por cento", "rotulo": "aponta as barras VP e CR",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.311, "fy": 0.30}], ["esperar", 3.0],
             ["apontar", ".viz canvas", {"caixa": False, "fx": 0.689, "fy": 0.30}]]},
    {"slide": 14, "fala": "O IDP é 1,3 dividido por 1,5", "rotulo": "aponta IDP",
     "faz": [["apontar", "LINHA:IDP = VA / VP", {"ms": 3500}]]},
    {"slide": 14, "fala": "O IDC é 1,3 dividido por 1,45", "rotulo": "aponta IDC",
     "faz": [["apontar", "LINHA:IDC = VA / CR", {"ms": 3500}]]},
    {"slide": 14, "fala": "E a ENT é 4 milhões", "rotulo": "aponta ENT",
     "faz": [["apontar", "LINHA:ENT ≈ ONT / IDC", {"ms": 6000}]]},
    {"slide": 14, "fala": "A resposta ao cliente cabe em duas frases", "rotulo": "aponta Diagnóstico",
     "faz": [["apontar", "LINHA:Diagnóstico", {"ms": 8000}]]},
    {"slide": 14, "t": -3, "faz": [["sumir"]]},

    # Slide 15 — sensibilidade do volume medido
    {"slide": 15, "fala": "vou arrastar o volume medido", "rotulo": "arrasta o volume para 36.000 m³",
     "faz": [["slider", "input[type=range]", 36000, {"dur": 4.0}]]},
    {"slide": 15, "fala": "e o VA cai 60 mil reais", "rotulo": "aponta a diferença de VA",
     "faz": [["apontar", "LINHA:Diferença de VA", {"ms": 5000}]]},
    {"slide": 15, "t": -3, "faz": [["sumir"]]},

    # Slide 16 — laboratório no simulador da Torre A
    {"slide": 16, "fala": "Clico em Iniciar", "rotulo": "clica Iniciar",
     "faz": [["clicar", "sim:#btn-rodar"]]},
    {"slide": 16, "fala": "Clico no I-2", "rotulo": "clica no ponto I-2",
     "faz": [["clicar", "sim:g.sen[data-id='I-2'] circle"]]},
    {"slide": 16, "fala": "Os limites são 10, 14 e 18", "rotulo": "aponta Limites",
     "faz": [["apontar", "sim:LINHA:Limites", {"ms": 5000}]]},
    {"slide": 16, "fala": "cada nível tem uma ação combinada", "rotulo": "aponta Ação (TARP)",
     "faz": [["apontar", "sim:LINHA:Ação (TARP)", {"ms": 7000}]]},
    {"slide": 16, "fala": "Na aba Leituras", "rotulo": "abre Leituras e filtra I-2",
     "faz": [["clicar", "sim:a:text-is('Leituras')"], ["escolher", "sim:#f-sensor", "I-2"],
             ["apontar", "sim:th:text-is('Medição (UTC)')", {"ms": 2200}], ["esperar", 2.0],
             ["apontar", "sim:th:text-is('Bruto')", {"ms": 2200}], ["esperar", 2.0],
             ["apontar", "sim:th:text-is('Engenharia')", {"ms": 2500}]]},
    {"slide": 16, "fala": "E na aba Drone e BIM", "rotulo": "abre Drone e BIM",
     "faz": [["clicar", "sim:a:text-is('Drone e BIM')"], ["apontar", "sim:.kpi:has-text('Avanço medido')", {"ms": 2500}]]},
    {"slide": 16, "fala": "o cronograma previa 45%", "rotulo": "aponta Previsto",
     "faz": [["apontar", "sim:.kpi:has-text('Previsto')", {"ms": 2500}]]},
    {"slide": 16, "fala": "O IDP fica em 0,86", "rotulo": "aponta IDP",
     "faz": [["apontar", "sim:.kpi:has-text('IDP')", {"ms": 3500}]]},
    {"slide": 16, "fala": "Nos dois casos", "rotulo": "desce até o avanço físico ponderado",
     "faz": [["apontar", "sim:h2:has-text('Avanço físico ponderado')", {"ms": 4000}]]},
    {"slide": 16, "t": -3.5, "rotulo": "clica Pausar",
     "faz": [["clicar", "sim:#btn-rodar"], ["esperar", 1.0], ["sumir"]]},
],
}
