#!/usr/bin/env bash
# Instala a(s) skill(s) deste repositório e prepara a configuração.
#   ./instalar.sh                              # Claude Code, para você (~/.claude/skills)
#   ./instalar.sh codex | antigravity | todos
#   ./instalar.sh claude --projeto ~/meu-projeto   # só naquele projeto + cria contexto e marca.json lá
#   ./instalar.sh claude --grupo video             # (repositório com várias skills) só um grupo
#   ./instalar.sh claude --skill padrao-de-utm     # (repositório com várias skills) só uma
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
ALVO="${1:-claude}"; [ $# -gt 0 ] && shift
PROJETO=""; GRUPO=""; SO=""
while [ $# -gt 0 ]; do
  case "$1" in
    --projeto) PROJETO="$(cd "$2" && pwd)"; shift 2 ;;
    --grupo) GRUPO="$2"; shift 2 ;;
    --skill) SO="$2"; shift 2 ;;
    *) echo "opção desconhecida: $1" >&2; exit 1 ;;
  esac
done
BASE_DEST="${PROJETO:-$HOME}"
case "$ALVO" in
  claude) DESTS=("$BASE_DEST/.claude/skills") ;;
  codex) DESTS=("$BASE_DEST/.agents/skills") ;;
  antigravity) DESTS=("$BASE_DEST/.antigravity/skills") ;;
  todos) DESTS=("$BASE_DEST/.claude/skills" "$BASE_DEST/.agents/skills" "$BASE_DEST/.antigravity/skills") ;;
  *) echo "runtime desconhecido: $ALVO (claude | codex | antigravity | todos)" >&2; exit 1 ;;
esac

SKILLS=()
while IFS= read -r f; do
  d="$(dirname "$f")"
  [ -n "$GRUPO" ] && [[ "$d" != *"/$GRUPO/"* ]] && continue
  [ -n "$SO" ] && [ "$(basename "$d")" != "$SO" ] && continue
  SKILLS+=("$d")
done < <(find "$AQUI" -mindepth 2 -maxdepth 3 -name SKILL.md -not -path '*/.git/*' | sort)
[ ${#SKILLS[@]} -eq 0 ] && { echo "nenhuma skill encontrada com esse filtro" >&2; exit 1; }

STAMP="$(date +%Y%m%d-%H%M%S)"
for dest in "${DESTS[@]}"; do
  mkdir -p "$dest"
  for s in "${SKILLS[@]}"; do
    n="$(basename "$s")"
    if [ -e "$dest/$n" ]; then mv "$dest/$n" "$dest/.$n.antes-$STAMP"; echo "  versão anterior guardada em $dest/.$n.antes-$STAMP"; fi
    cp -R "$s" "$dest/$n"; echo "✓ $n → $dest/$n"
  done
done

# Contexto e marca: só cria no projeto se ainda não existirem (nunca sobrescreve).
if [ -n "$PROJETO" ]; then
  if [ -f "$AQUI/CONTEXTO-DO-PROJETO.modelo.md" ] && [ ! -f "$PROJETO/CONTEXTO-DO-PROJETO.md" ]; then
    cp "$AQUI/CONTEXTO-DO-PROJETO.modelo.md" "$PROJETO/CONTEXTO-DO-PROJETO.md"
    echo "✓ criado $PROJETO/CONTEXTO-DO-PROJETO.md — preencha com os dados do seu negócio"
  fi
  if [ -f "$AQUI/marca.exemplo.json" ] && [ ! -f "$PROJETO/marca.json" ]; then
    cp "$AQUI/marca.exemplo.json" "$PROJETO/marca.json"
    echo "✓ criado $PROJETO/marca.json — troque nome, cores, fontes e logo pelos da sua marca"
  fi
fi

# Variáveis: pergunta só em terminal interativo e só se houver .env.example.
if [ -f "$AQUI/.env.example" ] && [ -t 0 ]; then
  CONF="$HOME/.config/skills/skills.env"
  mkdir -p "$(dirname "$CONF")"; touch "$CONF"; chmod 600 "$CONF"
  echo; echo "Variáveis (Enter mantém o valor atual ou o exemplo; segredo não aparece na tela e Enter pula):"
  [ -n "$PROJETO" ] && echo "  dica: PROJETO_RAIZ = $PROJETO"
  while IFS='=' read -r VAR EXEMPLO; do
    ATUAL="$(grep -E "^export $VAR=" "$CONF" 2>/dev/null | tail -1 | sed -E "s/^export $VAR=//; s/^\"//; s/\"$//")"
    if [[ "$VAR" =~ (KEY|TOKEN|SECRET|SENHA|PASSWORD)$ ]]; then
      read -r -s -p "  $VAR: " VAL </dev/tty; echo
      [ -z "$VAL" ] && continue
      case "$VAR" in
        PEXELS_API_KEY) SUF="pexels-api-key" ;;
        PIXABAY_API_KEY) SUF="pixabay-api-key" ;;
        *) SUF="" ;;
      esac
      if [ -n "$SUF" ] && [ "$(uname)" = "Darwin" ] && command -v security >/dev/null; then
        read -r -p "  Guardar no Keychain do macOS em vez do arquivo? [S/n] " R </dev/tty
        if [ "${R:-S}" != "n" ]; then
          KC="${KEYCHAIN_PREFIXO:-skills}-$SUF"
          security add-generic-password -U -s "$KC" -a "$USER" -w "$VAL"; echo "  ✓ $VAR no Keychain ($KC)"; continue
        fi
      fi
    else
      PADRAO="${ATUAL:-$EXEMPLO}"
      [ "$VAR" = "PROJETO_RAIZ" ] && [ -n "$PROJETO" ] && [ -z "$ATUAL" ] && PADRAO="$PROJETO"
      read -r -p "  $VAR [${PADRAO}]: " VAL </dev/tty; VAL="${VAL:-$PADRAO}"
      [ -z "$VAL" ] && continue
    fi
    grep -vE "^export $VAR=" "$CONF" > "$CONF.tmp" || true; mv "$CONF.tmp" "$CONF"
    printf 'export %s="%s"\n' "$VAR" "$VAL" >> "$CONF"
  done < <(grep -E '^[A-Z][A-Z0-9_]*=' "$AQUI/.env.example")
  chmod 600 "$CONF"
  echo; echo "Gravado em $CONF. Para carregar em todo terminal, acrescente ao seu ~/.zshrc ou ~/.bashrc:"
  echo '  [ -f "$HOME/.config/skills/skills.env" ] && source "$HOME/.config/skills/skills.env"'
fi
echo; echo "Pronto. Abra uma sessão nova do agente para ele ler as skills."
