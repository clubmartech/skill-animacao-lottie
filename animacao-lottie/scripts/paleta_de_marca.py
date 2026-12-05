#!/usr/bin/env python3
"""Monta o paleta.json (temas claro e escuro) a partir do marca.json do projeto.

Uso:  python3 paleta_de_marca.py [--marca marca.json] [--saida paleta.json]
Sem --marca usa $MARCA_CONFIG, depois $PROJETO_RAIZ/marca.json (ou ./marca.json); sem arquivo, a paleta neutra
embutida (azul #2563EB) e um aviso no stderr. Formato do marca.json: ver CONTRATO da suíte
({"cores": {"primaria", "secundaria", "destaque", "fundo", "texto"}, ...}).

Saída (consumida por gerar.py, recolorir_lote.py e lottie_cores.py): para "claro" e "escuro":
tinta, superficie, secundaria, principal, rampa (5 tons), fundo, linha, serie (5 cores), acento, acento_alerta.
A animação fica transparente: `fundo` é só referência (branco puro no claro, preto puro no escuro).
Ajuste o arquivo gerado à mão se a marca tiver regras próprias (cores por tema, acento de alerta).
"""
import argparse
import colorsys
import json
import os
import sys

sys.dont_write_bytecode = True
PADRAO = {"primaria": "#2563EB", "secundaria": "#0F172A", "destaque": "#F59E0B", "fundo": "#FFFFFF", "texto": "#111827"}


def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(c):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(v))) for v in c)


def mistura(a, b, t):
    """t = parte de `a` (0–1) sobre `b`."""
    return _hex([x * t + y * (1 - t) for x, y in zip(_rgb(a), _rgb(b))])


def luz(h, delta):
    r, g, b = [v / 255 for v in _rgb(h)]
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    ll = max(0.05, min(0.95, ll + delta))
    return _hex([v * 255 for v in colorsys.hls_to_rgb(hh, ll, ss)])


def gira(h, graus):
    r, g, b = [v / 255 for v in _rgb(h)]
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    return _hex([v * 255 for v in colorsys.hls_to_rgb((hh + graus / 360) % 1, ll, ss)])


def carregar(caminho):
    caminho = caminho or os.environ.get("MARCA_CONFIG") or os.path.join(os.environ.get("PROJETO_RAIZ") or os.getcwd(), "marca.json")
    if os.path.isfile(caminho):
        return {**PADRAO, **json.load(open(caminho, encoding="utf-8")).get("cores", {})}
    sys.stderr.write(f"aviso: marca.json nao encontrado ({caminho}); usando paleta neutra.\n")
    return dict(PADRAO)


def montar(c):
    p, d = c["primaria"], c["destaque"]
    rampa_c = [luz(p, -0.28), luz(p, -0.14), p, luz(p, 0.08), luz(p, 0.2)]
    rampa_e = [luz(p, -0.14), p, luz(p, 0.08), luz(p, 0.14), luz(p, 0.22)]
    serie = [d, gira(p, 150), p, gira(p, -60), luz(p, 0.2)]
    alerta = "#EF4444"
    return {
        "claro": {"tinta": "#000000", "superficie": mistura(p, "#FFFFFF", 0.15), "secundaria": luz(p, 0.2), "principal": p,
                  "rampa": rampa_c, "fundo": "#FFFFFF", "linha": luz(p, -0.14), "serie": serie, "acento": d, "acento_alerta": alerta},
        "escuro": {"tinta": "#FFFFFF", "superficie": mistura(p, "#000000", 0.25), "secundaria": luz(p, 0.2), "principal": p,
                   "rampa": rampa_e, "fundo": "#000000", "linha": luz(p, 0.2), "serie": serie, "acento": d, "acento_alerta": alerta},
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marca")
    ap.add_argument("--saida", default="paleta.json")
    a = ap.parse_args()
    paleta = montar(carregar(a.marca))
    paleta["_leia"] = "Gerado por paleta_de_marca.py a partir do marca.json. Ajuste a mao se a marca tiver regras de cor proprias."
    json.dump(paleta, open(a.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("gravado", a.saida)


if __name__ == "__main__":
    main()
