# Criar ou editar Lottie à mão

Para escrever ou corrigir o JSON de uma animação. Vale quando não há animação pronta que sirva, ou
quando a pronta precisa de outro tempo, outra ordem ou outra composição.

## Sumário

- [Estrutura mínima](#estrutura-mínima)
- [Formas e camadas](#formas-e-camadas)
- [Easing: escolha pelo comportamento](#easing-escolha-pelo-comportamento)
- [Tempos de referência](#tempos-de-referência)
- [Coreografia](#coreografia)
- [Dado, linha e loop](#dado-linha-e-loop)
- [Contenção visual](#contenção-visual)
- [O que não renderiza bem](#o-que-não-renderiza-bem)
- [Revisão antes de entregar](#revisão-antes-de-entregar)

## Estrutura mínima

- No topo, sempre: `v`, `fr`, `ip`, `op`, `w`, `h`, `nm`, `assets`, `layers`.
- `ip` é inclusivo e `op` é exclusivo: `ip 0`, `op 90` a 60 qps toca os quadros 0 a 89.
- Propriedade estática: `{"a": 0, "k": valor}`. Animada: `{"a": 1, "k": [quadros-chave]}`, com os
  quadros-chave em ordem crescente de `t`.
- Cor em RGB(A) de 0 a 1. Opacidade de 0 a 100. Valor escalar animado vai em lista: `"s": [45]`.
- A curva cúbica de aceleração `(x1,y1,x2,y2)` se divide entre dois quadros-chave. `o:{x:[x1],y:[y1]}` é a
  saída do quadro inicial e `i:{x:[x2],y:[y2]}` é a entrada do quadro final. `x` fica entre 0 e 1;
  `y` pode passar de 1 para dar um leve passa-e-volta.
- Slot (`slots` no topo, `sid` na propriedade) deixa a cor editável, mas nem todo player o resolve.
  Para o que vai ao ar, prefira o valor gravado na própria forma (o `lottie_cores.py` assa os slots).

## Formas e camadas

- Camada de forma é `ty: 4`. Agrupe com `ty: "gr"` e ponha o transform do grupo (`ty: "tr"`) por
  último no `it`.
- Preenchimento (`fl`) e traço (`st`) valem para as formas que vêm **antes** deles no mesmo grupo.
  Forma sem preenchimento nem traço não aparece.
- Dentro do grupo, a ordem de desenho é a inversa da lista. Confira no player quando a ordem importa.
- Primitivas: retângulo `rc`, elipse `el`, caminho `sh`, estrela/polígono `sr`, aparar caminho `tm`
  (para desenhar uma linha progressivamente).
- Máscara, matte, precomp e remapeamento de tempo funcionam, mas quebram com mais facilidade. Use
  quando forma simples não resolver.
- Camada visível de `ip` a `op`; `parent` compõe transforms, sem ciclo.

## Easing: escolha pelo comportamento

Escolha a curva pelo que o elemento está **fazendo** naquele trecho, e não pelo tipo de camada.
Parta da âncora mais próxima e ajuste uma qualidade só (aceleração, pouso, saída, passa-e-volta).

| Âncora | Comportamento | Curva | Sensação |
| --- | --- | --- | --- |
| entrada firme | entrar, revelar por máscara | `.20,.75,.34,.94` | rápido, pousa macio |
| pouso suave | assentar, número que termina de contar, logo | `.00,.65,.51,.99` | desacelera fundo, sem quicar |
| UI viva | mudança pequena de estado (toggle, acento) | `.85,.46,.14,.53` | animado, não para tudo |
| destaque | palavra ativa, floreio da marca | `.94,.75,.34,.94` | sai rápido, assenta macio |
| viagem | deslocar objeto, câmera, ir de um estado a outro | `1.00,.49,.00,.55` | curva em S |
| saída | sair, acompanhar um corte seco | `1.00,.02,.54,.42` | começa lento, termina rápido |
| corte em movimento | só o que é interrompido por corte ou máscara | `.15,.85,.95,.05` | rápido-lento-rápido, não assenta |

- Só o elemento principal ganha a personalidade forte. O apoio usa pouso suave ou viagem.
- Movimento longo pede mais tempo e aceleração suave. Movimento pequeno de UI é curto. A câmera é
  mais calma que os objetos.
- Linear só para o que é mecânico de propósito: rotação contínua, scanner, barra de progresso em loop.
- Passa-e-volta: pequeno e desligado por padrão. Prefira um quadro-chave que passa do alvo e volta.

## Tempos de referência

| Peça | Quadros a 60 qps |
| --- | --- |
| microinteração de UI | 12 a 30 |
| ícone de estado (sucesso, erro) | 30 a 75, com uma pausa curta |
| marca, logo | 45 a 120 |
| tarja de nome (lower third) | 45 a 90 para entrar, 30 a 60 para sair |
| revelação de texto | 45 a 150, conforme o tamanho |
| loader, ícone em loop | loop limpo entre 60 e 120 |

## Coreografia

- Decida quem lidera. O apoio entra 2 a 8 quadros depois em UI compacta, ou 4 a 14 em cena
  expressiva. O defasamento parte da origem que faz sentido: o primeiro item, o centro, a direção do
  caminho ou o foco.
- Construir, assentar e segurar: a pausa final é onde a mensagem fica.
- A opacidade costuma começar depois do movimento e terminar antes do pouso.
- Não anime todas as propriedades de todas as camadas. A quietude é o que dá contraste ao movimento.
- Um floreio por trecho. Vários ao mesmo tempo apagam a hierarquia.
- Se o movimento parece ocupado, simplifique a composição antes de acrescentar coreografia.

## Dado, linha e loop

- Anime o dado pela lógica dele: barra cresce da base, linha se desenha da esquerda para a direita,
  segmento se alarga até a proporção, ponto aparece, anel se forma.
- Número que conta: quadros-chave gravados (sem expressão), algarismos de largura fixa para não
  tremer e pouso suave. O rótulo chega depois que o número assenta.
- Sincronize rótulo e geometria: o rótulo aparece quando a linha chega ao ponto, e o valor conta
  enquanto a barra cresce.
- Dado sério não quica. Um pequeno salto só cabe em selo ou tom de comunidade.
- Desenho de caminho segue a ordem de leitura ou de construção, com velocidade visualmente igual.
- Loop: o primeiro e o último quadro coincidem em posição, opacidade, cor e velocidade aparente.
  Elementos repetidos ganham defasagem de fase por índice; todos pulsando juntos parece máquina.
- Para continuidade, transforme os mesmos objetos entre estados em vez de trocar por objetos novos.

## Contenção visual

- "Premium" e "limpo" querem dizer tirar, não pôr: escala, peso, espaço e tempo carregam a
  qualidade, e não moldura, borda, sombra, brilho ou tom sobre tom.
- Moldura e contêiner: zero por padrão. Separe primeiro com espaço e alinhamento, depois com um fio
  e só em último caso com cartão.
- Um tom de superfície. Dois quase-pretos ou dois quase-brancos empilhados ficam sujos.
- Divisor, se precisar: uma espessura e uma cor para todos.

## O que não renderiza bem

- Grave em quadros-chave contadores, partículas, órbitas e física. Não dependa de expressão.
- Desfoque, brilho, vidro, 3D real e deslocamento variam de player para player. Aproxime com
  formas e tons sólidos.
- Morph de caminho exige a mesma estrutura de vértices. Se não tiver, use máscara, troca ou fusão.
- SVG convertido: preserve o `viewBox`, resolva estilos que dependem de CSS e confira furos e
  interseções. Converta traço em preenchimento quando a junção ou a ponta mudar de player para
  player, exceto quando desenhar o traço é a própria animação.
- Campos densos: limite a quantidade e confira o desempenho. Repetidor não dá animação
  independente a cada cópia.

## Revisão antes de entregar

1. O JSON é válido (`python3 -c "import json;json.load(open('a.json'))"`).
2. Confira os quadros fixos no mesmo player do uso final: 0, primeiro trecho com sentido, meio,
   pouso e `op - 1`. Em loop, confira também a emenda.
3. Procure:
   - tela em branco;
   - fundo embutido indesejado;
   - forma sem cor;
   - ordem de camada errada;
   - corte nas bordas;
   - texto estourando;
   - easing uniforme em tudo;
   - pouso que fica flutuando.
4. O meio da animação já comunica o que acontece? O fim assenta na composição mais forte?
5. A mesma animação nos dois fundos (claro e escuro), lado a lado na prancha.
