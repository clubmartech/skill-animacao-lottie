---
name: animacao-lottie
description: >-
  Escolher, recolorir, criar, conferir e usar Lottie (.json e .lottie) em vídeo, site e
  ferramentas: quando Lottie é a mídia certa, curadoria de banco gratuito com licença, recoloração na
  paleta da marca, versões clara e escura por script, slots e temas do dotLottie assados para
  tocar em qualquer player, criação à mão com gosto de movimento, prancha para conferir quadro a
  quadro e incorporação leve no site. Use para "lottie", "animação lottie", "recolore essa
  animação", "baixa da LottieFiles", "anima esse ícone", "loader animado", "gráfico
  animado", "animação de sucesso". NÃO use para o vídeo inteiro (`producao-de-video`) nem para
  animação desenhada por código no quadro (`hyperframes`).
license: MIT
metadata:
  author: "Dionatha Rodrigues - Club Martech"
---

<!-- INTERFACE:BEGIN -->
## Interface de entrada e passagem

Consulte [o contrato desta skill](references/interface.md) quando precisar escolher contexto, formato ou encaminhar o resultado. Ele define entrada, saída, limites e relações; o método específico continua abaixo.
<!-- INTERFACE:END -->

# Animação Lottie — vetor animado que toca em qualquer lugar, na cor da marca

Lottie é animação vetorial em JSON: leve, nítida em qualquer tamanho, com transparência e controlável
por quadro. Serve bem para o que se repete e precisa ser leve: loader, estado de sucesso, ícone,
diagrama curto, gráfico que cresce. Animação de banco gratuito chega com a cor de outra marca e,
muitas vezes, com armadilhas: fundo branco embutido, cor guardada em *slot* que o player ignora,
transparência que escurece o acento. Esta skill leva a animação até a peça já na paleta, nos dois
fundos, conferida quadro a quadro.

## Antes de começar: contexto do projeto

Esta skill se adapta ao seu negócio pelo `marca.json` (`MARCA_CONFIG`: cores, fontes, logo) e, para decisões de licença e site, pelo arquivo de contexto do projeto (`CONTEXTO-DO-PROJETO.md` na raiz, ou o caminho em `CONTEXTO_PROJETO`). Campos que ela usa: `marca.nome`, `marca.config_visual`, `canais.cms`, `operacao.repositorio_ativos`, `operacao.aprovacao`, `operacao.regras_do_projeto`. A paleta de recoloração vem do `marca.json` por `scripts/paleta_de_marca.py`. Se o arquivo não existir ou faltar um campo necessário, pergunte ao usuário só o que faltar para a tarefa atual e ofereça gravar no arquivo (modelo em `references/contexto-do-projeto.md`). Nunca invente valores.

## Quando Lottie é a mídia certa

| Precisa de… | Use |
| --- | --- |
| loader, check, ícone, estado de formulário ou ferramenta, em loop leve | **Lottie** |
| diagrama curto, rede, fluxo, gráfico que cresce, como camada de vídeo ou de página | **Lottie** |
| cena de vídeo com texto, ritmo e marca (título, legenda, transição) | `hyperframes` (código no quadro); Lottie entra só como camada |
| micro-estado de UI muito simples (hover, opacidade) | CSS, sem player |
| ilustração com personagem genérico de banco | evite: não é a linguagem de quem tem foto e mascote próprios (se a marca não tem, prefira o abstrato) |

## Fluxo

1. **Acervo primeiro.** Procure o que já existe antes de baixar (pastas em `references/contexto-do-projeto.md`).
2. **Banco gratuito, com critério.** Escolha pelo que a animação *mostra*, rodando de verdade, e não pelo nome. Prefira o abstrato (rede, nó, fluxo, dado) ao personagem. Recuse logo de terceiro, clichê de circuito e animação com imagem raster, que não recolore. Leia a licença e peça o download ao usuário com nome, fonte, tamanho e licença. Registre cada arquivo.
3. **Inspecionar:** `python3 scripts/lottie_cores.py info arquivo.lottie` lista tamanho, quadros e cada cor com quantas vezes aparece e de que tipo é.
4. **Decidir a cor e registrar.** Gere a paleta da marca (`python3 scripts/paleta_de_marca.py --saida paleta.json`; sem `marca.json`, use `references/paleta-neutra.json`) e monte um `mapas-de-cor.json` (formato em `scripts/recolorir_lote.py`): por animação e tema, a cor de origem, a de destino e o motivo. O que não estiver no mapa segue a regra automática: neutro escuro vira tinta, branco fica branco, neutro claro vira superfície e as cores vão para a rampa da paleta pela luminosidade, o que preserva o volume.
5. **Recolorir em lote:** `python3 scripts/recolorir_lote.py mapas-de-cor.json --origem original/ --destino recolorido/` grava `claro/` e `escuro/`.
6. **Conferir tocando:** `python3 scripts/prancha.py --pares recolorido/claro recolorido/escuro --saida prancha.html` monta cada animação sobre o fundo dela. Para tirar print, use `--quadro 0.5` (congela) e confira o início, o meio e o fim. Só entrega o que passou no olho.
7. **Usar:** no vídeo, pelo adaptador Lottie do executor de vídeo; no site, pelo método de `references/web.md`.

## Regras de cor

- O fundo é da peça, não da animação. Entregue transparente, em duas versões: **clara** (traço escuro, para fundo branco) e **escura** (traço claro, para fundo preto).
- A cor principal da marca predomina nos detalhes. Acento entra com motivo (o tema do conteúdo) e nunca como protagonista.
- Branco que é detalhe sobre cor (o check dentro do círculo) continua branco. Branco que é **fundo embutido** vira a cor do fundo na versão escura.
- O mapa de cor fica salvo ao lado dos arquivos: refazer é rodar de novo, não lembrar.

## Bugs conhecidos

| Sintoma | Causa | Correção |
| --- | --- | --- |
| A animação some ou sai com a cor errada no lottie-web | cor guardada em **slots** (Lottie 1.0, dotLottie v2 com temas), que o lottie-web 5.x não resolve | `lottie_cores.py` assa os slots ao carregar: grava o valor na forma e remove o bloco |
| Caixa branca na versão escura | retângulo de fundo dentro da própria animação | troque `#FFFFFF` pela cor do fundo só na versão escura |
| Acento apagado sobre preto | o preenchimento tem transparência no original | aceite ou suba a opacidade da camada; a cor sozinha não resolve |
| Cores todas erradas numa exportação antiga | escala 0–255 em vez de 0–1 | o script detecta e preserva a escala |
| O print do Chrome headless nunca termina | as animações em loop prendem o processo | `--quadro` congela as animações; espere o arquivo e encerre o processo |
| `file://` não abre no navegador do app | política do painel | tire o print com Chrome headless, ou abra o `prancha.html` no navegador do usuário |

## Criar: por receita ou à mão

Animação própria se **gera por código**, não se desenha no JSON. `scripts/gerar.py` monta as
receitas de `scripts/receitas.py` com a paleta do projeto, nas versões clara e escura:

`python3 scripts/gerar.py --paleta paleta.json --destino pasta/ [--so funil ciclo] [--olhar icone.svg --nome-olhar olho]` (o `--olhar` anima as pupilas do ícone SVG da marca ou do mascote, se houver)

| Receita | Mostra | Toca |
| --- | --- | --- |
| `loader-sistema` | três nós se ligam e formam um sistema | loop |
| `silos-sistema` | caixas isoladas viram nós ligados a um centro, com rótulos nas arestas | uma vez |
| `mapa-precipicios` | rota se desenha no relevo, marcos de risco acendem, destino pulsa | uma vez |
| `funil` · `ciclo` · `loop-infinito` · `fluxo` | conversão, etapas que se repetem, iteração, passagem A → B → C | loop |
| `barras` · `linha` · `rosca` · `camadas` | dado que cresce da base, série que se desenha, proporção, empilhamento | loop |
| `--olhar` (de SVG) | anima as pupilas de um ícone ou mascote, cada uma no seu tempo, preservando as cores | loop |

As receitas não escrevem texto: o rótulo entra por cima. Receita nova usa as primitivas de
`scripts/lottie_base.py` (formas, traço, aparar caminho, quadro-chave com as âncoras de easing) e
o método de `references/criacao.md`: estrutura mínima, curva por comportamento, tempos de
referência, dado e loop, o que não renderiza bem e a revisão final. Para corrigir, mude a receita e
gere de novo, sem editar o JSON. Confira sempre na prancha, nos quadros fixos (início, meio e fim).

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| estrutura do JSON, easing, tempos, dados, loops, revisão de movimento | [`references/criacao.md`](references/criacao.md) |
| pôr no site ou na ferramenta: player, carregamento tardio, desempenho, acessibilidade, interação | [`references/web.md`](references/web.md) |
| campos de contexto, pastas, paleta, licenças de banco e restrições de site | [`references/contexto-do-projeto.md`](references/contexto-do-projeto.md) |

## Conecta com

| Quando o trabalho for… | Vá para |
| --- | --- |
| achar ou baixar mídia de banco público, com licença e registro | `acervo-de-midia` |
| valor exato de cor, quando é marca e quando é pessoal | `identidade-de-marca` |
| o vídeo inteiro, com render e autoverificação | `producao-de-video` |
| tocar o Lottie dentro de uma composição de vídeo (adaptador) | `hyperframes` |
| loader ou check numa ferramenta do site | `ferramentas-html` |
| diagrama ou gráfico estático, em vez de animado | `infograficos` |
| composição da cena onde a animação entra | `componentes-visuais-layout` |
