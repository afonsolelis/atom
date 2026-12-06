"""Gera uma página HTML por roteiro de videoaula, para leitura rápida a partir do portal da disciplina.

Origem:  disciplinas/<disciplina>/unidade_N/unidade_N_roteiro.md  (cópia para gravação)
Destino: disciplinas/<disciplina>/unidade_N/roteiros/aulaK.html   (K = 0 para o vídeo introdutório)

Uso:  python assets/gerar_roteiros_html.py            (as disciplinas da lista DISCIPLINAS)
      python assets/gerar_roteiros_html.py <pasta>    (só a disciplina indicada)

Rode de novo sempre que um unidade_N_roteiro.md mudar. Não depende de pacotes externos.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "disciplinas"

DISCIPLINAS = {
    "red_team_blue_team_strategies": "Red Team & Blue Team Strategies",
    "drones_e_sensores_iot_no_monitoramento_de_obras": "Drones e Sensores IoT no Monitoramento de Obras",
}

RE_TITULO = re.compile(r"^#{1,4} ")
RE_LISTA = re.compile(r"^(\d+)\. ")
RE_HR = re.compile(r"^-{3,}\s*$")


# ---------- markdown (subconjunto usado nos roteiros) ----------

def inline(texto: str) -> str:
    codigos: list[str] = []

    def guarda(m: re.Match) -> str:
        codigos.append(m.group(1))
        return f"\x00{len(codigos) - 1}\x00"

    texto = re.sub(r"`([^`]+)`", guarda, texto)
    texto = html.escape(texto, quote=False)
    texto = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", texto)
    texto = re.sub(r"\*(\S(?:[^*]*?\S)?)\*", r"<em>\1</em>", texto)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{html.escape(codigos[int(m.group(1))], quote=False)}</code>", texto)


def classe_da_linha(linha: str) -> str:
    limpa = linha.strip().strip("*").strip()
    if re.match(r"Fala\b", limpa):
        return "fala"
    if limpa.startswith("[TELA]") or (limpa.startswith("[") and limpa.endswith("]")):
        return "cena"
    if re.match(r"(Atenção|Conclusão|Objetivo|Na tela)\b", limpa):
        return "rotulo"
    return ""


def paragrafo(linhas: list[str]) -> str:
    """Junta as linhas de um parágrafo; duas quebras de espaço (ou \\) no fim viram <br>."""
    segmentos: list[str] = []
    atual = ""
    for linha in linhas:
        quebra = linha.endswith("  ") or linha.endswith("\\")
        atual = (atual + " " + linha.rstrip(" \\")).strip()
        if quebra:
            segmentos.append(atual)
            atual = ""
    if atual:
        segmentos.append(atual)
    partes = []
    for seg in segmentos:
        cls = classe_da_linha(seg)
        partes.append(f'<span class="ln {cls}">{inline(seg)}</span>' if cls else f'<span class="ln">{inline(seg)}</span>')
    return "<p>" + "\n".join(partes) + "</p>"


def inicia_bloco(linha: str) -> bool:
    return bool(RE_TITULO.match(linha) or RE_LISTA.match(linha) or RE_HR.match(linha) or linha.startswith(">"))


def markdown(md: str) -> str:
    linhas = md.splitlines()
    saida: list[str] = []
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        if not linha.strip():
            i += 1
        elif RE_TITULO.match(linha):
            nivel = len(linha) - len(linha.lstrip("#"))
            saida.append(f"<h{nivel}>{inline(linha[nivel:].strip())}</h{nivel}>")
            i += 1
        elif RE_HR.match(linha):
            saida.append("<hr>")
            i += 1
        elif linha.startswith(">"):
            dentro: list[str] = []
            while i < len(linhas) and linhas[i].startswith(">"):
                dentro.append(re.sub(r"^> ?", "", linhas[i]))
                i += 1
            saida.append("<blockquote>" + markdown("\n".join(dentro)) + "</blockquote>")
        elif RE_LISTA.match(linha):
            inicio = int(RE_LISTA.match(linha).group(1))
            itens: list[str] = []
            while i < len(linhas) and RE_LISTA.match(linhas[i]):
                itens.append(f"<li>{inline(RE_LISTA.sub('', linhas[i]).strip())}</li>")
                i += 1
            saida.append(f'<ol start="{inicio}">' + "".join(itens) + "</ol>")
        else:
            bloco = [linha]
            i += 1
            while i < len(linhas) and linhas[i].strip() and not inicia_bloco(linhas[i]):
                bloco.append(linhas[i])
                i += 1
            saida.append(paragrafo(bloco))
    return "\n".join(saida)


# ---------- páginas ----------

CSS = """
:root { --azul:#002057; --azul-medio:#1F44A8; --amarelo:#F0CE29; --texto:#1A1A1A; --mute:#5A6175; --fundo:#F2F4F8; --fs:1.12rem; }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; }
body { margin:0; font-family:'Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif; background:var(--fundo); color:var(--texto); line-height:1.65; }
.barra { position:sticky; top:0; z-index:5; display:flex; flex-wrap:wrap; align-items:center; gap:.5rem; padding:.6rem max(4vw,1rem); background:var(--azul); color:#fff; box-shadow:0 2px 10px rgba(0,0,0,.25); }
.barra .onde { margin-right:auto; font-weight:700; font-size:.95rem; }
.barra a, .barra button { font:inherit; font-size:.85rem; font-weight:700; color:#fff; background:rgba(255,255,255,.12); border:1px solid rgba(255,255,255,.3); border-radius:8px; padding:.4rem .75rem; text-decoration:none; cursor:pointer; }
.barra a:hover, .barra button:hover, .barra a:focus-visible, .barra button:focus-visible { background:var(--amarelo); color:var(--azul); border-color:var(--amarelo); outline:none; }
.barra a.slides { background:var(--amarelo); color:var(--azul); border-color:var(--amarelo); }
.barra .off { opacity:.35; pointer-events:none; }
main { max-width:920px; margin:0 auto; padding:2rem max(4vw,1rem) 4rem; font-size:var(--fs); }
.sobre { color:var(--mute); font-size:.9rem; font-weight:600; text-transform:uppercase; letter-spacing:.06em; margin:0; }
h1 { color:var(--azul); font-size:1.9em; line-height:1.2; margin:.3rem 0 .4rem; }
.unid { color:var(--mute); margin:0 0 1.6rem; padding-bottom:1rem; border-bottom:3px solid var(--amarelo); font-size:.95em; }
h3 { color:var(--azul); font-size:1.2em; margin:2.2rem 0 .8rem; padding-top:1rem; border-top:1px solid #D5DAE6; }
h4 { color:var(--azul-medio); margin:1.4rem 0 .5rem; }
p { margin:.9rem 0; }
.ln { display:block; margin:.35rem 0; }
p > .ln:first-child > strong:first-child { color:var(--azul); }
.cena { color:var(--mute); font-size:.92em; }
.rotulo { color:#3A4256; }
.fala, blockquote { background:#fff; border-left:5px solid var(--amarelo); border-radius:0 10px 10px 0; padding:.8rem 1.1rem; box-shadow:0 1px 3px rgba(0,32,87,.08); }
.fala { margin:.6rem 0; }
blockquote { margin:1rem 0; }
blockquote p { margin:.2rem 0; }
blockquote .ln { margin:0; }
ol { margin:.4rem 0 .8rem; padding-left:1.6rem; color:#3A4256; font-size:.95em; }
li { margin:.25rem 0; }
code { font-family:Consolas,'Cascadia Mono',monospace; font-size:.92em; background:#E6EAF3; padding:.08em .35em; border-radius:4px; }
hr { border:0; border-top:1px solid #D5DAE6; margin:2rem 0; }
.rodape { display:flex; justify-content:space-between; gap:1rem; margin-top:3rem; padding-top:1.2rem; border-top:3px solid var(--amarelo); }
.rodape a { color:var(--azul-medio); font-weight:700; text-decoration:none; }
.rodape a:hover { text-decoration:underline; }
@media print { .barra, .rodape { display:none; } body { background:#fff; } main { max-width:none; padding:0; font-size:11pt; } .fala, blockquote { box-shadow:none; border:1px solid #ccc; border-left:4px solid #999; } }
"""

JS = """
(function () {
  var raiz = document.documentElement, chave = 'roteiro-fs';
  var fs = parseFloat(localStorage.getItem(chave)) || 1.12;
  function aplica() { raiz.style.setProperty('--fs', fs + 'rem'); localStorage.setItem(chave, fs); }
  aplica();
  document.getElementById('menor').onclick = function () { fs = Math.max(0.8, fs - 0.1); aplica(); };
  document.getElementById('maior').onclick = function () { fs = Math.min(2.6, fs + 0.1); aplica(); };
  document.addEventListener('keydown', function (e) {
    var alvo = e.key === 'ArrowLeft' ? 'ant' : e.key === 'ArrowRight' ? 'prox' : null;
    var a = alvo && document.getElementById(alvo);
    if (a && a.getAttribute('href')) location.href = a.href;
  });
})();
"""


def secoes(md: str) -> tuple[str, list[tuple[int, str, str, str]]]:
    """Devolve (título da unidade, [(nº da aula, rótulo, título, corpo em markdown)])."""
    m = re.search(r"(?m)^# .*?Unidade \d+ — (.+)$", md)
    unidade = m.group(1).strip() if m else ""
    achadas = []
    for parte in re.split(r"(?m)^(?=## )", md)[1:]:
        cabecalho, _, corpo = parte.partition("\n")
        cabecalho = cabecalho[3:].strip()
        m = re.search(r"Videoaula (\d+)", cabecalho)
        if m:
            n, rotulo = int(m.group(1)), f"Roteiro da Videoaula {m.group(1)}"
            titulo = cabecalho.split("—", 1)[1].strip().strip('"“”') if "—" in cabecalho else rotulo
        elif "introdut" in cabecalho.lower():
            n, rotulo, titulo = 0, "Roteiro", "Vídeo introdutório da disciplina"
        else:
            continue
        corpo = re.sub(r"\n-{3,}\s*$", "\n", corpo.rstrip() + "\n")
        achadas.append((n, rotulo, titulo, corpo))
    return unidade, achadas


def pagina(disciplina: str, u: int, unidade: str, n: int, rotulo: str, titulo: str, corpo: str,
           ant: tuple[int, int] | None, prox: tuple[int, int] | None) -> str:
    def link(alvo, ident, texto):
        if alvo is None:
            return f'<a id="{ident}" class="off" aria-disabled="true">{texto}</a>'
        return f'<a id="{ident}" href="../../unidade_{alvo[0]}/roteiros/aula{alvo[1]}.html">{texto}</a>'

    def nome(alvo):
        return "Vídeo introdutório" if alvo[1] == 0 else f"Aula {alvo[1]}"

    onde = "Vídeo introdutório" if n == 0 else f"Aula {n}"
    rod_ant = f'<a href="../../unidade_{ant[0]}/roteiros/aula{ant[1]}.html">← {nome(ant)}</a>' if ant else "<span></span>"
    rod_prox = f'<a href="../../unidade_{prox[0]}/roteiros/aula{prox[1]}.html">{nome(prox)} →</a>' if prox else "<span></span>"
    e = html.escape
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Roteiro · {e(onde)} · {e(disciplina)}</title>
<style>{CSS}</style>
</head>
<body>
<nav class="barra" aria-label="Navegação do roteiro">
  <span class="onde">Roteiro · {e(onde)}</span>
  <a href="../../index.html">☰ Aulas</a>
  <a class="slides" href="../slides/aula{n}.html">Slides</a>
  {link(ant, "ant", "← Anterior")}
  {link(prox, "prox", "Próximo →")}
  <button id="menor" type="button" aria-label="Diminuir a letra">A−</button>
  <button id="maior" type="button" aria-label="Aumentar a letra">A+</button>
</nav>
<main>
  <p class="sobre">{e(disciplina)} · {e(rotulo)}</p>
  <h1>{inline(titulo)}</h1>
  <p class="unid">Unidade {u} — {e(unidade)}</p>
{markdown(corpo)}
  <div class="rodape">{rod_ant}{rod_prox}</div>
</main>
<script>{JS}</script>
</body>
</html>
"""


def gerar(pasta: str) -> None:
    disciplina = DISCIPLINAS.get(pasta, pasta)
    base = RAIZ / pasta
    todas = []
    for u in (1, 2, 3, 4):
        origem = base / f"unidade_{u}" / f"unidade_{u}_roteiro.md"
        unidade, achadas = secoes(origem.read_text(encoding="utf-8"))
        todas += [(u, unidade, *s) for s in achadas]
    todas.sort(key=lambda s: s[2])
    for i, (u, unidade, n, rotulo, titulo, corpo) in enumerate(todas):
        ant = (todas[i - 1][0], todas[i - 1][2]) if i else None
        prox = (todas[i + 1][0], todas[i + 1][2]) if i + 1 < len(todas) else None
        destino = base / f"unidade_{u}" / "roteiros" / f"aula{n}.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(pagina(disciplina, u, unidade, n, rotulo, titulo, corpo, ant, prox),
                           encoding="utf-8", newline="\n")
    print(f"{pasta}: {len(todas)} roteiros -> aulas {[s[2] for s in todas]}")


if __name__ == "__main__":
    for p in sys.argv[1:] or DISCIPLINAS:
        gerar(p.strip("/\\").split("/")[-1])
