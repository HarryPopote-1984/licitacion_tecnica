# Checklist pre-envío — armada-2026

> **MODO LOCAL** — no subir a Mercado Público hasta autorización explícita del usuario. Ver `.cursor/rules/propuesta-licitacion.mdc`.

## Portal Mercado Público

- [ ] ID **3134-72-LR26**
- [ ] Fecha/hora cierre confirmada en portal
- [ ] Oferta irrevocable ≥ **120 días**
- [ ] Valor portal = Cuadro 1 + Cuadro 2 **sin IVA** ≤ $364.741.681 neto (recomendado: **$360.026.049**)

## Anexos obligatorios

- [ ] **A.1** identificación — borrador en `anexo-a1-identificacion.md`
- [ ] **A.2** DJ integridad — borrador en `anexo-a2-integridad.md`
- [ ] **B** todas las filas con **ubicación página** — cero "no cumple"
- [ ] **C** DJ normativa + garantía técnica — borrador en `anexo-c-normativa-garantia.md`
- [ ] **D** cuadros 1, 2, 3 + validez días
- [ ] **E** — solo adjudicatario (post-adjudicación)

## Garantía seriedad

- [ ] Monto **$ 2.000.000** CLP (o equivalente UF/USD)
- [ ] Beneficiario DIRECTEMAR RUT 61.102.014-7
- [ ] Vigencia ≥ 120 días; pagadera a la vista
- [ ] Entrega Partes Valparaíso o licitaciones@directemar.cl

## Técnico — eliminatorios

- [ ] 10 criterios generales Anexo B = cumple
- [ ] 22 criterios módulos Anexo B = cumple
- [ ] Propiedad intelectual **DIRECTEMAR** declarada
- [ ] Marcha blanca **30 días** en cronograma
- [ ] SLA: diagnóstico ≤4h, falla menor <1d, **falla mayor <8h**, informe ≤48h
- [ ] **850 HH** evolutivas declaradas (100 pts evaluación >800 HH)

## Económico

- [ ] Total IVA incl. ≤ **$434.042.600** (recomendado: **$428.430.998**)
- [ ] Hora evolutiva cuadro 3: **$48.000** neto + **850 HH** declaradas

## Red team

- [ ] Matriz sin gaps **alta** abiertos
- [ ] anexo-b-referencias.md traspasado a Word
- [ ] anexo-d-economico.md traspasado a Word
- [ ] Export Word ejecutado — `python3 licitaciones/armada-2026/scripts/export-anexos-word.py`
- [ ] Páginas Anexo B validadas en vista impresión Word

## Interno

- [ ] Revisión propuesta — [`revision-hector.md`](revision-hector.md)
- [ ] Poder representante si aplica
- [ ] Revisión legal/comercial
