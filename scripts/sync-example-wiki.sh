#!/usr/bin/env bash
# Construit un Insight Hub généré par /fonda-code:generate-docs (une démo)
# et le publie comme sous-site statique de ce wiki, servi sous /<nom>/.
#
# Usage : [SITE_BASE=/sous-dossier/] ./scripts/sync-example-wiki.sh <dossier docs de la démo> <nom du sous-site>
#   ex. : ./scripts/sync-example-wiki.sh ../../Demos/legacy/docs exemple-fonda-code-modernisation
#         ./scripts/sync-example-wiki.sh ../../Demos/existant/docs exemple-fonda-code-evolution
#   SITE_BASE : `base` du wiki hôte (défaut /) — le sous-site est servi sous ${SITE_BASE}<nom>/
#
# À relancer après chaque régénération d'une démo, puis commiter docs/public/<nom>/.

set -euo pipefail

WIKI_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
[ $# -ge 2 ] || { echo "Usage : $0 <dossier docs de la démo> <nom du sous-site>" >&2; exit 1; }
EXAMPLE_DIR="$(cd "$1" && pwd)"
NAME="$2"
SITE_BASE="${SITE_BASE:-/}"
BASE="${SITE_BASE%/}/${NAME}/"
OUT_DIR="$WIKI_ROOT/docs/public/${NAME}"

[ -f "$EXAMPLE_DIR/docs/.vitepress/config.ts" ] || [ -f "$EXAMPLE_DIR/docs/.vitepress/config.mts" ] || {
  echo "Wiki d'exemple introuvable : $EXAMPLE_DIR" >&2
  exit 1
}

echo "Source : $EXAMPLE_DIR"

# Avertit (sans bloquer) si la démo a été générée par une autre version du plugin que celle installée
PLUGIN_JSON="${PLUGIN_JSON:-$HOME/.claude/plugins/marketplaces/fdt-marketplace/fonda-code/.claude-plugin/plugin.json}"
HARNESS_PAGE="$EXAMPLE_DIR/docs/modernisation/claude-harness.md"
if [ -f "$PLUGIN_JSON" ] && command -v jq >/dev/null; then
  PLUGIN_VERSION="$(jq -r '.version' "$PLUGIN_JSON")"
  DEMO_VERSION="$(sed -n 's/^pluginVersion: *"\{0,1\}\([^"]*\)"\{0,1\} *$/\1/p' "$HARNESS_PAGE" 2>/dev/null | head -1)"
  if [ "${DEMO_VERSION:-}" != "$PLUGIN_VERSION" ]; then
    echo "Attention : démo générée avec le plugin ${DEMO_VERSION:-inconnu}, plugin installé ${PLUGIN_VERSION}. Régénérer avec /fonda-code:generate-docs." >&2
  fi
fi
[ -d "$EXAMPLE_DIR/node_modules" ] || (cd "$EXAMPLE_DIR" && npm ci)

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

(cd "$EXAMPLE_DIR" && ./node_modules/.bin/vitepress build docs --base "$BASE" --outDir "$TMP_DIR/site")

# Les liens écrits en HTML brut dans le markdown généré (<a href="/docs/...">) ignorent `base` :
# on préfixe ceux qui visent un dossier du site, dans les pages HTML et dans les chunks JS du routeur
node "$WIKI_ROOT/scripts/prefix-root-links.mjs" "$TMP_DIR/site" "$BASE"

# La démo s'ouvre en thème clair par défaut (le visiteur peut toujours basculer en sombre)
node "$WIKI_ROOT/scripts/demo-light-default.mjs" "$TMP_DIR/site"

rm -rf "$OUT_DIR"
mkdir -p "$(dirname "$OUT_DIR")"
cp -r "$TMP_DIR/site" "$OUT_DIR"

echo "Publié dans : $OUT_DIR ($(du -sh "$OUT_DIR" | cut -f1))"
