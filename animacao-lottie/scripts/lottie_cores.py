#!/usr/bin/env python3
"""Inspeciona e recolore animações Lottie (.json ou .lottie), sem dependência externa.

    python3 lottie_cores.py info  arquivo.lottie|.json            # cores, quantas vezes, tipo
    python3 lottie_cores.py extrair arquivo.lottie --saida a.json  # JSON da animação principal
    python3 lottie_cores.py recolorir arquivo --paleta paleta.json --tema claro|escuro \
        [--troca "#ORIGEM=#DESTINO" ...] --saida saida.json

Onde a cor mora no Lottie: preenchimento e traço (`fl`, `st` → `c`), gradiente (`gf`, `gs` → `g`,
4 números por parada: posição, r, g, b), camada sólida (`sc`, hex), texto (`fc`, `sc`) e efeito de
cor (`ty: 2` → `v`). Cor animada guarda a cor em cada quadro-chave (`s`, e às vezes `e`).
Escala 0–1 (bodymovin atual) ou 0–255 (exportações antigas): o script detecta e preserva.

Regra de recoloração automática (sobrescrita por --troca):
- neutro escuro → `tinta` do tema (preto no claro, branco no escuro);
- branco puro fica branco (costuma ser detalhe sobre cor: o check dentro do círculo);
- neutro claro e cromática quase branca → `superficie` do tema; neutro médio → `secundaria`;
- cromáticas → rampa da paleta pela luminosidade original (escura→escura, clara→clara),
  preservando o volume da ilustração.
"""
import sys

sys.dont_write_bytecode = True

import argparse
import colorsys
import json
import zipfile
from pathlib import Path


# ------------------------------------------------------------------ leitura

def carregar(caminho):
    """Devolve (animação, nome_interno), já com slots assados. Em .lottie, a primeira animação do manifesto."""
    p = Path(caminho)
    if p.suffix.lower() == ".lottie":
        with zipfile.ZipFile(p) as z:
            nomes = z.namelist()
            manifesto = json.loads(z.read("manifest.json")) if "manifest.json" in nomes else {}
            ids = [a.get("id") for a in manifesto.get("animations", []) if a.get("id")]
            candidatos = [n for n in nomes if n.endswith(".json") and n.split("/")[0] in ("animations", "a")]
            escolhido = next((n for i in ids for n in candidatos if Path(n).stem == i), None) or candidatos[0]
            anim = json.loads(z.read(escolhido))
            assar_slots(anim)
            return anim, escolhido
    anim = json.loads(p.read_text(encoding="utf-8"))
    assar_slots(anim)
    return anim, None


def assar_slots(anim):
    """Grava o valor de cada slot direto na propriedade que o usa e remove `slots`.

    Slots (Lottie 1.0, dotLottie v2 com temas) deixam a cor parametrizável, mas o lottie-web 5.x
    e outros players não os resolvem: a animação some ou toca com a cor reserva. Assar torna o
    arquivo um Lottie comum, que toca em qualquer player. Devolve quantas propriedades mudaram."""
    slots = anim.get("slots") or {}
    n = 0

    def visitar(no):
        nonlocal n
        if isinstance(no, dict):
            sid = no.get("sid")
            if sid in slots:
                valor = slots[sid].get("p", {})
                if isinstance(valor, dict) and isinstance(valor.get("k"), dict) and "p" in valor:
                    valor = valor["k"]  # slot de gradiente: {k: {a, k}, p: paradas}
                if isinstance(valor, dict) and "k" in valor:
                    no["a"], no["k"] = valor.get("a", 0), valor["k"]
                    n += 1
                no.pop("sid", None)
            for v in no.values():
                visitar(v)
        elif isinstance(no, list):
            for v in no:
                visitar(v)

    if slots:
        visitar(anim.get("layers", []))
        visitar(anim.get("assets", []))
        anim.pop("slots", None)
    return n


def _hex(rgb, escala):
    r, g, b = (max(0, min(255, round(float(v) * (255 if escala == 1 else 1)))) for v in rgb[:3])
    return "#%02X%02X%02X" % (r, g, b)


def _rgb(hexcor, escala):
    h = hexcor.lstrip("#")
    v = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return [x / 255 for x in v] if escala == 1 else [float(x) for x in v]


def _escala(valores):
    return 255 if any(isinstance(x, (int, float)) and x > 1.0001 for x in valores[:3]) else 1


# ------------------------------------------------------------------ varredura

def _visitar_cor(prop, fn):
    """`prop` é {a, k}: estático ([r,g,b,a]) ou animado ([{s:[..], e:[..]}, ...])."""
    if not isinstance(prop, dict) or "k" not in prop:
        return
    k = prop["k"]
    if isinstance(k, list) and k and isinstance(k[0], (int, float)):
        prop["k"] = fn(k)
    elif isinstance(k, list):
        for q in k:
            if isinstance(q, dict):
                for chave in ("s", "e"):
                    if isinstance(q.get(chave), list) and q[chave] and isinstance(q[chave][0], (int, float)):
                        q[chave] = fn(q[chave])


def _visitar_gradiente(prop, n_paradas, fn):
    def troca(lista):
        lista = list(lista)
        for i in range(n_paradas):
            j = i * 4
            if j + 3 < len(lista):
                lista[j + 1:j + 4] = fn(lista[j + 1:j + 4])
        return lista
    if not isinstance(prop, dict) or "k" not in prop:
        return
    k = prop["k"]
    if isinstance(k, list) and k and isinstance(k[0], (int, float)):
        prop["k"] = troca(k)
    elif isinstance(k, list):
        for q in k:
            if isinstance(q, dict):
                for chave in ("s", "e"):
                    if isinstance(q.get(chave), list):
                        q[chave] = troca(q[chave])


def percorrer(no, fn):
    """Aplica fn(lista_rgb[a]) -> lista em toda cor da árvore."""
    if isinstance(no, dict):
        ty = no.get("ty")
        if ty in ("fl", "st") and "c" in no:
            _visitar_cor(no["c"], fn)
        elif ty in ("gf", "gs") and isinstance(no.get("g"), dict):
            _visitar_gradiente(no["g"].get("k"), int(no["g"].get("p", 0)), fn)
        elif ty == 2 and isinstance(no.get("v"), dict):  # efeito: controle de cor
            _visitar_cor(no["v"], fn)
        if ty == 1 and isinstance(no.get("sc"), str) and no["sc"].startswith("#"):  # camada sólida
            no["sc"] = _hex(fn(_rgb(no["sc"], 1)), 1)
        for chave in ("fc", "sc"):  # documento de texto
            if chave in no and isinstance(no[chave], list) and len(no[chave]) >= 3 and ty is None:
                no[chave] = fn(no[chave])
        for v in no.values():
            percorrer(v, fn)
    elif isinstance(no, list):
        for v in no:
            percorrer(v, fn)


def inventario(anim):
    contagem = {}

    def conta(lista):
        e = _escala(lista)
        h = _hex(lista, e)
        contagem[h] = contagem.get(h, 0) + 1
        return lista

    percorrer(anim, conta)
    return contagem


def classificar(hexcor):
    r, g, b = (int(hexcor[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    neutra = (max(r, g, b) - min(r, g, b)) < 0.08 or s < 0.12
    if hexcor.upper() == "#FFFFFF":
        return "branco", l
    if neutra:
        return ("neutro-escuro" if l < 0.35 else "neutro-claro" if l > 0.85 else "neutro-medio"), l
    return "cromatica", l


# ------------------------------------------------------------------ recoloração

def mapa_automatico(contagem, paleta, tema):
    t = paleta[tema]
    rampa = t["rampa"]  # escura → clara
    mapa = {}
    cromaticas = []
    for h in contagem:
        tipo, l = classificar(h)
        if tipo == "branco":
            mapa[h] = "#FFFFFF"
        elif tipo == "neutro-escuro":
            mapa[h] = t["tinta"]
        elif tipo == "neutro-claro":
            mapa[h] = t["superficie"]
        elif tipo == "neutro-medio":
            mapa[h] = t["secundaria"]
        elif l > 0.88:  # cromática quase branca: fundo de cartão, não destaque
            mapa[h] = t["superficie"]
        else:
            cromaticas.append((l, h))
    cromaticas.sort()
    n = len(cromaticas)
    if n == 1:
        mapa[cromaticas[0][1]] = t["principal"]
    elif n:
        for i, (_, h) in enumerate(cromaticas):
            mapa[h] = rampa[round(i * (len(rampa) - 1) / (n - 1))]
    return mapa


def recolorir(anim, mapa):
    trocadas = {}

    def troca(lista):
        e = _escala(lista)
        h = _hex(lista, e)
        destino = mapa.get(h)
        if not destino:
            return lista
        trocadas[h] = destino
        return _rgb(destino, e) + list(lista[3:])

    percorrer(anim, troca)
    return trocadas


# ------------------------------------------------------------------ CLI

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("info")
    i.add_argument("arquivo")
    x = sub.add_parser("extrair")
    x.add_argument("arquivo")
    x.add_argument("--saida", required=True)
    r = sub.add_parser("recolorir")
    r.add_argument("arquivo")
    r.add_argument("--paleta", required=True, help="JSON com temas claro/escuro: tinta, superficie, secundaria, principal, rampa")
    r.add_argument("--tema", choices=["claro", "escuro"], required=True)
    r.add_argument("--troca", action="append", default=[], help='"#ORIGEM=#DESTINO" (sobrescreve o automático)')
    r.add_argument("--saida", required=True)
    a = ap.parse_args(argv)

    anim, interno = carregar(a.arquivo)
    if a.cmd == "info":
        cont = inventario(anim)
        print(f"{Path(a.arquivo).name}  {anim.get('w')}x{anim.get('h')}  {anim.get('fr')} qps  "
              f"quadros {anim.get('ip')}–{anim.get('op')}  camadas {len(anim.get('layers', []))}  "
              f"assets {len(anim.get('assets', []))}" + (f"  ({interno})" if interno else ""))
        for h, n in sorted(cont.items(), key=lambda kv: -kv[1]):
            tipo, l = classificar(h)
            print(f"  {h}  ×{n:<3} {tipo:<14} L={l:.2f}")
        return 0
    if a.cmd == "extrair":
        Path(a.saida).write_text(json.dumps(anim, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print("ok", a.saida)
        return 0
    paleta = json.loads(Path(a.paleta).read_text(encoding="utf-8"))
    mapa = mapa_automatico(inventario(anim), paleta, a.tema)
    for t in a.troca:
        origem, destino = (s.strip().upper() for s in t.split("="))
        mapa[origem] = destino
    trocadas = recolorir(anim, mapa)
    anim.setdefault("meta", {})["recolorido"] = {"tema": a.tema, "mapa": trocadas}
    Path(a.saida).write_text(json.dumps(anim, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"ok {a.saida}  " + "  ".join(f"{o}→{d}" for o, d in sorted(trocadas.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
