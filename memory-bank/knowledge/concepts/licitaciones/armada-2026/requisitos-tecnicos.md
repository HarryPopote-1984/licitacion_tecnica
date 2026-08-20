---
type: Concept
title: Armada 2026 — Requisitos técnicos
description: Requisitos funcionales e integraciones del sistema OO.II. DIRECTEMAR
tags: [licitacion, armada-2026, tecnico]
status: current
generated:
  by: agent/cursor
  at: 2026-08-20
sources:
  - resource: licitaciones/armada-2026/raw/adjuntos/Res_4100-900-135_BASES_DE_LICITACIÓN.pdf
    title: Bases — objeto y contexto técnico
---

# Requisitos técnicos — armada-2026

## Funcionalidad core (objeto licitación)

1. Generar **órdenes de ingreso y egreso**
2. Seguimiento y **cobro** de documentos emitidos por Autoridad Marítima
3. Emisión **en línea y presencial** (60+ oficinas de recaudación / Capitanías)
4. Cobros en **moneda nacional** (armador chileno) y **USD** (armador extranjero)
5. Registro en línea de hechos económicos con **integración contable externa**

## Integraciones mencionadas en bases (sistema actual)

### Bases de datos emisión

- Usuario marítimo (agencias, armadores, PJ/PN)
- Valor dólar observado y Reuter (carga manual Finanzas)
- Naves (nombre, señal, TRG)
- Inspectores, prácticos, pilotos
- Agentes, armadores, Capitanías de Puerto

### Sistemas fuente

- Planillas inspección / practicaje / pilotaje
- SIAN, INTERMAR, Registro de naves
- Contabilidad, EDUMAR, otros

## Oferta técnica — entregables exigidos

| ID | Requisito | Fuente |
|----|-----------|--------|
| RT01 | Completar **anexo B** y subir al portal | Cláusula 8, Carpeta Anexos Técnicos |
| RT02 | Señalar en anexo B **dónde** está cada criterio evaluable | Cláusula 10 evaluación técnica |
| RT03 | Indicar plazos (horas) atención incidentes | Cláusula 8 — Anexos Técnicos (2) |
| RT04 | Indicar plazos (días) superación fallas | Cláusula 8 — Anexos Técnicos (3) |
| RT05 | Garantía técnica según **anexo C** | Cláusula 8 |
| RT06 | Cumplir bases técnicas — evaluación **cumple / no cumple** | Etapa técnica 58% |

## Notas

- Reemplaza sistema de recaudaciones legacy (desde 2003)
- Catálogo Mercado Público no cubre características exigidas (base justifica licitación)
- Detalle granular criterios técnicos en **anexo B** — ver [anexo-b-criterios-tecnicos.md](anexo-b-criterios-tecnicos.md)

## Relaciones

- [criterios-evaluacion](criterios-evaluacion.md)
- [anexos-obligatorios](anexos-obligatorios.md)
