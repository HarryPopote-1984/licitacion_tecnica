---
type: Reference
title: Patrón — cronograma Gantt
description: Fases típicas y sintaxis Mermaid gantt para propuestas
tags: [planificacion, shared, propuesta]
status: current
generated:
  by: agent/cursor
  at: 2026-08-20
sources: []
---

# Patrón — cronograma Gantt

## Fases típicas

1. Descubrimiento / análisis
2. Diseño detallado
3. Desarrollo / iteraciones
4. QA / hardening
5. UAT con cliente
6. Despliegue y estabilización

## Plantilla Mermaid

```mermaid
gantt
    title Cronograma propuesto
    dateFormat YYYY-MM-DD
    section Descubrimiento
    Kickoff y análisis     :a1, 2026-01-01, 14d
    section Diseno
    Arquitectura detallada :a2, after a1, 21d
    section Implementacion
    MVP                    :a3, after a2, 45d
    section QA
    Pruebas y hardening    :a4, after a3, 21d
    section Despliegue
    Go-live                :a5, after a4, 7d
```

Ajustar fechas al plazo contractual de la licitación activa.
