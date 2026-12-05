#!/usr/bin/env python3
"""Gera uma prancha HTML autocontida para conferir Lotties lado a lado, tocando de verdade.

    python3 prancha.py --saida prancha.html  pasta_ou_arquivo.json [...]
    python3 prancha.py --saida prancha.html --pares claro/ escuro/   # mesma animação nos dois fundos
    python3 prancha.py --saida p.html --pares claro/ escuro/ --quadro 0.6   # congela em 60% (para print)

As animações entram embutidas no HTML (abre por file://, sem servidor). O player é o lottie-web
5.12.2 do cdnjs, o mesmo do adaptador de vídeo. Cada célula mostra o nome, o tamanho e um botão
de pausa; clicar na célula alterna o fundo (branco ↔ preto) para testar contraste.
"""
import sys

sys.dont_write_bytecode = True

import argparse
import html
import json
from pathlib import Path

PLAYER = "https://cdnjs.cloudflare.com/ajax/libs/bodymovin/5.12.2/lottie.min.js"


def coletar(caminhos):
    itens = []
    for c in caminhos:
        p = Path(c)
        for f in (sorted(p.glob("*.json")) if p.is_dir() else [p]):
            itens.append((f.stem, f.parent.name, json.loads(f.read_text(encoding="utf-8")), f.stat().st_size))
    return itens


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entradas", nargs="*")
    ap.add_argument("--pares", nargs=2, metavar=("CLARO", "ESCURO"))
    ap.add_argument("--titulo", default="Prancha de Lotties")
    ap.add_argument("--quadro", type=float, help="congela todas no mesmo ponto (0–1 da duração); para print e conferência")
    ap.add_argument("--saida", required=True)
    a = ap.parse_args(argv)

    celulas = []
    if a.pares:
        claros = {n: (d, t) for n, _, d, t in coletar([a.pares[0]])}
        escuros = {n: (d, t) for n, _, d, t in coletar([a.pares[1]])}
        for nome in sorted(set(claros) | set(escuros)):
            for fundo, base in (("#FFFFFF", claros), ("#000000", escuros)):
                if nome in base:
                    celulas.append((nome, "claro" if fundo == "#FFFFFF" else "escuro", fundo, *base[nome]))
    else:
        for nome, grupo, dados, tam in coletar(a.entradas):
            celulas.append((nome, grupo, "#FFFFFF", dados, tam))

    dados = [c[3] for c in celulas]
    blocos = "".join(
        f'<figure style="background:{fundo}" data-i="{i}"><div class="anim" id="a{i}"></div>'
        f'<figcaption>{html.escape(nome)} · {html.escape(grupo)} · {tam // 1024 or 1} KB</figcaption></figure>'
        for i, (nome, grupo, fundo, _, tam) in enumerate(celulas)
    )
    pagina = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(a.titulo)}</title>
<style>
body{{margin:0;background:#fff;font:13px/1.4 system-ui,sans-serif;color:#000}}
h1{{font-size:16px;font-weight:600;margin:16px}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:8px;padding:0 16px 16px}}
figure{{margin:0;border:1px solid #ddd;cursor:pointer}}
.anim{{width:100%;aspect-ratio:1}}
figcaption{{padding:6px 8px;font-size:12px;background:#fff;border-top:1px solid #ddd}}
</style><script src="{PLAYER}"></script></head><body>
<h1>{html.escape(a.titulo)} — {len(celulas)} animações · clique para trocar o fundo</h1><main>{blocos}</main>
<script>
const D={json.dumps(dados, ensure_ascii=False, separators=(",", ":"))};
const Q={json.dumps(a.quadro)};
D.forEach((d,i)=>{{const an=lottie.loadAnimation({{container:document.getElementById('a'+i),renderer:'svg',loop:Q===null,autoplay:Q===null,animationData:d}});
  if(Q!==null) an.addEventListener('DOMLoaded',()=>an.goToAndStop(Math.floor(Q*(an.totalFrames-1)),true));}});
document.querySelectorAll('figure').forEach(f=>f.addEventListener('click',()=>{{f.style.background=f.style.background.includes('255')?'#000':'#fff'}}));
</script></body></html>"""
    Path(a.saida).write_text(pagina, encoding="utf-8")
    print(f"ok {a.saida} — {len(celulas)} célula(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
