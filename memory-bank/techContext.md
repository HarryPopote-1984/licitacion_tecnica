# Tech Context — Snoop

## Stack

| Capa | Tecnología | Versión |
|------|------------|---------|
| Agente | Cursor (Agent mode) | — |
| Memoria | Memory Bank + `.cursor/rules/` | scaffold 2026 |
| Código aplicación | _pendiente_ | — |
| Frontend | _pendiente_ | — |
| Backend | _pendiente_ | — |
| Base de datos | _pendiente_ | — |

## Setup de desarrollo

```bash
# Repo ya inicializado con git
cd ~/Desktop/cotizaciones/snoop

# Abrir en Cursor
# File → Open Folder → snoop

# Comandos del agente (en chat Agent mode)
# initialize memory bank   ← ya ejecutado
# PLAN: <objetivo>
# ACT
# update memory bank
```

## Dependencias clave

- Cursor con rules en `.cursor/rules/` (6 archivos `.mdc`)
- Skill opcional: `record-memory` en `~/.cursor/skills/record-memory/`

## Restricciones

- No commitear secretos ni `.env`
- Documentos de licitación pueden contener datos sensibles — no volcar contenido confidencial al Memory Bank sin criterio
- Sin MCP de memoria en fase 1 (Memory Bank en archivos markdown basta)

## Estructura licitaciones

```
licitaciones/
├── _template/          # NUEVA LICITACION
├── armada-2026/        # Piloto activo
│   ├── raw/adjuntos/
│   └── entregables/
template/export/        # copy-scaffold.sh
```

## Skills de proyecto

`.cursor/skills/analizar-bases`, `matriz-cumplimiento`, `propuesta-tecnica`

## Licitación activa

`armada-2026` — ID Mercado Público **3134-72-LR26**
