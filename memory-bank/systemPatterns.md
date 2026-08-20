# System Patterns — Snoop

## Arquitectura del workspace

```mermaid
flowchart TB
    subgraph shared [Capa compartida]
        Rules[.cursor/rules]
        Skills[.cursor/skills]
        MBOp[memory-bank operativo]
        SharedConcepts[_shared/]
    end

    subgraph perLic [Por licitacion]
        LicFolder[licitaciones/slug]
        Raw[raw/]
        Entregables[entregables/]
        LicConcepts[knowledge/licitaciones/slug]
    end

    Rules --> LicFolder
    Skills --> LicFolder
    Raw -->|ingest| LicConcepts
    LicConcepts --> Entregables
    SharedConcepts --> LicConcepts
```

## Flujo de propuesta

```mermaid
flowchart LR
    Nueva[NUEVA_LICITACION] --> Ingest[ingest]
    Ingest --> Analizar[analizar-bases]
    Analizar --> Matriz[matriz-cumplimiento]
    Matriz --> Plan[PLAN]
    Plan --> Propuesta[propuesta-tecnica]
    Propuesta --> Checklist[checklist_pre-envio]
```

## Memory Bank — 3 estructuras

| Estructura | Dónde | Para qué |
|------------|-------|----------|
| Árbol | `memory-bank/*.md` | Estado del workspace |
| Conjunto | `tags` en conceptos | `#licitacion`, `#shared` |
| Grafo | links entre conceptos | Requisitos ↔ criterios ↔ propuesta |

## Estructura de módulos

| Ruta | Responsabilidad |
|------|-----------------|
| `licitaciones/<slug>/raw/` | Fuentes inmutables |
| `licitaciones/<slug>/entregables/` | Matriz, propuesta, checklist |
| `memory-bank/knowledge/concepts/licitaciones/<slug>/` | Dominio por licitación |
| `memory-bank/knowledge/concepts/_shared/` | Patrones reutilizables |
| `template/export/` | Clonar subset a otro repo |

## Decisiones técnicas clave

Ver `decisiones.md` para ADRs formales.
