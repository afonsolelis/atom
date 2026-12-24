"""Ações de tela de cada videoaula para tools/gravar_video.py.

Cada aula tem um arquivo tools/video_acoes/aulaNN.py com:

AULA = {
    "troca": {slide: "trecho da fala em que o slide entra"},   # só para linhas [TELA] com mais de um slide
    "acoes": [ {"slide": n, "fala": "trecho da fala", "rotulo": "o que aparece no teleprompter", "faz": [passos]} ],
}

Quando a ação acontece:
    "fala": "trecho"   no instante em que a fala chega a esse trecho (o trecho precisa existir na fala do slide);
                       "mais": s  soma s segundos a esse instante.
    "t": s             s segundos depois de o slide entrar; se negativo, s segundos antes de o slide sair.

Passos (métodos de Palco em gravar_video.py). O seletor é CSS/Playwright dentro do slide ativo;
com o prefixo "sim:" ele vale dentro do simulador embutido (iframe).
    ["clicar", sel]                          ["apontar", sel, {"ms": 2600}]      (moldura amarela em volta)
    ["apontar", sel, {"caixa": False, "fx": .3, "fy": .4}]   (só o cursor, num ponto do elemento)
    ["arrastar", sel, dx, dy, {"dur": 3}]    ["roda", sel, delta]
    ["passar", sel, fx0, fx1, {"fy": .5, "dur": 8}]          (mouse de um lado ao outro do elemento)
    ["slider", sel, valor, {"dur": 3.5}]     ["escolher", sel, "rótulo da opção"]
    ["digitar", sel, "texto"]                (clica no campo, apaga e digita tecla a tecla)
    ["esperar", s]                           ["sumir"]                            (esconde o cursor)

Aulas sem arquivo são gravadas só com a troca de slides.
"""

import importlib
import re
from pathlib import Path

BOTAO = "button.btn-viz:has-text('{}')".format

AULAS = {}
ERROS = {}  # aula -> erro ao carregar o arquivo (um arquivo com defeito não derruba as outras aulas)
for _arq in sorted(Path(__file__).parent.glob("aula[0-9][0-9].py")):
    _n = int(re.search(r"\d+", _arq.stem).group())
    try:
        AULAS[_n] = importlib.import_module(f"video_acoes.{_arq.stem}").AULA
    except Exception as _e:  # noqa: BLE001
        ERROS[_n] = f"{type(_e).__name__}: {_e}"
