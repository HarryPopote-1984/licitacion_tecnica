---
type: Concept
title: Armada 2026 — Integraciones del sistema
description: Hub, flujos SIAN/INTERMAR/contabilidad/Banco Estado/ODR/legados y POC Hito 1
tags: [licitacion, armada-2026, integraciones, arquitectura]
status: current
generated:
  by: agent/cursor
  at: 2026-08-20
sources:
  - resource: licitaciones/armada-2026/entregables/propuesta-tecnica.md
    title: Secc. 3.9, Secc. 3.12
  - resource: licitaciones/armada-2026/raw/adjuntos/Res_4100-900-135_BASES_DE_LICITACIÓN.pdf
    title: Bases 5.f.2, 5.g, Anexo 1, punto 2.c
---

# Integraciones — armada-2026

## Sistemas conectados

| Sistema | Rol | Patrón |
|---------|-----|--------|
| Planillas practicaje/pilotaje/inspección | Origen montos + N° planilla | API/BD + evento cierre |
| SIAN | Solicitud servicio → OO.II. | REST idempotente |
| INTERMAR | Idem | REST idempotente |
| Registro naves | Maestro naves | Sync |
| Contabilidad externa | Devengo, pago, incobrable | Outbox eventos |
| BC Chile / CMF | Dólar observado | Job diario |
| Banco Estado | Caja Vecina, TXT, botón pago | Batch + redirect BD |
| POS / webpay | Recaudación | Batch conciliación |
| ODR | Carrito web + mora checkout | REST bidireccional |
| Apps legadas | Lectura/escritura BD recaudaciones | Vistas SQL + SP (5.g) |

## Bases clave

- **5.f.2:** pruebas integración legados en QA DIRECTEMAR
- **5.g.1–5:** vistas, escritura, APIs OO.II., patrón IDs, migración histórica
- **Anexo 1, punto 2.c:** integración emisión, medios pago, mora ODR

## POC Hito 1 (12 semanas)

P1 planillas → P2 SIAN/INTERMAR → P3 contabilidad → P4 Banco Estado → P5 ODR → acta cierre.

## Relaciones

- [bases-tecnicas-anexo-1.md](bases-tecnicas-anexo-1.md)
- Propuesta Secc. 3.9–3.12 en `licitaciones/armada-2026/entregables/propuesta-tecnica.md`
