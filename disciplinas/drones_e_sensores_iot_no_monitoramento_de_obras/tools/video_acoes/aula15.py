"""Ações de tela da Videoaula 15 (ver tools/video_acoes/__init__.py)."""
BOTAO = "button.btn-viz:has-text('{}')".format
ABA = "sim:#abas a[href='#{}']".format
CHIP = ".viz .hud .chip >> nth={}".format
RAJADA = "input[type=range]:visible"


def PONTO(fx, fy):
    """Só o cursor, num ponto do canvas (frações medidas na captura)."""
    return ["apontar", ".viz canvas", {"caixa": False, "fx": fx, "fy": fy}]


def NOTIF(fy, ms=4000):
    """Tabela Notificações do simulador: moldura na tabela e cursor na linha (fração da altura; a mais nova fica em cima).
    As linhas são redesenhadas 4 vezes por segundo e só existem depois que o cenário anda; o corpo da tabela é fixo.
    Quando a fala chega aqui (relógio perto de 07:52) a tabela já tem as 4 linhas: 07:50, 07:46, 07:36 e 07:32."""
    return ["apontar", "sim:#tb-alm", {"ms": ms, "fx": 0.3, "fy": fy}]


AULA = {
"troca": {2: "Pelo sumário"},
"acoes": [
    # Slide 10 — cerca virtual em torno da escavadeira
    {"slide": 10, "fala": "Clico e o trabalhador se aproxima", "rotulo": "clica Aproximar trabalhador",
     "faz": [["clicar", BOTAO("trabalhador")]]},
    {"slide": 10, "fala": "o operador recebe um aviso na cabine", "rotulo": "aponta Aviso na cabine: SIM",
     "faz": [["apontar", CHIP(1), {"ms": 5000}]]},
    {"slide": 10, "fala": "E, em escavações, poços e galerias", "rotulo": "clica Afastar trabalhador",
     "faz": [["clicar", BOTAO("trabalhador")]]},
    {"slide": 10, "fala": "Somam-se ainda os sensores", "faz": [["sumir"]]},

    # Slide 12 — precisão, revocação e o limiar
    {"slide": 12, "fala": "Limiar baixo encontra mais situações de risco", "rotulo": "arrasta o limiar até 0,30",
     "faz": [["slider", "input[type=range]", 0.30, {"dur": 3.0}]]},
    {"slide": 12, "fala": "Limiar alto, o contrário", "rotulo": "arrasta o limiar até 0,70",
     "faz": [["slider", "input[type=range]", 0.70, {"dur": 3.0}]]},
    {"slide": 12, "fala": "ajusta-se o limiar para revocação alta", "rotulo": "volta o limiar a 0,50",
     "faz": [["slider", "input[type=range]", 0.50, {"dur": 2.5}]]},
    {"slide": 12, "fala": "E um projeto ético detecta o EPI", "faz": [["sumir"]]},

    # Slide 15 — calculadora: vento, detector e taxa de frequência
    {"slide": 15, "fala": "multiplico por 3,6 e chego a 46,8", "rotulo": "aponta 46,8 km/h e a frase ALERTA",
     "faz": [PONTO(0.438, 0.104), ["esperar", 3.5], PONTO(0.509, 0.330)]},
    {"slide": 15, "fala": "E o limite de 72 quilômetros por hora", "rotulo": "arrasta Rajada medida até 20,0 m/s",
     "faz": [["slider", RAJADA, 20, {"dur": 3.0}]]},
    {"slide": 15, "fala": "O alerta da plataforma deve disparar", "rotulo": "devolve a rajada a 13,0 m/s",
     "faz": [["slider", RAJADA, 13, {"dur": 2.0}]]},
    {"slide": 15, "fala": "A segunda conta é a do detector de capacete", "rotulo": "clica Detector",
     "faz": [["clicar", BOTAO("Detector")]]},
    {"slide": 15, "fala": "O modelo acertou 102", "mais": -1.0, "rotulo": "aponta VP 102, FN 18 e FP 34",
     "faz": [PONTO(0.114, 0.153), ["esperar", 0.8], PONTO(0.271, 0.153), ["esperar", 0.8], PONTO(0.426, 0.153)]},
    {"slide": 15, "fala": "A precisão é 102 sobre 136", "rotulo": "aponta Precisão 0,75", "faz": [PONTO(0.961, 0.247)]},
    {"slide": 15, "fala": "A revocação é 102 sobre 120", "rotulo": "aponta Revocação 0,85", "faz": [PONTO(0.961, 0.313)]},
    {"slide": 15, "fala": "O F1, que resume", "rotulo": "aponta F1 0,80", "faz": [PONTO(0.961, 0.378)]},
    {"slide": 15, "fala": "Ou seja, o modelo encontra 85%", "rotulo": "aponta a frase dos 85%", "faz": [PONTO(0.455, 0.428)]},
    {"slide": 15, "fala": "A terceira conta mostra como medir", "rotulo": "clica Taxa de frequência",
     "faz": [["clicar", BOTAO("Taxa de frequência")]]},
    {"slide": 15, "fala": "Cento e oitenta trabalhadores", "rotulo": "aponta Horas-homem", "faz": [PONTO(0.403, 0.102)]},
    {"slide": 15, "fala": "a conta é quatro vezes um milhão", "rotulo": "aponta TF ≈ 8,4", "faz": [PONTO(0.505, 0.215)]},
    {"slide": 15, "t": -3, "faz": [["sumir"]]},

    # Slide 17 — laboratório: a rajada na grua da Torre A
    {"slide": 17, "fala": "Abro a aba Cenários e clico", "rotulo": "clica Iniciar cenário (Rajada de quase 47 km/h)",
     "faz": [["clicar", "sim:[data-cen='rajada']"]]},
    {"slide": 17, "fala": "Abro Séries temporais", "rotulo": "abre Séries temporais e escolhe AN-01",
     "faz": [["clicar", ABA("series")], ["escolher", "sim:#s-sensor", "Anemômetro AN-01 (grua)"]]},
    {"slide": 17, "fala": "No gráfico há duas linhas", "rotulo": "aponta atenção 30,0 e alerta 42,0",
     "faz": [["apontar", "sim:LINHA:atenção 30,0", {"ms": 3500}], ["esperar", 3.6], ["apontar", "sim:LINHA:alerta 42,0", {"ms": 3500}]]},
    {"slide": 17, "fala": "É a rajada da nossa cena", "rotulo": "aponta a curva acima de 42",
     "faz": [["apontar", "sim:#grafico", {"caixa": False, "fx": 0.66, "fy": 0.14}]]},
    {"slide": 17, "fala": "Na aba Alarmes", "rotulo": "abre Alarmes",
     "faz": [["clicar", ABA("alarmes")], NOTIF(0.5, 2500)]},
    {"slide": 17, "fala": "Às 7h32 vem a atenção", "rotulo": "aponta 07:32 · atenção", "faz": [NOTIF(0.875, 6500)]},
    {"slide": 17, "fala": "Às 7h36 vem o alerta", "rotulo": "aponta 07:36 · alerta", "faz": [NOTIF(0.625, 6500)]},
    {"slide": 17, "fala": "Quando o vento cai", "rotulo": "aponta as normalizações",
     "faz": [NOTIF(0.375, 2500), ["esperar", 1.2], NOTIF(0.125, 3000)]},
    {"slide": 17, "fala": "O anemômetro já existia na grua", "faz": [["sumir"]]},
],
}
