#!/usr/bin/env python3
"""Genera plan de proyecto Excel (WBS + Gantt) para armada-2026."""

from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "entregables" / "excel" / "plan-proyecto-armada-2026.xlsx"

# Fecha inicio editable — alinear a contrato adjudicado
PROJECT_START = datetime(2026, 10, 1)

HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
PHASE_FILLS = {
    "Análisis": PatternFill("solid", fgColor="D9E2F3"),
    "Diseño": PatternFill("solid", fgColor="E2EFDA"),
    "Desarrollo": PatternFill("solid", fgColor="FFF2CC"),
    "Despliegue": PatternFill("solid", fgColor="FCE4D6"),
    "Soporte": PatternFill("solid", fgColor="EDEDED"),
}
GANTT_FILL = PatternFill("solid", fgColor="4472C4")
THIN = Side(style="thin", color="AAAAAA")


def end_date(start: datetime, days: int) -> datetime:
    return start + timedelta(days=days - 1)


def build_tasks(start: datetime) -> list[dict]:
    """Tareas principales encadenadas (días corridos)."""
    defs = [
        ("Análisis", "POC integraciones P1–P5 (Secc. 3.12)", 60, "Hito 1", "Pruebas SIAN, BE, ODR, contabilidad"),
        ("Análisis", "Levantamiento + documento integración", 15, "Hito 1", "Talleres sistemas legados"),
        ("Diseño", "Arquitectura detallada + mockups + modelo BD", 30, "Hito 1", "Entrega doc diseño"),
        ("Desarrollo", "Core emisión OO.II.", 90, "Hito 2", "M01–M06"),
        ("Desarrollo", "Integraciones + cobranza + recaudación", 60, "Hito 3", "M07–M14, Hub"),
        ("Despliegue", "Piloto capitanías", 45, "Hito 3–4", "UAT piloto"),
        ("Despliegue", "Marcha blanca (mín. 30 días corridos)", 30, "QA por módulo", "Anexo B G06"),
        ("Despliegue", "Rollout nacional", 60, "Hito 5", "60 oficinas"),
        ("Soporte", "Operación + 850 HH evolutivas", 1460, "Cuadro 2 Anexo D", "48 meses post producción"),
    ]
    tasks: list[dict] = []
    cursor = start
    for i, (phase, name, dur, hito, notes) in enumerate(defs, 1):
        t_start = cursor
        t_end = end_date(t_start, dur)
        tasks.append(
            {
                "id": i,
                "wbs": f"{i}",
                "phase": phase,
                "name": name,
                "duration": dur,
                "start": t_start,
                "end": t_end,
                "hito": hito,
                "notes": notes,
                "predecessor": i - 1 if i > 1 else "",
            }
        )
        cursor = t_end + timedelta(days=1)
    return tasks


POC_ROWS = [
    ("D1", "1–3", "Descubrimiento", "Talleres por sistema; matriz interfaces", "Doc interfaces aprobado"),
    ("P1", "4–5", "Planillas + maestros", "Planilla practicaje → OO.II. multimoneda", "PDF FONLIT/terceros"),
    ("P2", "6–7", "SIAN o INTERMAR", "POST creación OO.II. en QA", "OO.II. impaga + correlativo"),
    ("P3", "8–9", "Contabilidad", "Emisión + pago → adaptador contable", "Asiento OK"),
    ("P4", "10", "Banco Estado", "TXT + Caja Vecina sandbox", "Estado pagada"),
    ("P5", "11", "ODR", "Carrito OO.II. vencida + mora checkout", "Comprobante con mora"),
    ("Cierre", "12", "Cierre POC", "Informe riesgos + acta", "Acta DIRECTEMAR"),
]

HITOS_ANEXO_D = [
    ("1", "Documentación levantamiento y diseño", "15%", "Hito 1"),
    ("2", "Emisión + gestión docs + administración", "40%", "Hito 2"),
    ("3", "Pago terceros + cobranza + reportes", "30%", "Hito 3"),
    ("4", "Gestión tarifas", "10%", "Hito 4"),
    ("5", "Recepción final + capacitación", "5%", "Hito 5"),
]


def style_header_row(ws, row: int, cols: int) -> None:
    for c in range(1, cols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def sheet_instrucciones(wb: Workbook) -> None:
    ws = wb.active
    ws.title = "Instrucciones"
    ws["A1"] = "Plan de proyecto — armada-2026 (3134-72-LR26)"
    ws["A1"].font = Font(bold=True, size=14)
    lines = [
        "",
        "Uso (similar a MS Project simplificado):",
        "1. Hoja 'Cronograma': edita fecha inicio celda C2 si cambia contrato.",
        "2. Recalcula Fin = Inicio + Duración - 1 (días corridos).",
        "3. Hoja 'Gantt': barras azules = meses con actividad activa.",
        "4. Hoja 'POC': detalle semanas Hito 1 (Secc. 3.12 propuesta).",
        "5. Hoja 'Hitos Anexo D': referencia pagos desarrollo.",
        "",
        "Fuente: licitaciones/armada-2026/entregables/propuesta-tecnica.md Secc. 10 y Secc. 3.12",
        "Regenerar: python3 licitaciones/armada-2026/scripts/export-plan-excel.py",
        "",
        "MODO LOCAL — no enviar a Mercado Público sin autorización.",
    ]
    for i, text in enumerate(lines, 2):
        ws[f"A{i}"] = text
    ws.column_dimensions["A"].width = 90


def sheet_cronograma(wb: Workbook, tasks: list[dict], start: datetime) -> None:
    ws = wb.create_sheet("Cronograma")
    ws["A1"] = "Fecha inicio proyecto (editar):"
    ws["B1"] = start.strftime("%Y-%m-%d")
    ws["B1"].number_format = "YYYY-MM-DD"
    ws["B1"].font = Font(bold=True, color="C00000")

    headers = [
        "ID",
        "WBS",
        "Fase",
        "Actividad",
        "Predecesora",
        "Duración (días)",
        "Inicio",
        "Fin",
        "Hito Anexo D",
        "Notas",
    ]
    for col, h in enumerate(headers, 1):
        ws.cell(row=3, column=col, value=h)
    style_header_row(ws, 3, len(headers))

    for ri, t in enumerate(tasks, 4):
        ws.cell(row=ri, column=1, value=t["id"])
        ws.cell(row=ri, column=2, value=t["wbs"])
        ws.cell(row=ri, column=3, value=t["phase"])
        ws.cell(row=ri, column=4, value=t["name"])
        ws.cell(row=ri, column=5, value=t["predecessor"])
        ws.cell(row=ri, column=6, value=t["duration"])
        ws.cell(row=ri, column=7, value=t["start"])
        ws.cell(row=ri, column=8, value=t["end"])
        ws.cell(row=ri, column=9, value=t["hito"])
        ws.cell(row=ri, column=10, value=t["notes"])
        for c in (7, 8):
            ws.cell(row=ri, column=c).number_format = "DD/MM/YYYY"
        fill = PHASE_FILLS.get(t["phase"])
        if fill:
            for c in range(1, len(headers) + 1):
                ws.cell(row=ri, column=c).fill = fill

    widths = [5, 6, 12, 42, 12, 14, 12, 12, 16, 36]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A4"


def month_range(start: datetime, end: datetime) -> list[tuple[int, int]]:
    """Lista (año, mes) desde start hasta end."""
    months = []
    y, m = start.year, start.month
    while (y, m) <= (end.year, end.month):
        months.append((y, m))
        m += 1
        if m > 12:
            m = 1
            y += 1
    return months


def overlaps_month(task_start: datetime, task_end: datetime, year: int, month: int) -> bool:
    ms = datetime(year, month, 1)
    if month == 12:
        me = datetime(year, 12, 31)
    else:
        me = datetime(year, month + 1, 1) - timedelta(days=1)
    return task_start <= me and task_end >= ms


def sheet_gantt(wb: Workbook, tasks: list[dict]) -> None:
    ws = wb.create_sheet("Gantt")
    dev_end = tasks[-2]["end"]  # hasta rollout (sin barra soporte 4 años)
    months = month_range(tasks[0]["start"], dev_end)

    ws.cell(row=1, column=1, value="Actividad")
    ws.cell(row=1, column=2, value="Inicio")
    ws.cell(row=1, column=3, value="Fin")
    for i, (y, m) in enumerate(months, 4):
        ws.cell(row=1, column=i, value=f"{m:02d}/{y}")
    style_header_row(ws, 1, 3 + len(months))

    for ri, t in enumerate(tasks[:8], 2):  # sin fila soporte en gantt visual
        ws.cell(row=ri, column=1, value=t["name"])
        ws.cell(row=ri, column=2, value=t["start"])
        ws.cell(row=ri, column=3, value=t["end"])
        ws.cell(row=ri, column=2).number_format = "DD/MM/YY"
        ws.cell(row=ri, column=3).number_format = "DD/MM/YY"
        for ci, (y, m) in enumerate(months, 4):
            cell = ws.cell(row=ri, column=ci)
            if overlaps_month(t["start"], t["end"], y, m):
                cell.fill = GANTT_FILL
        fill = PHASE_FILLS.get(t["phase"])
        if fill:
            ws.cell(row=ri, column=1).fill = fill

    ws.cell(row=10, column=1, value="Soporte 48 meses (ver Cronograma fila 9)")
    ws.cell(row=10, column=2, value=tasks[8]["start"])
    ws.cell(row=10, column=3, value=tasks[8]["end"])
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 11
    ws.column_dimensions["C"].width = 11
    for i in range(4, 4 + len(months)):
        ws.column_dimensions[get_column_letter(i)].width = 7
    ws.freeze_panes = "D2"


def sheet_poc(wb: Workbook) -> None:
    ws = wb.create_sheet("POC Integraciones")
    headers = ["Fase", "Semanas", "Nombre", "Actividad", "Criterio éxito"]
    for col, h in enumerate(headers, 1):
        ws.cell(row=1, column=col, value=h)
    style_header_row(ws, 1, len(headers))
    for ri, row in enumerate(POC_ROWS, 2):
        for ci, val in enumerate(row, 1):
            ws.cell(row=ri, column=ci, value=val)
    widths = [8, 10, 18, 48, 36]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w


def sheet_hitos(wb: Workbook) -> None:
    ws = wb.create_sheet("Hitos Anexo D")
    headers = ["Ítem", "Entregable", "% desarrollo", "Vinculo cronograma"]
    for col, h in enumerate(headers, 1):
        ws.cell(row=1, column=col, value=h)
    style_header_row(ws, 1, len(headers))
    for ri, row in enumerate(HITOS_ANEXO_D, 2):
        for ci, val in enumerate(row, 1):
            ws.cell(row=ri, column=ci, value=val)
    ws.column_dimensions["A"].width = 6
    ws.column_dimensions["B"].width = 45
    ws.column_dimensions["C"].width = 14
    ws.column_dimensions["D"].width = 18


def main() -> None:
    tasks = build_tasks(PROJECT_START)
    wb = Workbook()
    sheet_instrucciones(wb)
    sheet_cronograma(wb, tasks, PROJECT_START)
    sheet_gantt(wb, tasks)
    sheet_poc(wb)
    sheet_hitos(wb)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(f"✓ Excel: {OUT}")
    print(f"  Desarrollo hasta: {tasks[7]['end'].strftime('%d-%m-%Y')}")
    print(f"  Soporte hasta: {tasks[8]['end'].strftime('%d-%m-%Y')}")


if __name__ == "__main__":
    main()
