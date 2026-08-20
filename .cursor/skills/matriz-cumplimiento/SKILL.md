---
name: matriz-cumplimiento
description: >-
  Genera matriz requisito → cumple → evidencia → gap en licitaciones/<slug>/entregables/matriz-cumplimiento.md
  desde conceptos de dominio. Usar con @matriz-cumplimiento, matriz de cumplimiento, o tras @analizar-bases.
disable-model-invocation: true
---

# Matriz de cumplimiento

## Pre-requisitos

1. `licitacion_activa` en `activeContext.md`.
2. Conceptos en `memory-bank/knowledge/concepts/licitaciones/<slug>/` (idealmente tras `@analizar-bases`).

## Plantilla

Copiar estructura desde `memory-bank/.templates/matriz-cumplimiento.md`.

## Salida

`licitaciones/<slug>/entregables/matriz-cumplimiento.md`

## Columnas

| ID | Requisito | Fuente | Cumple | Evidencia propuesta | Gap | Prioridad |

- **ID**: R001, R002, … (estable, referenciado en propuesta)
- **Cumple**: Sí | Parcial | No
- **Prioridad**: alta si eliminatorio o alto puntaje en riesgo

## Pasos

1. Leer conceptos: `requisitos-tecnicos`, `requisitos-administrativos`, `criterios-evaluacion`, `anexos-obligatorios`.
2. Una fila por requisito verificable.
3. Añadir sección **Criterios de evaluación** (ponderación, puntaje est., riesgo) — ver `evaluacion-puntaje.mdc`.
4. Listar **Gaps críticos** y **Supuestos**.
5. Modo red team: señalar dónde se pierden puntos.
6. Actualizar `licitaciones/<slug>/README.md` → entregables/matriz = `borrador` o `revisión`.
7. Append `log.md`: `## [YYYY-MM-DD] session | matriz-cumplimiento <slug>`.

## Bloqueo

No invocar `@propuesta-tecnica` hasta que el usuario haya revisado gaps de prioridad **alta** (o documentado aceptación de riesgo).
