# Contexto do projeto — animação Lottie

Camada de configuração desta skill: o que muda de um projeto para outro. O `SKILL.md` descreve o método; aqui ficam os campos do contexto, as pastas, a paleta, as licenças e as restrições de site.

## Campos usados

Arquivo `CONTEXTO-DO-PROJETO.md` (raiz do projeto, ou o caminho em `CONTEXTO_PROJETO`). Modelo completo: `CONTEXTO-DO-PROJETO.modelo.md` da suíte.

| Campo | Para que serve | Exemplo neutro | Obrigatório? |
| --- | --- | --- | --- |
| `marca.nome` | nome nos arquivos de licença e no LEIA-ME das pastas | Empresa Exemplo | opcional |
| `marca.config_visual` | caminho do `marca.json`, de onde sai a paleta de recoloração | ./marca.json | recomendado |
| `canais.cms` | decide como incorporar no site (WordPress, Webflow, site estático) | WordPress | opcional |
| `operacao.repositorio_ativos` | onde ficam os Lotties e o registro de fontes (`ATIVOS_DIR`) | ./ativos | opcional |
| `operacao.aprovacao` | quem aprova o download de animação de banco | designer responsável | recomendado |
| `operacao.regras_do_projeto` | guard-rails do projeto (download, licença, publicação) | ./REGRAS.md | opcional |

**Sem o campo:** sem `marca.json` use `references/paleta-neutra.json` (azul) e avise; sem `operacao.aprovacao`, peça a aprovação de cada download ao usuário na hora. Nunca invente valores.

## Variáveis

| Variável | Para que serve | Padrão |
| --- | --- | --- |
| `PROJETO_RAIZ`, `ATIVOS_DIR`, `MARCA_CONFIG` | raiz do projeto, pasta de ativos e `marca.json` | diretório atual · `$PROJETO_RAIZ/ativos` · `$PROJETO_RAIZ/marca.json` |

## Pastas sugeridas

Estrutura em `$ATIVOS_DIR` (a mesma de `acervo-de-midia/references/pastas.json`; ajuste ao seu projeto):

| O quê | Pasta |
| --- | --- |
| Lotties de banco recoloridos | `midia/banco-publico/lottie/`: `original/`, `<marca>/claro/`, `<marca>/escuro/`, `mapas-de-cor.json`, `prancha.html`, `LEIA-ME.md` e o texto da licença |
| Registro de fonte e licença de cada arquivo baixado | `midia/banco-publico/registro-fontes.jsonl` |
| Coleções de ícones Lottie de terceiros | `marca/icones/...`, com a licença registrada ao lado (ex.: a coleção Wired Outline da Lordicon: uso interno livre; peça pública só depois de confirmar o plano, detalhe em `acervo-de-midia`) |
| Lotties **próprios**, gerados por receita | `marca/animacoes/lottie/`: `claro/`, `escuro/`, `prancha.html`, `LEIA-ME.md` (usos e o comando para refazer) |
| Paleta de recoloração e de geração | `paleta.json`, gerada por `scripts/paleta_de_marca.py` (modelo: [`paleta-neutra.json`](paleta-neutra.json)) |
| Ícone ou mascote para o olhar animado | SVG da marca, com cores preservadas (na versão clara, branco do olho funde com o fundo branco) |
| Adaptador Lottie do vídeo (HyperFrames) | `hyperframes` › `references/runtimes.md` (seção Lottie / dotLottie), se instalado |
| Ferramentas do site (onde entram loader e check) | skill `ferramentas-html` |

## Paleta e regra de cor

- O `paleta.json` tem os temas `claro` e `escuro` com: `tinta`, `superficie`, `secundaria`, `principal`, `rampa` (5 tons), `fundo`, `linha`, `serie` (5 cores para nós de categoria), `acento` (destino, conquista) e `acento_alerta` (risco). `paleta_de_marca.py` deriva tudo de `cores.primaria` e `cores.destaque` do `marca.json`; ajuste à mão se a marca tiver cores por tema ou regras próprias.
- A cor principal da marca predomina nos detalhes. O fundo da peça é sempre branco ou preto puros, nunca cinza.
- Acento só com motivo de tema (uma cor fixa por tema de conteúdo, se a marca as define).
- A superfície clara é a cor primária a 15% sobre branco: tom derivado, só para fundo de cartão e grade dentro da animação na versão clara; na escura, o equivalente é a primária a 25% sobre preto.
- Logo oficial e cores nativas de emoji não se recolorem.

## Licenças

| Origem | Licença | O que exige |
| --- | --- | --- |
| LottieFiles, animação gratuita | Lottie Simple License (versão vigente na página da animação) | uso comercial e modificação livres. Crédito não obrigatório, mas recomendado. O derivado segue a mesma licença, por isso o texto dela fica ao lado dos arquivos. Proibido compilar o banco para montar serviço concorrente |
| LottieFiles, animação paga ou premium | licença do marketplace | não baixe sem decisão do responsável |
| Lordicon | plano gratuito exige crédito; o pago dispensa | confirmar o plano antes de peça pública |

Reconfira os termos vigentes antes de usar. Pela regra de `acervo-de-midia`, todo download é pedido ao usuário com nome, fonte, tamanho e licença, e vira uma linha no `registro-fontes.jsonl`.

## Restrições do site

- Script de terceiro pesa no INP (num caso real, 505 ms só por isso). Toda animação no site carrega o player **só na página que usa e só quando a animação entra na tela** (`web.md`). Meça antes e depois.
- Ferramentas em widgets HTML com JavaScript e CSS próprios: check de sucesso e loader entram pelo evento de resultado da ferramenta, com `loop: false` no check.

## Conferência de prancha em máquina com painel que bloqueia `file://`

- Se o navegador do seu app não abre `file://`, veja a prancha com o Chrome headless (ajuste o caminho do executável ao seu sistema) ou abra `prancha.html` no navegador do usuário:

  `"<caminho do Chrome>" --headless=new --user-data-dir=/tmp/prancha --window-size=1200,1750 --virtual-time-budget=3000 --screenshot=saida.png file:///…/prancha.html`

  O processo não termina sozinho com animação em loop. Gere a prancha com `--quadro`, espere o PNG e encerre o processo (`pkill -f "user-data-dir=/tmp/prancha"`).
- Todo Python roda com `sys.dont_write_bytecode` porque pastas sincronizadas (Drive, Dropbox) copiam `__pycache__`.
