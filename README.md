# animacao-lottie

> Skill para agentes de IA (Claude Code, Codex, Antigravity e outros que leem `SKILL.md`) · grupo **Design e visual**
> Autor: **Dionatha Rodrigues - Club Martech** · licença MIT

Escolher, recolorir, criar, conferir e usar Lottie (.json e .lottie) em vídeo, site e ferramentas: quando Lottie é a mídia certa, curadoria de banco gratuito com licença, recoloração na paleta da marca, versões clara e escura por script, slots e temas do dotLottie assados para tocar em qualquer player, criação à mão com gosto de movimento, prancha para conferir quadro a quadro e incorporação leve no site.

**Quando usar.** Use para "lottie", "animação lottie", "recolore essa animação", "baixa da LottieFiles", "anima esse ícone", "loader animado", "gráfico animado", "animação de sucesso".

**Quando não usar.** NÃO use para o vídeo inteiro (`producao-de-video`) nem para animação desenhada por código no quadro (`hyperframes`).

Funciona para qualquer empresa, nicho, mercado e país: o que é do seu negócio vem da configuração abaixo,
não do texto da skill.

## Como usar

1. Diga a necessidade (loader, estado de sucesso, ícone animado, gráfico) e onde vai tocar (vídeo, site, ferramenta).
2. Tenha o marca.json; a skill gera paleta.json com scripts/paleta_de_marca.py para recolorir ou criar nas versões clara e escura.
3. Para animação de banco, aprove o download com fonte e licença e registre em registro-fontes.jsonl.
4. Confira na prancha quadro a quadro e use o método leve de incorporação no site (player só quando a animação entra na tela).

## Exemplo

**Pedido ao agente:**

> Preciso de um loader e de um check de sucesso animados nas cores da minha marca de cosméticos, para a loja online, em versão clara e escura.

**O que você recebe:**

Paleta derivada do marca.json, dois Lotties próprios gerados por receita (loader em loop e check sem loop) em pastas claro/ e escuro/, prancha.html para conferir, instruções de incorporação com carregamento sob demanda e peso final de cada arquivo.

**Script da skill, para conferir instalação e opções** — rode dentro da pasta da skill (`animacao-lottie/` neste repositório ou `~/.claude/skills/animacao-lottie/` depois de instalar):

```bash
python3 scripts/gerar.py --help
```

## O que vem no repositório

```
SKILL.md
references/
  contexto-do-projeto.md
  criacao.md
  interface.md
  paleta-neutra.json
  web.md
scripts/
  gerar.py
  lottie_base.py
  lottie_cores.py
  paleta_de_marca.py
  prancha.py
  receitas.py
  recolorir_lote.py
```

## Configuração

## Contexto do projeto

A skill se adapta ao seu negócio, mercado e país pelo arquivo `CONTEXTO-DO-PROJETO.md` na raiz do projeto
(ou o caminho em `CONTEXTO_PROJETO`). O modelo completo vem neste repositório
(`CONTEXTO-DO-PROJETO.modelo.md`); a skill lê só os campos abaixo. Se faltar algum, o agente pergunta só o que
a tarefa precisa e oferece gravar — nunca inventa.

| Campo | O que é / exemplo |
| --- | --- |
| `marca.nome` | Empresa Exemplo |
| `marca.config_visual` | caminho do `marca.json` (paleta, fontes, logo) |
| `canais.cms` | ex.: WordPress, Webflow, Ghost, Shopify, site estático |
| `operacao.repositorio_ativos` | onde ficam imagens, vídeos, sons (ver `ATIVOS_DIR`) |
| `operacao.aprovacao` | quem aprova antes de publicar |
| `operacao.regras_do_projeto` | arquivo de regras/guardrails do projeto, se houver |

Detalhes, exemplos e o que acontece sem cada campo: `references/contexto-do-projeto.md` dentro da skill.

### Variáveis de ambiente

| Variável | Obrigatória | Segredo | Para que serve | Como preencher |
| --- | --- | --- | --- | --- |
| `ATIVOS_DIR` | não | não | Pasta de ativos (imagens, vídeos, sons, logos). | padrões do contrato Ex.: `./marca.json`. |
| `MARCA_CONFIG` | não | não | Caminho do `marca.json` (paleta, fontes, logo). | padrões do contrato Ex.: `./marca.json`. |
| `PROJETO_RAIZ` | não | não | Raiz do seu projeto. | padrões do contrato Ex.: `./marca.json`. |

## Identidade visual (`marca.json`)

Os scripts e modelos visuais leem cores, fontes e logo do `marca.json` (caminho em `MARCA_CONFIG`; padrão
`marca.json` na raiz do projeto). Sem ele, usam uma paleta neutra e avisam. Partida: `marca.exemplo.json`
deste repositório. Para criar a identidade do zero, use a skill
[`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca).

## Requisitos

**Programas de linha de comando**

- `lottie` — pacote Python/Node indicado no SKILL.md

**Python 3.10+** — os scripts usam só a biblioteca padrão.

## Instalação

```bash
gh repo clone clubmartech/skill-animacao-lottie
cd skill-animacao-lottie
./instalar.sh                                  # Claude Code, para você (~/.claude/skills)
./instalar.sh claude --projeto ~/meu-projeto   # só num projeto (recomendado: já prepara o contexto)
```

Outros agentes: `./instalar.sh codex` (`~/.agents/skills`), `./instalar.sh antigravity`
(`~/.antigravity/skills`) ou `./instalar.sh todos`. Qualquer agente que leia `SKILL.md` com frontmatter
`name` + `description` funciona: copie a pasta da skill para onde ele procura skills.

Versão já instalada é guardada ao lado como `.<nome>.antes-<data>`; nada é apagado.

Com `--projeto`, o instalador também cria no projeto o `CONTEXTO-DO-PROJETO.md` (a partir do modelo) e o
`marca.json` (a partir do exemplo), **só se ainda não existirem**. Preencha os dois com os dados do seu negócio.

Em terminal interativo, o `instalar.sh` pergunta cada variável do `.env.example` e grava em
`~/.config/skills/skills.env` (permissão 600); as chaves de API que os scripts sabem ler do Keychain do macOS
podem ir para lá. Para carregar as variáveis em todo terminal:

```bash
echo '[ -f "$HOME/.config/skills/skills.env" ] && source "$HOME/.config/skills/skills.env"' >> ~/.zshrc
```

Prefere à mão? `cp .env.example .env`, preencha e rode `set -a; source .env; set +a` antes dos scripts.

Depois, abra uma sessão nova do agente.

## Como conferir

1. Abra uma sessão nova e peça algo que case com "Quando usar".
2. O agente deve carregar a skill `animacao-lottie` (no Claude Code, `/skills` lista as instaladas).
3. Rode um script com `--help` para conferir dependências e variáveis antes do uso real.

## Skills relacionadas

Da mesma suíte (cada uma tem repositório próprio e todas estão em [`Skills`](https://github.com/clubmartech/Skills)). Sem elas, esta skill funciona e só não encaminha:

- [`acervo-de-midia`](https://github.com/clubmartech/skill-acervo-de-midia)
- [`componentes-visuais-layout`](https://github.com/clubmartech/skill-componentes-visuais-layout)
- [`ferramentas-html`](https://github.com/clubmartech/skill-ferramentas-html)
- [`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca)
- [`infograficos`](https://github.com/clubmartech/skill-infograficos)
- [`producao-de-video`](https://github.com/clubmartech/skill-producao-de-video)
- [`roteador-de-skills`](https://github.com/clubmartech/skill-roteador-de-skills)

Complementares de terceiros, opcionais (se instaladas, a skill aproveita): `hyperframes`.

---

**Autor:** Dionatha Rodrigues - Club Martech · [clubmartech.com.br](https://clubmartech.com.br) · Licença [MIT](LICENSE): use, adapte e redistribua mantendo o aviso de copyright.
