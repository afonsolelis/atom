"""Ações de tela da Videoaula 10 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
CTRL = ".ctrl:has-text('{}') input[type=range]".format
KPI = "sim:LINHA:{}".format  # os indicadores são redesenhados 4 vezes por segundo: LINHA acha o rótulo num passo só
TH = "sim:#v-leituras th:text-is('{}')".format

AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 5 — ponte de Wheatstone
    {"slide": 5, "fala": "O resultado é da ordem de microvolts", "rotulo": "arrasta a Deformação até 1.000 µε",
     "faz": [["slider", CTRL("Deformação ε"), 1000, {"dur": 3.0}], ["apontar", "LINHA:= 3,3 × 2", {"ms": 3500}]]},
    {"slide": 5, "fala": "O condicionamento também inclui", "rotulo": "volta a Deformação para 100 µε",
     "faz": [["slider", CTRL("Deformação ε"), 100, {"dur": 3.0}], ["esperar", 1.0], ["sumir"]]},

    # Slide 6 — laço de corrente 4–20 mA
    {"slide": 6, "fala": "O zero da escala fica em quatro miliampères", "rotulo": "arrasta a Pressão até 0 kPa",
     "faz": [["slider", CTRL("Pressão no piezômetro"), 0, {"dur": 2.0}]]},
    {"slide": 6, "fala": "se a corrente cair a zero", "rotulo": "marca Romper o cabo",
     "faz": [["clicar", "label.chk input"]]},
    {"slide": 6, "fala": "Para o microcontrolador ler", "rotulo": "desmarca Romper o cabo",
     "faz": [["clicar", "label.chk input"]]},
    {"slide": 6, "fala": "quatro a vinte miliampères viram zero vírgula quarenta e oito", "rotulo": "arrasta a Pressão até 200 kPa",
     "faz": [["slider", CTRL("Pressão no piezômetro"), 200, {"dur": 3.0}], ["apontar", "LINHA:V = I × 120", {"ms": 4000}]]},
    {"slide": 6, "fala": "Na tela está o piezômetro de zero a duzentos", "rotulo": "volta a Pressão para 70 kPa",
     "faz": [["slider", CTRL("Pressão no piezômetro"), 70, {"dur": 3.0}]]},
    {"slide": 6, "fala": "A corrente é quatro mais setenta", "rotulo": "aponta I = 9,60 mA",
     "faz": [["apontar", "LINHA:I = 4 + p", {"ms": 6000}]]},
    {"slide": 6, "fala": "em que a pressão é a corrente menos quatro", "rotulo": "aponta p = 70 kPa",
     "faz": [["apontar", "LINHA:p = (I", {"ms": 8000}]]},
    {"slide": 6, "fala": "Os sensores de corda vibrante são um terceiro caso", "faz": [["sumir"]]},

    # Slide 7 — quantos bits tem o ADC
    {"slide": 7, "fala": "cada degrau vale uns quatro vírgula nove milivolts", "rotulo": "aponta 1 LSB = 4,9 mV",
     "faz": [["apontar", ".hud .chip:has-text('1 LSB')", {"ms": 4000}]]},
    {"slide": 7, "fala": "Passo para doze bits", "rotulo": "clica 12 bits · ESP32",
     "faz": [["clicar", BOTAO("12 bits")]]},
    {"slide": 7, "fala": "Passo para dezesseis bits", "rotulo": "clica 16 bits · ADS1115",
     "faz": [["clicar", BOTAO("16 bits")]]},
    {"slide": 7, "t": -3, "faz": [["sumir"]]},

    # Slide 8 — por que a linha ficou reta
    {"slide": 8, "fala": "O sinal inteiro, de cento e sessenta e cinco microvolts", "rotulo": "aponta Sinal no ADC e Degraus: 0",
     "faz": [["apontar", ".hud .chip:has-text('Sinal no ADC')", {"ms": 4000}], ["esperar", 4.0],
             ["apontar", ".hud .chip:has-text('Degraus')", {"ms": 3500}]]},
    {"slide": 8, "fala": "A solução é amplificar", "rotulo": "clica Ganho 500",
     "faz": [["clicar", BOTAO("Ganho 500")]]},
    {"slide": 8, "fala": "uns cem degraus do ADC", "rotulo": "aponta Degraus: 102",
     "faz": [["apontar", ".hud .chip:has-text('Degraus')", {"ms": 4000}]]},
    {"slide": 8, "fala": "Os valores são ilustrativos", "mais": 2.0, "faz": [["sumir"]]},

    # Slide 12 — calculadora de autonomia
    {"slide": 12, "fala": "a média dá uns zero vírgula oitenta e dois miliampère", "rotulo": "aponta Consumo médio e Autonomia",
     "faz": [["apontar", "LINHA:Consumo médio", {"ms": 3500}], ["esperar", 3.6],
             ["apontar", "LINHA:Autonomia em horas", {"ms": 3200}], ["esperar", 3.3],
             ["apontar", "LINHA:Autonomia em dias", {"ms": 3500}]]},
    {"slide": 12, "fala": "Agora eu mudo só o consumo dormindo", "rotulo": "arrasta o Consumo dormindo até 10 mA",
     "faz": [["slider", CTRL("Consumo dormindo"), 10, {"dur": 3.0}]]},
    {"slide": 12, "fala": "A média sobe para dez vírgula seis", "rotulo": "aponta Consumo médio e Autonomia em dias",
     "faz": [["apontar", "LINHA:Consumo médio", {"ms": 3500}], ["esperar", 4.2],
             ["apontar", "LINHA:Autonomia em dias", {"ms": 4000}]]},
    {"slide": 12, "fala": "Quem decide a autonomia é o sono", "rotulo": "aponta a barra Dormindo",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.595, "fy": 0.45}]]},
    {"slide": 12, "fala": "E o protótipo do estagiário?", "rotulo": "arrasta a Capacidade da bateria até 500 mAh",
     "faz": [["slider", CTRL("Capacidade útil da bateria"), 500, {"dur": 3.5}]]},
    {"slide": 12, "fala": "dá umas quarenta e sete horas", "rotulo": "aponta Autonomia em horas e em dias",
     "faz": [["apontar", "LINHA:Autonomia em horas", {"ms": 2500}], ["esperar", 2.2],
             ["apontar", "LINHA:Autonomia em dias", {"ms": 3500}]]},
    {"slide": 12, "fala": "Num gateway ou numa câmera", "faz": [["sumir"]]},

    # Slide 15 — laboratório: três horas sem internet (o cenário começa sozinho ao entrar no slide)
    # A 140 palavras por minuto a fala chega a "Às oito horas" 24 s depois de o slide entrar, e o simulador chega
    # às 08:00 em 12 s. Para a tela acompanhar a fala, o relógio é pausado antes das 08:00 e solto em "Às oito horas".
    {"slide": 15, "fala": "São sete da manhã", "rotulo": "clica Pausar (segura o relógio antes das 08:00)",
     "faz": [["clicar", "sim:#btn-rodar"], ["apontar", "sim:#relogio", {"ms": 3000}]]},
    {"slide": 15, "fala": "Na aba Leituras, cada linha é uma mensagem", "rotulo": "aponta Leituras recebidas e as colunas",
     "faz": [["apontar", KPI("Leituras recebidas"), {"ms": 2000}], ["esperar", 1.5],
             ["apontar", TH("Bruto"), {"ms": 1200}], ["esperar", 0.4],
             ["apontar", TH("Engenharia"), {"ms": 1200}], ["esperar", 0.4],
             ["apontar", TH("Bateria"), {"ms": 1200}], ["esperar", 0.4],
             ["apontar", TH("Rede"), {"ms": 1500}]]},
    {"slide": 15, "fala": "Às oito horas, a fibra do escritório de obra cai", "mais": -2.0, "rotulo": "clica Iniciar (o relógio volta a andar)",
     "faz": [["clicar", "sim:#btn-rodar"]]},
    {"slide": 15, "fala": "As leituras recebidas param em oitenta e seis", "rotulo": "aponta Leituras recebidas (86)",
     "faz": [["apontar", KPI("Leituras recebidas"), {"ms": 3000}]]},
    {"slide": 15, "fala": "e o indicador Na fila dos nós começa a subir", "rotulo": "aponta Na fila dos nós",
     "faz": [["apontar", KPI("Na fila dos nós"), {"ms": 9000}]]},
    {"slide": 15, "fala": "Às nove, são umas oitenta e seis", "rotulo": "aponta Na fila dos nós",
     "faz": [["apontar", KPI("Na fila dos nós"), {"ms": 7000}]]},
    {"slide": 15, "fala": "A fila zera de uma vez", "rotulo": "aponta a fila em 0 e as Reenviadas (258)",
     "faz": [["apontar", KPI("Na fila dos nós"), {"ms": 2000}], ["esperar", 1.4],
             ["apontar", KPI("Reenviadas (guardadas"), {"ms": 3000}]]},
    {"slide": 15, "fala": "Marco só com problema", "rotulo": "marca só com problema",
     "faz": [["clicar", "sim:#f-problema"]]},
    {"slide": 15, "fala": "Na coluna Medição, em UTC", "rotulo": "aponta Medição (UTC)",
     "faz": [["apontar", TH("Medição (UTC)"), {"ms": 4000}]]},
    # a hora de medição das primeiras linhas reenviadas (logo abaixo do cabeçalho da coluna)
    {"slide": 15, "fala": "mas trazem a hora em que foram medidas", "rotulo": "percorre as horas das linhas reenviadas",
     "faz": [["apontar", TH("Medição (UTC)"), {"caixa": False, "fy": 1.5}], ["esperar", 1.6],
             ["apontar", TH("Medição (UTC)"), {"caixa": False, "fy": 2.45}], ["esperar", 1.6],
             ["apontar", TH("Medição (UTC)"), {"caixa": False, "fy": 4.35}]]},
    {"slide": 15, "fala": "O relógio do topo está no horário local", "rotulo": "aponta o relógio",
     "faz": [["apontar", "sim:#relogio", {"ms": 5000}]]},
    {"slide": 15, "fala": "Nenhuma leitura se perdeu", "mais": 1.0, "faz": [["sumir"]]},
],
}
