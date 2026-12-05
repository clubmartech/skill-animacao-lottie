#!/usr/bin/env python3
"""Gera as animações das receitas nas versões clara e escura, a partir da paleta do projeto.

    python3 gerar.py --paleta paleta.json --destino pasta/            # todas as receitas
    python3 gerar.py --paleta paleta.json --destino pasta/ --so funil ciclo
    python3 gerar.py --paleta paleta.json --destino pasta/ --olhar icone.svg --nome-olhar olhar-icone

Grava `destino/claro/<nome>.json` e `destino/escuro/<nome>.json`. O ícone de `--olhar` mantém as
cores originais (logo não se recolore) e sai igual nos dois temas. Depois: prancha.py para conferir.
"""
import sys

sys.dont_write_bytecode = True

import argparse
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import receitas  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--paleta", required=True)
    ap.add_argument("--destino", required=True)
    ap.add_argument("--so", nargs="*", help="só estas receitas: " + ", ".join(receitas.RECEITAS))
    ap.add_argument("--olhar", help="SVG de ícone com olhos (pupila preta) para animar o olhar")
    ap.add_argument("--nome-olhar", default="olhar")
    a = ap.parse_args(argv)
    paleta = json.loads(Path(a.paleta).read_text(encoding="utf-8"))
    nomes = a.so if a.so is not None else list(receitas.RECEITAS)
    for tema in ("claro", "escuro"):
        pasta = Path(a.destino) / tema
        pasta.mkdir(parents=True, exist_ok=True)
        for nome in nomes:
            anim = receitas.RECEITAS[nome](paleta[tema])
            (pasta / f"{nome}.json").write_text(json.dumps(anim, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            print(f"  ✓ {tema:<6} {nome}  {anim['w']}x{anim['h']}  {anim['op'] / anim['fr']:.1f} s")
        if a.olhar:
            anim = receitas.olhar_svg(a.olhar, nome=a.nome_olhar)
            (pasta / f"{a.nome_olhar}.json").write_text(json.dumps(anim, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            print(f"  ✓ {tema:<6} {a.nome_olhar}  {anim['w']}x{anim['h']}  {anim['op'] / anim['fr']:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
