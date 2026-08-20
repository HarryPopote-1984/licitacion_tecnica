# Guía traspaso entregables → Word / PDF oficial

> Pasos para llevar borradores Snoop al formato exigido por DIRECTEMAR (Anexos A.1–D).

## Archivos fuente

| Anexo MP | Borrador Snoop | Plantilla Word |
|----------|----------------|----------------|
| A.1 | `anexo-a1-identificacion.md` | `raw/adjuntos/ANEXOS_DE_BASES.docx` |
| A.2 | `anexo-a2-integridad.md` | idem |
| B | `anexo-b-referencias.md` | idem (tablas 1–4) |
| C | `anexo-c-normativa-garantia.md` | idem (Parte 1 literal) |
| D | `anexo-d-economico.md` | idem (cuadros 1–3 + validez) |
| Cuerpo técnico | `propuesta-tecnica.md` | Documento Word/PDF numerado |

## Orden recomendado

1. **Propuesta técnica** → Word con numeración de páginas (pie o encabezado)
2. **Anexo B** → copiar tablas; rellenar columna **Página** cruzando con PDF propuesta
3. **Anexos A.1, A.2, C, D** → pegar datos en plantilla DOCX oficial
4. Revisión cruzada: mismos RUT, razón social y representante en todos los anexos
5. Exportar PDF firmables donde aplique

## Anexo B — mapeo sección → página

Tras generar PDF de `propuesta-tecnica.md`, buscar encabezados y completar `anexo-b-referencias.md`:

| Sección propuesta | Contenido Anexo B |
|-------------------|-------------------|
| Secc. 3.2 G01 | ADMINISTRACIÓN |
| Secc. 3 stack + Secc. 6 | INFRAESTRUCTURA |
| Secc. 5 G03–G04 | SEGURIDAD (×2 filas) |
| Secc. 10 | PLANIFICACIÓN Gantt + marcha blanca |
| Secc. 3.2 G07 | Dólar BC/CMF |
| Secc. 8 | DOCUMENTACIÓN + PI |
| Secc. 3.3–3.11 | REQUERIMIENTO SISTEMA + legados + mesa ayuda |
| Secc. 3.3 | M01–M06 |
| Secc. 3.4 | M07–M09 |
| Secc. 3.5 | M10–M14 |
| Secc. 3.6 | M15–M17 |
| Secc. 3.7 | M18 |
| Secc. 3.8 | M19–M22 |
| Secc. 4 + Secc. 4.1 | Tabla 3 SLA + HH evolutivas |
| Tabla 4 | N° contratos sector público |

## Anexo D — campos portal

| Campo Word | Valor borrador (estrategia recomendada) |
|------------|----------------------------------------|
| Cuadro 1 total neto | $ 263.901.345 (techo hitos) |
| Cuadro 2 mensual neto | $ 2.002.598 |
| Cuadro 2 total 48m neto | $ 96.124.704 |
| Cuadro 3 hora evolutiva | $ 48.000 neto/hora |
| Validez días | **120** (mínimo bases) |
| **Portal MP (C1+C2 neto)** | **$ 360.026.049** |

## Conversión Markdown → Word

**Automático (recomendado):**

```bash
python3 licitaciones/armada-2026/scripts/export-anexos-word.py
python3 licitaciones/armada-2026/scripts/export-plan-excel.py
```

| Salida | Archivo |
|--------|---------|
| Word propuesta + anexos | `entregables/word/` |
| **Plan Project-like** | `entregables/excel/plan-proyecto-armada-2026.xlsx` |

| Archivo | Contenido |
|---------|-----------|
| `propuesta-tecnica.docx` | Propuesta técnica |
| `anexos-oferta.docx` | Anexos A.1–D rellenados |
| `mapa-paginas.txt` | Sección → página estimada |

Completar antes datos en `licitaciones/armada-2026/oferente.yaml`.

**Manual:** pegar secciones en plantilla `raw/adjuntos/ANEXOS_DE_BASES.docx`.

Para diagramas Mermaid: exportar imagen desde editor o reemplazar por captura del Gantt en Word.

## Checklist final traspaso

- [ ] PDF propuesta numerado generado
- [ ] Anexo B: 32 filas **Cumple = Sí** + páginas reales
- [ ] Anexo B tabla 3: SLA + **850 HH** evolutivas
- [ ] Anexo B tabla 4: N° contratos + certificados adjuntos
- [ ] Anexos A.1, A.2, C firmados
- [ ] Anexo D cuadros 1–3 + validez 120 días
- [ ] Garantía seriedad $2M (Cláusula 8.f — **no** es anexo C)
