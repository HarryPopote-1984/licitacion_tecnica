# Knowledge — capa de dominio

Conocimiento **compuesto** del proyecto.

- **Operativo** (`memory-bank/*.md`) → estado del workspace y licitación activa.
- **Dominio** (`knowledge/concepts/`) → qué sabemos de cada licitación y patrones reutilizables.

## Layout

```
knowledge/concepts/
├── _shared/                    # Patrones entre licitaciones (FinOps, seguridad, Gantt, Chile)
└── licitaciones/
    └── <slug>/                 # Un folder por licitación
        ├── overview.md
        ├── requisitos-tecnicos.md
        ├── requisitos-administrativos.md
        ├── criterios-evaluacion.md
        └── anexos-obligatorios.md
```

## Fuentes raw

Inmutables en `licitaciones/<slug>/raw/` — el agente **lee**, no escribe.

Legacy opcional: `raw/` en raíz del repo (preferir `licitaciones/<slug>/raw/`).

## Cuándo crear un concepto

- Tras `ingest:` o `@analizar-bases`
- Patrón reutilizable en 2+ licitaciones → promover a `_shared/`

## Convenciones (OKF-lite)

Frontmatter mínimo: `type`, `title`, `description`, `tags`, `status`.

Tag obligatorio por licitación: `licitacion` + slug (ej. `armada-2026`).

Enlazar: `[criterios](../licitaciones/armada-2026/criterios-evaluacion.md)`
