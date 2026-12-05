#!/usr/bin/env python3
"""Recolore um conjunto de Lotties a partir de um arquivo de mapas, nos dois temas.

    python3 recolorir_lote.py mapas-de-cor.json --origem pasta/original --destino pasta/recolorido

`mapas-de-cor.json`:
    {"paleta": "caminho/da/paleta.json",            # relativo ao próprio arquivo de mapas
     "lotties": {"nome": {"claro": {"#ORIGEM": "#DESTINO"}, "escuro": {...}, "nota": "por quê"}}}

Cada `nome` lê `origem/nome.lottie` (ou `.json`) e grava `destino/claro/nome.json` e
`destino/escuro/nome.json`. Cor sem troca explícita segue a regra automática de lottie_cores.py.
O arquivo de mapas é o registro da decisão: refazer é rodar de novo.
"""
import sys

sys.dont_write_bytecode = True

import argparse
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lottie_cores as lc  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mapas")
    ap.add_argument("--origem", required=True)
    ap.add_argument("--destino", required=True)
    a = ap.parse_args(argv)
    mapas_p = Path(a.mapas)
    cfg = json.loads(mapas_p.read_text(encoding="utf-8"))
    paleta = json.loads((mapas_p.parent / cfg["paleta"]).read_text(encoding="utf-8"))
    origem, destino = Path(a.origem), Path(a.destino)
    falhas = 0
    for nome, regra in cfg["lotties"].items():
        fonte = next((origem / f"{nome}{ext}" for ext in (".lottie", ".json") if (origem / f"{nome}{ext}").exists()), None)
        if not fonte:
            print(f"  ! {nome}: sem arquivo em {origem}")
            falhas += 1
            continue
        for tema in ("claro", "escuro"):
            anim, _ = lc.carregar(fonte)
            mapa = lc.mapa_automatico(lc.inventario(anim), paleta, tema)
            mapa.update({k.upper(): v.upper() for k, v in (regra.get(tema) or {}).items()})
            trocadas = lc.recolorir(anim, mapa)
            sobra = [h for h in lc.inventario(anim) if h not in set(mapa.values()) | {"#FFFFFF", "#000000"}]
            anim.setdefault("meta", {})["recolorido"] = {"tema": tema, "mapa": trocadas}
            saida = destino / tema / f"{nome}.json"
            saida.parent.mkdir(parents=True, exist_ok=True)
            saida.write_text(json.dumps(anim, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            aviso = f"  · cor fora do mapa: {', '.join(sobra)}" if sobra else ""
            print(f"  ✓ {tema:<6} {nome}  ({len(trocadas)} cores){aviso}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
