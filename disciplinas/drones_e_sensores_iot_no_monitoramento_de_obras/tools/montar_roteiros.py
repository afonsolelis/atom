"""Remonta as cópias de gravação unidade_N/unidade_N_roteiro.md.

Origem:  unidade_N/roteiros_15min.md (falas integrais das videoaulas) e, na Unidade 1,
         o roteiro do vídeo introdutório de unidade_1/unidade_1.md.
Destino: unidade_N/unidade_N_roteiro.md (o cabeçalho que já existe é mantido).

Uso (na pasta da disciplina):  python tools/montar_roteiros.py
Depois, na raiz do repositório: python assets/gerar_roteiros_html.py   (páginas do botão Roteiro)
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MARCA = re.compile(r"(?m)^## Roteiro d[ao] ")


def a_partir_da_marca(texto: str, marca: re.Pattern) -> str:
    m = marca.search(texto)
    if not m:
        raise SystemExit(f"marca não encontrada: {marca.pattern}")
    return texto[m.start():]


for u in range(1, 5):
    pasta = RAIZ / f"unidade_{u}"
    destino = pasta / f"unidade_{u}_roteiro.md"
    atual = destino.read_text(encoding="utf-8")
    cabecalho = atual[: MARCA.search(atual).start()]
    aulas = a_partir_da_marca((pasta / "roteiros_15min.md").read_text(encoding="utf-8"), re.compile(r"(?m)^## Roteiro da Videoaula "))
    intro = ""
    if u == 1:
        unidade = (pasta / "unidade_1.md").read_text(encoding="utf-8")
        bloco = re.search(r"(?ms)^### (Roteiro do vídeo introdutório.*?)^---\s*$", unidade)
        if not bloco:
            raise SystemExit("roteiro do vídeo introdutório não encontrado em unidade_1.md")
        intro = "## " + bloco.group(1).rstrip() + "\n\n---\n\n"
    novo = cabecalho + intro + aulas
    if novo != atual:
        destino.write_text(novo, encoding="utf-8", newline="\n")
        print(f"unidade_{u}_roteiro.md atualizado")
    else:
        print(f"unidade_{u}_roteiro.md já estava igual")
