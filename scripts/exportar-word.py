import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

FENCE = chr(96) * 3

ENTREGABLES = {
    "acta-levantamiento": {
        "titulo": "Acta de Levantamiento de Información y Alcance del Proyecto",
        "archivos": ["00-cuestionario-cliente.md", "01-brief-y-alcance.md"],
    },
    "ers-srs": {
        "titulo": "Especificación de Requisitos de Software (ERS / SRS)",
        "archivos": ["01-brief-y-alcance.md", "02-requisitos-srs.md"],
    },
    "arquitectura-ux": {
        "titulo": "Documento de Arquitectura Técnica, Datos, Seguridad y UX/UI",
        "archivos": ["03-arquitectura-y-datos.md", "04-flujos-ux-ui.md"],
    },
    "informe-integral": {
        "titulo": "Informe Técnico Integral de Ingeniería Pre-Desarrollo",
        "archivos": [
            "01-brief-y-alcance.md",
            "02-requisitos-srs.md",
            "03-arquitectura-y-datos.md",
            "04-flujos-ux-ui.md",
            "05-plan-riesgos-y-pruebas.md",
        ],
    },
    "blueprint-tecnico": {
        "titulo": "Blueprint Técnico de Producto y Desarrollo",
        "archivos": [
            "01-brief-y-alcance.md",
            "02-requisitos-srs.md",
            "03-arquitectura-y-datos.md",
            "04-flujos-ux-ui.md",
            "05-plan-riesgos-y-pruebas.md",
        ],
    },
    "propuesta": {
        "titulo": "Propuesta de Alcance, Entregables y Control de Cambios",
        "archivos": ["propuesta-cliente.md"],
    },
}


def hex_to_rgb(hex_color: str) -> RGBColor:
    clean = hex_color.lstrip("#")
    if len(clean) != 6:
        clean = "1B365D"
    return RGBColor(int(clean[0:2], 16), int(clean[2:4], 16), int(clean[4:6], 16))


def find_style(doc, candidates):
    wanted = {c.lower() for c in candidates}
    for s in doc.styles:
        if (s.name and s.name.lower() in wanted) or (s.style_id and s.style_id.lower() in wanted):
            return s
    return None


def add_safe_heading(doc, text: str, level: int, color_hex: str):
    text = text.replace("`", "")
    lvl = max(1, min(level, 4))
    rgb = hex_to_rgb(color_hex)
    style = find_style(doc, [f"Heading {lvl}", f"Heading{lvl}", f"Título {lvl}", f"Titulo {lvl}", f"Ttulo{lvl}"])
    if style is not None:
        p = doc.add_paragraph(text, style=style)
        for run in p.runs:
            run.font.color.rgb = rgb if lvl <= 2 else RGBColor(30, 41, 59)
        return p

    sizes = {1: 16, 2: 13.5, 3: 11.5, 4: 10.5}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14 if lvl == 1 else 10 if lvl == 2 else 6)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

    p_pr = p._p.get_or_add_pPr()
    outline = OxmlElement("w:outlineLvl")
    outline.set(qn("w:val"), str(lvl - 1))
    p_pr.append(outline)

    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(sizes[lvl])
    r.font.color.rgb = rgb if lvl <= 2 else RGBColor(30, 41, 59)
    return p


def add_safe_bullet(doc, text: str):
    style = find_style(doc, ["List Bullet", "ListBullet", "Lista con viñetas"])
    if style is not None:
        p = doc.add_paragraph(style=style)
        p.paragraph_format.space_after = Pt(2)
        add_inline_formatted(p, text)
        return p

    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.32)
    p.paragraph_format.first_line_indent = Inches(-0.16)
    p.paragraph_format.space_after = Pt(2)
    p.add_run("• ")
    add_inline_formatted(p, text)
    return p


def add_safe_numbered(doc, text: str, number: int):
    style = find_style(doc, ["List Number", "ListNumber", "Lista con números"])
    if style is not None:
        p = doc.add_paragraph(style=style)
        p.paragraph_format.space_after = Pt(2)
        add_inline_formatted(p, text)
        return p

    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.35)
    p.paragraph_format.first_line_indent = Inches(-0.22)
    p.paragraph_format.space_after = Pt(2)
    r_num = p.add_run(f"{number}. ")
    r_num.bold = True
    add_inline_formatted(p, text)
    return p


def set_cell_shading(cell, hex_color: str):
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), hex_color.lstrip("#"))
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table, border_color: str = "CBD5E1"):
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for name in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{name}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), border_color)
        borders.append(el)
    tbl_pr.append(borders)


def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def add_bottom_border(paragraph, color_hex: str = "CBD5E1"):
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color_hex.lstrip("#"))
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_page_number_field(paragraph, field_name: str):
    run = paragraph.add_run()
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor(100, 116, 139)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {field_name} "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_sep)
    run._r.append(fld_end)


def crear_membrete_base(destino: Path, color_hex: str = "1B365D"):
    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11.0)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(0.9)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(30, 41, 59)

    header = section.header
    htbl = header.add_table(rows=1, cols=2, width=Inches(6.5))
    htbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(htbl, "CBD5E1")
    c0, c1 = htbl.rows[0].cells
    c0.width = Inches(4.5)
    c1.width = Inches(2.0)
    set_cell_margins(c0, 60, 60, 100, 100)
    set_cell_margins(c1, 60, 60, 100, 100)
    p0 = c0.paragraphs[0]
    r0 = p0.add_run("[INSERTAR LOGO / NOMBRE DE LA ENTIDAD O MARCA]")
    r0.bold = True
    r0.font.size = Pt(9.5)
    r0.font.color.rgb = hex_to_rgb(color_hex)
    p0b = c0.add_paragraph("Documento Técnico — Evidencia de Ingeniería Pre-Desarrollo")
    p0b.runs[0].font.size = Pt(8.5)
    p0b.runs[0].font.color.rgb = RGBColor(100, 116, 139)

    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r1 = p1.add_run("Código: FT-TI-001\nVersión: 1.0")
    r1.font.size = Pt(8.5)
    r1.font.color.rgb = RGBColor(71, 85, 105)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_left = fp.add_run("[Dirección / Pie institucional editable]   |   Página ")
    r_left.font.size = Pt(8.5)
    r_left.font.color.rgb = RGBColor(100, 116, 139)
    add_page_number_field(fp, "PAGE")
    r_mid = fp.add_run(" de ")
    r_mid.font.size = Pt(8.5)
    r_mid.font.color.rgb = RGBColor(100, 116, 139)
    add_page_number_field(fp, "NUMPAGES")

    destino.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(destino))


def crear_documento_personal(ficha: dict, color_hex: str = "0F172A") -> Document:
    """Documento limpio sin membrete contractual para proyectos personales."""
    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11.0)
    section.top_margin = Inches(0.9)
    section.bottom_margin = Inches(0.85)
    section.left_margin = Inches(0.95)
    section.right_margin = Inches(0.95)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(30, 41, 59)

    nombre = ficha.get("nombre_proyecto", "Proyecto Personal")
    version = ficha.get("version", "1.0")

    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_bottom_border(hp, "E2E8F0")
    rh = hp.add_run(f"{nombre}   •   Blueprint Técnico v{version}")
    rh.font.size = Pt(8.5)
    rh.font.color.rgb = RGBColor(100, 116, 139)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_left = fp.add_run("Documento Técnico de Producto   |   Página ")
    r_left.font.size = Pt(8.5)
    r_left.font.color.rgb = RGBColor(100, 116, 139)
    add_page_number_field(fp, "PAGE")
    r_mid = fp.add_run(" de ")
    r_mid.font.size = Pt(8.5)
    r_mid.font.color.rgb = RGBColor(100, 116, 139)
    add_page_number_field(fp, "NUMPAGES")

    return doc


def add_inline_formatted(paragraph, text: str):
    token_re = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")
    parts = token_re.split(text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = paragraph.add_run(part[2:-2].replace("`", ""))
            r.bold = True
        elif part.startswith("`") and part.endswith("`"):
            r = paragraph.add_run(part[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(15, 23, 42)
        elif part.startswith("*") and part.endswith("*"):
            r = paragraph.add_run(part[1:-1].replace("`", ""))
            r.italic = True
        else:
            paragraph.add_run(part)


def add_styled_table(doc, headers, rows, color_hex: str):
    if not headers:
        return
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, "CBD5E1")

    for j, h in enumerate(headers):
        cell = table.rows[0].cells[j]
        set_cell_shading(cell, color_hex)
        set_cell_margins(cell, 80, 80, 100, 100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h.strip().replace("`", ""))
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    for i, row in enumerate(rows):
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j in range(len(headers)):
            val = (row[j].strip() if j < len(row) else "").replace("[ ] ", "☐ ").replace("[x] ", "☑ ").replace("[X] ", "☑ ")
            cell = table.rows[i + 1].cells[j]
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 70, 70, 100, 100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            add_inline_formatted(p, val)
            for run in p.runs:
                if run.font.size is None:
                    run.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def add_callout_box(doc, title: str, text: str, bg_hex: str = "F1F5F9", accent_hex: str = "1B365D"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.rows[0].cells[0]
    set_cell_shading(cell, bg_hex)
    set_cell_margins(cell, 100, 100, 160, 140)
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "18")
    left.set(qn("w:color"), accent_hex.lstrip("#"))
    borders.append(left)
    tc_pr.append(borders)
    p = cell.paragraphs[0]
    if title:
        rt = p.add_run(title + "\n")
        rt.bold = True
        rt.font.size = Pt(9.5)
        rt.font.color.rgb = hex_to_rgb(accent_hex)
    add_inline_formatted(p, text)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def render_mermaid_to_png(mermaid_code: str, out_png: Path) -> bool:
    npx_bin = shutil.which("npx") or shutil.which("npx.cmd")
    if not npx_bin:
        return False
    with tempfile.NamedTemporaryFile("w", suffix=".mmd", delete=False, encoding="utf-8") as tmp:
        tmp.write(mermaid_code)
        mmd_path = Path(tmp.name)
    try:
        cmd = [
            npx_bin,
            "-y",
            "@mermaid-js/mermaid-cli",
            "-i",
            str(mmd_path),
            "-o",
            str(out_png),
            "-b",
            "white",
            "-s",
            "2",
        ]
        res = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=90,
            shell=(os.name == "nt"),
        )
        return res.returncode == 0 and out_png.exists() and out_png.stat().st_size > 0
    except Exception:
        return False
    finally:
        if mmd_path.exists():
            mmd_path.unlink(missing_ok=True)


def add_portada(doc, ficha: dict, titulo_doc: str, color_hex: str):
    modo = ficha.get("modo", "publico").lower()
    rgb = hex_to_rgb(color_hex)
    fecha_str = ficha.get("fecha") or date.today().isoformat()

    p_kicker = doc.add_paragraph()
    p_kicker.paragraph_format.space_before = Pt(24)
    p_kicker.paragraph_format.space_after = Pt(6)
    if modo == "personal":
        kicker_txt = "BLUEPRINT TÉCNICO DE PRODUCTO — PROYECTO PERSONAL"
    elif modo == "publico":
        kicker_txt = "EVIDENCIA CONTRACTUAL Y TÉCNICA — SECTOR PÚBLICO"
    else:
        kicker_txt = "DOCUMENTO TÉCNICO DE INGENIERÍA PRE-DESARROLLO"
    rk = p_kicker.add_run(kicker_txt)
    rk.bold = True
    rk.font.size = Pt(10)
    rk.font.color.rgb = rgb

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_after = Pt(6)
    rt = p_title.add_run(titulo_doc)
    rt.bold = True
    rt.font.size = Pt(20)
    rt.font.color.rgb = rgb

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(18)
    rs = p_sub.add_run(ficha.get("nombre_proyecto", "[Nombre del Proyecto]"))
    rs.bold = True
    rs.font.size = Pt(13)
    rs.font.color.rgb = RGBColor(51, 65, 85)

    if modo == "personal":
        autor = ficha.get("autor") or ficha.get("contratista_o_responsable") or "[Autor]"
        meta_rows = [
            ["Proyecto", ficha.get("nombre_proyecto", "[Nombre del Proyecto]")],
            ["Autor / Creador", autor],
            ["Tipo de Aplicación", ficha.get("tipo_app", "[Web / PWA / Móvil / API]")],
            ["Stack Objetivo", ficha.get("stack_objetivo", "[Por definir en arquitectura]")],
            ["Repositorio", ficha.get("repositorio", "[Pendiente de creación]")],
            ["Versión / Fecha", f"v{ficha.get('version', '1.0')} — {fecha_str}"],
        ]
        add_styled_table(doc, ["Ficha Técnica", "Detalle"], meta_rows, color_hex)

        estandares = ficha.get("estandares_tecnicos")
        if estandares is None:
            estandares = ficha.get("marco_normativo")
        if estandares:
            add_callout_box(
                doc,
                "Estándares Técnicos de Referencia",
                "\n".join(f"• {item}" for item in estandares),
                "F1F5F9",
                color_hex,
            )
        doc.add_page_break()
        return

    if modo == "publico":
        meta_rows = [
            ["Entidad", ficha.get("entidad_o_cliente", "[Nombre de la Entidad]")],
            ["Dependencia / Secretaría", ficha.get("dependencia", "[Dependencia responsable]")],
            ["Contrato / Proceso N°", ficha.get("numero_contrato", "[Número de contrato]")],
            ["Objeto Contractual", ficha.get("objeto_contrato", "[Objeto contractual]")],
            ["Producto / Obligación", ficha.get("obligacion_asociada", "[Obligación o producto]")],
            ["Contratista / Responsable", ficha.get("contratista_o_responsable", "[Nombre del contratista]")],
            ["Supervisor del Contrato", ficha.get("supervisor", "[Nombre y cargo del supervisor]")],
            ["Versión / Fecha", f"v{ficha.get('version', '1.0')} — {fecha_str}"],
        ]
    else:
        meta_rows = [
            ["Cliente / Empresa", ficha.get("entidad_o_cliente", "[Nombre del Cliente]")],
            ["Proyecto", ficha.get("nombre_proyecto", "[Nombre del Proyecto]")],
            ["Fase / Hito", ficha.get("obligacion_asociada", "Fase de Análisis y Diseño")],
            ["Responsable Técnico", ficha.get("contratista_o_responsable", "[Responsable Técnico]")],
            ["Aprobador Cliente", ficha.get("supervisor", "[Contacto del Cliente]")],
            ["Versión / Fecha", f"v{ficha.get('version', '1.0')} — {fecha_str}"],
        ]

    add_styled_table(doc, ["Campo", "Detalle"], meta_rows, color_hex)

    p_ctrl = doc.add_paragraph()
    p_ctrl.paragraph_format.space_before = Pt(8)
    r_ctrl = p_ctrl.add_run("Control Documental")
    r_ctrl.bold = True
    r_ctrl.font.size = Pt(11.5)
    r_ctrl.font.color.rgb = rgb

    ctrl_rows = [
        [
            f"v{ficha.get('version', '1.0')}",
            fecha_str,
            "Emisión inicial para revisión y aprobación",
            ficha.get("contratista_o_responsable", "[Elaboró]"),
            ficha.get("supervisor", "[Revisó / Aprobó]"),
        ]
    ]
    add_styled_table(doc, ["Versión", "Fecha", "Descripción", "Elaboró", "Revisó / Aprobó"], ctrl_rows, color_hex)

    normas = ficha.get("marco_normativo") or (
        [
            "Política de Gobierno Digital (MinTIC) y Modelo de Seguridad y Privacidad de la Información (MSPI).",
            "Ley 1581 de 2012 — Régimen General de Protección de Datos Personales.",
            "Norma Técnica Colombiana NTC 5854 / WCAG 2.1 Nivel AA (Accesibilidad Web).",
            "Estándares OWASP Top 10 para seguridad de aplicaciones web y APIs.",
        ]
        if modo == "publico"
        else [
            "Estándares OWASP Top 10 de seguridad en aplicaciones web y APIs.",
            "Ley 1581 de 2012 de Protección de Datos Personales (cuando aplique).",
            "Lineamientos WCAG 2.1 Nivel AA de accesibilidad y diseño adaptable.",
        ]
    )
    add_callout_box(doc, "Marco Normativo y Estándares de Calidad Aplicados", "\n".join(f"• {n}" for n in normas), "F1F5F9", color_hex)
    doc.add_page_break()


def parse_markdown_into_doc(doc, md_text: str, color_hex: str, render_mermaid: bool, tmp_dir: Path):
    lines = md_text.splitlines()
    i = 0
    mermaid_idx = 0
    num_counter = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            num_counter = 0
            i += 1
            continue

        if stripped.startswith(FENCE):
            num_counter = 0
            lang = stripped[3:].strip().lower()
            block_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(FENCE):
                block_lines.append(lines[i])
                i += 1
            i += 1
            code_text = "\n".join(block_lines)

            if lang == "mermaid":
                mermaid_idx += 1
                png_path = tmp_dir / f"diagrama_{mermaid_idx}.png"
                if render_mermaid and render_mermaid_to_png(code_text, png_path):
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_img.add_run().add_picture(str(png_path), width=Inches(6.2))
                    p_cap = doc.add_paragraph(f"Figura {mermaid_idx}. Diagrama técnico generado automáticamente.")
                    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_cap.runs[0].italic = True
                    p_cap.runs[0].font.size = Pt(9)
                    p_cap.runs[0].font.color.rgb = RGBColor(100, 116, 139)
                else:
                    add_callout_box(
                        doc,
                        f"[Espacio reservado para Diagrama Mermaid #{mermaid_idx}]",
                        "Ejecuta el exportador con --mermaid para incrustar este diagrama como imagen PNG automáticamente, o pega aquí tu versión editada.\n\n" + code_text,
                        "F8FAFC",
                        color_hex,
                    )
            else:
                add_callout_box(doc, f"Bloque técnico ({lang or 'texto'})", code_text, "F8FAFC", "475569")
            continue

        if stripped in ("---", "***", "___"):
            num_counter = 0
            i += 1
            continue

        m_head = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_head:
            num_counter = 0
            level = len(m_head.group(1))
            text = m_head.group(2).strip()
            add_safe_heading(doc, text, level, color_hex)
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|?$", lines[i + 1].strip()):
            num_counter = 0
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row_cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(row_cells)
                i += 1
            add_styled_table(doc, headers, rows, color_hex)
            continue

        if stripped.startswith(">"):
            num_counter = 0
            q_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            add_callout_box(doc, "Nota", " ".join(q_lines), "F1F5F9", color_hex)
            continue

        m_bullet = re.match(r"^[-*]\s+(.*)$", stripped)
        if m_bullet:
            num_counter = 0
            text = m_bullet.group(1)
            text = text.replace("[ ] ", "☐ ").replace("[x] ", "☑ ").replace("[X] ", "☑ ")
            add_safe_bullet(doc, text)
            i += 1
            continue

        m_num = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m_num:
            num_counter += 1
            add_safe_numbered(doc, m_num.group(1), num_counter)
            i += 1
            continue

        num_counter = 0
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        add_inline_formatted(p, stripped)
        i += 1


def add_bloque_firmas(doc, ficha: dict, color_hex: str):
    modo = ficha.get("modo", "publico").lower()
    doc.add_page_break()
    add_safe_heading(doc, "Constancia de Entrega y Aprobación", 1, color_hex)

    texto_cierre = (
        "Las partes suscriben el presente documento como constancia técnica de levantamiento, revisión y aprobación de los productos aquí contenidos, dentro del marco de ejecución contractual vigente."
        if modo == "publico"
        else "Las partes aprueban el alcance, especificaciones y exclusiones descritas en este documento como línea base para la fase de desarrollo. Cualquier cambio posterior se gestionará mediante control de cambios."
    )
    p = doc.add_paragraph(texto_cierre)
    p.paragraph_format.space_after = Pt(18)

    rol_1 = "CONTRATISTA / EQUIPO TÉCNICO" if modo == "publico" else "RESPONSABLE TÉCNICO"
    rol_2 = "SUPERVISIÓN DEL CONTRATO / ENTIDAD" if modo == "publico" else "APROBACIÓN DEL CLIENTE"

    firmas = [
        [
            f"\n\n____________________________________\n{ficha.get('contratista_o_responsable', '[Nombre completo]')}\n{rol_1}",
            f"\n\n____________________________________\n{ficha.get('supervisor', '[Nombre completo y cargo]')}\n{rol_2}",
        ]
    ]
    add_styled_table(doc, ["Elaboró / Entrega", "Revisó / Recibe a satisfacción"], firmas, color_hex)


def cargar_ficha(caso_dir: Path, repo_root: Path, slug: str, tipo: str, modo_cli: str | None) -> dict:
    ficha_personal_caso = caso_dir / "ficha-personal.json"
    ficha_std_caso = caso_dir / "ficha-entregable.json"

    if modo_cli == "personal" and ficha_personal_caso.exists():
        ficha = json.loads(ficha_personal_caso.read_text(encoding="utf-8"))
    elif ficha_std_caso.exists():
        ficha = json.loads(ficha_std_caso.read_text(encoding="utf-8"))
    elif ficha_personal_caso.exists():
        ficha = json.loads(ficha_personal_caso.read_text(encoding="utf-8"))
    else:
        default_tpl = (
            repo_root / "plantillas" / "ficha-personal.json"
            if (modo_cli == "personal" or tipo == "blueprint-tecnico")
            else repo_root / "plantillas" / "ficha-entregable.json"
        )
        ficha = json.loads(default_tpl.read_text(encoding="utf-8"))
        ficha["nombre_proyecto"] = slug

    if modo_cli:
        ficha["modo"] = modo_cli
    elif tipo == "blueprint-tecnico" and "modo" not in ficha:
        ficha["modo"] = "personal"

    return ficha


def main():
    parser = argparse.ArgumentParser(
        description="Exporta entregables Markdown de software-discovery-kit a Word (.docx) editable (modos publico, privado y personal)."
    )
    parser.add_argument("--crear-membrete", type=str, help="Crea la plantilla membrete-base.docx en la ruta indicada y termina.")
    parser.add_argument("--caso", type=str, help="Nombre de la carpeta dentro de casos/ (ej. mi-app-personal).")
    parser.add_argument("--tipo", type=str, choices=list(ENTREGABLES.keys()), default="informe-integral", help="Tipo de entregable Word a compilar.")
    parser.add_argument("--modo", type=str, choices=["publico", "privado", "personal"], default=None, help="Sobrescribe el modo definido en la ficha JSON (publico, privado o personal).")
    parser.add_argument("--membrete", type=str, help="Ruta a plantilla .docx personalizada con membrete.")
    parser.add_argument("--salida", type=str, help="Ruta de salida personalizada para el .docx.")
    parser.add_argument("--mermaid", action="store_true", help="Renderiza diagramas Mermaid a PNG e incrusta las imágenes en el Word.")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent

    if args.crear_membrete:
        dest = Path(args.crear_membrete)
        crear_membrete_base(dest)
        print(f"OK: Membrete base creado en {dest}")
        return

    if not args.caso:
        parser.error("Debes especificar --caso <slug> o --crear-membrete <ruta>.")

    caso_dir = repo_root / "casos" / args.caso
    if not caso_dir.exists():
        sys.exit(f"ERROR: No existe la carpeta del caso: {caso_dir}")

    ficha = cargar_ficha(caso_dir, repo_root, args.caso, args.tipo, args.modo)
    modo = ficha.get("modo", "publico").lower()
    color_hex = ficha.get("color_primario", "0F172A" if modo == "personal" else "1B365D")

    if modo == "personal" and not args.membrete:
        doc = crear_documento_personal(ficha, color_hex)
    else:
        membrete_path = Path(args.membrete) if args.membrete else (repo_root / "plantillas" / "word" / "membrete-base.docx")
        if not membrete_path.exists():
            crear_membrete_base(membrete_path, color_hex)
        doc = Document(str(membrete_path))

    cfg = ENTREGABLES[args.tipo]
    add_portada(doc, ficha, cfg["titulo"], color_hex)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        encontrados = 0
        for filename in cfg["archivos"]:
            md_file = caso_dir / filename
            if not md_file.exists():
                continue
            if encontrados > 0:
                doc.add_page_break()
            parse_markdown_into_doc(doc, md_file.read_text(encoding="utf-8"), color_hex, args.mermaid, tmp_dir)
            encontrados += 1

    if encontrados == 0:
        sys.exit(f"ERROR: No se encontraron archivos Markdown fuente para '{args.tipo}' dentro de {caso_dir}")

    if modo != "personal":
        add_bloque_firmas(doc, ficha, color_hex)

    entregables_dir = caso_dir / "entregables-word"
    entregables_dir.mkdir(parents=True, exist_ok=True)
    out_path = Path(args.salida) if args.salida else (entregables_dir / f"{args.caso}-{args.tipo}.docx")
    doc.save(str(out_path))
    print(f"OK: Documento Word ({modo}) generado en {out_path} ({encontrados} archivo(s) compilado(s))")


if __name__ == "__main__":
    main()
