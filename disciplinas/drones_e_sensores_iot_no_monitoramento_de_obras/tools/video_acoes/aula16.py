"""Ações de tela da Videoaula 16 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
ABA = "sim:#abas a[href='#{}']".format
CHIP = ".viz .hud .chip >> nth={}".format


def PONTO(fx, fy):
    """Só o cursor, num ponto do canvas (frações medidas na captura)."""
    return ["apontar", ".viz canvas", {"caixa": False, "fx": fx, "fy": fy}]


def KPI(texto, ms=3000, fy=2.6):
    """Indicador do simulador: moldura no rótulo e cursor no valor, logo abaixo. O simulador redesenha os
    indicadores e as tabelas 4 vezes por segundo; 'LINHA:' mede a caixa de uma vez só e não falha no meio do redesenho."""
    return ["apontar", "sim:LINHA:" + texto, {"ms": ms, "fy": fy}]


def REGISTRO(texto, ms=3500):
    """Linha do Registro do broker (simulador)."""
    return ["apontar", "sim:LINHA:" + texto, {"ms": ms}]


AULA = {
"troca": {2: "Pelo sumário", 19: "Recapitulando", 20: "A gente começou esta disciplina"},
"acoes": [
    # Slide 6 — máscara de privacidade, desfoque e retenção
    {"slide": 6, "fala": "Clico e aplico a máscara de privacidade", "rotulo": "clica Máscara de privacidade",
     "faz": [["clicar", BOTAO("Máscara de privacidade")]]},
    {"slide": 6, "fala": "caem de 7 para 4", "rotulo": "aponta Dados pessoais expostos: 4",
     "faz": [["apontar", CHIP(0), {"ms": 2000}]]},
    {"slide": 6, "fala": "Clico de novo e ligo o desfoque", "rotulo": "clica Desfocar rostos e placas",
     "faz": [["clicar", BOTAO("Desfocar rostos e placas")]]},
    {"slide": 6, "fala": "e os dados expostos vão a zero", "rotulo": "aponta Dados pessoais expostos: 0",
     "faz": [["apontar", CHIP(0), {"ms": 3000}]]},
    {"slide": 6, "fala": "o prazo de guarda definido", "rotulo": "clica Prazo de guarda: 30 dias",
     "faz": [["clicar", BOTAO("Prazo de guarda")], ["esperar", 0.6], ["apontar", CHIP(1), {"ms": 5000}]]},
    {"slide": 6, "fala": "Entram ainda o aviso nos acessos", "faz": [["sumir"]]},

    # Slide 11 — o caminho do dado: TLS e ACL por tópico
    # o roteiro manda ligar o TLS em "E o MQTT da Aula 12 deve rodar sobre TLS", mas a fala seguinte ainda descreve o
    # texto puro ("cartão-postal, que qualquer um no caminho lê"): o TLS só é ligado em "Com TLS, a mensagem vira carta lacrada"
    {"slide": 11, "fala": "e não na 1883, em texto puro", "rotulo": "aponta Interceptador lê a leitura: SIM",
     "faz": [["apontar", CHIP(0), {"ms": 6000}]]},
    {"slide": 11, "fala": "Com TLS, a mensagem vira carta lacrada", "rotulo": "clica MQTT com TLS (8883)",
     "faz": [["clicar", BOTAO("MQTT com TLS")], ["esperar", 1.2], ["apontar", CHIP(0), {"ms": 4000}]]},
    {"slide": 11, "fala": "Se alguém roubar a credencial dele", "rotulo": "clica Credencial do I-2 roubada",
     "faz": [["clicar", BOTAO("Credencial do I-2 roubada")], ["esperar", 1.5], ["apontar", CHIP(1), {"ms": 3500}]]},
    {"slide": 11, "fala": "Com a ACL ligada", "rotulo": "clica ACL por tópico",
     "faz": [["clicar", BOTAO("ACL por tópico")], ["esperar", 1.5], ["apontar", CHIP(1), {"ms": 3500}]]},
    {"slide": 11, "t": -2.5, "faz": [["sumir"]]},

    # Slide 14 — calculadora de senhas, teto da multa e prazo do incidente
    {"slide": 14, "fala": "umas 2,8 horas", "rotulo": "aponta 2,8 h", "faz": [PONTO(0.117, 0.220)]},
    {"slide": 14, "fala": "Agora, uma senha aleatória de 12 caracteres", "rotulo": "clica 12 de 62 símbolos, 10⁹/s (offline)",
     "faz": [["clicar", BOTAO("12 de 62")]]},
    {"slide": 14, "fala": "seriam uns cem mil anos", "rotulo": "aponta ≈ 102 mil anos", "faz": [PONTO(0.288, 0.220)]},
    {"slide": 14, "fala": "E a senha de fábrica?", "rotulo": "clica Senha de fábrica",
     "faz": [["clicar", BOTAO("Senha de fábrica")], PONTO(0.468, 0.127)]},
    {"slide": 14, "fala": "A segunda conta é a do teto da multa", "rotulo": "clica Multa",
     "faz": [["clicar", "button.btn-viz:text-is('Multa')"]]},
    {"slide": 14, "fala": "2% dá 18 milhões", "rotulo": "aponta Multa = R$ 18,0 mi", "faz": [PONTO(0.256, 0.373)]},
    {"slide": 14, "fala": "Com faturamento de 3,5 bilhões", "rotulo": "arrasta o faturamento até 3.500 R$ mi",
     "faz": [["slider", "input[type=range]:visible", 3500, {"dur": 2.5}], PONTO(0.451, 0.109), ["esperar", 1.2], PONTO(0.256, 0.373)]},
    {"slide": 14, "fala": "A terceira conta é a do prazo", "rotulo": "clica Prazo",
     "faz": [["clicar", "button.btn-viz:text-is('Prazo')"]]},
    {"slide": 14, "fala": "A construtora descobre na quinta-feira", "rotulo": "aponta qui (descoberta)", "faz": [PONTO(0.269, 0.187)]},
    {"slide": 14, "fala": "então a contagem é sexta, segunda e terça", "mais": -0.5, "rotulo": "aponta sex, seg e ter",
     "faz": [PONTO(0.340, 0.187), ["esperar", 0.5], PONTO(0.553, 0.187), ["esperar", 0.5], PONTO(0.624, 0.187)]},
    {"slide": 14, "fala": "sai até terça-feira", "rotulo": "aponta comunicação até terça seguinte", "faz": [PONTO(0.546, 0.285)]},
    {"slide": 14, "t": -3, "faz": [["sumir"]]},

    # Slide 17 — laboratório: a senha do gateway da Torre A era admin
    {"slide": 17, "fala": "gateway com admin e admin", "rotulo": "aponta Senha do GW-01: admin (fábrica)",
     "faz": [KPI("Senha do GW-01", 2500), ["esperar", 2.4], KPI("Painel do gateway na internet", 3500)]},
    {"slide": 17, "fala": "Na aba Cenários, inicio", "rotulo": "abre Cenários e inicia A senha do gateway era admin",
     "faz": [["clicar", ABA("cenarios")], ["clicar", "sim:[data-cen='admin']"]]},
    {"slide": 17, "fala": "Volto à Segurança", "rotulo": "abre Segurança e LGPD",
     "faz": [["clicar", ABA("seguranca")], ["apontar", "sim:LINHA:Registro do broker", {"ms": 2500}]]},
    {"slide": 17, "fala": "Aos 20 minutos", "rotulo": "aponta 07:20 · Varredura externa", "faz": [REGISTRO("Varredura externa encontrou")]},
    {"slide": 17, "fala": "Aos 25, ele faz login", "rotulo": "aponta 07:25 · Login admin/admin", "faz": [REGISTRO("Login admin/admin no painel")]},
    {"slide": 17, "fala": "Aos 35, copia a credencial", "rotulo": "aponta 07:35 · Invasor copia a credencial", "faz": [REGISTRO("Invasor copia a credencial")]},
    {"slide": 17, "fala": "a partir dos 50 minutos", "rotulo": "aponta Leituras falsas aceitas",
     "faz": [KPI("Leituras falsas aceitas", 4500)]},
    {"slide": 17, "fala": "Olha em Séries temporais", "rotulo": "abre Séries temporais e escolhe I-2",
     "faz": [["clicar", ABA("series")], ["escolher", "sim:#s-sensor", "Inclinômetro I-2"],
             ["apontar", "sim:#grafico", {"caixa": False, "fx": 0.8, "fy": 0.2}]]},
    {"slide": 17, "fala": "enquanto os pontos vermelhos", "rotulo": "aponta os pontos vermelhos",
     "faz": [["apontar", "sim:#grafico", {"caixa": False, "fx": 0.8, "fy": 0.8}]]},
    {"slide": 17, "fala": "Foram catorze leituras falsas aceitas", "mais": -1.0, "rotulo": "volta a Segurança e LGPD: Leituras falsas aceitas",
     "faz": [["clicar", ABA("seguranca")], KPI("Leituras falsas aceitas", 6000)]},
    # liga a ACL e repete o cenário. A primeira publicação negada só entra no registro uns 10 s depois de repetir
    # (07:50 no relógio do simulador): a ação espera esse tempo antes de apontar a linha, senão ela ainda não existe
    {"slide": 17, "fala": "Agora eu ligo a ACL por tópico", "mais": -2.5, "rotulo": "marca ACL por tópico, Cenários, Repetir este cenário, volta a Segurança",
     "faz": [["clicar", "sim:#pt-acl"], ["clicar", ABA("cenarios")], ["clicar", "sim:#btn-repetir"], ["clicar", ABA("seguranca")],
             KPI("Proteções ligadas", 2500), ["esperar", 9.0],
             REGISTRO("NEGADA pela ACL", 3000), ["esperar", 1.6], KPI("Leituras falsas aceitas", 2200), ["esperar", 1.0],
             KPI("Publicações negadas (ACL)", 3000)]},
    # liga a credencial única e repete; as tentativas recusadas entram no registro uns 5 s depois de repetir (07:25)
    {"slide": 17, "fala": "E se eu ligar também a credencial única?", "rotulo": "marca Credencial única, Cenários, Repetir este cenário, volta a Segurança",
     "faz": [["clicar", "sim:#pt-senha"], ["clicar", ABA("cenarios")], ["clicar", "sim:#btn-repetir"], ["clicar", ABA("seguranca")],
             KPI("Senha do GW-01", 2500), ["esperar", 5.0],
             REGISTRO("5 tentativas com senhas de fábrica", 7000)]},
    {"slide": 17, "t": -3, "faz": [["sumir"]]},
],
}
