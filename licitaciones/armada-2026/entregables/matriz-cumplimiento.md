# Matriz de cumplimiento — armada-2026

> Actualizada tras ingest PDF bases técnicas (p.31+) y borradores A.1/A.2.

## Resumen

| Métrica | Valor |
|---------|-------|
| Total requisitos | 35+ |
| Cumple (Sí) | 31 |
| Parcial | 3 |
| No / Gap | 1 |
| Prioridad alta pendiente | 2 |

## Matriz principal

| ID | Requisito | Fuente | Cumple | Evidencia | Gap | Prioridad |
|----|-----------|--------|--------|-----------|-----|-----------|
| R001 | Sistema OO.II. + cobranza + soporte 48m | Cláusula 1 de las bases | Sí | propuesta Secc. 3.3–3.11 | Traspaso Word | media |
| R002 | Integraciones SIAN, INTERMAR, contabilidad, Banco Estado, ODR | Bases 5.g + Anexo 1 | Sí | propuesta Secc. 3.9–3.12 | Ejecutar POC Hito 1 en QA | media |
| R003 | Anexo B — 10 criterios generales | DOCX tabla 1 | Sí | propuesta Secc. 3.2, Secc. 3.9–3.10, Secc. 5, Secc. 8, Secc. 10 | Trasladar a Word + páginas PDF | media |
| R004 | Anexo B — 22 criterios módulos | DOCX tabla 2 | Sí | propuesta Secc. 3.3–3.8 | Validado vs anexo 1 PDF | baja |
| R005 | Marcha blanca ≥30 días | Anexo B / bases 5.i.2 | Sí | propuesta Secc. 10 Gantt | — | baja |
| R006 | Propiedad intelectual DIRECTEMAR | Anexo B G09 | Sí | propuesta Secc. 8 G09 | — | baja |
| R007 | SLA diagnóstico ≤4h (100 pts) | Cláusula 10 de las bases | Sí | propuesta Secc. 4, anexo-b | — | baja |
| R007b | SLA falla mayor <8h (100 pts) | Cláusula 10 de las bases | Sí | propuesta Secc. 4 | — | baja |
| R008 | SLA falla menor <1d (100 pts) | Cláusula 10 de las bases | Sí | propuesta Secc. 4 | — | baja |
| R008b | HH evolutivas ≥400 (oferta 850) | Bases 5.e | Sí | propuesta Secc. 4.1, anexo-b, anexo-d | — | baja |
| R009 | Garantía seriedad **$2.000.000** | Cláusula 8.f.5 de las bases | No | — | Emitir garantía | alta |
| R010 | Anexo A.1 identificación | DOCX | Parcial | anexo-a1-identificacion.md | Completar datos + firma | alta |
| R011 | Anexo A.2 integridad + respaldos | DOCX / eval 2% | Parcial | anexo-a2-integridad.md | Adjuntar evidencia respaldos | alta |
| R012 | Anexo C firmado | DOCX | Parcial | anexo-c-normativa-garantia.md | Firmar DJ Parte 1 | media |
| R013 | Anexo D cuadros 1-3 | DOCX | Sí | anexo-d-economico | Traspasar a Word | media |
| R014 | Oferta portal ≤ $434M IVA incl. | Cláusula 5 / Anexo D | Sí | $428.430.998 IVA incl. | Validar vs competencia | baja |
| R015 | Validez oferta ≥120 días | Anexo D tabla 8 | Parcial | anexo-d | Completar campo | baja |
| R016 | Experiencia sector público | Anexo B tabla 4 | No | — | N° contratos | media |
| R017 | Acuerdo confidencialidad DIRECTEMAR | Anexo B G04 | Parcial | propuesta Secc. 5 | Carta compromiso | media |
| R018 | Dólar observado BC/CMF automático | Anexo B G07 | Sí | propuesta Secc. 3.2 G07 | — | baja |
| R019 | Stack MS SQL 2022 + Docker + AD + JWT | Bases 2.a | Sí | propuesta Secc. 3 stack | — | baja |
| R020 | Interoperabilidad legados 5.g | Bases 5.g | Sí | propuesta Secc. 3.9 | — | baja |

## Criterios evaluación (ponderación)

| Criterio | Peso | Respuesta | Puntaje est. | Riesgo |
|----------|------|-----------|--------------|--------|
| Admin formal | 5% | Carpeta admin | 0 hasta A.1/A.2 | alto |
| Comportamiento DIRECTEMAR | 8% | [consultar MP] | ? | medio |
| Programa integridad | 2% | A.2 + respaldos | 0 hasta completar | alto |
| Técnica cumple/no cumple | ~20% etapa | Anexo B | inadmisible si 1 NC | **crítico** |
| SLA tiempos | 38% etapa | Anexo B tabla 3 | alto si ≤4h/<1d | medio |
| Económica hitos | 15% | Anexo D C1 | depende competencia | medio |
| Económica soporte | 12% | Anexo D C2 | depende competencia | medio |

## Gaps críticos

1. Traspasar **Anexos A.1–D** a Word — ver `guia-traspaso-word.md`
2. Numerar páginas PDF propuesta → completar Anexo B
3. **Garantía $2M** antes del cierre
4. **Experiencia sector público** — N° contratos + certificados (Anexo B tabla 4)
5. Completar datos reales A.1 + firmas A.1/A.2/C

## Supuestos

- Pricing estrategia híbrida: hitos techo + soporte −4,7% — ver `anexo-d-economico.md`
- Fechas cierre: confirmar en portal post Ord. 146
