"""Ações de tela da Videoaula 11 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
# No simulador, os indicadores e as linhas das tabelas são redesenhados 4 vezes por segundo:
# "sim:LINHA:texto" acha o texto e a caixa dele num passo só, sem depender de o elemento continuar na página.
SIM = "sim:LINHA:{}".format


def VER(sel):
    """Leva o cursor ao alvo e rola o simulador até ele, sem clicar nem marcar (a moldura e o clique vêm no passo seguinte)."""
    return ["roda", sel, 0, {"vezes": 1}]


AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 4 — triângulo alcance × taxa × consumo
    {"slide": 4, "fala": "Redes de longo alcance e baixo consumo transmitem pouco", "rotulo": "clica LoRaWAN e NB-IoT",
     "faz": [["clicar", BOTAO("LoRaWAN")], ["esperar", 1.8], ["clicar", BOTAO("NB-IoT")]]},
    {"slide": 4, "fala": "Redes de alta taxa gastam muita energia ou alcançam pouco", "rotulo": "clica 4G/5G e Wi-Fi",
     "faz": [["clicar", BOTAO("4G/5G")], ["esperar", 1.6], ["clicar", BOTAO("Wi-Fi")]]},
    {"slide": 4, "fala": "A esses três critérios se somam", "mais": 2.0, "faz": [["sumir"]]},

    # Slide 5 — propagação: alcance de cada rede no mapa
    {"slide": 5, "fala": "do que os 2,4 gigahertz do Wi-Fi", "rotulo": "clica Wi-Fi",
     "faz": [["clicar", BOTAO("Wi-Fi")], ["esperar", 0.8],
             ["apontar", ".hud .chip:has-text('conectados')", {"ms": 4000}]]},
    {"slide": 5, "fala": "No canteiro, cada parede", "mais": -1.5, "rotulo": "clica LoRaWAN",
     "faz": [["clicar", BOTAO("LoRaWAN")], ["esperar", 1.5], ["sumir"]]},

    # Slide 6 — calculadora do orçamento de enlace
    {"slide": 6, "fala": "A perda no espaço livre, a 915 megahertz", "rotulo": "aponta FSPL = 95,2 dB",
     "faz": [["apontar", "LINHA:FSPL (915 MHz)", {"ms": 5000}]]},
    {"slide": 6, "fala": "A conta, passo a passo", "rotulo": "aponta Prx = -111,2 dBm",
     "faz": [["apontar", "LINHA:= 14 + 2 + 3", {"ms": 9000}]]},
    {"slide": 6, "fala": "Em SF7, um rádio LoRa típico ouve até menos 123 dBm", "rotulo": "aponta Sensibilidade SF7 e Fecha com folga",
     "faz": [["apontar", "LINHA:Sensibilidade SF7", {"ms": 5500}], ["esperar", 6.0],
             ["apontar", "LINHA:Fecha com folga", {"ms": 2500}]]},
    {"slide": 6, "fala": "Vou mudar para SF12", "rotulo": "clica SF12",
     "faz": [["clicar", BOTAO("SF12")], ["esperar", 0.6], ["apontar", "LINHA:Sensibilidade SF12", {"ms": 6000}]]},
    {"slide": 6, "fala": "Então por que não usar sempre SF12?", "mais": 2.0, "faz": [["sumir"]]},

    # Slide 8 — fator de espalhamento × tempo no ar × energia
    {"slide": 8, "fala": "fica no ar cerca de 62 milissegundos em SF7", "rotulo": "aponta Tempo no ar: 62 ms",
     "faz": [["apontar", ".hud .chip:has-text('Tempo no ar')", {"ms": 3000}]]},
    {"slide": 8, "fala": "Em SF12, cerca de um segundo e quarenta e oito", "rotulo": "clica SF12",
     "faz": [["clicar", BOTAO("SF12")], ["esperar", 0.5], ["apontar", ".hud .chip:has-text('Tempo no ar')", {"ms": 2500}]]},
    {"slide": 8, "fala": "a mensagem em SF7 custa uns 7,4", "mais": 3.0, "rotulo": "aponta Carga a 120 mA (24 × SF7)",
     "faz": [["apontar", ".hud .chip:has-text('Carga a 120 mA')", {"ms": 6000}]]},
    {"slide": 8, "fala": "ele ocupa o canal vinte e quatro vezes mais tempo", "rotulo": "aponta a faixa do canal",
     "faz": [["apontar", ".viz canvas", {"caixa": False, "fx": 0.5, "fy": 0.9}]]},
    {"slide": 8, "fala": "o menor SF que garanta o enlace", "rotulo": "clica SF7",
     "faz": [["clicar", BOTAO("SF7")], ["esperar", 1.5], ["sumir"]]},

    # Slide 12 — armazenar e reenviar
    {"slide": 12, "fala": "o nó deve fazer armazenar e reenviar", "rotulo": "clica Com armazenar e reenviar",
     "faz": [["clicar", BOTAO("Com armazenar e reenviar")], ["esperar", 2.0], ["sumir"]]},

    # Slide 14 — laboratório: o sinal sai do 3º subsolo? (aba Rede LoRaWAN; os controles ficam abaixo da tabela)
    {"slide": 14, "fala": "O caso difícil é o PZ-03", "rotulo": "aponta a linha do PZ-03",
     "faz": [["apontar", SIM("PZ-03"), {"ms": 3500}]]},
    {"slide": 14, "fala": "Ele está a só cinquenta e cinco metros", "rotulo": "aponta 55 m e 35 dB",
     "faz": [["apontar", SIM("55 m"), {"ms": 6500}]]},
    {"slide": 14, "fala": "recebe menos 82,5 dBm", "rotulo": "aponta -82,5 dBm e SF7",
     "faz": [["apontar", SIM("82,5 dBm"), {"ms": 2500}]]},
    {"slide": 14, "fala": "fecha em SF7 com 40,5 decibéis de margem", "mais": 1.0, "rotulo": "aponta Pior margem: PZ-03 · 40,5 dB",
     "faz": [["apontar", SIM("40,5 dB"), {"ms": 4500}]]},
    {"slide": 14, "fala": "Clico em Iniciar", "rotulo": "clica Iniciar e arrasta as perdas para 70 dB",
     "faz": [["clicar", "sim:#btn-rodar"], VER("sim:#r-perda"), ["slider", "sim:#r-perda", 70, {"dur": 2.0}]]},
    {"slide": 14, "fala": "O ADR sobe o PZ-03 para SF9", "mais": 1.5, "rotulo": "aponta SF9, 11,5 dB e 6,9 anos",
     "faz": [VER(SIM("SF9")), ["apontar", SIM("SF9"), {"ms": 3000}], ["esperar", 2.4],
             ["apontar", SIM("6,9 anos"), {"ms": 3500}]]},
    {"slide": 14, "fala": "Agora noventa", "rotulo": "arrasta as perdas para 90 dB",
     "faz": [VER("sim:#r-perda"), ["slider", "sim:#r-perda", 90, {"dur": 1.5}], ["apontar", "sim:#rede-nota", {"ms": 6000}]]},
    {"slide": 14, "fala": "e a fila no nó começa a crescer", "mais": -0.5, "rotulo": "aponta Leituras na fila",
     "faz": [VER(SIM("Leituras na fila")), ["apontar", SIM("Leituras na fila"), {"ms": 3500}]]},
    {"slide": 14, "fala": "Volto para 35", "mais": -1.0, "rotulo": "arrasta as perdas de volta para 35 dB",
     "faz": [VER("sim:#r-perda"), ["slider", "sim:#r-perda", 35, {"dur": 1.5}]]},
    {"slide": 14, "fala": "Agora desligo o ADR", "mais": 0.5, "rotulo": "desmarca ADR (taxa adaptativa)",
     "faz": [VER("sim:#r-adr"), ["clicar", "sim:#r-adr"], ["apontar", "sim:#rede-nota", {"ms": 3500}], ["esperar", 3.0],
             VER(SIM("1,4 anos")), ["apontar", SIM("1,4 anos"), {"ms": 5000}]]},
    {"slide": 14, "fala": "Por fim, ligo o Gateway com 4G de reserva", "rotulo": "marca Gateway com 4G de reserva",
     "faz": [VER("sim:#r-4g"), ["clicar", "sim:#r-4g"]]},
    {"slide": 14, "fala": "Nada muda na tabela", "mais": 1.0, "rotulo": "aponta Saída para a internet (fibra)",
     "faz": [VER(SIM("Saída para a internet")), ["apontar", SIM("Saída para a internet"), {"ms": 5000}]]},
    {"slide": 14, "t": -3.5, "rotulo": "clica Pausar",
     "faz": [["clicar", "sim:#btn-rodar"], ["esperar", 1.0], ["sumir"]]},
],
}
