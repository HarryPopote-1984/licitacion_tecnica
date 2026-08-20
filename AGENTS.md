# Snoop — Plataforma de propuestas técnicas

## Comunicación

- Responder siempre en español, salvo que se indique otra cosa.
- No usar herramientas para saludos o confirmaciones breves.

## Arquitectura del workspace

Plataforma **multi-licitación** (modelo híbrido):

| Capa | Ubicación |
|------|-----------|
| Comportamiento | `.cursor/rules/` (8 rules) |
| Skills | `.cursor/skills/` (`analizar-bases`, `matriz-cumplimiento`, `propuesta-tecnica`) |
| Licitaciones | `licitaciones/<slug>/` (raw + entregables) |
| Memoria operativa | `memory-bank/*.md` |
| Dominio por licitación | `memory-bank/knowledge/concepts/licitaciones/<slug>/` |
| Patrones reutilizables | `memory-bank/knowledge/concepts/_shared/` |
| Export | `template/export/` |

## Licitación activa

Siempre leer `licitacion_activa` en `memory-bank/activeContext.md` antes de trabajar.

## Comandos del workspace

```
NUEVA LICITACION: <slug> <organismo>
LICITACION ACTIVA: <slug>
ingest: licitaciones/<slug>/raw/...
@analizar-bases
@matriz-cumplimiento
@propuesta-tecnica
PLAN: ...
ACT
update memory bank
lint memory bank
```

Ver `.cursor/rules/propuesta-licitacion.mdc` y `plan-act.mdc`.

## Memory Bank

Al iniciar cada tarea relevante:

1. Leer `memory-bank/index.md`, `activeContext.md`, `progress.md`.
2. Cargar conceptos de `licitaciones/<licitacion_activa>/` si aplica.
3. Consultar `_shared/` para patrones reutilizables.

Al terminar: actualizar `activeContext.md`, `progress.md`, `index.md`, `log.md`.

Nunca guardar secretos en `memory-bank/`.

**Modo local (default):** no enviar a Mercado Público ni inventar datos del oferente. Ver `.cursor/rules/propuesta-licitacion.mdc`.

## Convenciones

- Flujo obligatorio: bases → matriz → propuesta (no saltar matriz)
- SDD backend: `.cursor/rules/sdd-backend.mdc`
- Dominio: `.cursor/rules/knowledge-wiki.mdc`
- Evaluación: `.cursor/rules/evaluacion-puntaje.mdc`
