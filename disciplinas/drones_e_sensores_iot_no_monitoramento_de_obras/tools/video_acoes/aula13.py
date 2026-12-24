"""Ações de tela da Videoaula 13 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
ABA = "sim:#abas a[href='#{}']".format
VELOCIDADE = "input[type=range] >> nth=1"


def KPI(texto, ms=3000, fy=2.6):
    """Indicador do simulador: moldura no rótulo e cursor no valor, logo abaixo. O simulador redesenha os
    indicadores 4 vezes por segundo; 'LINHA:' mede a caixa de uma vez só e não falha no meio do redesenho."""
    return ["apontar", "sim:LINHA:" + texto, {"ms": ms, "fy": fy}]

AULA = {
"troca": {2: "Pelo sumário", 3: "Nesta unidade a gente vai montar"},
"acoes": [
    # Slide 8 — o sensor mudo (painel do Edifício Aurora)
    {"slide": 8, "fala": "Pense no inclinômetro que parou de mandar dados", "rotulo": "clica Romper o cabo",
     "faz": [["clicar", BOTAO("Romper o cabo")]]},
    {"slide": 8, "fala": "Sensor mudo não é sensor verde", "rotulo": "clica Regra de sensor mudo",
     "faz": [["clicar", BOTAO("Regra de sensor mudo")]]},
    {"slide": 8, "fala": "Quando eu ligo essa regra", "rotulo": "aponta INC-01: SEM DADOS",
     "faz": [["apontar", ".viz .hud .chip", {"ms": 5000}]]},
    {"slide": 8, "fala": "Falta um cuidado com o público", "faz": [["sumir"]]},

    # Slide 13 — histerese desligada e ligada
    {"slide": 13, "fala": "Sem histerese, clico aqui", "rotulo": "clica Sem histerese",
     "faz": [["clicar", BOTAO("Sem histerese")]]},
    {"slide": 13, "fala": "São três alertas e duas normalizações", "rotulo": "aponta Notificações: 5",
     "faz": [["apontar", ".viz .hud .chip", {"ms": 4500}]]},
    {"slide": 13, "fala": "Agora clico em com histerese", "rotulo": "clica Com histerese",
     "faz": [["clicar", BOTAO("Com histerese")]]},
    {"slide": 13, "fala": "então sai uma notificação só", "rotulo": "aponta Notificações: 1",
     "faz": [["apontar", ".viz .hud .chip", {"ms": 4500}]]},
    {"slide": 13, "fala": "A terceira técnica é a confirmação", "faz": [["sumir"]]},

    # Slide 16 — calculadora: velocidade e tempo até o próximo nível
    {"slide": 16, "fala": "Pelo valor, ele está em atenção", "rotulo": "aponta Pelo valor, Pela velocidade e Nível",
     "faz": [["apontar", "LINHA:Pelo valor", {"ms": 3200}], ["esperar", 3.2],
             ["apontar", "LINHA:Pela velocidade", {"ms": 3500}], ["esperar", 2.6],
             ["apontar", "LINHA:Nível do I-2", {"ms": 3000}]]},
    {"slide": 16, "fala": "Quanto tempo até o alerta por valor?", "rotulo": "aponta Dias até 14 mm",
     "faz": [["apontar", "LINHA:Dias até 14 mm", {"ms": 6000}]]},
    {"slide": 16, "fala": "Até o alarme, dezoito menos 11,5", "rotulo": "aponta Dias até 18 mm",
     "faz": [["apontar", "LINHA:Dias até 18 mm", {"ms": 6000}]]},
    {"slide": 16, "fala": "Mexo aqui na velocidade", "rotulo": "arrasta Velocidade até 0,3 mm/dia",
     "faz": [["slider", VELOCIDADE, 0.3, {"dur": 3.0}]]},
    {"slide": 16, "fala": "passa de 2,1 para 8,3 dias", "rotulo": "aponta Dias até 14 mm e o nível",
     "faz": [["apontar", "LINHA:Dias até 14 mm", {"ms": 2600}], ["esperar", 2.4],
             ["apontar", "LINHA:Nível do I-2", {"ms": 2600}]]},
    {"slide": 16, "fala": "Nessa conta, quem define o nível", "rotulo": "devolve Velocidade a 1,2",
     "faz": [["slider", VELOCIDADE, 1.2, {"dur": 2.0}]]},
    {"slide": 16, "fala": "ou seja, só 5,4% dos alarmes", "rotulo": "aponta Alarmes que exigiam ação",
     "faz": [["apontar", "LINHA:Alarmes que exigiam ação", {"ms": 6000}]]},
    {"slide": 16, "t": -3, "faz": [["sumir"]]},

    # Slide 17 — laboratório: o fim de semana dos alarmes
    {"slide": 17, "fala": "O painel está como num sistema", "rotulo": "aponta Regras ligadas: 1 de 7",
     "faz": [KPI("Regras ligadas", 2500)]},
    {"slide": 17, "fala": "Vou rodar o fim de semana", "mais": -2.5, "rotulo": "abre Cenários e inicia 37 alarmes num fim de semana",
     "faz": [["clicar", ABA("cenarios")], ["clicar", "sim:[data-cen='fds']"]]},
    {"slide": 17, "fala": "Volto à aba Alarmes", "rotulo": "abre Alarmes",
     "faz": [["clicar", ABA("alarmes")], ["apontar", "sim:LINHA:o que chegou ao celular", {"caixa": False, "fy": 3.0}]]},  # tira o cursor da aba (dica)
    # o cenário leva 60 s: o total (44) só fecha no fim deste parágrafo
    {"slide": 17, "fala": "E quantas exigiam alguma ação?", "mais": 2.0, "rotulo": "aponta Notificações no cenário e Sensores em alerta",
     "faz": [KPI("Notificações no cenário", 3000), ["esperar", 2.6],
             KPI("Sensores em alerta", 3500, fy=1.7)]},
    {"slide": 17, "fala": "Agora eu ligo as duas regras", "rotulo": "marca Histerese e Persistência",
     "faz": [["clicar", "sim:#rg-histerese"], ["esperar", 0.6], ["clicar", "sim:#rg-persistencia"]]},
    {"slide": 17, "fala": "A persistência só sobe de nível", "rotulo": "aponta Regras ligadas: 3 de 7",
     "faz": [KPI("Regras ligadas", 2500)]},
    {"slide": 17, "fala": "E repito o cenário", "mais": -1.0, "rotulo": "Cenários, Repetir este cenário e volta a Alarmes",
     "faz": [["clicar", ABA("cenarios")], ["clicar", "sim:#btn-repetir"], ["esperar", 1.0], ["clicar", ABA("alarmes")],
             KPI("Notificações no cenário", 4000)]},
    {"slide": 17, "fala": "No TARP, embaixo", "rotulo": "aponta o TARP dos inclinômetros",
     "faz": [["apontar", "sim:#tarp", {"ms": 7000}]]},
    {"slide": 17, "t": -3, "faz": [["sumir"]]},
],
}
