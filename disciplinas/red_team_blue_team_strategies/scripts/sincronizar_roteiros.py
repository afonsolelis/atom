"""Regrava unidade_N/unidade_N_roteiro.md (cópia para gravação) a partir dos roteiros de unidade_N.md.

Uso:  python scripts/sincronizar_roteiros.py [N ...]      (sem argumentos: as quatro unidades)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def roteiros(md: str) -> list[str]:
    """Seções '## Roteiro ...' (vídeo introdutório) e '### Roteiro ...' de unidade_N.md,
    cada uma até o próximo título de nível 1 a 3, já com o título no nível 2."""
    partes = re.split(r"(?m)^(?=#{1,3} )", md)
    return [re.sub(r"^#{2,3} ", "## ", p.rstrip()) for p in partes if re.match(r"#{2,3} Roteiro", p)]


def sincronizar(u: int) -> None:
    origem = RAIZ / f"unidade_{u}" / f"unidade_{u}.md"
    destino = RAIZ / f"unidade_{u}" / f"unidade_{u}_roteiro.md"
    atual = destino.read_text(encoding="utf-8")
    cabecalho = atual[: re.search(r"(?m)^## ", atual).start()]
    secoes = roteiros(origem.read_text(encoding="utf-8"))
    destino.write_text(cabecalho + "\n\n".join(secoes) + "\n", encoding="utf-8")
    print(f"{destino.relative_to(RAIZ)}: {len(secoes)} roteiros")


if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4]:
        sincronizar(n)
