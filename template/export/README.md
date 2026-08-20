# Exportar scaffold Snoop

Copia el subset esencial de la plataforma a un **nuevo repo o carpeta** (cliente, equipo, disco).

Snoop sigue siendo el **workspace maestro**; este export es opcional.

## Qué se copia

| Origen | Destino | Notas |
|--------|---------|-------|
| `.cursor/rules/` | `.cursor/rules/` | 8 rules |
| `.cursor/skills/` | `.cursor/skills/` | 3 skills |
| `memory-bank/` | `memory-bank/` | Operativo + `_shared/`; vaciar `licitaciones/*` si repo limpio |
| `licitaciones/_template/` | `licitaciones/_template/` | Plantilla nueva licitación |
| `AGENTS.md` | `AGENTS.md` | |
| `.gitignore` | `.gitignore` | Fusionar si existe |

**No copiar** por defecto: `licitaciones/armada-2026/` (datos de licitación específica).

## Uso del script

```bash
./template/export/copy-scaffold.sh /ruta/destino/nuevo-proyecto
cd /ruta/destino/nuevo-proyecto
git init
# En Cursor Agent:
initialize memory bank
NUEVA LICITACION: mi-licitacion-2026 Organismo X
```

## Personalización post-export

1. Editar `memory-bank/projectbrief.md` con objetivo del nuevo workspace
2. `initialize memory bank` o rellenar operativos manualmente
3. Copiar PDFs a `licitaciones/<slug>/raw/`

## Alternativa manual

```bash
SCAFFOLD=/Users/hectorvargas/Desktop/cotizaciones/snoop
DEST=/ruta/destino

cp -R "$SCAFFOLD/.cursor" "$DEST/"
cp -R "$SCAFFOLD/memory-bank" "$DEST/"
cp -R "$SCAFFOLD/licitaciones/_template" "$DEST/licitaciones/"
mkdir -p "$DEST/licitaciones" "$DEST/template/export"
cp "$SCAFFOLD/AGENTS.md" "$DEST/"
cp "$SCAFFOLD/.gitignore" "$DEST/"
```
