#!/usr/bin/env bash
# Exporta subset del scaffold Snoop a un directorio destino.
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Uso: $0 /ruta/destino [--with-armada]"
  echo "  --with-armada  incluye licitaciones/armada-2026/ (piloto)"
  exit 1
fi

DEST="$1"
WITH_ARMADA=false
if [ "${2:-}" = "--with-armada" ]; then
  WITH_ARMADA=true
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

mkdir -p "$DEST/licitaciones"

echo "Exportando desde: $ROOT"
echo "Destino: $DEST"

cp -R "$ROOT/.cursor" "$DEST/"
cp -R "$ROOT/memory-bank" "$DEST/"
cp -R "$ROOT/licitaciones/_template" "$DEST/licitaciones/"
cp "$ROOT/AGENTS.md" "$DEST/"
cp "$ROOT/.gitignore" "$DEST/" 2>/dev/null || true
mkdir -p "$DEST/template/export"
cp "$ROOT/template/export/README.md" "$DEST/template/export/"
cp "$ROOT/template/export/copy-scaffold.sh" "$DEST/template/export/"
chmod +x "$DEST/template/export/copy-scaffold.sh"

# Limpiar conceptos de licitaciones específicas salvo flag
if [ "$WITH_ARMADA" = false ]; then
  rm -rf "$DEST/memory-bank/knowledge/concepts/licitaciones/armada-2026" 2>/dev/null || true
  find "$DEST/memory-bank/knowledge/concepts/licitaciones" -mindepth 1 -maxdepth 1 -type d -empty -delete 2>/dev/null || true
else
  mkdir -p "$DEST/licitaciones"
  cp -R "$ROOT/licitaciones/armada-2026" "$DEST/licitaciones/" 2>/dev/null || true
fi

echo "Listo. Siguiente:"
echo "  cd $DEST && git init"
echo "  # Cursor: initialize memory bank"
