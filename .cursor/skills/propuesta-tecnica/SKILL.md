---
name: propuesta-tecnica
description: >-
  Redacta borrador de propuesta técnica en licitaciones/<slug>/entregables/propuesta-tecnica.md
  con checklist Gemini y trazabilidad a matriz de cumplimiento. Usar con @propuesta-tecnica
  tras matriz aprobada, o PLAN/ACT de propuesta técnica.
disable-model-invocation: true
---

# Propuesta técnica

## Pre-requisitos

1. `licitacion_activa` en `activeContext.md`.
2. Existe `licitaciones/<slug>/entregables/matriz-cumplimiento.md`.
3. Gaps de prioridad **alta** resueltos o explícitamente aceptados por el usuario.

## Plantilla

`memory-bank/.templates/propuesta-tecnica.md`

## Checklist secciones

Ver [checklist-gemini.md](checklist-gemini.md).

## Salida

- `licitaciones/<slug>/entregables/propuesta-tecnica.md`
- `licitaciones/<slug>/entregables/checklist-pre-envio.md`

## Trazabilidad

Cada sección debe referenciar IDs de matriz (R001, …) en tabla §0.

## Pasos

1. Leer matriz + conceptos de dominio + `_shared/` si aplica.
2. Redactar secciones 1–10 según plantilla.
3. Generar Gantt Mermaid en §9 con fases realistas vs. plazos de bases.
4. Red team (evaluacion-puntaje.mdc): 3–5 riesgos de pérdida de puntaje.
5. Crear `checklist-pre-envio.md`: anexos, formato, plazos, firmas.
6. Actualizar README entregables → `borrador`.
7. Append `log.md`: `## [YYYY-MM-DD] session | propuesta-tecnica <slug>`.

## Reglas

- No contradecir matriz de cumplimiento.
- Marcar `[SUPUESTO]` donde falte confirmación del usuario.
- Diagramas en Mermaid preferido.
