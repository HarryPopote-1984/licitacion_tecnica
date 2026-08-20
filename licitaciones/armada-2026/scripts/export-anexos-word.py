#!/usr/bin/env python3
"""Exporta propuesta y anexos Armada 2026 a Word desde plantilla oficial."""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None  # type: ignore

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_LINE_SPACING

BASE = Path(__file__).resolve().parent.parent
RAW_TEMPLATE = BASE / "raw" / "adjuntos" / "ANEXOS_DE_BASES.docx"
PROPUESTA_MD = BASE / "entregables" / "propuesta-tecnica.md"
OUT_DIR = BASE / "entregables" / "word"
OFERENTE_YAML = BASE / "oferente.yaml"

LINES_PER_PAGE = 42

ECON = {
    "hitos_total": "263.901.345",
    "soporte_mensual": "2.002.598",
    "soporte_total_48m": "96.124.704",
    "hora_evolutiva": "48.000",
    "hh_incluidas": "850",
    "validez_dias": "120",
}

# Mapeo fila tabla Anexo B general → clave sección propuesta
ANEXO_B_GENERAL = [
    ("ADMINISTRACIÓN", "3.2"),
    ("INFRAESTRUCTURA TECNOLÓGICA", "3"),
    ("SEGURIDAD", "5"),  # primera fila seguridad
    ("SEGURIDAD", "5"),  # segunda fila — misma sección
    ("PLANIFICACIÓN", "10"),  # Gantt
    ("PLANIFICACIÓN", "10"),  # marcha blanca
    ("FUNCIONALIDADES", "3.2"),
    ("DOCUMENTACIÓN TÉCNICA", "8"),
    ("DOCUMENTACIÓN TÉCNICA", "8"),
    ("REQUERIMIENTO DEL SISTEMA", "3.3"),
]

ANEXO_B_MODULOS = ["3.3"] * 6 + ["3.4"] * 3 + ["3.5"] * 5 + ["3.6"] * 3 + ["3.7"] + ["3.8"] * 4

SLA_ROWS = [
    "≤ 4 horas",
    "< 1 día hábil",
    "< 8 horas",
    "≤ 48 horas",
    "850 HH incluidas (mín. 400) — Secc. 4.1",
    "Teléfono + email + portal; 8:00–17:00 hábil — Secc. 3.10",
]


def load_oferente() -> dict:
    if not OFERENTE_YAML.exists():
        raise FileNotFoundError(f"Falta {OFERENTE_YAML} — copiar desde oferente.example.yaml")
    text = OFERENTE_YAML.read_text(encoding="utf-8")
    if yaml:
        return yaml.safe_load(text) or {}
    # fallback mínimo sin PyYAML
    data: dict = {"empresa": {}, "representante": {}, "banco": {}, "experiencia": {}}
    section = None
    for line in text.splitlines():
        if line.strip().endswith(":") and not line.startswith(" "):
            section = line.strip()[:-1]
            if section in ("empresa", "representante", "banco", "experiencia"):
                data[section] = data.get(section) or {}
            continue
        m = re.match(r"\s+(\w+):\s+(.+)", line)
        if m and section in data:
            val = m.group(2).strip().strip('"')
            if val.isdigit():
                data[section][m.group(1)] = int(val)
            else:
                data[section][m.group(1)] = val
    return data


def strip_md(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", text)
    return text.strip()


def section_key(heading: str) -> str:
    m = re.match(r"^(\d+(?:\.\d+)?)", heading)
    return m.group(1) if m else heading[:20]


def build_propuesta_docx(md_path: Path, out_path: Path) -> dict[str, int]:
    """Genera propuesta Word y retorna mapa sección → página estimada."""
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Arial"
    style.font.size = Pt(11)
    style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    page_map: dict[str, int] = {}
    line_count = 0
    current_page = 1
    in_code = False

    def tick(lines: int = 1, key: str | None = None) -> None:
        nonlocal line_count, current_page
        line_count += lines
        new_page = (line_count // LINES_PER_PAGE) + 1
        if key:
            page_map[key] = current_page
        current_page = new_page

    tick(3, "0")
    doc.add_heading("Propuesta técnica — DIRECTEMAR Sistema Recaudaciones", level=0)
    tick(2)

    lines_iter = md_path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines_iter):
        raw = lines_iter[i]
        line = raw.rstrip()
        if line.startswith("```"):
            in_code = not in_code
            if in_code:
                doc.add_paragraph("[Diagrama — ver versión fuente markdown]")
                tick(3)
            i += 1
            continue
        if in_code:
            i += 1
            continue
        if not line.strip():
            tick(1)
            i += 1
            continue
        if line.startswith("# "):
            i += 1
            continue
        if line.startswith("## "):
            title = strip_md(line[3:])
            doc.add_heading(title, level=1)
            tick(2, section_key(title))
            i += 1
            continue
        if line.startswith("### "):
            title = strip_md(line[4:])
            doc.add_heading(title, level=2)
            tick(2, section_key(title))
            i += 1
            continue
        if line.startswith("|"):
            table_rows: list[list[str]] = []
            while i < len(lines_iter) and lines_iter[i].strip().startswith("|"):
                row_line = lines_iter[i].strip()
                if re.match(r"^\|[\s\-:|]+\|$", row_line):
                    i += 1
                    continue
                cells = [strip_md(c.strip()) for c in row_line.strip("|").split("|")]
                table_rows.append(cells)
                i += 1
            if table_rows:
                cols = max(len(r) for r in table_rows)
                tbl = doc.add_table(rows=len(table_rows), cols=cols)
                tbl.style = "Table Grid"
                for ri, row in enumerate(table_rows):
                    for ci, cell in enumerate(row):
                        if ci < cols:
                            tbl.rows[ri].cells[ci].text = cell
                tick(len(table_rows) + 1)
            continue
        if line.startswith(">"):
            i += 1
            continue
        if line.startswith("- "):
            doc.add_paragraph(strip_md(line[2:]), style="List Bullet")
            tick(1)
            i += 1
            continue
        doc.add_paragraph(strip_md(line))
        tick(1)
        i += 1

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    return page_map


def page_ref(page_map: dict[str, int], key: str) -> str:
    p = page_map.get(key)
    return f"p. {p}" if p else "p. —"


def fill_label_paragraphs(doc: Document, mapping: dict[str, str]) -> None:
    for para in doc.paragraphs:
        text = para.text.strip()
        for label, value in mapping.items():
            if text == label or text.startswith(label):
                para.text = f"{label} {value}" if value else label
                break


def fill_anexo_b_tables(doc: Document, page_map: dict[str, int], contratos: int) -> None:
    t0 = doc.tables[0]
    for i, (_, section) in enumerate(ANEXO_B_GENERAL):
        row = i + 2
        if row < len(t0.rows):
            t0.rows[row].cells[2].text = page_ref(page_map, section)

    t1 = doc.tables[1]
    for i, key in enumerate(ANEXO_B_MODULOS):
        row = i + 2
        if row < len(t1.rows):
            t1.rows[row].cells[2].text = page_ref(page_map, key)

    t2 = doc.tables[2]
    for i, val in enumerate(SLA_ROWS):
        row = i + 1
        if row < len(t2.rows):
            t2.rows[row].cells[1].text = val

    t3 = doc.tables[3]
    t3.rows[1].cells[1].text = str(contratos) if contratos else ""


def fill_anexo_d_tables(doc: Document) -> None:
    t4 = doc.tables[4]
    t4.rows[10].cells[1].text = ECON["hitos_total"]

    t5 = doc.tables[5]
    t5.rows[1].cells[2].text = ECON["soporte_mensual"]
    t5.rows[1].cells[3].text = ECON["soporte_total_48m"]

    t6 = doc.tables[6]
    t6.rows[1].cells[2].text = ECON["hora_evolutiva"]

    t7 = doc.tables[7]
    t7.rows[0].cells[1].text = ECON["validez_dias"]


def fill_oferente_fields(doc: Document, o: dict) -> None:
    emp = o.get("empresa", {})
    rep = o.get("representante", {})
    banco = o.get("banco", {})

    fill_label_paragraphs(
        doc,
        {
            "NOMBRE:": emp.get("nombre", ""),
            "RAZÓN SOCIAL:": emp.get("razon_social", ""),
            "RUT N°:": emp.get("rut", ""),
            "DOMICILIO:": emp.get("domicilio", ""),
            "CORREO ELECTRÓNICO:": emp.get("email", ""),
            "NÚMERO DE TELÉFONO:": emp.get("telefono", ""),
            "REPRESENTANTE LEGAL:": rep.get("nombre", ""),
            "RUN DEL REPRESENTANTE LEGAL:": rep.get("run", ""),
            "NÚMERO DE CUENTA BANCARIA:": banco.get("cuenta", ""),
            "TIPO DE CUENTA BANCARIA:": banco.get("tipo", ""),
            "BANCO EN EL QUE OPERA:": banco.get("banco", ""),
        },
    )

    rs = emp.get("razon_social", "")
    rn = rep.get("nombre", "")
    run = rep.get("run", "")

    if not (rn and rs and emp.get("rut")):
        return  # DJ A.2/C: dejar plantilla oficial sin rellenar

    for para in doc.paragraphs:
        t = para.text
        if "Yo…………" in t and "Representante Legal" in t:
            para.text = (
                f"Yo {rn}, R.U.N. {run}, en mi calidad de Representante Legal de la Empresa "
                f"{rs}, R.U.T {emp.get('rut', '')}, en relación a la Propuesta Pública para la "
                "provisión de un sistema informático de emisión de documentos de cobro y gestión "
                "de cobranza, y soporte por un periodo de 48 meses, declaro que mi representado:"
            )
        if "Yo ……………" in t and "normativa legal vigente" in t:
            para.text = (
                f"Yo {rn}, RUN N° {run}, en mi calidad de representante legal de la empresa "
                f"{rs}, RUT Nº {emp.get('rut', '')}, declaro bajo juramento que mi representada "
                "cumple con la normativa legal vigente y normas que sancionan la divulgación, "
                "entrega o el uso indebido de información clasificada, como también del que por "
                "negligencia o inobservancia de las leyes o reglamentos diere lugar a la sustracción, "
                "divulgación o destrucción de dichos documentos, especialmente en contratos que "
                "comprometen la defensa nacional o la seguridad de la República, establecidas en "
                "los puntos 3.- y 4.- de las bases técnicas."
            )
            # siguiente párrafo es garantía — buscar en siguientes
        if "Además, me comprometo" in t or "Además,  me  comprometo" in t:
            para.text = (
                "Además, me comprometo a otorgar una garantía técnica que asegure de manera "
                "irrestricta la calidad del software, la estabilidad de la plataforma y el "
                "correcto funcionamiento de la totalidad del SISTEMA, establecidas en el punto "
                "5.-, letra m) de las bases técnicas."
            )


def update_anexo_b_markdown(page_map: dict[str, int], out_md: Path) -> None:
    """Actualiza anexo-b-referencias.md con páginas estimadas."""
    src = BASE / "entregables" / "anexo-b-referencias.md"
    content = src.read_text(encoding="utf-8")
    replacements = {
        "Secc. 3.2 G01": page_ref(page_map, "3.2"),
        "Secc. 3 stack + Secc. 6": f"{page_ref(page_map, '3')}, {page_ref(page_map, '6')}",
        "Secc. 5 G03": page_ref(page_map, "5"),
        "Secc. 5 G04": page_ref(page_map, "5"),
        "Secc. 10 G05": page_ref(page_map, "10"),
        "Secc. 10 G06": page_ref(page_map, "10"),
        "Secc. 3.3.1 G07": page_ref(page_map, "3.2"),
        "Secc. 8 G08": page_ref(page_map, "8"),
        "Secc. 8 G09": page_ref(page_map, "8"),
        "Secc. 3.3–3.11 G10": f"{page_ref(page_map, '3.3')}–{page_ref(page_map, '3.11')}",
        "Secc. 3.9": page_ref(page_map, "3.9"),
        "Secc. 3.10": page_ref(page_map, "3.10"),
        "Secc. 3.3": page_ref(page_map, "3.3"),
        "Secc. 3.4": page_ref(page_map, "3.4"),
        "Secc. 3.5": page_ref(page_map, "3.5"),
        "Secc. 3.6": page_ref(page_map, "3.6"),
        "Secc. 3.7": page_ref(page_map, "3.7"),
        "Secc. 3.8": page_ref(page_map, "3.8"),
        "Secc. 4": page_ref(page_map, "4"),
        "Secc. 4.1": page_ref(page_map, "4.1"),
    }
    for section, page in replacements.items():
        content = content.replace(f"| {section} | [al exportar] |", f"| {section} | {page} |")
        content = content.replace(f"| Sí | {section} | [al exportar] |", f"| Sí | {section} | {page} |")
    content = re.sub(r"\| p\. — \|", "| [verificar en Word] |", content)
    out_md.write_text(content, encoding="utf-8")


def main() -> int:
    o = load_oferente()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    propuesta_out = OUT_DIR / "propuesta-tecnica.docx"
    page_map = build_propuesta_docx(PROPUESTA_MD, propuesta_out)
    print(f"✓ Propuesta: {propuesta_out} ({len(page_map)} secciones mapeadas)")

    anexos_out = OUT_DIR / "anexos-oferta.docx"
    shutil.copy2(RAW_TEMPLATE, anexos_out)
    doc = Document(str(anexos_out))
    fill_oferente_fields(doc, o)
    fill_anexo_b_tables(doc, page_map, o.get("experiencia", {}).get("contratos_sector_publico", 0))
    fill_anexo_d_tables(doc)
    doc.save(str(anexos_out))
    print(f"✓ Anexos A.1–D: {anexos_out}")

    update_anexo_b_markdown(page_map, BASE / "entregables" / "anexo-b-referencias.md")
    print("✓ anexo-b-referencias.md actualizado con páginas estimadas")

    pages_log = OUT_DIR / "mapa-paginas.txt"
    pages_log.write_text(
        "\n".join(f"{k}\t→ p. {v}" for k, v in sorted(page_map.items(), key=lambda x: x[1])),
        encoding="utf-8",
    )
    print(f"✓ Mapa páginas: {pages_log}")
    print("\nRevisar numeración real en Word (Archivo → Imprimir) y ajustar si difiere.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
