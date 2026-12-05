#!/usr/bin/env python3
"""Receitas de animação: cada função recebe o tema (cores) e devolve o documento Lottie.

Tema (vem da paleta do projeto, por versão clara ou escura):
    fundo, tinta, linha, superficie, principal, secundaria, rampa (escura→clara), serie (cores
    de categoria), acento (destaque com motivo)

As receitas não escrevem texto: o rótulo entra por cima, em HTML ou na composição de vídeo.
Todas a 60 qps. As que dizem "loop" emendam o último quadro no primeiro; "uma vez" termina
assentadas, para tocar com `loop: false`.
"""
import sys

sys.dont_write_bytecode = True

import math
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lottie_base import (animado, aparar, camada, caminho, cor_animada, documento, elipse, estatico,  # noqa: E402
                         fechar, forma_circulo, forma_reta, forma_suave, grupo, polar, preenchimento,
                         retangulo, traco)


def _no(nome, pos, diam, t, cheio=True, cor_no=None, quadros=(0, 14), saida=None, largura=6):
    """Nó circular que surge com leve salto (e, se pedido, sai)."""
    c = cor_no or t["principal"]
    formas = [elipse(diam), preenchimento(c if cheio else t["fundo"])]
    if not cheio:
        formas.append(traco(c, largura))
    pts = [(quadros[0], [0, 0], "salto"), (quadros[1], [100, 100])]
    if saida:
        pts[-1] = (quadros[1], [100, 100], "segura")
        pts += [(saida[0], [100, 100], "saida"), (saida[1], [0, 0])]
    return camada(nome, [grupo(formas)], posicao=pos, escala=animado(pts))


def _aresta(nome, a, b, t, quadros, cor_linha=None, largura=5, saida=None, opacidade=100):
    tm_fim = [(quadros[0], 0, "entrada"), (quadros[1], 100)]
    tm_ini = 0
    if saida:
        tm_fim[-1] = (quadros[1], 100, "segura")
        tm_fim.append((saida[1], 100))
        tm_ini = animado([(saida[0], 0, "saida"), (saida[1], 100)])
    return camada(nome, [grupo([caminho([a, b]), traco(cor_linha or t["linha"], largura, opacidade),
                                aparar(tm_ini, animado(tm_fim))])])


# ------------------------------------------------------------------ marca

def loader_sistema(t):
    """Loop 2 s: três nós se ligam e formam um sistema; desfaz e recomeça. Para ferramenta e formulário."""
    anim = documento("loader-sistema", 200, 200, 120)
    p = [polar(100, 108, 54, a) for a in (0, 120, 240)]
    saida = (100, 116)
    anim["layers"] += [
        _no("no-1", p[0], 26, t, quadros=(0, 14), saida=saida),
        _no("no-2", p[1], 26, t, quadros=(28, 42), saida=saida),
        _no("no-3", p[2], 26, t, quadros=(56, 70), saida=saida),
        _aresta("aresta-1-2", p[0], p[1], t, (10, 34), largura=5, saida=saida),
        _aresta("aresta-2-3", p[1], p[2], t, (38, 62), largura=5, saida=saida),
        _aresta("aresta-3-1", p[2], p[0], t, (66, 90), largura=5, saida=saida),
    ]
    return fechar(anim)


def silos_sistema(t):
    """Uma vez, 4,5 s: cinco caixas isoladas viram nós e se ligam a um centro. A tese em uma cena."""
    W, H, F = 800, 450, 270
    anim = documento("silos-sistema", W, H, F)
    serie = (t["serie"] * 2)[:5]
    centro = [400, 225]
    fila = [[130 + 135 * i, 225] for i in range(5)]
    alvo = [polar(400, 225, 165, a) for a in (0, 72, 144, 216, 288)]
    nos, arestas, tags = [], [], []
    for i in range(5):
        ini = i * 6
        forma = retangulo(animado([(70 + i * 4, [92, 92], "viagem"), (128 + i * 4, [66, 66])]), None,
                          raio=animado([(70 + i * 4, 14, "viagem"), (128 + i * 4, 33)]))
        nos.append(camada(f"no-{i + 1}", [grupo([forma, preenchimento(t["fundo"]), traco(serie[i], 9)])],
                          posicao=animado([(70 + i * 4, fila[i], "viagem"), (128 + i * 4, alvo[i])]),
                          escala=animado([(ini, [0, 0], "salto"), (ini + 18, [100, 100])])))
        arestas.append(_aresta(f"raio-{i + 1}", centro, alvo[i], t, (134 + i * 5, 166 + i * 5), largura=5))
        arestas.append(_aresta(f"anel-{i + 1}", alvo[i], alvo[(i + 1) % 5], t, (168 + i * 6, 196 + i * 6),
                               largura=3, opacidade=55))
        meio = [(centro[0] + alvo[i][0]) / 2, (centro[1] + alvo[i][1]) / 2]
        tags.append(camada(f"tag-{i + 1}", [grupo([retangulo(36, 16, raio=8), preenchimento(t["principal"])])],
                           posicao=meio, escala=animado([(200 + i * 5, [0, 0], "salto"), (216 + i * 5, [100, 100])])))
    nucleo = _no("centro", centro, 92, t, quadros=(118, 140))
    anim["layers"] += tags + nos + [nucleo] + arestas
    return fechar(anim)


def mapa_precipicios(t):
    """Uma vez, 5 s: a rota se desenha no relevo, os precipícios se acendem e o destino pulsa."""
    W, H, F = 800, 450, 300
    anim = documento("mapa-precipicios", W, H, F)
    camadas = []
    for i, (y, amp, fase) in enumerate([(110, 18, 0), (190, 24, 1.3), (280, 20, 2.1), (365, 16, 0.6)]):
        pts = [[x, round(y + amp * math.sin(x / 95 + fase), 1)] for x in range(-20, 840, 80)]
        camadas.append(camada(f"relevo-{i + 1}", [grupo([caminho(**_kw(forma_suave(pts))), traco(t["linha"], 3, 40)])],
                              opacidade=animado([(i * 6, 0, "entrada"), (30 + i * 6, 100)])))
    rota = [[70, 340], [180, 268], [300, 300], [410, 205], [530, 238], [640, 150], [730, 118]]
    camadas.append(camada("rota", [grupo([caminho(**_kw(forma_suave(rota))), traco(t["principal"], 9),
                                          aparar(0, animado([(30, 0, "viagem"), (210, 100)]))])]))
    camadas.append(_no("partida", rota[0], 28, t, quadros=(24, 38)))
    for n, (p, q) in enumerate([([300, 300], 104), ([530, 238], 158)]):
        alerta = [p[0] + 44, p[1] + 46]
        tri = forma_reta([[0, -30], [30, 22], [-30, 22]], True)
        marca = [grupo([retangulo(6, 18, (0, -2), 3), preenchimento(t["tinta"])]),  # o "!" fica por cima
                 grupo([elipse(7, (0, 12)), preenchimento(t["tinta"])]),
                 grupo([caminho(**_kw(tri)), preenchimento(t["fundo"]), traco(t["tinta"], 6)])]
        camadas.append(camada(f"precipicio-{n + 1}", marca, posicao=alerta,
                              escala=animado([(q, [0, 0], "salto"), (q + 18, [100, 100])])))
        camadas.append(camada(f"onda-{n + 1}", [grupo([elipse(animado([(q, [30, 30], "entrada"), (q + 40, [120, 120])])),
                                                       traco(t["acento_alerta"], 4)])],
                              posicao=alerta, opacidade=animado([(q, 0, "entrada"), (q + 6, 80, "saida"), (q + 40, 0)])))
    fim = rota[-1]
    camadas.append(_no("destino", fim, 42, t, cor_no=t["acento"], quadros=(206, 222)))
    camadas.append(camada("pulso-destino", [grupo([elipse(animado([(222, [42, 42], "entrada"), (270, [150, 150])])),
                                                  traco(t["acento"], 4)])],
                          posicao=fim, opacidade=animado([(0, 0, "segura"), (222, 90, "saida"), (270, 0)])))
    anim["layers"] += list(reversed(camadas))
    return fechar(anim)


def _kw(f):
    return {"vertices": f["v"], "entrada": f["i"], "saida": f["o"], "fechado": f["c"]}


# ------------------------------------------------------------------ gráficos e diagramas

def funil(t):
    """Loop 3 s: o funil parado e os pontos descendo; só parte chega ao fim (conversão)."""
    anim = documento("funil", 400, 400, 180)
    rampa = list(reversed(t["rampa"]))[:4]
    faixas = [(80, 128, 300, 236), (140, 184, 226, 168), (196, 236, 160, 112), (248, 284, 104, 70)]
    camadas = []
    for i, (y0, y1, l0, l1) in enumerate(faixas):
        f = forma_reta([[200 - l0 / 2, y0], [200 + l0 / 2, y0], [200 + l1 / 2, y1], [200 - l1 / 2, y1]], True)
        camadas.append(camada(f"faixa-{i + 1}", [grupo([caminho(**_kw(f)), preenchimento(rampa[i])])]))
    gotas = [(0, 130, 196), (18, 110, 140), (36, 262, 250), (54, 170, 300), (72, 230, 196), (90, 150, 250)]
    for n, (s, x0, para) in enumerate(gotas):
        chega = para >= 300
        pontos = [(s, [x0, 30], "entrada"), (s + 30, [x0 + (200 - x0) * 0.4, 110], "linear"),
                  (s + 60, [200 + (x0 - 200) * 0.25, para - 10], "linear" if chega else "saida")]
        if chega:
            pontos.append((s + 84, [200, 368]))
        ops = [(s, 0, "entrada"), (s + 8, 100)]
        ops += [(s + 76, 100, "saida"), (s + 86, 0)] if chega else [(s + 50, 100, "saida"), (s + 60, 0)]
        camadas.append(camada(f"ponto-{n + 1}", [grupo([elipse(12), preenchimento(t["tinta"])])],
                              posicao=animado(pontos), opacidade=animado(ops)))
    anim["layers"] += list(reversed(camadas))
    return fechar(anim)


def ciclo(t):
    """Loop 4 s: quatro etapas num círculo e um arco que gira; cada etapa acende quando ele passa."""
    F = 240
    anim = documento("ciclo", 400, 400, F)
    c, r = (200, 200), 128
    arco = 0.22
    camadas = [camada("trilho", [grupo([caminho(**_kw(forma_circulo(r, c))), traco(t["linha"], 4, 35)])]),
               camada("arco", [grupo([caminho(**_kw(forma_circulo(r, c))), traco(t["principal"], 9),
                                      aparar(0, arco * 100, animado([(0, 0, "linear"), (F, 360)]))])])]
    for i, ang in enumerate((0, 90, 180, 270)):
        pos = polar(c[0], c[1], r, ang)
        passa = ((ang - arco * 360) % 360) / 360 * F
        q = max(2, min(F - 30, round(passa)))
        preench = cor_animada([(0, t["fundo"], "segura"), (q, t["fundo"], "destaque"), (q + 10, t["principal"], "pouso"),
                               (q + 26, t["fundo"])])
        camadas.append(camada(f"etapa-{i + 1}", [grupo([elipse(40), preenchimento(preench), traco(t["principal"], 6)])],
                              posicao=pos, escala=animado([(0, [100, 100], "segura"), (q, [100, 100], "destaque"),
                                                           (q + 10, [120, 120], "pouso"), (q + 26, [100, 100])])))
    anim["layers"] += list(reversed(camadas))
    return fechar(anim)


def loop_infinito(t):
    """Loop 2 s: um segmento percorre o ∞ sem parar. Iteração, melhoria contínua."""
    F = 120
    anim = documento("loop-infinito", 400, 200, F)
    a, cx, cy = 165, 200, 100
    pts = []
    for k in range(24):
        u = 2 * math.pi * k / 24
        d = 1 + math.sin(u) ** 2
        pts.append([round(cx + a * math.cos(u) / d, 2), round(cy + a * math.sin(u) * math.cos(u) / d, 2)])
    forma = _kw(forma_suave(pts, fechado=True))
    anim["layers"] += [
        camada("percurso", [grupo([caminho(**forma), traco(t["principal"], 10),
                                   aparar(0, 28, animado([(0, 0, "linear"), (F, 360)]))])]),
        camada("trilho", [grupo([caminho(**forma), traco(t["linha"], 6, 32)])]),
    ]
    return fechar(anim)


def barras(t):
    """Loop 3,5 s: barras crescem da base, a última em destaque; seguram e recolhem."""
    F = 210
    anim = documento("barras", 400, 300, F)
    alturas = [90, 128, 108, 162, 200]
    camadas = [camada("base", [grupo([caminho([[40, 252], [360, 252]]), traco(t["tinta"], 3)])])]
    for i, h in enumerate(alturas):
        x = 80 + 60 * i
        c = t["principal"] if i == len(alturas) - 1 else t["secundaria"]
        ini = 10 + i * 7
        camadas.append(camada(f"barra-{i + 1}", [grupo([retangulo(40, h, (0, -h / 2), 6), preenchimento(c)])],
                              posicao=[x, 250],
                              escala=animado([(ini, [100, 0], "pouso"), (ini + 40, [100, 100], "segura"),
                                              (172 + (4 - i) * 4, [100, 100], "saida"), (196 + (4 - i) * 2, [100, 0])])))
    anim["layers"] += list(reversed(camadas))
    return fechar(anim)


def linha(t):
    """Loop 4 s: a linha se desenha da esquerda, os pontos surgem quando ela chega, a área preenche."""
    F = 240
    anim = documento("linha", 400, 300, F)
    pts = [[40, 222], [110, 190], [180, 206], [250, 140], [320, 112], [370, 62]]
    total = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    camadas = [camada(f"grade-{i + 1}", [grupo([caminho([[30, y], [380, y]]), traco(t["superficie"], 2)])])
               for i, y in enumerate((90, 160, 230))]
    area = forma_reta(pts + [[370, 250], [40, 250]], True)
    camadas.append(camada("area", [grupo([caminho(**_kw(area)), preenchimento(t["principal"], 16)])],
                          opacidade=animado([(108, 0, "entrada"), (140, 100, "segura"), (200, 100, "saida"), (222, 0)])))
    camadas.append(camada("linha", [grupo([caminho(**_kw(forma_reta(pts))), traco(t["principal"], 5),
                                           aparar(animado([(200, 0, "saida"), (222, 100)]),
                                                  animado([(20, 0, "viagem"), (110, 100)]))])]))
    acum = 0
    for i, p in enumerate(pts):
        if i:
            acum += math.dist(pts[i - 1], p)
        q = round(20 + 90 * acum / total)
        camadas.append(camada(f"ponto-{i + 1}", [grupo([elipse(13), preenchimento(t["fundo"]), traco(t["principal"], 4)])],
                              posicao=p, escala=animado([(q, [0, 0], "salto"), (q + 14, [100, 100], "segura"),
                                                         (200, [100, 100], "saida"), (218, [0, 0])])))
    anim["layers"] += list(reversed(camadas))
    return fechar(anim)


def rosca(t):
    """Loop 4 s: os segmentos se abrem até a proporção, seguram e se fecham girando."""
    F = 240
    anim = documento("rosca", 300, 300, F)
    fatias = [40, 25, 20, 15]
    cores = [t["principal"], t["secundaria"], t["rampa"][1], t["rampa"][2]]
    camadas = [camada("trilho", [grupo([caminho(**_kw(forma_circulo(92, (150, 150)))), traco(t["superficie"], 34)])])]
    ini = 0
    for i, (pct, c) in enumerate(zip(fatias, cores)):
        a0, q = ini + 0.6, 12 + i * 16
        fim = animado([(q, a0, "pouso"), (q + 40, ini + pct - 0.6, "segura"), (192, ini + pct - 0.6, "saida"), (222, a0)])
        camadas.append(camada(f"fatia-{i + 1}", [grupo([caminho(**_kw(forma_circulo(92, (150, 150)))), traco(c, 34),
                                                        aparar(a0, fim)])],
                              ancora=[150, 150], posicao=[150, 150],
                              rotacao=animado([(0, 0, "segura"), (192, 0, "saida"), (222, 90)])))
        ini += pct
    anim["layers"] += list(reversed(camadas))
    return fechar(anim)


def camadas(t):
    """Loop 4 s: quatro camadas descem e se empilham (arquitetura); seguram e sobem em ordem inversa."""
    F = 240
    anim = documento("camadas", 400, 400, F)
    ys = [292, 232, 172, 112]
    cores = t["rampa"][:4]
    out = []
    for i, (y, c) in enumerate(zip(ys, cores)):
        q = 8 + i * 14
        s = 176 + (3 - i) * 8
        out.append(camada(f"camada-{i + 1}", [grupo([retangulo(232, 46, raio=12), preenchimento(c)])],
                          posicao=animado([(q, [200, y - 110], "pouso"), (q + 30, [200, y], "segura"),
                                           (s, [200, y], "saida"), (s + 26, [200, y - 90])]),
                          opacidade=animado([(q, 0, "entrada"), (q + 12, 100, "segura"), (s + 8, 100, "saida"), (s + 26, 0)])))
    anim["layers"] += list(reversed(out))
    return fechar(anim)


def fluxo(t):
    """Loop 3 s: um ponto atravessa A → B → C; cada nó acende quando o ponto chega."""
    F = 180
    anim = documento("fluxo", 600, 200, F)
    xs = [100, 300, 500]
    out = [camada("conexao-1", [grupo([caminho([[128, 100], [272, 100]]), traco(t["linha"], 4)])]),
           camada("conexao-2", [grupo([caminho([[328, 100], [472, 100]]), traco(t["linha"], 4)])])]
    chegadas = [10, 64, 118]
    for i, x in enumerate(xs):
        q = chegadas[i]
        preench = cor_animada([(0, t["fundo"], "segura"), (q, t["fundo"], "destaque"), (q + 8, t["principal"], "pouso"),
                               (q + 34, t["fundo"])])
        out.append(camada(f"no-{i + 1}", [grupo([elipse(56), preenchimento(preench), traco(t["principal"], 6)])],
                          posicao=[x, 100], escala=animado([(0, [100, 100], "segura"), (q, [100, 100], "destaque"),
                                                            (q + 8, [114, 114], "pouso"), (q + 26, [100, 100])])))
    out.append(camada("pacote", [grupo([elipse(16), preenchimento(t["tinta"])])],
                      posicao=animado([(14, [100, 100], "viagem"), (60, [300, 100], "segura"), (68, [300, 100], "viagem"),
                                       (114, [500, 100])]),
                      opacidade=animado([(4, 0, "entrada"), (14, 100, "segura"), (118, 100, "saida"), (130, 0)])))
    anim["layers"] += list(reversed(out))
    return fechar(anim)


# ------------------------------------------------------------------ ícone a partir de SVG

_NUM = r"-?\d*\.?\d+(?:e-?\d+)?"


def _subcaminhos(d):
    """SVG path (M L H V C S Q Z, absolutos e relativos) → [(vertices, entrada, saida, fechado)]."""
    tokens = re.findall(r"[MLHVCSQZmlhvcsqz]|" + _NUM, d)
    out, v, ent, sai = [], [], [], []
    x = y = 0.0
    cmd, i, ult_c2 = None, 0, None

    def fecha(fechado):
        nonlocal v, ent, sai
        if v:
            if fechado and len(v) > 1 and math.dist(v[0], v[-1]) < 0.01:
                ent[0] = ent[-1]
                v, ent, sai = v[:-1], ent[:-1], sai[:-1]
            out.append((v, ent, sai, fechado))
        v, ent, sai = [], [], []

    while i < len(tokens):
        tk = tokens[i]
        if tk.isalpha():
            cmd = tk
            i += 1
            if cmd in "Zz":
                fecha(True)
                continue
        rel = cmd.islower()
        C = cmd.upper()
        nums = []
        n = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4}[C]
        for _ in range(n):
            nums.append(float(tokens[i]))
            i += 1
        ox, oy = (x, y) if rel else (0.0, 0.0)
        if C == "M":
            fecha(False)
            x, y = nums[0] + ox, nums[1] + oy
            v, ent, sai = [[x, y]], [[0, 0]], [[0, 0]]
            cmd = "l" if rel else "L"
            continue
        if C in "LHV":
            if C == "L":
                x, y = nums[0] + ox, nums[1] + oy
            elif C == "H":
                x = nums[0] + (ox if rel else 0)
            else:
                y = nums[0] + (oy if rel else 0)
            v.append([x, y]); ent.append([0, 0]); sai.append([0, 0])
            ult_c2 = None
            continue
        if C == "C":
            c1 = [nums[0] + ox, nums[1] + oy]; c2 = [nums[2] + ox, nums[3] + oy]; p = [nums[4] + ox, nums[5] + oy]
        elif C == "S":
            px, py = v[-1]
            c1 = [2 * px - ult_c2[0], 2 * py - ult_c2[1]] if ult_c2 else [px, py]
            c2 = [nums[0] + ox, nums[1] + oy]; p = [nums[2] + ox, nums[3] + oy]
        else:  # Q → cúbica
            q = [nums[0] + ox, nums[1] + oy]; p = [nums[2] + ox, nums[3] + oy]
            px, py = v[-1]
            c1 = [px + 2 / 3 * (q[0] - px), py + 2 / 3 * (q[1] - py)]
            c2 = [p[0] + 2 / 3 * (q[0] - p[0]), p[1] + 2 / 3 * (q[1] - p[1])]
        sai[-1] = [c1[0] - v[-1][0], c1[1] - v[-1][1]]
        v.append(p); ent.append([c2[0] - p[0], c2[1] - p[1]]); sai.append([0, 0])
        x, y = p
        ult_c2 = c2
    fecha(False)
    return out


def _caixa(subs):
    xs = [p[0] for s in subs for p in s[0]]
    ys = [p[1] for s in subs for p in s[0]]
    return min(xs), min(ys), max(xs), max(ys)


def olhar_svg(svg, lado=512, nome="olhar", pupila="#000000", olhares=None):
    """Loop 6 s: anima as pupilas de um ícone SVG, cada uma no seu tempo (olhos independentes).

    Pupila = caminho com a cor `pupila`. O limite do olhar vem do branco do olho que a contém."""
    texto = Path(svg).read_text(encoding="utf-8")
    vb = [float(n) for n in re.search(r'viewBox="([^"]+)"', texto).group(1).split()]
    escala = lado / max(vb[2], vb[3]) * 100
    F = 360
    anim = documento(nome, lado, lado, F)
    nomes = {"white": "#FFFFFF", "black": "#000000"}
    elementos = []
    for m in re.finditer(r"<path\b([^>]*)/?>", texto):
        at = m.group(1)
        d = re.search(r'\bd="([^"]+)"', at).group(1)
        fill = (re.search(r'\bfill="([^"]+)"', at) or [None, None])[1]
        stroke = (re.search(r'\bstroke="([^"]+)"', at) or [None, None])[1]
        sw = float((re.search(r'stroke-width="([^"]+)"', at) or [None, "1"])[1])
        elementos.append((d, nomes.get(fill, fill), nomes.get(stroke, stroke), sw))
    brancos = [_caixa(_subcaminhos(d)) for d, f, _, _ in elementos if f == "#FFFFFF"]
    olhares = olhares or [[(0, 0, 0), (50, 0.7, -0.2), (110, 0.7, -0.2), (150, -0.5, 0.45), (220, -0.5, 0.45),
                           (260, 0.1, -0.6), (320, 0.1, -0.6), (360, 0, 0)],
                          [(0, 0, 0), (80, -0.6, 0.3), (150, -0.6, 0.3), (190, 0.55, 0.5), (250, 0.55, 0.5),
                           (290, -0.2, -0.65), (330, -0.2, -0.65), (360, 0, 0)]]
    formas, n_pupila = [], 0
    for d, fill, stroke, sw in elementos:
        subs = _subcaminhos(d)
        itens = [caminho(s[0], s[1], s[2], s[3]) for s in subs]
        if fill and fill.startswith("#"):
            itens.append(preenchimento(fill))
        if stroke and stroke.startswith("#"):
            itens.append(traco(stroke, sw))
        if fill and fill.upper() == pupila.upper() and n_pupila < len(olhares):
            x0, y0, x1, y1 = _caixa(subs)
            pc = ((x0 + x1) / 2, (y0 + y1) / 2)
            olho = next((b for b in brancos if b[0] <= pc[0] <= b[2] and b[1] <= pc[1] <= b[3]), None)
            if olho:
                oc = ((olho[0] + olho[2]) / 2, (olho[1] + olho[3]) / 2)
                folga = (olho[2] - olho[0]) / 2 - (x1 - x0) / 2 - (olho[2] - olho[0]) * 0.06
                pts = []
                for k, (q, ux, uy) in enumerate(olhares[n_pupila]):
                    ease = "viagem" if k % 2 == 0 else "segura"
                    if k in (0, len(olhares[n_pupila]) - 1) and ux == 0 and uy == 0:
                        alvo = [0, 0]  # repouso = posição original do ícone, para a emenda do loop
                    else:
                        alvo = [round(oc[0] - pc[0] + ux * folga, 1), round(oc[1] - pc[1] + uy * folga, 1)]
                    pts.append((q, alvo, ease))
                formas.append(grupo(itens, nome=f"pupila-{n_pupila + 1}", posicao=animado(pts)))
                n_pupila += 1
                continue
        formas.append(grupo(itens))
    anim["layers"].append(camada("icone", list(reversed(formas)), escala=[escala, escala]))
    return fechar(anim)


RECEITAS = {
    "loader-sistema": loader_sistema,
    "silos-sistema": silos_sistema,
    "mapa-precipicios": mapa_precipicios,
    "funil": funil,
    "ciclo": ciclo,
    "loop-infinito": loop_infinito,
    "barras": barras,
    "linha": linha,
    "rosca": rosca,
    "camadas": camadas,
    "fluxo": fluxo,
}
