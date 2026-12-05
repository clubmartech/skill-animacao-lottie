# Lottie no site e nas ferramentas

Todo player carrega JavaScript, e o custo cai em página que já sofre com script de terceiro.
Ponha a animação só onde ela ajuda a entender, e carregue o player só nessa página.

## Qual player

| Player | Quando | Observação |
| --- | --- | --- |
| `lottie-web` (bodymovin) | `.json`, controle fino por quadro, mesmo player do vídeo | renderer `svg` para nitidez; `canvas` para animação pesada |
| `@lottiefiles/dotlottie-web` | `.lottie` (zip, até ~90% menor), temas e máquina de estados | canvas + WASM; fixe a versão |
| CSS puro | hover, opacidade, girar um ícone | sem player nenhum |

Fixe sempre a versão do CDN (por exemplo, `lottie-web` 5.12.2 no cdnjs). Versão "latest" muda sem aviso.

## Esqueleto (JavaScript puro)

```html
<div class="anim" role="img" aria-label="Enviando sua mensagem" style="width:120px;aspect-ratio:1"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/bodymovin/5.12.2/lottie.min.js" defer></script>
<script>
document.addEventListener('DOMContentLoaded', () => {
  const el = document.querySelector('.anim');
  const reduzir = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const io = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting) return;
    io.disconnect();
    const anim = lottie.loadAnimation({ container: el, renderer: 'svg', loop: !reduzir,
      autoplay: !reduzir, path: '/caminho/animacao-claro.json' });
    if (reduzir) anim.addEventListener('DOMLoaded', () => anim.goToAndStop(anim.totalFrames - 1, true));
  }, { rootMargin: '100px' });
  io.observe(el);
});
</script>
```

- **Carregamento tardio:** só carrega quando a animação vai aparecer (`IntersectionObserver` com margem).
- **Movimento reduzido:** respeite `prefers-reduced-motion`. Mostre o quadro final parado ou uma imagem estática.
- **Acessibilidade:** se a animação informa algo, use `role="img"` com `aria-label` dizendo o que ela comunica. Se é decorativa, use `aria-hidden="true"`.
- **Tema:** carregue a versão clara ou escura conforme o fundo da seção, nunca uma só para os dois.
- **Fallback:** se o player falhar, deixe o primeiro quadro ou um SVG estático no lugar.

## Interação

| Quer | Como |
| --- | --- |
| tocar no hover | `anim.play()` no `mouseenter` e `anim.stop()` no `mouseleave` (no dotLottie, `playMode: 'hover'`) |
| estados num arquivo só (enviando → enviado) | segmentos: `anim.playSegments([0, 30], true)` e depois `[30, 60]` |
| acompanhar a rolagem | `anim.goToAndStop(progresso * anim.totalFrames, true)` no evento de scroll, com `autoplay: false` |
| resultado de ferramenta (calculou, validou) | toque o check uma vez (`loop: false`) no evento de sucesso |

## Desempenho

- Mire em menos de 1.000 elementos no DOM por animação (renderer svg). Acima disso, use `canvas`.
- Evite máscara pesada, desfoque, 3D, expressão e imagem raster grande. Prefira forma simples e
  transform (posição, escala, rotação, opacidade).
- Imagem dentro da animação: no tamanho de exibição, comprimida. Se der, vire vetor.
- Um player por página. Várias animações na mesma página compartilham a biblioteca.
- Meça depois: a página não pode piorar o INP nem o LCP por causa da animação.
