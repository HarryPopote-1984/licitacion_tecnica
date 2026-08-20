# Plan de proyecto Excel — armada-2026

Archivo: **`plan-proyecto-armada-2026.xlsx`**

## Hojas

| Hoja | Contenido |
|------|-----------|
| **Instrucciones** | Cómo usar y regenerar |
| **Cronograma** | WBS tipo Project: ID, fase, actividad, duración, inicio, fin, hito |
| **Gantt** | Barras azules por **mes** (desarrollo + despliegue) |
| **POC Integraciones** | 12 semanas Hito 1 (Secc. 3.12) |
| **Hitos Anexo D** | % pagos desarrollo |

## Editar fechas

1. Abre **Cronograma** → celda **B1** (fecha inicio; hoy: `2026-10-01`)
2. Ajusta **Inicio/Fin** por fila si cambia el plan
3. Regenerar desde cero:

```bash
python3 licitaciones/armada-2026/scripts/export-plan-excel.py
```

## Notas

- Duraciones en **días corridos** (marcha blanca 30d según bases).
- Gantt mensual no muestra barra detallada de soporte 48m — ver fila 9 Cronograma.
- Modo local — no envío MP.
