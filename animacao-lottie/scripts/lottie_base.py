#!/usr/bin/env python3
"""Primitivas para escrever Lottie em Python, sem dependência externa.

Formato bodymovin (o que o lottie-web e o Skottie leem): cada quadro-chave guarda `o` e `i` do
trecho até o próximo; o último só tem `t` e `s`. Easing por comportamento, com as âncoras de
`references/criacao.md`. Cor em hex vira RGB 0–1. Camadas: a primeira da lista fica por cima.

    from lottie_base import *
    anim = documento("exemplo", 200, 200, quadros=120)
    anim["layers"].append(camada("no", [grupo([elipse(40), preenchimento("#2563EB")])],
                                 escala=animado([(0, [0, 0], "entrada"), (24, [100, 100])])))
"""
import sys

sys.dont_write_bytecode = True

import math

# Âncoras de easing (x1, y1, x2, y2) — escolhidas pelo comportamento do trecho.
EASING = {
    "entrada": (0.20, 0.75, 0.34, 0.94),    # entrar, revelar
    "pouso": (0.00, 0.65, 0.51, 0.99),      # assentar sem quicar
    "ui": (0.85, 0.46, 0.14, 0.53),         # mudança pequena de estado
    "destaque": (0.94, 0.75, 0.34, 0.94),   # floreio do elemento principal
    "viagem": (1.00, 0.49, 0.00, 0.55),     # deslocar de um estado a outro
    "saida": (1.00, 0.02, 0.54, 0.42),      # sair
    "linear": (0.0, 0.0, 1.0, 1.0),         # mecânico de propósito (rotação, esteira)
    "salto": (0.34, 1.40, 0.64, 1.00),      # pop com leve passa-e-volta (selo, nó)
}


def cor(hexcor, alfa=1.0):
    h = hexcor.lstrip("#")
    return [round(int(h[i:i + 2], 16) / 255, 4) for i in (0, 2, 4)] + [alfa]


def _lista(v):
    return list(v) if isinstance(v, (list, tuple)) else [v]


def estatico(v):
    return {"a": 0, "k": v}


def animado(pontos):
    """pontos: [(quadro, valor, easing_do_trecho_seguinte), ...]; o último dispensa easing."""
    k = []
    for n, p in enumerate(pontos):
        t, v = p[0], p[1]
        ease = p[2] if len(p) > 2 else "pouso"
        q = {"t": t, "s": _lista(v)}
        if n < len(pontos) - 1:
            if ease == "segura":
                q["h"] = 1
            else:
                x1, y1, x2, y2 = EASING[ease]
                q["o"] = {"x": x1, "y": y1}
                q["i"] = {"x": x2, "y": y2}
        k.append(q)
    return {"a": 1, "k": k}


def _prop(v):
    if isinstance(v, dict) and "a" in v:
        return v
    return estatico(v)


def transform(ancora=(0, 0), posicao=(0, 0), escala=(100, 100), rotacao=0, opacidade=100, tipo="tr"):
    lst = lambda v: v if isinstance(v, dict) else list(v)  # animado já vem pronto
    t = {"a": _prop(lst(ancora)), "p": _prop(lst(posicao)), "s": _prop(lst(escala)),
         "r": _prop(rotacao), "o": _prop(opacidade)}
    if tipo == "tr":
        t.update({"ty": "tr", "sk": estatico(0), "sa": estatico(0)})
    return t


def grupo(itens, nome="g", **tr):
    return {"ty": "gr", "nm": nome, "it": list(itens) + [transform(**tr)]}


def elipse(diametro, centro=(0, 0)):
    d = diametro if isinstance(diametro, dict) else [diametro, diametro]
    return {"ty": "el", "p": _prop(list(centro)), "s": _prop(d), "d": 1}


def retangulo(largura, altura, centro=(0, 0), raio=0):
    tam = largura if isinstance(largura, dict) else [largura, altura]
    return {"ty": "rc", "p": _prop(list(centro)), "s": _prop(tam), "r": _prop(raio), "d": 1}


def _forma(v, entrada, saida, fechado):
    return {"c": fechado, "v": [list(p) for p in v], "i": [list(p) for p in entrada], "o": [list(p) for p in saida]}


def caminho(vertices, entrada=None, saida=None, fechado=False, chaves=None):
    """Caminho estático (vertices + tangentes relativas) ou animado (chaves = [(t, forma, ease)])."""
    if chaves:
        return {"ty": "sh", "ks": animado([(t, [f], *e) for t, f, *e in chaves])}
    z = [[0, 0]] * len(vertices)
    return {"ty": "sh", "ks": estatico(_forma(vertices, entrada or z, saida or z, fechado))}


def forma_suave(pontos, fechado=False, tensao=0.5):
    """spline interpolante suave → curva cúbica: curva que passa por todos os pontos (relevo, rota, laço)."""
    n = len(pontos)
    ent, sai = [], []
    for i in range(n):
        a = pontos[(i - 1) % n] if (fechado or i > 0) else pontos[i]
        b = pontos[(i + 1) % n] if (fechado or i < n - 1) else pontos[i]
        tx, ty = (b[0] - a[0]) * tensao / 3, (b[1] - a[1]) * tensao / 3  # 0,5 → spline suave padrão (1/6)
        ent.append([-tx, -ty])
        sai.append([tx, ty])
    return _forma(pontos, ent, sai, fechado)


def forma_reta(pontos, fechado=False):
    z = [[0, 0]] * len(pontos)
    return _forma(pontos, z, z, fechado)


def forma_circulo(raio, centro=(0, 0), inicio_topo=True):
    """Círculo como caminho, começando no topo e em sentido horário (para aparar como arco)."""
    k = 0.5523 * raio
    cx, cy = centro
    v = [[cx, cy - raio], [cx + raio, cy], [cx, cy + raio], [cx - raio, cy]]
    sai = [[k, 0], [0, k], [-k, 0], [0, -k]]
    ent = [[-k, 0], [0, -k], [k, 0], [0, k]]
    return _forma(v, ent, sai, True)


def preenchimento(hexcor, opacidade=100):
    c = hexcor if isinstance(hexcor, dict) else estatico(cor(hexcor))
    return {"ty": "fl", "c": c, "o": _prop(opacidade), "r": 1}


def traco(hexcor, largura, opacidade=100, tracejado=None):
    c = hexcor if isinstance(hexcor, dict) else estatico(cor(hexcor))
    t = {"ty": "st", "c": c, "o": _prop(opacidade), "w": _prop(largura), "lc": 2, "lj": 2, "ml": 4}
    if tracejado:
        t["d"] = [{"n": "d", "nm": "traço", "v": estatico(tracejado[0])},
                  {"n": "g", "nm": "vão", "v": estatico(tracejado[1])},
                  {"n": "o", "nm": "deslocamento", "v": _prop(tracejado[2] if len(tracejado) > 2 else 0)}]
    return t


def aparar(inicio=0, fim=100, deslocamento=0):
    return {"ty": "tm", "s": _prop(inicio), "e": _prop(fim), "o": _prop(deslocamento), "m": 1}


def cor_animada(pontos):
    return animado([(t, cor(h), *e) for t, h, *e in pontos])


def camada(nome, formas, ip=0, op=None, **tr):
    return {"ddd": 0, "ty": 4, "nm": nome, "sr": 1, "ip": ip, "op": op, "st": 0, "bm": 0,
            "ks": transform(tipo="ks", **tr), "ao": 0, "shapes": list(formas)}


def documento(nome, largura, altura, quadros, qps=60):
    return {"v": "5.12.2", "fr": qps, "ip": 0, "op": quadros, "w": largura, "h": altura, "nm": nome,
            "ddd": 0, "assets": [], "layers": [], "markers": []}


def fechar(anim):
    """Completa `op` das camadas sem fim definido e confere o mínimo da especificação."""
    for L in anim["layers"]:
        if L.get("op") is None:
            L["op"] = anim["op"]
    for chave in ("v", "fr", "ip", "op", "w", "h", "nm", "assets", "layers"):
        assert chave in anim, chave
    return anim


def polar(cx, cy, r, graus):
    a = math.radians(graus - 90)
    return [round(cx + r * math.cos(a), 2), round(cy + r * math.sin(a), 2)]
