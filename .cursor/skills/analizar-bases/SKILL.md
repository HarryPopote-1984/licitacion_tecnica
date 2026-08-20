---
name: analizar-bases
description: >-
  Extrae requisitos, plazos, criterios de evaluación y anexos obligatorios
  desde licitaciones/<slug>/raw/. Crea conceptos en memory-bank/knowledge/concepts/licitaciones/<slug>/.
  Usar tras ingest o cuando el usuario invoque @analizar-bases, analizar bases, o analizar licitación.
disable-model-invocation: true
---

# Analizar bases de licitación

## Pre-requisitos

1. Leer `memory-bank/activeContext.md` → obtener `licitacion_activa` (slug).
2. Fuentes en `licitaciones/<slug>/raw/` (PDF, DOCX). No modificar raw/.
3. Si faltan fuentes ingeridas, ejecutar `ingest:` primero.

## Salidas obligatorias

Crear o actualizar en `memory-bank/knowledge/concepts/licitaciones/<slug>/`:

| Archivo | Contenido |
|---------|-----------|
| `overview.md` | Organismo, objeto, plazos clave, montos si aplican |
| `requisitos-tecnicos.md` | Requisitos técnicos numerados con fuente |
| `requisitos-administrativos.md` | Documentación, garantías, plazos administrativos |
| `criterios-evaluacion.md` | Criterios, ponderación, mínimos eliminatorios |
| `anexos-obligatorios.md` | Lista de anexos y formatos exigidos |

## Frontmatter (OKF-lite)

```yaml
---
type: Concept
title: ...
description: ...
tags: [licitacion, <slug>]
status: current
generated:
  by: agent/cursor
  at: YYYY-MM-DD
sources:
  - resource: licitaciones/<slug>/raw/...
    title: ...
---
```

## Pasos

1. Leer todas las fuentes disponibles en `raw/`.
2. Extraer requisitos **citando documento y sección/página** cuando sea posible.
3. Enlazar conceptos entre sí (grafo).
4. Consultar `_shared/patron-licitacion-chile.md` para checklist administrativo genérico.
5. Actualizar `memory-bank/index.md` (tabla dominio).
6. Append `memory-bank/log.md`: `## [YYYY-MM-DD] ingest \| analizar-bases <slug>`.
7. Actualizar `licitaciones/<slug>/README.md` (objeto, fechas si se conocen).

## Reglas

- No inventar requisitos — usar `[PENDIENTE: verificar en bases]` si no está claro.
- No copiar texto literal extenso de PDFs — sintetizar.
- Marcar supuestos explícitamente.
