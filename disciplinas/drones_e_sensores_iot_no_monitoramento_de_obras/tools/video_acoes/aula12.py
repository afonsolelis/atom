"""Ações de tela da Videoaula 12 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
FILTRO = "sim:button[data-f='{}']".format
# No simulador, as linhas das tabelas e os indicadores são redesenhados 4 vezes por segundo:
# "sim:LINHA:texto" acha o texto e a caixa dele num passo só, sem depender de o elemento continuar na página.
SIM = "sim:LINHA:{}".format


def VER(sel):
    """Leva o cursor ao alvo e rola o simulador até ele, sem clicar nem marcar (a moldura e o clique vêm no passo seguinte)."""
    return ["roda", sel, 0, {"vezes": 1}]


AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 6 — tópicos e curingas
    {"slide": 6, "fala": "Vou assinar obra, torre-a, mais, piezômetro", "rotulo": "aponta o filtro do assinante",
     "faz": [["apontar", "input[type=text]", {"ms": 4000}]]},
    {"slide": 6, "fala": "Na simulação, chegam os níveis de todos os piezômetros", "rotulo": "aponta Casam com o filtro: 3 de 8",
     "faz": [["apontar", ".hud .chip:has-text('Casam com o filtro')", {"ms": 5000}]]},
    {"slide": 6, "fala": "Agora vou assinar obra, barra, torre-a, barra, cerquilha", "rotulo": "clica # torre A",
     "faz": [["clicar", BOTAO("# torre A")], ["esperar", 3.5],
             ["apontar", ".hud .chip:has-text('Casam com o filtro')", {"ms": 4500}]]},
    {"slide": 6, "fala": "a cerquilha só pode ficar no final do tópico", "rotulo": "clica # no meio",
     "faz": [["clicar", BOTAO("# no meio")], ["esperar", 0.5], ["apontar", ".hud .chip", {"ms": 2500}]]},
    {"slide": 6, "t": -0.5, "faz": [["sumir"]]},

    # Slide 13 — calculadora de volume e cardinalidade
    {"slide": 13, "fala": "Sessenta sensores, lidos a cada quinze minutos", "mais": 4.0, "rotulo": "aponta Pontos por dia: 5.760",
     "faz": [["apontar", ".hud .chip:has-text('Pontos por dia')", {"ms": 6000}]]},
    {"slide": 13, "fala": "Agora vou ligar um único acelerômetro", "rotulo": "clica Acelerômetro contínuo 500 Hz",
     "faz": [["clicar", BOTAO("Acelerômetro contínuo 500 Hz")]]},
    {"slide": 13, "fala": "o que dá cerca de 130 milhões de valores por dia", "rotulo": "aponta Pontos por dia: 129,6 mi",
     "faz": [["apontar", ".hud .chip:has-text('Pontos por dia')", {"ms": 5000}]]},
    {"slide": 13, "fala": "vinte piezômetros formam vinte séries", "rotulo": "aponta Séries no índice: 20",
     "faz": [["apontar", ".hud .chip:has-text('Séries no índice')", {"ms": 3000}]]},
    {"slide": 13, "fala": "Mas imagine que alguém pôs o identificador", "rotulo": "clica Tag errada (ID da leitura)",
     "faz": [["clicar", BOTAO("Tag errada (ID da leitura)")]]},
    {"slide": 13, "fala": "e o contador dispara", "rotulo": "aponta Séries no índice",
     "faz": [["apontar", ".hud .chip:has-text('Séries no índice')", {"ms": 5000}]]},
    {"slide": 13, "t": -3.5, "rotulo": "desliga os dois botões",
     "faz": [["clicar", BOTAO("Tag errada (ID da leitura)")], ["clicar", BOTAO("Acelerômetro contínuo 500 Hz")], ["sumir"]]},

    # Slide 15 — laboratório: assine o tópico certo (aba MQTT, relógio já andando)
    {"slide": 15, "fala": "A assinatura que vem pronta", "rotulo": "aponta o campo da assinatura",
     "faz": [["apontar", "sim:#m-filtro", {"ms": 5000}]]},
    {"slide": 15, "fala": "O payload é um JSON", "rotulo": "aponta o Payload",
     "faz": [["apontar", SIM('{"ts"'), {"ms": 8000}]]},
    {"slide": 15, "fala": "Clico em todos os piezômetros", "rotulo": "clica todos os piezômetros",
     "faz": [["clicar", FILTRO("obra/torre-a/+/piezometro/+/nivel")]]},
    {"slide": 15, "fala": "Agora só chegam PZ-01", "rotulo": "aponta os tópicos entregues",
     "faz": [["apontar", SIM("piezometro/PZ-0"), {"ms": 3000}]]},
    {"slide": 15, "fala": "Clico em cerquilha barra nível", "rotulo": "clica #/nivel (inválido)",
     "faz": [["clicar", FILTRO("obra/torre-a/#/nivel")], ["esperar", 0.6], ["apontar", "sim:#m-valida", {"ms": 4500}]]},
    {"slide": 15, "fala": "Agora digito obra, torre-a, mais, mais, I-2", "rotulo": "digita obra/torre-a/+/+/I-2/#",
     "faz": [["digitar", "sim:#m-filtro", "obra/torre-a/+/+/I-2/#"]]},
    {"slide": 15, "fala": "Só chegam as leituras do inclinômetro", "mais": -1.0, "rotulo": "aponta o tópico do I-2",
     "faz": [VER(SIM("inclinometro/I-2")), ["apontar", SIM("inclinometro/I-2"), {"ms": 5500}]]},
    {"slide": 15, "fala": "Nos tópicos do broker, o status do gateway", "rotulo": "aponta status/GW-01 online",
     "faz": [VER(SIM("status/GW-01")), ["apontar", SIM("status/GW-01"), {"ms": 6000}]]},
    {"slide": 15, "fala": "Agora abro Séries temporais", "rotulo": "abre Séries temporais e escolhe PZ-03",
     "faz": [["clicar", "sim:a[href='#series']"], ["escolher", "sim:#s-sensor", "Piezômetro PZ-03"]]},
    {"slide": 15, "fala": "Embaixo está o line protocol de verdade", "rotulo": "aponta o Line protocol",
     "faz": [VER("sim:#lp"), ["apontar", "sim:#lp", {"ms": 16000}]]},
    {"slide": 15, "fala": "No volume, onze sensores", "mais": -1.0, "rotulo": "aponta Séries, Pontos por dia e Pontos por ano",
     "faz": [VER(SIM("Séries (sensores)")), ["apontar", SIM("Séries (sensores)"), {"ms": 1800}], ["esperar", 1.0],
             ["apontar", SIM("Pontos por dia"), {"ms": 2500}], ["esperar", 1.8],
             ["apontar", SIM("Pontos por ano"), {"ms": 3000}]]},
    {"slide": 15, "t": -3, "faz": [["sumir"]]},
],
}
