#!/usr/bin/env python3
"""
Generate the Jamia Millia Islamia Minor Project Report (.docx)
matching Afreen Jahan's edited template style and Minor_Project_Report_Guidelines_2026_(1).pages.
"""

import json
import os
import re
from docx import Document
from docx.shared import Inches, Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DOCX = os.path.join(BASE_DIR, "docs", "Minor_Project_Report_PD_Gut_Microbiome_Dec2026.docx")
FIG_DIR = os.path.join(BASE_DIR, "docs", "report", "figures")
LOGO_PATH = os.path.join(BASE_DIR, "docs", "report", "jmi_logo.jpeg")
PAGE_MAP_PATH = os.path.join(BASE_DIR, "docs", "report", "page_numbers.json")

REPORT_TITLE = (
    "Parkinson’s Disease Gut Microbiome: An Integrated Computational Analysis of "
    "Microbial Taxonomy, Machine Learning and Genome-Scale Metabolic Modelling"
)
STUDENT_NAME = "Afreen Jahan"
ROLL_NO = "25MBI006"
ENROLLMENT_NO = "25-04267"
SUPERVISOR_NAME = "Dr. Rafat Parveen"
SUPERVISOR_DESIG_1 = "Hony. Director (IQAC) (Registrar Office)"
SUPERVISOR_DESIG_2 = "Professor, Department of Computer Science"

ITALIC_TAXA = [
    "substantia nigra pars compacta",
    "Blautia wexlerae",
    "Blautia hansenii",
    "Faecalibacterium prausnitzii",
    "Bifidobacterium adolescentis",
    "Bifidobacterium dentium",
    "Bifidobacterium pullorum",
    "Bifidobacterium gallinarum",
    "Roseburia intestinalis",
    "Anaerostipes hadrus",
    "Fusicatenibacter saccharivorans",
    "Eubacterium rectale",
    "Eubacterium limosum",
    "Ruthenibacterium lactatiformans",
    "Actinomyces oris",
    "Streptococcus mutans",
    "Streptococcus australis",
    "Clostridium leptum",
    "Enterococcus avium",
    "Eisenbergiella tayi",
    "Hungatella hathewayi",
    "Ruminococcus lactaris",
    "Ruminococcus callidus",
    "Lactobacillus salivarius",
    "Lactobacillus rhamnosus",
    "Lactobacillus fermentum",
    "Lactobacillus paragasseri",
    "Scardovia wiggsiae",
    "Turicibacter sanguinis",
    "Coprobacillus cateniformis",
    "Porphyromonas asaccharolytica",
    "Cloacibacillus evryensis",
    "B. wexlerae",
    "F. prausnitzii",
    "B. adolescentis",
    "B. dentium",
    "R. lactatiformans",
    "B. hansenii",
    "R. intestinalis",
    "A. hadrus",
    "E. rectale",
    "F. saccharivorans",
    "Limosilactobacillus",
    "Subdoligranulum",
    "Sellimonas",
    "Segatella",
    "Agathobacter",
    "Blautia",
    "Roseburia",
    "Faecalibacterium",
    "Ruthenibacterium",
    "Bifidobacterium",
    "Streptococcus",
    "Actinomyces",
    "Lactobacillus",
    "Angelakisella",
    "Ligilactobacillus",
    "Caproiciproducens",
    "Oscillospira",
    "Colidextribacter",
    "Lachnospiraceae",
    "Ruminococcaceae",
    "Firmicutes",
    "Eubacterium",
]
TAXA_REGEX = re.compile(
    r"(?<![A-Za-z])(" + "|".join(re.escape(t) for t in sorted(ITALIC_TAXA, key=len, reverse=True)) + r")(?![A-Za-z])"
)


def load_page_map():
    if os.path.exists(PAGE_MAP_PATH):
        with open(PAGE_MAP_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def pg(page_map, key, default="—"):
    return str(page_map.get(key, default))


def set_run_font(run, size_pt, bold=False, italic=False, color=RGBColor(0, 0, 0)):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.underline = False
    run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), "Times New Roman")


def set_outline_level(paragraph, level):
    pPr = paragraph._p.get_or_add_pPr()
    existing = pPr.find(qn("w:outlineLvl"))
    if existing is not None:
        pPr.remove(existing)
    ol = OxmlElement("w:outlineLvl")
    ol.set(qn("w:val"), str(level))
    pPr.append(ol)


def add_page_number_field(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def apply_section_layout(sec):
    sec.page_width = Mm(210)
    sec.page_height = Mm(297)
    sec.top_margin = Inches(1.0)
    sec.bottom_margin = Inches(1.0)
    sec.left_margin = Inches(1.0)
    sec.right_margin = Inches(1.0)


def set_pg_num_type(sec, fmt="decimal", start=1):
    sectPr = sec._sectPr
    existing = sectPr.find(qn("w:pgNumType"))
    if existing is not None:
        sectPr.remove(existing)
    pgNum = parse_xml(f'<w:pgNumType {nsdecls("w")} w:fmt="{fmt}" w:start="{start}"/>')
    sectPr.append(pgNum)


def configure_document():
    doc = Document()
    sec0 = doc.sections[0]
    apply_section_layout(sec0)
    sec0.footer.is_linked_to_previous = False

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.bold = False
    normal.font.underline = False
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)
    return doc


def add_roman_front_section(doc):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    apply_section_layout(sec)
    set_pg_num_type(sec, fmt="lowerRoman", start=1)
    sec.footer.is_linked_to_previous = False
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run()
    set_run_font(fr, 11, bold=False)
    add_page_number_field(fr)
    return sec


def add_arabic_body_section(doc):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    apply_section_layout(sec)
    set_pg_num_type(sec, fmt="decimal", start=1)
    sec.footer.is_linked_to_previous = False
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run()
    set_run_font(fr, 11, bold=False)
    add_page_number_field(fr)
    return sec


def add_chapter_heading(doc, text, page_break=True, centered=False):
    if page_break:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if centered else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.keep_with_next = True
    set_outline_level(p, 0)
    r = p.add_run(text)
    set_run_font(r, 22, bold=True)
    return p


def add_h1(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    set_outline_level(p, 1)
    r = p.add_run(text)
    set_run_font(r, 16, bold=True)
    return p


def add_h2(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    set_outline_level(p, 2)
    r = p.add_run(text)
    set_run_font(r, 14, bold=True)
    return p


def add_h3(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    set_outline_level(p, 3)
    r = p.add_run(text)
    set_run_font(r, 12, bold=True)
    return p


def split_taxa_runs(text):
    parts = []
    last = 0
    for m in TAXA_REGEX.finditer(text):
        if m.start() > last:
            parts.append((text[last:m.start()], False))
        parts.append((m.group(0), True))
        last = m.end()
    if last < len(text):
        parts.append((text[last:], False))
    return parts if parts else [(text, False)]


def emit_runs_nonbold(p, segments, size_pt=12):
    for seg in segments:
        if isinstance(seg, str):
            for sub, is_it in split_taxa_runs(seg):
                r = p.add_run(sub)
                set_run_font(r, size_pt, bold=False, italic=is_it)
        else:
            txt, _b, it = seg
            if it:
                r = p.add_run(txt)
                set_run_font(r, size_pt, bold=False, italic=True)
            else:
                for sub, is_it in split_taxa_runs(txt):
                    r = p.add_run(sub)
                    set_run_font(r, size_pt, bold=False, italic=is_it)


def add_rich_para(doc, segments, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    emit_runs_nonbold(p, segments, size_pt=12)
    return p


def add_body(doc, text, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6):
    return add_rich_para(doc, [text], align=align, space_after=space_after)


def add_bullet(doc, label, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.left_indent = Inches(0.35)
    p.paragraph_format.first_line_indent = Inches(-0.2)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    r_bul = p.add_run("•  ")
    set_run_font(r_bul, 12, bold=False, italic=False)
    if label:
        r_lbl = p.add_run(label + " ")
        set_run_font(r_lbl, 12, bold=False, italic=True)
    emit_runs_nonbold(p, [text], size_pt=12)
    return p


def set_cell_shading(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table, border_color="888888"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="{border_color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def add_toc_table(doc, headers, rows, col_widths):
    """Clean Saqlain-style TOC/LOF/LOT table: header bottom border only, no row borders, no shading."""
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = table._tbl.tblPr
    tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="none"/><w:bottom w:val="none"/>'
            f'<w:insideH w:val="none"/><w:left w:val="none"/>'
            f'<w:right w:val="none"/><w:insideV w:val="none"/>'
            f'</w:tblBorders>'
        )
    )
    trPr = table.rows[0]._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    for j, h in enumerate(headers):
        cell = table.rows[0].cells[j]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(
            parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
                f'</w:tcBorders>'
            )
        )
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if j == 1 else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(h)
        set_run_font(r, 11, bold=True)
        cell.width = Inches(col_widths[j])

    for i, (label, pno, is_bold, indent_in) in enumerate(rows):
        trPr_r = table.rows[i + 1]._tr.get_or_add_trPr()
        trPr_r.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        c0 = table.rows[i + 1].cells[0]
        c1 = table.rows[i + 1].cells[1]
        c0.width = Inches(col_widths[0])
        c1.width = Inches(col_widths[1])

        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p0.paragraph_format.left_indent = Inches(indent_in)
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(label)
        set_run_font(r0, 11, bold=is_bold)

        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(str(pno))
        set_run_font(r1, 11, bold=is_bold)


def add_styled_table(doc, caption_text, headers, rows, col_widths=None, font_pt=10):
    if caption_text:
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
        cap.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        cap.paragraph_format.space_before = Pt(8)
        cap.paragraph_format.space_after = Pt(4)
        cap.paragraph_format.keep_with_next = True
        r_cap = cap.add_run(caption_text)
        set_run_font(r_cap, 11, bold=True)

    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table)

    trPr = table.rows[0]._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    for j, h in enumerate(headers):
        cell = table.rows[0].cells[j]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, "E8EEF5")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(str(h))
        set_run_font(r, font_pt, bold=True)
        if col_widths:
            cell.width = Inches(col_widths[j])

    for i, row in enumerate(rows):
        trPr_r = table.rows[i + 1]._tr.get_or_add_trPr()
        trPr_r.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        for j, val in enumerate(row):
            cell = table.rows[i + 1].cells[j]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if i % 2 == 1:
                set_cell_shading(cell, "F8FAFC")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            if isinstance(val, list):
                for seg in val:
                    if isinstance(seg, str):
                        r = p.add_run(seg)
                        set_run_font(r, font_pt, bold=False, italic=False)
                    else:
                        txt, b, it = seg
                        r = p.add_run(txt)
                        set_run_font(r, font_pt, bold=b, italic=it)
            else:
                r = p.add_run(str(val))
                set_run_font(r, font_pt, bold=False)
            if col_widths:
                cell.width = Inches(col_widths[j])

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)
    return table


def add_figure(doc, img_path, caption_text, width_in=5.5):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(4)
    p_img.paragraph_format.keep_with_next = True
    r_img = p_img.add_run()
    r_img.add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(10)
    r_cap = p_cap.add_run(caption_text)
    set_run_font(r_cap, 11, bold=False, italic=True)


def build_front_matter(doc, page_map):
    # 1. COVER PAGE (matches Afreen's edited Page 1 + JMI logo)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(44)
    r = p.add_run(REPORT_TITLE.upper())
    set_run_font(r, 17, bold=True)

    mid_lines = [
        (STUDENT_NAME.upper(), 15, True, 4),
        (f"(Roll No.: {ROLL_NO})", 12, True, 24),
        ("Minor Project Report", 14, True, 16),
        ("M.Sc. Bioinformatics", 13, True, 4),
        ("Semester-III", 13, True, 4),
        ("2026-27", 13, True, 18),
    ]
    for txt, sz, bld, sa in mid_lines:
        pm = doc.add_paragraph()
        pm.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pm.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pm.paragraph_format.space_after = Pt(sa)
        rm = pm.add_run(txt)
        set_run_font(rm, sz, bold=bld)

    # Centered Jamia Millia Islamia Logo
    if os.path.exists(LOGO_PATH):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(22)
        p_logo.add_run().add_picture(LOGO_PATH, width=Inches(1.35))

    bot_lines = [
        ("DEPARTMENT OF COMPUTER SCIENCE", 13, True, 4),
        ("FACULTY OF SCIENCES", 13, True, 4),
        ("JAMIA MILLIA ISLAMIA", 13, True, 4),
        ("DECEMBER 2026", 13, True, 0),
    ]
    for txt, sz, bld, sa in bot_lines:
        pb = doc.add_paragraph()
        pb.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pb.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pb.paragraph_format.space_after = Pt(sa)
        rb = pb.add_run(txt)
        set_run_font(rb, sz, bold=bld)

    # Start Roman-numbered Front Matter Section (i, ii, iii, iv, v, ...)
    add_roman_front_section(doc)

    # 2. DECLARATION (page i)
    add_chapter_heading(doc, "Declaration", page_break=False, centered=True)
    add_body(
        doc,
        f"I, {STUDENT_NAME}, a student of M.Sc. Bioinformatics Semester - III 2026-27 hereby declare that the Minor project report entitled “{REPORT_TITLE}” which is submitted by me to the Department of Computer Science, Jamia Millia Islamia, New Delhi, is a record of the original bonafide work carried out by me.",
        space_after=48,
    )
    for txt in [STUDENT_NAME, f"Roll No.: {ROLL_NO}", f"Enrollment No.: {ENROLLMENT_NO}"]:
        ps = doc.add_paragraph()
        ps.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        ps.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        ps.paragraph_format.space_after = Pt(4)
        rs = ps.add_run(txt)
        set_run_font(rs, 12, bold=False)

    # 3. CERTIFICATE (page ii)
    add_chapter_heading(doc, "Certificate", page_break=True, centered=True)
    add_body(
        doc,
        f"On the basis of declaration made by the student {STUDENT_NAME}, I hereby certify that the project report entitled “{REPORT_TITLE}” submitted by {STUDENT_NAME} to the Department of Computer Science, Jamia Millia Islamia, New Delhi, for Minor Project, is carried out by her under my guidance and supervision.",
        space_after=96,
    )
    cert_sig = [
        ("(Internal Supervisor)", True, 2),
        (SUPERVISOR_NAME, True, 14),
        (SUPERVISOR_DESIG_1, False, 4),
        (SUPERVISOR_DESIG_2, False, 4),
        ("Jamia Millia Islamia, New Delhi", False, 0),
    ]
    for txt, bld, sa in cert_sig:
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        pc.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pc.paragraph_format.space_after = Pt(sa)
        rc = pc.add_run(txt)
        set_run_font(rc, 12, bold=bld)

    # 4. ACKNOWLEDGEMENT (page iii)
    add_chapter_heading(doc, "Acknowledgement", page_break=True, centered=True)
    add_body(
        doc,
        f"I wish to express my sincere gratitude to my supervisor, {SUPERVISOR_NAME}, {SUPERVISOR_DESIG_1}, and {SUPERVISOR_DESIG_2}, Jamia Millia Islamia, New Delhi, for her steady encouragement, critical feedback, and thoughtful guidance throughout this Minor Project.",
    )
    add_body(
        doc,
        "I am also deeply grateful to the Head of the Department and all faculty members of the Department of Computer Science for providing a supportive academic setting, computational curriculum support and the computing environment required for bioinformatics research.",
    )
    add_body(
        doc,
        "I also gratefully acknowledge the authors and data stewards of the public microbiome resources used in this investigation. Finally, I thank my family and classmates for their unwavering moral support.",
        space_after=48,
    )
    for txt in [STUDENT_NAME, f"Roll No.: {ROLL_NO}"]:
        pa = doc.add_paragraph()
        pa.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        pa.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pa.paragraph_format.space_after = Pt(4)
        ra = pa.add_run(txt)
        set_run_font(ra, 12, bold=True)

    # 5. TABLE OF CONTENTS (page iv)
    add_chapter_heading(doc, "Table of Contents", page_break=True, centered=True)
    toc_specs = [
        ("Declaration", "Declaration", True, 0.0),
        ("Certificate", "Certificate", True, 0.0),
        ("Acknowledgement", "Acknowledgement", True, 0.0),
        ("Table of Contents", "Table of Contents", True, 0.0),
        ("List of Figures", "List of Figures", True, 0.0),
        ("List of Tables", "List of Tables", True, 0.0),
        ("Chapter 1: Introduction", "Chapter 1: Introduction", True, 0.0),
        ("1.1 Background and Clinical Motivation", "1.1 Background and Clinical Motivation", False, 0.2),
        ("1.2 Methodological Limitations and Research Gap", "1.2 Methodological Limitations and Research Gap", False, 0.2),
        ("1.3 Objectives of the Project", "1.3 Objectives of the Project", False, 0.2),
        ("1.4 Scope and Scientific Guardrails", "1.4 Scope and Scientific Guardrails", False, 0.2),
        ("Chapter 2: Literature Review and Study Datasets", "Chapter 2: Literature Review and Study Datasets", True, 0.0),
        ("2.1 The Gut–Brain Axis in Parkinson's Disease", "2.1 The Gut–Brain Axis in Parkinson's Disease", False, 0.2),
        ("2.2 Primary 16S rRNA Cohort: Aho et al. (2019) — PRJEB27564", "2.2 Primary 16S rRNA Cohort: Aho et al. (2019) — PRJEB27564", False, 0.2),
        ("2.3 Shotgun Metagenomic Cohort: Wallen et al. (2022) — PRJNA834801", "2.3 Shotgun Metagenomic Cohort: Wallen et al. (2022) — PRJNA834801", False, 0.2),
        ("2.4 Machine Learning Meta-Analysis Reference: Romano et al. (2025)", "2.4 Machine Learning Meta-Analysis Reference: Romano et al. (2025)", False, 0.2),
        ("2.5 Genome-Scale Metabolic Modelling Reference: Hensen and Thiele (2025)", "2.5 Genome-Scale Metabolic Modelling Reference: Hensen and Thiele (2025)", False, 0.2),
        ("Chapter 3: Materials and Methodology", "Chapter 3: Materials and Methodology", True, 0.0),
        ("3.1 Computational Environment and Reproducibility Architecture", "3.1 Computational Environment and Reproducibility Architecture", False, 0.2),
        ("3.2 16S rRNA Sequencing Pipeline (PRJEB27564)", "3.2 16S rRNA Sequencing Pipeline (PRJEB27564)", False, 0.2),
        ("3.3 Ecological Diversity and Differential Abundance Analysis", "3.3 Ecological Diversity and Differential Abundance Analysis", False, 0.2),
        ("3.4 Machine Learning Benchmarking and Cross-Algorithm Consensus", "3.4 Machine Learning Benchmarking and Cross-Algorithm Consensus", False, 0.2),
        ("3.5 Shotgun Metadata Audit and Profile Alignment (PRJNA834801)", "3.5 Shotgun Metadata Audit and Profile Alignment (PRJNA834801)", False, 0.2),
        ("3.6 Shotgun Multivariable Modelling: MaAsLin2 M1 vs. M2", "3.6 Shotgun Multivariable Modelling: MaAsLin2 M1 vs. M2", False, 0.2),
        ("3.7 Genome-Scale Metabolic Modelling Audit and Species Contribution Analysis", "3.7 Genome-Scale Metabolic Modelling Audit and Species Contribution Analysis", False, 0.2),
        ("Chapter 4: Results", "Chapter 4: Results", True, 0.0),
        ("4.1 16S Amplicon Processing, Diversity and Sensitivity Analysis", "4.1 16S Amplicon Processing, Diversity and Sensitivity Analysis", False, 0.2),
        ("4.2 Differential Abundance and Machine Learning Benchmark", "4.2 Differential Abundance and Machine Learning Benchmark", False, 0.2),
        ("4.3 Shotgun Cohort Metadata Audit and Covariate Imbalances", "4.3 Shotgun Cohort Metadata Audit and Covariate Imbalances", False, 0.2),
        ("4.4 Shotgun Species, Pathway and KO Associations (MaAsLin2 M1 vs. M2)", "4.4 Shotgun Species, Pathway and KO Associations (MaAsLin2 M1 vs. M2)", False, 0.2),
        ("4.5 Genome-Scale Metabolic Modelling QC and Species Flux Contributions", "4.5 Genome-Scale Metabolic Modelling QC and Species Flux Contributions", False, 0.2),
        ("4.6 Integrated HUMAnN3 Pathway and GEM SCFA Comparison", "4.6 Integrated HUMAnN3 Pathway and GEM SCFA Comparison", False, 0.2),
        ("Chapter 5: Cross-Layer Integration, Discussion and Limitations", "Chapter 5: Cross-Layer Integration, Discussion and Limitations", True, 0.0),
        ("5.1 Convergent Evidence: Depletion of Key Butyrate Producers", "5.1 Convergent Evidence: Depletion of Key Butyrate Producers", False, 0.2),
        ("5.2 Divergent Evidence: Pathway Potential vs. GEM Flux Predictions", "5.2 Divergent Evidence: Pathway Potential vs. GEM Flux Predictions", False, 0.2),
        ("5.3 Impact of Clinical Confounding (Age, Sex and Constipation)", "5.3 Impact of Clinical Confounding (Age, Sex and Constipation)", False, 0.2),
        ("5.4 Methodological and Scientific Limitations", "5.4 Methodological and Scientific Limitations", False, 0.2),
        ("Chapter 6: Conclusion and Future Work", "Chapter 6: Conclusion and Future Work", True, 0.0),
        ("6.1 Summary of Major Contributions", "6.1 Summary of Major Contributions", False, 0.2),
        ("6.2 Planned Future Extensions", "6.2 Planned Future Extensions", False, 0.2),
        ("References", "References", True, 0.0),
    ]
    toc_rows = [(lbl, pg(page_map, key), is_b, ind) for lbl, key, is_b, ind in toc_specs]
    add_toc_table(doc, ["Section / Chapter Title", "Page No."], toc_rows, [5.47, 0.8])

    # 6. LIST OF FIGURES
    add_chapter_heading(doc, "List of Figures", page_break=True, centered=True)
    fig_specs = [
        ("Figure 3.1", "Integrated three-layer computational workflow across PRJEB27564, PRJNA834801, and Hensen & Thiele (2025) GEM outputs."),
        ("Figure 4.1", "ASV rarefaction curves across 131 baseline PRJEB27564 samples showing plateau stability at 20,000 reads."),
        ("Figure 4.2", "Alpha diversity group comparisons (Observed ASVs, Shannon, Simpson 1-D, and Pielou evenness) at 20,000 reads (n = 126)."),
        ("Figure 4.3", "Genus-level Bray–Curtis Principal Coordinates Analysis (PCoA) across 131 PRJEB27564 samples."),
        ("Figure 4.4", "Bray–Curtis PCoA across the 128 PRJEB27564 samples with complete collection dates."),
        ("Figure 4.5", "Mean repeated 10-fold CV AUROC across 32 machine learning configurations."),
        ("Figure 4.6", "Mean repeated 10-fold CV AUPRC across 32 machine learning configurations."),
        ("Figure 4.7", "Random Forest top-20 genus importance selection stability across 100 cross-validation models (10% CLR)."),
        ("Figure 4.8", "Sequencing read depth distribution across 724 PRJNA834801 shotgun metagenomic samples."),
        ("Figure 4.9", "38 robustly PD-associated gut bacterial species in PRJNA834801 (q < 0.05 in both M1 and M2 MaAsLin2 models)."),
        ("Figure 4.10", "Integrated forest plot comparing HUMAnN3 PWY-5088 (M1 and M2) and HC3-adjusted GEM species-SCFA flux contributions."),
    ]
    fig_rows = [(f"{fno}: {cap}", pg(page_map, fno), False, 0.0) for fno, cap in fig_specs]
    add_toc_table(doc, ["Figure Title", "Page No."], fig_rows, [5.47, 0.8])

    # 7. LIST OF TABLES
    add_chapter_heading(doc, "List of Tables", page_break=True, centered=True)
    tbl_specs = [
        ("Table 2.1", "Summary of independent cohorts and published reference datasets used in this study."),
        ("Table 3.1", "Core software environment and verified R/Python package versions."),
        ("Table 4.1", "PRJEB27564 taxonomic assignment summary across SILVA 138.2 ranks (7,501 ASVs)."),
        ("Table 4.2", "PRJEB27564 alpha diversity statistical test summary at 20,000-read rarefaction (n = 126)."),
        ("Table 4.3", "PRJEB27564 beta diversity PERMANOVA, PERMDISP, and collection-date sensitivity results."),
        ("Table 4.4", "Top-ranked configurations from the 32-model 16S machine learning benchmark (10×10-fold CV)."),
        ("Table 4.5", "Cross-algorithm consensus shared top-20 genera in the matched 10% CLR configuration."),
        ("Table 4.6", "PRJNA834801 clinical covariate completeness and baseline PD-vs-control balance audit (n = 724)."),
        ("Table 4.7", "Summary of MaAsLin2 differential abundance results across species, pathways, and KOs (M1 vs. M2)."),
        ("Table 4.8", "Selected robust PD-associated species in PRJNA834801 (q < 0.05 in both M1 and M2)."),
        ("Table 4.9", "Hensen & Thiele (2025) HC3-adjusted species–SCFA flux-contribution regressions (654-sample cohort)."),
        ("Table 4.10", "HUMAnN3 short-chain fatty acid (SCFA) pathway associations in M1 and M2 (PRJNA834801)."),
        ("Table 5.1", "Cross-layer evidence synthesis linking 16S, shotgun species, HUMAnN3 pathways, and GEM flux predictions."),
    ]
    tbl_rows = [(f"{tno}: {cap}", pg(page_map, tno), False, 0.0) for tno, cap in tbl_specs]
    add_toc_table(doc, ["Table Title", "Page No."], tbl_rows, [5.47, 0.8])


def build_chapter_1(doc):
    # Restart page numbering at Arabic 1 for Chapter 1
    add_arabic_body_section(doc)
    add_chapter_heading(doc, "Chapter 1: Introduction", page_break=False)

    add_h1(doc, "1.1 Background and Clinical Motivation")
    add_body(
        doc,
        "Parkinson's disease (PD) is the second most prevalent progressive neurodegenerative disorder globally, defined pathologically by the loss of dopaminergic neurons in the substantia nigra pars compacta and the intracellular accumulation of misfolded alpha-synuclein aggregates (Lewy bodies). Although clinical diagnosis relies on cardinal motor features - bradykinesia, resting tremor, rigidity, and postural instability - non-motor symptoms frequently manifest years or even decades before motor onset.",
    )
    add_body(
        doc,
        "Gastrointestinal dysfunction, particularly chronic constipation, is among the earliest and most common prodromal manifestations of PD. Under the gut-first hypothesis and Braak staging model, alpha-synuclein pathology may initiate within the enteric nervous system and propagate retrogradely via the vagus nerve along the bidirectional gut–brain axis. In parallel, gut microbial communities regulate intestinal epithelial barrier permeability, mucosal immune tone, and systemic pools of short-chain fatty acids (SCFAs), neurotransmitter precursors, and secondary bile acids. The main genes linked to Parkinson's disease are of two categories—susceptibility genes (like GBA1 and LRRK2) that raise your chances of developing it, and rarer inherited (monogenic) genes (like SNCA, PRKN, PINK1, and DJ-1) that can directly drive familial cases.",
    )

    add_h1(doc, "1.2 Methodological Limitations and Research Gap")
    add_body(
        doc,
        "Although numerous observational studies have documented taxonomic differences between PD patients and healthy controls, relying solely on univariate relative abundance creates three major methodological limitations:",
    )
    add_bullet(
        doc,
        "Effect of confounding factors:",
        "Microbiome data can be affected by age, sex, medication, constipation, stool consistency and sequencing-related variations. These factors may influence the observed differences between groups.",
    )
    add_bullet(
        doc,
        "Limited functional information:",
        "Knowing which bacteria are present does not tell us exactly what they can do. Taxonomic analysis identifies microorganisms, while functional analysis helps identify their potential metabolic activities.",
    )
    add_bullet(
        doc,
        "Gap between functional potential and metabolic modelling:",
        "HUMAnN identifies potential metabolic pathways in the microbial community, whereas Genome-Scale Metabolic Models (GEMs) predict possible metabolic contributions of individual microorganisms. These results may not always agree and need to be studied together.",
    )

    add_h1(doc, "1.3 Objectives of the Project")
    add_h2(doc, "1.3.1 Central Research Question")
    add_body(
        doc,
        "Do gut microbial taxonomic changes, functional pathway profiles, and genome-scale metabolic modelling provide complementary or differing evidence of metabolic alterations associated with Parkinson's disease?",
    )

    add_h2(doc, "1.3.2 Specific Computational Objectives")
    add_bullet(
        doc,
        "Objective 1 (16S Taxonomic and Ecological Profiling — PRJEB27564):",
        "Process paired-end 16S V3–V4 amplicon reads using Cutadapt and DADA2 with SILVA 138.2 classification, and evaluate alpha and beta diversity including collection-date sensitivity.",
    )
    add_bullet(
        doc,
        "Objective 2 (16S Differential Abundance and Machine Learning — PRJEB27564):",
        "Evaluate compositional genus shifts via ANCOM-BC2 and benchmark 32 machine learning configurations (4 algorithms × 4 prevalence thresholds × 2 normalizations) under 10×10-fold repeated cross-validation to prioritize consensus genera.",
    )
    add_bullet(
        doc,
        "Objective 3 (Shotgun Taxonomic and Functional Modelling — PRJNA834801):",
        "Audit NCBI BioSample XML and author clinical metadata, quantify baseline covariate imbalances, and evaluate species-, pathway-, and KO-level associations with and without age and sex adjustment via MaAsLin2.",
    )
    add_bullet(
        doc,
        "Objective 4 (GEM Reanalysis and Cross-Layer Integration — Hensen & Thiele, 2025):",
        "Perform shadow-price quality control on published whole-body GEM outputs across the reconciled Wallen cohort, model species-specific SCFA contributions with HC3-robust standard errors, and synthesize agreements and disagreements across all analytical layers.",
    )

    add_h1(doc, "1.4 Scope and Scientific Guardrails")
    add_body(
        doc,
        "To uphold strict scientific integrity, four guardrails govern every stage of this work: (i) the independent Finnish 16S cohort (PRJEB27564) and United States shotgun cohort (PRJNA834801) are never merged at the sample-matrix level; (ii) observational associations are never interpreted as causal mechanisms; (iii) HUMAnN3 pathway abundances are strictly distinguished from GEM shadow-price flux contributions and experimentally measured metabolite concentrations; and (iv) machine learning outputs are reported as internal predictive signals rather than validated diagnostic tools.",
    )


def build_chapter_2(doc):
    add_chapter_heading(doc, "Chapter 2: Literature Review and Study Datasets", page_break=True)

    add_h1(doc, "2.1 The Gut–Brain Axis in Parkinson's Disease")
    add_body(
        doc,
        "Converging clinical, neuropathological, and metagenomic research implicates the gut–brain axis in PD pathogenesis and symptom progression. In healthy gut ecosystems, obligate anaerobes within the families Lachnospiraceae and Ruminococcaceae—notably Blautia, Roseburia, Faecalibacterium, and Agathobacter—ferment dietary polysaccharides into butyrate and propionate. Butyrate fuels colonic epithelial cells, suppresses NF-kappa-B-mediated mucosal inflammation, and strengthens tight-junction barriers. Conversely, depletion of SCFA-producing Firmicutes alongside expansion of taxa such as Streptococcus, Actinomyces, and Bifidobacterium dentium has been reported across geographically diverse PD populations, although effect magnitudes remain sensitive to bowel transit time, sex, age, and pharmacotherapy.",
    )

    add_h1(doc, "2.2 Primary 16S rRNA Cohort: Aho et al. (2019) — PRJEB27564")
    add_body(
        doc,
        "Aho et al. (2019) examined gut microbiota stability over a two-year follow-up in Finnish PD patients and controls using 16S rRNA V3–V4 sequencing (ENA BioProject PRJEB27564). While the original article reported 64 PD cases and 64 controls, harmonizing baseline sequencing runs against the curated meta-analysis metadata of Romano et al. (2025) yields 131 baseline stool samples (67 PD, 64 controls). Accordingly, the 131-sample analysis is documented as a harmonized baseline reprocessing rather than an exact 128-sample reproduction of the original publication's sample subset.",
    )

    add_h1(doc, "2.3 Shotgun Metagenomic Cohort: Wallen et al. (2022) — PRJNA834801")
    add_body(
        doc,
        "Wallen et al. (2022) generated deep shotgun metagenomic data (Illumina NovaSeq 6000) for the NeuroGenetics Research Consortium (PRJNA834801), comprising 490 PD patients and 234 controls (N = 724 matched subjects in the published source workbook). Processed matrices distributed in Source_Data_24Oct2022.xlsx include MetaPhlAn3 species counts and relative abundances alongside HUMAnN3 KEGG Ortholog (KO) and MetaCyc pathway counts. Notably, the cohort exhibits pronounced baseline imbalances in constipation prevalence, sex ratio, and age, requiring explicit statistical adjustment.",
    )

    add_h1(doc, "2.4 Machine Learning Meta-Analysis Reference: Romano et al. (2025)")
    add_body(
        doc,
        "Romano et al. (2025) benchmarked microbiome machine learning models across multi-cohort PD datasets, demonstrating that single-cohort generalization typically yields modest AUROC (~0.65–0.75) and that prevalence thresholding, normalization (log-standardization vs. CLR), and leakage-free cross-validation strongly influence model rankings. Their methodology provided the experimental template for our 32-configuration 16S benchmark.",
    )

    add_h1(doc, "2.5 Genome-Scale Metabolic Modelling Reference: Hensen and Thiele (2025)")
    add_body(
        doc,
        "Hensen and Thiele (2025) personalized whole-body metabolic reconstructions (muWBMs) for the Wallen et al. (2022) cohort using AGORA2/APOLLO microbial pan-species models and flux balance analysis (FBA). After removing 5 swab-collected samples and 65 subjects with incomplete clinical metadata, their primary cohort retained 654 subjects (435 PD, 219 controls). By computing shadow prices on blood-circulation demand reactions (DM_*[bc]), their published outputs quantify species-level metabolic constraints on circulating metabolites. In this study, those published GEM outputs were retrieved, audited at the individual sample level, and reanalyzed with HC3-robust linear models.",
    )

    tbl21_rows = [
        ["PRJEB27564 (Aho et al., 2019)", "Finland", "16S rRNA (V3–V4)", "131 baseline (67 PD, 64 Ctrl)", "ASV ecology, ANCOM-BC2, 32-model ML benchmark"],
        ["PRJNA834801 (Wallen et al., 2022)", "USA", "Shotgun (NovaSeq 6000)", "724 matched (490 PD, 234 Ctrl)", "Species (719), Pathways (511), KOs (8,528); MaAsLin2 M1/M2"],
        ["Hensen & Thiele (2025) GEMs", "USA (Wallen subset)", "Whole-body FBA (AGORA2/APOLLO)", "654 reconciled (435 PD, 219 Ctrl); 653 valid QC", "Shadow-price QC & HC3 species-SCFA contribution modelling"],
        ["Romano et al. (2025)", "Multi-cohort", "16S/Shotgun ML framework", "Methodological reference", "Reference benchmark design for 32-config repeated CV"],
    ]
    add_styled_table(
        doc,
        "Table 2.1: Summary of independent cohorts and published reference datasets used in this study.",
        ["Dataset / Reference", "Region", "Modality", "Analysed Sample Scope", "Role in Project"],
        tbl21_rows,
        col_widths=[1.45, 0.85, 1.15, 1.35, 1.45],
        font_pt=9.5,
    )


def build_chapter_3(doc):
    add_chapter_heading(doc, "Chapter 3: Materials and Methodology", page_break=True)

    add_h1(doc, "3.1 Computational Environment and Reproducibility Architecture")
    add_body(
        doc,
        "All analytical workflows were organized inside a version-controlled Git repository (PD_Gut_Microbiome) separating raw reads, curated metadata, processed matrices, modular scripts (scripts/01 through scripts/50 for 16S analysis), and result tables. In compliance with departmental submission guidelines, source code listings are not bound into this report.",
    )
    add_figure(
        doc,
        os.path.join(FIG_DIR, "integrated_workflow_diagram.png"),
        "Figure 3.1: Integrated three-layer computational workflow across PRJEB27564 (16S), PRJNA834801 (shotgun), and Hensen & Thiele (2025) GEM outputs.",
        width_in=6.1,
    )

    tbl31_rows = [
        ["R Runtime", "4.5.1 (2025-06-13)", "Primary statistical, DADA2, ANCOM-BC2, MaAsLin2, and ML environment"],
        ["Python Runtime (pd_microbiome)", "3.11.16", "Metadata XML parsing, cohort reconciliation, and tabular validation"],
        ["dada2", "1.38.0", "16S error learning, ASV denoising, read merging, chimera removal, SILVA taxonomy"],
        ["ANCOMBC", "2.12.1", "Bias-corrected compositional differential abundance analysis on 16S genera"],
        ["SIAMCAT", "2.14.0", "16S repeated stratified 10-fold CV machine learning pipeline"],
        ["vegan", "2.7.8", "Rarefaction curves, Bray–Curtis dissimilarity, PERMANOVA, PERMDISP"],
        ["Maaslin2", "1.24.1", "Multivariable linear modelling for Wallen species, pathways, and KOs"],
        ["sandwich / lmtest", "3.1.3 / 0.9.40", "HC3 heteroskedasticity-consistent covariance estimation for GEM regressions"],
        ["ggplot2 / dplyr", "4.0.5 / 1.2.1", "Data manipulation and publication figure generation"],
    ]
    add_styled_table(
        doc,
        "Table 3.1: Core software environment and verified R/Python package versions.",
        ["Software / Package", "Verified Version", "Analytical Role"],
        tbl31_rows,
        col_widths=[1.8, 1.35, 3.1],
        font_pt=9.5,
    )

    add_h1(doc, "3.2 16S rRNA Sequencing Pipeline (PRJEB27564)")
    add_body(
        doc,
        "Raw paired-end FASTQ reads for 131 baseline stool samples were inspected with FastQC and MultiQC. Linked V3–V4 locus primers were trimmed via Cutadapt, followed by DADA2 quality filtering, parametric error-model estimation, exact Amplicon Sequence Variant (ASV) inference, paired-end read merging, and consensus bimera removal. ASVs were classified against the SILVA v138.2 genus-level training database and aggregated into sample-by-genus count and relative-abundance matrices.",
    )

    add_h1(doc, "3.3 Ecological Diversity and Differential Abundance Analysis")
    add_h2(doc, "3.3.1 Alpha Diversity and Rarefaction")
    add_body(
        doc,
        "Rarefaction diagnostics were evaluated across depths from 2,500 to 50,000 reads. A rarefaction depth of 20,000 reads was selected to balance richness saturation with sample retention, preserving 126 samples (63 PD, 63 controls) and excluding 5 low-depth samples. Observed ASVs, Shannon index, Simpson (1 − D), and Pielou evenness were compared via two-sided Wilcoxon rank-sum tests with Benjamini–Hochberg (BH) correction.",
    )
    add_h2(doc, "3.3.2 Beta Diversity, Date Sensitivity, and ANCOM-BC2")
    add_body(
        doc,
        "Genus-level Bray–Curtis dissimilarities across all 131 samples were ordinated via Principal Coordinates Analysis (PCoA) with additive correction and tested using PERMANOVA (vegan::adonis2, 9,999 permutations) and PERMDISP. Because collection month differed slightly between groups (p = 0.00563), sensitivity PERMANOVAs (unadjusted, month-adjusted, quarter-adjusted, and month-stratified) were evaluated on the 128 samples with complete collection dates. Differential genus abundance was assessed using ANCOM-BC2 (BH q < 0.05) together with its conservative pseudo-count sensitivity check, alongside genus-level Wilcoxon tests.",
    )

    add_h1(doc, "3.4 Machine Learning Benchmarking and Cross-Algorithm Consensus")
    add_body(
        doc,
        "Using SIAMCAT and the experimental grid of Romano et al. (2025), 32 machine learning configurations were evaluated across four algorithms (Ridge, LASSO, Elastic Net, Random Forest), four prevalence filters (5% = 198 genera, 10% = 158 genera, 20% = 133 genera, 30% = 115 genera), and two normalizations (log-standardization vs. CLR). Performance was measured across 10 repeats of stratified 10-fold cross-validation (100 independent splits), with feature scaling performed strictly within training folds to eliminate data leakage. Feature rankings from Random Forest permutation importance, Elastic Net signed coefficients, and ANCOM-BC2 log fold changes were cross-compared on the matched 10% CLR feature space (158 genera).",
    )

    add_h1(doc, "3.5 Shotgun Metadata Audit and Profile Alignment (PRJNA834801)")
    add_body(
        doc,
        "Public ENA run-info tables lacked clinical variables for PRJNA834801. Therefore, NCBI BioSample XML records were parsed and reconciled against Wallen et al.'s Source_Data_24Oct2022.xlsx workbook across 57 clinical, demographic, medication, and dietary covariates. Reconciliation verified 724 matched subjects (490 PD, 234 controls), zero case-status discrepancies, zero workbook-only records, and one archive-only sample (DP344 / SRR19064765, PD case) excluded from the processed matrices. Baseline covariate imbalances were quantified via Standardized Mean Differences (SMD).",
    )

    add_h1(doc, "3.6 Shotgun Multivariable Modelling: MaAsLin2 M1 vs. M2")
    add_body(
        doc,
        "Aligned MetaPhlAn3 species (719 features), HUMAnN3 MetaCyc pathways (511 features), and HUMAnN3 KO groups (8,528 features) across all 724 samples were filtered at ≥5% prevalence (retaining 257 species, 407 pathways, and 4,679 KOs) and modelled using MaAsLin2 (normalization = NONE, LOG transformation, LM method, BH FDR). Model M1 adjusted for sequencing depth and collection method (Feature ~ PD_status + Total_sequences_scaled + Collection_method), whereas Model M2 additionally adjusted for age and sex (Feature ~ PD_status + Age + Sex + Total_sequences_scaled + Collection_method). Features significant at q < 0.05 in both M1 and M2 were classified as robust associations.",
    )

    add_h1(doc, "3.7 Genome-Scale Metabolic Modelling Audit and Species Contribution Analysis")
    add_h2(doc, "3.7.1 Shadow-Price Coverage Quality Control and Sample Reconciliation")
    add_body(
        doc,
        "Published Hensen and Thiele (2025) FBA solutions (726 files in resultFlux) and metadata.xlsx were audited against PRJNA834801 clinical records. Solver shadow-price validity percentages were calculated across 724 matched subjects, and model identifiers (muWBM_<sample>_<sex>) were mapped to the 654-sample cohort (435 PD, 219 controls; excluding 5 swab samples and incomplete metadata), flagging any sample with zero valid shadow records.",
    )
    add_h2(doc, "3.7.2 HC3-Robust Species-SCFA Contribution Regressions")
    add_body(
        doc,
        "Species-level metabolic contributions to blood-circulation demand reactions (DM_*[bc]) were computed as contribution = −1 × shadow_price × relative_abundance and log1p-transformed. Three prioritized species–SCFA hypotheses bridging the 16S and shotgun findings—Blautia wexlerae with butyrate (DM_but[bc]), Faecalibacterium prausnitzii with butyrate (DM_but[bc]), and Bifidobacterium adolescentis with propionate (DM_ppa[bc])—were evaluated via age- and sex-adjusted OLS regressions (log_contribution ~ Case_status + Age_at_collection + Sex) using HC3 heteroskedasticity-consistent standard errors (sandwich::vcovHC, lmtest::coeftest) and BH correction across the three tests.",
    )


def build_chapter_4(doc):
    add_chapter_heading(doc, "Chapter 4: Results", page_break=True)

    add_h1(doc, "4.1 16S Amplicon Processing, Diversity and Sensitivity Analysis")
    add_h2(doc, "4.1.1 DADA2 Filtering and Taxonomic Assignment (PRJEB27564)")
    add_body(
        doc,
        "Across 131 baseline PRJEB27564 samples, DADA2 quality filtering retained 84.62% ± 2.70% of input reads (mean 75,207 filtered reads per sample; range 2,909–205,372). Sequence inference and bimera removal produced 7,501 ASVs, of which 5,353 (71.36%) resolved to 315 distinct genera under SILVA 138.2 (Table 4.1).",
    )

    tbl41_rows = [
        ["Kingdom", "7,501", "0", "100.00%"],
        ["Phylum", "7,485", "16", "99.79%"],
        ["Class", "7,476", "25", "99.67%"],
        ["Order", "7,432", "69", "99.08%"],
        ["Family", "6,762", "739", "90.15%"],
        ["Genus", "5,353", "2,148", "71.36%"],
    ]
    add_styled_table(
        doc,
        "Table 4.1: PRJEB27564 taxonomic assignment summary across SILVA 138.2 ranks (7,501 ASVs).",
        ["Taxonomic Rank", "ASVs Assigned", "ASVs Unassigned", "Assigned (%)"],
        tbl41_rows,
        col_widths=[1.6, 1.5, 1.6, 1.55],
    )

    add_figure(
        doc,
        os.path.join(FIG_DIR, "ASV_rarefaction_curves.png"),
        "Figure 4.1: ASV rarefaction curves across 131 baseline PRJEB27564 samples showing plateau stability at 20,000 reads.",
        width_in=5.3,
    )

    add_h2(doc, "4.1.2 Alpha and Beta Diversity Outcomes")
    add_body(
        doc,
        "At 20,000-read rarefaction (n = 126: 63 PD, 63 controls; Figure 4.1), none of the four alpha diversity metrics differed significantly between PD and controls after BH correction (Table 4.2, Figure 4.2). Pielou evenness showed only a nominal unadjusted difference (p = 0.0177, BH q = 0.0709), indicating preserved overall within-sample richness and evenness.",
    )

    tbl42_rows = [
        ["Observed ASVs", "332 (340.19)", "329 (332.75)", "+0.063", "0.5419", "0.5419"],
        ["Shannon", "4.187 (4.171)", "4.280 (4.274)", "-0.151", "0.1433", "0.1910"],
        ["Simpson (1 − D)", "0.963 (0.958)", "0.969 (0.964)", "-0.204", "0.0487", "0.0974"],
        ["Pielou Evenness", "0.728 (0.718)", "0.744 (0.741)", "-0.245", "0.0177", "0.0709"],
    ]
    add_styled_table(
        doc,
        "Table 4.2: PRJEB27564 alpha diversity statistical test summary at 20,000-read rarefaction (n = 126).",
        ["Index", "PD Median (Mean)", "Control Median (Mean)", "Rank-Biserial r", "Raw p-value", "BH q-value"],
        tbl42_rows,
        col_widths=[1.15, 1.25, 1.3, 0.85, 0.85, 0.85],
        font_pt=9.5,
    )

    add_figure(
        doc,
        os.path.join(FIG_DIR, "alpha_diversity_group_comparison.png"),
        "Figure 4.2: Alpha diversity group comparisons (Observed ASVs, Shannon, Simpson 1-D, and Pielou evenness) at 20,000 reads (n = 126).",
        width_in=5.5,
    )

    add_body(
        doc,
        "Genus-level Bray–Curtis beta diversity across all 131 samples revealed a statistically significant community shift (PERMANOVA R² = 0.0241, F = 3.1816, p = 0.0002; Figure 4.3) without dispersion bias (PERMDISP p = 0.5275). On the 128 date-complete samples (Figure 4.4), the PD effect remained significant after month adjustment (R² = 0.0215, p = 0.0016), quarter adjustment (R² = 0.0253, p = 0.0005), and within-month stratification (R² = 0.0249, p = 0.0003; Table 4.3), confirming a reproducible though small (~2.2%–2.5% variance explained) compositional separation.",
    )

    tbl43_rows = [
        ["Primary Bray–Curtis PERMANOVA", "131 (67 PD, 64 Ctrl)", "1", "0.0241", "3.1816", "0.0002"],
        ["Primary PERMDISP (dispersion)", "131 (67 PD, 64 Ctrl)", "1", "—", "0.4038", "0.5275"],
        ["Date-complete Unadjusted PERMANOVA", "128", "1", "0.0249", "3.2219", "0.0004"],
        ["Month-adjusted PERMANOVA (PD term)", "128", "1 (month=11)", "0.0215", "2.7823", "0.0016"],
        ["Quarter-adjusted PERMANOVA (PD term)", "128", "1 (quarter=3)", "0.0253", "3.2769", "0.0005"],
        ["Month-stratified PERMANOVA", "128", "1", "0.0249", "3.2219", "0.0003"],
    ]
    add_styled_table(
        doc,
        "Table 4.3: PRJEB27564 beta diversity PERMANOVA, PERMDISP, and collection-date sensitivity results.",
        ["Test / Model", "Samples", "Df", "R²", "F-statistic", "p-value"],
        tbl43_rows,
        col_widths=[2.15, 1.15, 0.85, 0.65, 0.75, 0.7],
        font_pt=9.5,
    )

    add_figure(
        doc,
        os.path.join(FIG_DIR, "Bray_Curtis_PCoA.png"),
        "Figure 4.3: Genus-level Bray–Curtis Principal Coordinates Analysis (PCoA) across 131 PRJEB27564 samples (PCoA1 = 10.37%, PCoA2 = 6.92%).",
        width_in=5.1,
    )
    add_figure(
        doc,
        os.path.join(FIG_DIR, "Bray_Curtis_PCoA_128_date_complete.png"),
        "Figure 4.4: Bray–Curtis PCoA across the 128 PRJEB27564 samples with complete collection dates (PCoA1 = 10.48%, PCoA2 = 6.98%).",
        width_in=5.1,
    )

    add_h1(doc, "4.2 Differential Abundance and Machine Learning Benchmark")
    add_h2(doc, "4.2.1 ANCOM-BC2 Compositional Differential Abundance")
    add_body(
        doc,
        "ANCOM-BC2 tested 157 prevalent genera and identified 49 nominally significant genera after BH correction (q < 0.05): 13 elevated in PD (led by Limosilactobacillus, 10.30× fold change, q = 5.87 × 10⁻⁷; Subdoligranulum, 3.01×, q = 2.18 × 10⁻⁵; UCG-008, 2.92×, q = 2.73 × 10⁻⁵) and 36 higher in controls (including Sellimonas, 0.28×; Segatella, 0.17×; Agathobacter, 0.30×, q = 0.0037; and Blautia, 0.53×, q = 0.0086). However, zero genera passed ANCOM-BC2's conservative pseudo-count sensitivity filter, and BH-adjusted Wilcoxon tests yielded zero significant genera, demonstrating that univariate 16S genus shifts are sensitive to compositional reference assumptions.",
    )

    add_h2(doc, "4.2.2 32-Configuration Machine Learning Benchmark and Consensus")
    add_h3(doc, "4.2.2.1 Cross-Validated AUROC and AUPRC Performance")
    add_body(
        doc,
        "Across all 32 configurations (10×10-fold repeated CV), Random Forest at 10% prevalence with CLR normalization (158 genera) achieved the highest mean repeat AUROC of 0.6775 ± 0.0215 (mean curve AUROC = 0.6894), followed closely by Ridge regression at 20% LOG (AUROC = 0.6766 ± 0.0140) and Elastic Net at 30% LOG (AUROC = 0.6697 ± 0.0244; highest mean repeat AUPRC = 0.6672 ± 0.0217; Table 4.4, Figures 4.5–4.6). These results confirm a genuine but modest disease signal unsuitable for standalone clinical diagnosis.",
    )

    tbl44_rows = [
        ["RandomForest", "10%", "log.clr", "158", "0.6775 ± 0.0215", "0.6404 ± 0.0206"],
        ["Ridge", "20%", "log.std", "133", "0.6766 ± 0.0140", "0.6487 ± 0.0205"],
        ["ElasticNet", "30%", "log.std", "115", "0.6697 ± 0.0244", "0.6672 ± 0.0217"],
        ["Ridge", "10%", "log.std", "158", "0.6696 ± 0.0118", "0.6506 ± 0.0151"],
        ["RandomForest", "5%", "log.std", "198", "0.6675 ± 0.0229", "0.6506 ± 0.0259"],
        ["Ridge", "10%", "log.clr", "158", "0.6658 ± 0.0125", "0.6500 ± 0.0214"],
        ["RandomForest", "10%", "log.std", "158", "0.6643 ± 0.0251", "0.6600 ± 0.0178"],
        ["RandomForest", "30%", "log.std", "115", "0.6642 ± 0.0280", "0.6554 ± 0.0286"],
    ]
    add_styled_table(
        doc,
        "Table 4.4: Top-ranked configurations from the 32-model 16S machine learning benchmark (10×10-fold CV, n = 131).",
        ["Algorithm", "Prev. Filter", "Norm.", "Genera", "Mean Repeat AUROC ± SD", "Mean Repeat AUPRC ± SD"],
        tbl44_rows,
        col_widths=[1.05, 0.75, 0.75, 0.65, 1.5, 1.55],
        font_pt=9.5,
    )

    add_figure(
        doc,
        os.path.join(FIG_DIR, "ML_AUROC_prevalence_comparison.png"),
        "Figure 4.5: Mean repeated 10-fold CV AUROC across 32 machine learning configurations (4 algorithms × 4 prevalence filters × 2 normalizations).",
        width_in=5.5,
    )
    add_figure(
        doc,
        os.path.join(FIG_DIR, "ML_AUPRC_prevalence_comparison.png"),
        "Figure 4.6: Mean repeated 10-fold CV AUPRC across 32 machine learning configurations.",
        width_in=5.5,
    )

    add_h3(doc, "4.2.2.2 Cross-Algorithm Feature Consensus (10% CLR)")
    add_body(
        doc,
        "Comparing feature selection across Random Forest, Elastic Net, and ANCOM-BC2 on the matched 10% CLR matrix (158 genera) identified 10 shared top-20 genera between Random Forest and Elastic Net (Figure 4.7, Table 4.5). Blautia (RF top-10 frequency 79%; EN rank 2, 98% selection; ANCOM-BC2 lfc = −0.631) and Agathobacter (RF top-10 frequency 77%; EN rank 7, 100% selection; ANCOM-BC2 lfc = −1.188) showed complete three-way alignment toward healthy controls, while Ruthenibacterium (RF rank 1, 81% top-10; EN rank 18; ANCOM-BC2 lfc = +0.693) showed three-way alignment toward PD.",
    )

    tbl45_rows = [
        [[("Ruthenibacterium", False, True)], "1 (81%)", "18 (97%)", "+0.0735", "+0.693 (q = 0.0272)", "PD-associated (aligned)"],
        [[("Blautia", False, True)], "4 (79%)", "2 (98%)", "-0.2270", "-0.631 (q = 0.0086)", "Control-associated (aligned)"],
        [[("Agathobacter", False, True)], "3 (77%)", "7 (100%)", "-0.1058", "-1.188 (q = 0.0037)", "Control-associated (aligned)"],
        [[("Bifidobacterium", False, True)], "7 (50%)", "9 (100%)", "+0.0902", "+0.621 (q = 0.1744)", "PD-associated (ML aligned)"],
        [[("Angelakisella", False, True)], "10 (35%)", "17 (100%)", "+0.0755", "-0.023 (q = 0.9334)", "PD in ML; null in ANCOM"],
        [[("Ligilactobacillus", False, True)], "11 (23%)", "6 (100%)", "+0.1266", "Not tested", "PD-associated in ML"],
        [[("UCG-008", False, True)], "13 (25%)", "16 (99%)", "-0.0766", "+1.072 (q = 2.7e-5)", "Discordant direction"],
        [[("Caproiciproducens", False, True)], "14 (27%)", "10 (99%)", "-0.0890", "+0.070 (q = 0.8516)", "Control in ML; null in ANCOM"],
        [[("Oscillospira", False, True)], "16 (22%)", "5 (100%)", "-0.1715", "-0.313 (q = 0.2902)", "Control-associated (aligned)"],
        [[("Colidextribacter", False, True)], "19 (15%)", "1 (100%)", "-0.3171", "-0.340 (q = 0.1829)", "Control-associated (aligned)"],
    ]
    add_styled_table(
        doc,
        "Table 4.5: Cross-algorithm consensus shared top-20 genera in the matched 10% CLR configuration (n = 131).",
        ["Genus", "RF Rank (Top-10%)", "EN Rank (Sel.%)", "EN Mean Coef", "ANCOM-BC2 lfc (q)", "Consensus Status"],
        tbl45_rows,
        col_widths=[1.15, 0.95, 0.9, 0.85, 1.25, 1.15],
        font_pt=9,
    )

    add_figure(
        doc,
        os.path.join(FIG_DIR, "RF_top20_importance_stability.png"),
        "Figure 4.7: Random Forest top-20 genus importance selection stability across 100 cross-validation models (10% CLR).",
        width_in=5.2,
    )

    add_h1(doc, "4.3 Shotgun Cohort Metadata Audit and Covariate Imbalances")
    add_body(
        doc,
        "Harmonizing BioSample XML metadata with Wallen et al.'s workbook verified 724 matched subjects (490 PD, 234 controls) with 100% completeness for disease status, age, sex, collection method (719 OMNIgene GUT, 5 swabs), and total sequencing depth (mean ~34.66M PD vs. ~35.21M controls; Figure 4.8). However, baseline balance checks revealed major confounding in constipation (44.44% PD vs. 11.56% controls, SMD = +0.735, p = 2.12 × 10⁻¹⁹), sex (36.73% female PD vs. 70.09% female controls, SMD = −0.703, p = 2.94 × 10⁻¹⁷), and age (68.66 vs. 65.82 years, SMD = +0.329, p = 4.84 × 10⁻⁵; Table 4.6).",
    )

    tbl46_rows = [
        ["Constipation (Y/N)", "693 (95.72%)", "44.44% (n=468)", "11.56% (n=225)", "+0.735", "2.12 × 10⁻¹⁹"],
        ["Sex (% Female)", "724 (100.0%)", "36.73% (n=490)", "70.09% (n=234)", "-0.703", "2.94 × 10⁻¹⁷"],
        ["Age at collection (mean yrs)", "724 (100.0%)", "68.66 (n=490)", "65.82 (n=234)", "+0.329", "4.84 × 10⁻⁵"],
        ["Alcohol consumption (Y/N)", "703 (97.10%)", "36.71% (n=474)", "51.09% (n=229)", "-0.295", "3.23 × 10⁻⁴"],
        ["Probiotic use (Y/N)", "694 (95.86%)", "11.94% (n=469)", "19.11% (n=225)", "-0.206", "0.0146"],
        ["BMI (mean kg/m²)", "720 (99.45%)", "27.97 (n=490)", "28.44 (n=230)", "-0.084", "0.8562"],
        ["Current antibiotics (Y/N)", "705 (97.38%)", "7.74% (n=478)", "6.61% (n=227)", "+0.043", "0.6463"],
        ["Total sequences (mean)", "724 (100.0%)", "34.66M (n=490)", "35.21M (n=234)", "-0.033", "0.3959"],
    ]
    add_styled_table(
        doc,
        "Table 4.6: PRJNA834801 clinical covariate completeness and baseline PD-vs-control balance audit (n = 724).",
        ["Covariate", "Complete (%)", "PD Value", "Control Value", "SMD", "p-value"],
        tbl46_rows,
        col_widths=[1.55, 0.95, 1.15, 1.15, 0.65, 0.8],
        font_pt=9.5,
    )

    add_figure(
        doc,
        os.path.join(FIG_DIR, "PRJNA834801_read_depth_boxplot.png"),
        "Figure 4.8: Sequencing read depth distribution across 724 PRJNA834801 shotgun metagenomic samples.",
        width_in=4.7,
    )

    add_h1(doc, "4.4 Shotgun Species, Pathway and KO Associations (MaAsLin2 M1 vs. M2)")
    add_h2(doc, "4.4.1 Effect of Age and Sex Adjustment Across Feature Layers")
    add_body(
        doc,
        "At ≥5% prevalence across all 724 subjects, MaAsLin2 tested 257 MetaPhlAn3 species, 407 MetaCyc pathways, and 4,679 KO groups (Table 4.7). Adding age and sex in Model M2 reduced significant pathways from 236 to 181 (168 shared) and reduced significant KOs from 1,673 to 1,079 under MaAsLin2 global BH (or 2,362 to 1,410 with 1,283 shared under PD-term-specific BH). Validation of M1 pathway estimates against Wallen et al.'s published statistics across all 407 pathways demonstrated exact reproducibility (maximum coefficient difference = 3.60 × 10⁻¹⁴).",
    )

    tbl47_rows = [
        ["MetaPhlAn3 Species", "257 (of 719)", "51 (38↑, 13↓)", "59 (35↑, 24↓)", "38 (26↑, 12↓)"],
        ["HUMAnN3 Pathways", "407 (of 511)", "236 (180↑, 56↓)", "181 (116↑, 65↓)", "168"],
        ["HUMAnN3 KOs (MaAsLin2 global BH)", "4,679 (of 8,528)", "1,673 (1,343↑, 330↓)", "1,079 (717↑, 362↓)", "—"],
        ["HUMAnN3 KOs (PD-term BH)", "4,679 (of 8,528)", "2,362 (1,959↑, 403↓)", "1,410 (990↑, 420↓)", "1,283"],
    ]
    add_styled_table(
        doc,
        "Table 4.7: Summary of MaAsLin2 differential abundance results across species, pathways, and KOs (M1 vs. M2, n = 724).",
        ["Feature Layer", "Tested (≥5% Prev.)", "M1 Sig. (q < 0.05)", "M2 Sig. (q < 0.05)", "Significant in Both"],
        tbl47_rows,
        col_widths=[1.75, 1.05, 1.25, 1.25, 0.95],
        font_pt=9.5,
    )

    add_h2(doc, "4.4.2 Robustly Altered Species in PRJNA834801")
    add_body(
        doc,
        "Exactly 38 bacterial species remained statistically significant at q < 0.05 in both M1 and M2 without directional reversal (26 enriched in PD, 12 depleted in PD; Figure 4.9, Table 4.8). PD-enriched taxa included Bifidobacterium dentium, Actinomyces oris, Clostridium leptum, Streptococcus mutans, and Ruthenibacterium lactatiformans, whereas PD-depleted taxa were dominated by SCFA-producing Firmicutes including Roseburia intestinalis, Fusicatenibacter saccharivorans, Anaerostipes hadrus, Blautia wexlerae, Eubacterium rectale, and Faecalibacterium prausnitzii.",
    )

    add_figure(
        doc,
        os.path.join(FIG_DIR, "wallen_robust_38_species_M2.png"),
        "Figure 4.9: 38 robustly PD-associated gut bacterial species in PRJNA834801 (q < 0.05 in both M1 and M2 MaAsLin2 models).",
        width_in=5.4,
    )

    tbl48_rows = [
        [[("Bifidobacterium dentium", False, True)], "+2.029", "2.10 × 10⁻⁶", "+2.118", "1.53 × 10⁻⁶", "Higher in PD"],
        [[("Actinomyces oris", False, True)], "+1.823", "9.79 × 10⁻⁸", "+1.850", "1.98 × 10⁻⁷", "Higher in PD"],
        [[("Clostridium leptum", False, True)], "+1.810", "3.52 × 10⁻⁶", "+1.825", "1.36 × 10⁻⁵", "Higher in PD"],
        [[("Streptococcus mutans", False, True)], "+1.636", "2.35 × 10⁻⁶", "+1.526", "3.70 × 10⁻⁵", "Higher in PD"],
        [[("Ruthenibacterium lactatiformans", False, True)], "+1.120", "7.27 × 10⁻⁶", "+1.282", "5.43 × 10⁻⁷", "Higher in PD"],
        [[("Roseburia intestinalis", False, True)], "-2.225", "4.62 × 10⁻⁴", "-2.573", "6.57 × 10⁻⁵", "Lower in PD"],
        [[("Fusicatenibacter saccharivorans", False, True)], "-1.827", "1.05 × 10⁻²", "-2.083", "3.44 × 10⁻³", "Lower in PD"],
        [[("Anaerostipes hadrus", False, True)], "-1.625", "5.81 × 10⁻³", "-1.950", "7.18 × 10⁻⁴", "Lower in PD"],
        [[("Blautia wexlerae", False, True)], "-1.929", "4.64 × 10⁻⁵", "-1.913", "1.31 × 10⁻⁴", "Lower in PD"],
        [[("Eubacterium rectale", False, True)], "-1.456", "3.28 × 10⁻²", "-1.857", "4.00 × 10⁻³", "Lower in PD"],
        [[("Faecalibacterium prausnitzii", False, True)], "-1.328", "1.05 × 10⁻²", "-1.717", "7.00 × 10⁻⁴", "Lower in PD"],
        [[("Blautia hansenii", False, True)], "-0.923", "4.13 × 10⁻²", "-0.942", "3.45 × 10⁻²", "Lower in PD"],
    ]
    add_styled_table(
        doc,
        "Table 4.8: Selected robust PD-associated species in PRJNA834801 (q < 0.05 in both M1 and M2).",
        ["Species", "M1 Coef", "M1 q-value", "M2 Coef", "M2 q-value", "Direction"],
        tbl48_rows,
        col_widths=[1.85, 0.75, 0.9, 0.75, 0.9, 1.1],
        font_pt=9.5,
    )

    add_h1(doc, "4.5 Genome-Scale Metabolic Modelling QC and Species Flux Contributions")
    add_body(
        doc,
        "Shadow-price coverage auditing across 724 matched subjects in Hensen and Thiele's (2025) resultFlux files showed a mean valid shadow-record rate of 92.72% ± 5.79%, with one sample (DP249, female, PD) exhibiting 0% valid shadow records. Reconciling sample IDs to the 654-sample GEM cohort (435 PD, 219 controls; excluding 5 swabs and incomplete clinical records) yielded 653 valid modelled subjects and 5,028,211 sample–species–reaction entries across 442 pan-species and 116 blood-circulation demand reactions (DM_*[bc]).",
    )
    add_body(
        doc,
        "Age- and sex-adjusted OLS regressions with HC3 standard errors (Table 4.9) showed highly significant reductions in predicted butyrate contributions (DM_but[bc]) in PD for Blautia wexlerae (n = 583; β = −1.123, SE = 0.192, HC3 p = 8.93 × 10⁻⁹, BH q = 2.68 × 10⁻⁸) and Faecalibacterium prausnitzii (n = 597; β = −1.078, SE = 0.213, HC3 p = 5.35 × 10⁻⁷, BH q = 8.03 × 10⁻⁷). In F. prausnitzii, male sex (β = +0.963, p = 1.26 × 10⁻⁵) and age (β = −0.023, p = 0.0275) also exerted independent effects. Conversely, Bifidobacterium adolescentis propionate contribution (DM_ppa[bc], n = 241) showed no significant PD effect (β = +0.423, SE = 0.447, HC3 p = 0.3448, BH q = 0.3448), though male sex showed a strong positive association (β = +2.454, p = 1.07 × 10⁻⁷).",
    )

    tbl49_rows = [
        [[("Blautia wexlerae", False, True)], "Butyrate (DM_but[bc])", "583", "-1.1230", "0.1924", "-5.84", "8.93 × 10⁻⁹", "2.68 × 10⁻⁸"],
        [[("Faecalibacterium prausnitzii", False, True)], "Butyrate (DM_but[bc])", "597", "-1.0775", "0.2126", "-5.07", "5.35 × 10⁻⁷", "8.03 × 10⁻⁷"],
        [[("Bifidobacterium adolescentis", False, True)], "Propionate (DM_ppa[bc])", "241", "+0.4229", "0.4467", "+0.95", "0.3448", "0.3448"],
    ]
    add_styled_table(
        doc,
        "Table 4.9: Hensen & Thiele (2025) HC3-adjusted species–SCFA flux-contribution regressions (654-sample cohort, 653 valid).",
        ["Pan-Species", "Target Reaction", "n", "PD β", "HC3 SE", "t", "HC3 p-value", "BH q-value"],
        tbl49_rows,
        col_widths=[1.45, 1.15, 0.4, 0.6, 0.6, 0.5, 0.78, 0.77],
        font_pt=9,
    )

    add_h1(doc, "4.6 Integrated HUMAnN3 Pathway and GEM SCFA Comparison")
    add_body(
        doc,
        "Across the 10 HUMAnN3 MetaCyc pathways annotated to butanoate or propanoate metabolism (Table 4.10), canonical fermentation-to-butanoate pathways (PWY-5676, CENTFERM-PWY, P163-PWY, PWY-5677) were non-significant in age- and sex-adjusted M2 (q = 0.140–0.515), whereas PWY-5088 (L-glutamate degradation VIII to propanoate) remained significantly elevated in PD in both M1 (β = +0.427, q = 0.0074) and M2 (β = +0.383, q = 0.0298; Figure 4.10). This contrast highlights that community-wide pathway gene abundance and species-resolved constraint-based flux capacity capture distinct aspects of SCFA metabolism.",
    )

    tbl410_rows = [
        ["PWY-5088: L-glutamate degradation VIII (to propanoate)", "+0.427", "0.0074", "+0.383", "0.0298"],
        ["ARGDEG-PWY: L-arginine, putrescine, and 4-aminobutanoate deg.", "+0.889", "0.0048", "+0.660", "0.0574"],
        ["PWY0-1277: 3-phenylpropanoate & 3-(3-hydroxyphenyl)propanoate deg.", "+0.664", "0.0121", "+0.549", "0.0615"],
        ["HCAMHPDEG-PWY: 3-phenylpropanoate deg. to 2-hydroxypentadienoate", "+0.764", "0.0135", "+0.600", "0.0820"],
        ["P163-PWY: L-lysine fermentation to acetate and butanoate", "+0.297", "0.2230", "+0.397", "0.1400"],
        ["PWY-5677: succinate fermentation to butanoate", "+0.072", "0.7989", "+0.308", "0.2461"],
        ["PWY-5676: acetyl-CoA fermentation to butanoate II", "-0.095", "0.2630", "-0.077", "0.4341"],
        ["CENTFERM-PWY: pyruvate fermentation to butanoate", "+0.185", "0.0959", "+0.083", "0.5152"],
        ["PWY-5022: 4-aminobutanoate degradation V", "+0.236", "0.1770", "+0.103", "0.6156"],
        ["P108-PWY: pyruvate fermentation to propanoate I", "+0.122", "0.3646", "+0.062", "0.7000"],
    ]
    add_styled_table(
        doc,
        "Table 4.10: HUMAnN3 short-chain fatty acid (SCFA) pathway associations in M1 and M2 (PRJNA834801, n = 724).",
        ["MetaCyc Pathway", "M1 Coef", "M1 q-value", "M2 Coef", "M2 q-value"],
        tbl410_rows,
        col_widths=[3.25, 0.75, 0.75, 0.75, 0.75],
        font_pt=9,
    )

    add_figure(
        doc,
        os.path.join(FIG_DIR, "integrated_HUMAnN_GEM_forest_plot.png"),
        "Figure 4.10: Integrated forest plot comparing HUMAnN3 PWY-5088 (M1 and M2) and HC3-adjusted GEM species-SCFA flux contributions.",
        width_in=5.4,
    )


def build_chapter_5(doc):
    add_chapter_heading(doc, "Chapter 5: Cross-Layer Integration, Discussion and Limitations", page_break=True)

    add_h1(doc, "5.1 Convergent Evidence: Depletion of Key Butyrate Producers")
    add_body(
        doc,
        "Integrating findings across the Finnish 16S cohort and the US shotgun cohort reveals consistent convergence around butyrate-producing Firmicutes (Table 5.1). In PRJEB27564 (16S), Blautia and Agathobacter were top-ranked consensus genera depleted in PD across Random Forest, Elastic Net, and ANCOM-BC2. In PRJNA834801 (shotgun), species-level MaAsLin2 modelling confirmed robust depletion of Blautia wexlerae, Blautia hansenii, Faecalibacterium prausnitzii, Roseburia intestinalis, Anaerostipes hadrus, Eubacterium rectale, and Fusicatenibacter saccharivorans after age and sex adjustment. Reanalysis of Hensen and Thiele's (2025) whole-body GEMs corroborated these taxonomic losses at the metabolic-constraint layer, demonstrating large HC3-adjusted reductions in predicted butyrate contributions from Blautia wexlerae and Faecalibacterium prausnitzii (q < 10⁻⁶).",
    )
    add_body(
        doc,
        "PD-enriched taxa also exhibited cross-cohort parallels: Ruthenibacterium ranked first in 16S Random Forest stability and was positive in Elastic Net and ANCOM-BC2, matching the robust enrichment of Ruthenibacterium lactatiformans in Wallen shotgun data (M2 β = +1.282, q = 5.43 × 10⁻⁷). Similarly, genus Bifidobacterium contributed positively to PD classification in 16S ML models, while Bifidobacterium dentium was strongly enriched in shotgun profiles (M2 β = +2.118, q = 1.53 × 10⁻⁶) even though Bifidobacterium adolescentis was null in both shotgun abundance (M2 q = 0.285) and GEM propionate flux contribution (q = 0.345)—underscoring species-level heterogeneity masked by genus-level 16S profiling.",
    )

    tbl51_rows = [
        [[("Blautia / B. wexlerae", False, True)], "Depleted in PD (RF rank 4, EN rank 2, ANCOM q=0.0086)", "Depleted (M2 β=-1.913, q=1.3e-4)", "PWY-5676/CENTFERM null in M2", "Reduced butyrate contrib. (β=-1.123, q=2.7e-8)", "Convergent depletion"],
        [[("Agathobacter / E. rectale", False, True)], "Depleted in PD (RF rank 3, EN rank 7, ANCOM q=0.0037)", "Depleted (M2 β=-1.857, q=4.0e-3)", "Butyrate ferm. pathways null in M2", "Not in targeted 3-species test", "Taxonomic convergence"],
        [[("Faecalibacterium prausnitzii", False, True)], "Not top-20 genus in 16S ML", "Depleted (M2 β=-1.717, q=7.0e-4)", "Butyrate ferm. pathways null in M2", "Reduced butyrate contrib. (β=-1.078, q=8.0e-7)", "Shotgun–GEM convergent"],
        [[("Bifidobacterium spp.", False, True)], "Genus PD-associated in 16S ML (RF 7, EN 9)", "B. dentium ↑ (q=1.5e-6); B. adolescentis null", "PWY-5088 propanoate ↑ (q=0.030)", "B. adolescentis propionate null (q=0.345)", "Species-specific divergence"],
        [[("Ruthenibacterium / R. lactatiformans", False, True)], "Enriched in PD (RF rank 1, EN 18, ANCOM q=0.027)", "Enriched (M2 β=+1.282, q=5.4e-7)", "Amino-acid/propanoate deg. ↑", "Not in targeted 3-species test", "Convergent PD enrichment"],
    ]
    add_styled_table(
        doc,
        "Table 5.1: Cross-layer evidence synthesis linking 16S, shotgun species, HUMAnN3 pathways, and GEM flux predictions.",
        ["Taxon / Axis", "16S (PRJEB27564)", "Shotgun Species (PRJNA834801 M2)", "HUMAnN3 Pathways (M2)", "GEM Flux Contrib. (HC3)", "Cross-Layer Verdict"],
        tbl51_rows,
        col_widths=[1.05, 1.15, 1.1, 0.95, 1.1, 0.9],
        font_pt=8.5,
    )

    add_h1(doc, "5.2 Divergent Evidence: Pathway Potential vs. GEM Flux Predictions")
    add_body(
        doc,
        "A major methodological takeaway is the divergence between community-level HUMAnN3 pathway abundance and species-resolved GEM flux predictions. While GEM modelling demonstrated substantial PD-associated deficits in Blautia wexlerae and Faecalibacterium prausnitzii butyrate contributions, community-wide HUMAnN3 butanoate fermentation pathways (PWY-5676, CENTFERM-PWY) were non-significant after age and sex adjustment, and L-glutamate degradation to propanoate (PWY-5088) was elevated in PD. This occurs because unstratified HUMAnN3 abundances aggregate functional gene counts across the entire community—where compensatory taxa can mask losses in key butyrate producers—whereas GEM contributions weight species abundance by constraint-based dual shadow prices across coupled host–microbiome metabolic networks.",
    )

    add_h1(doc, "5.3 Impact of Clinical Confounding (Age, Sex and Constipation)")
    add_body(
        doc,
        "Auditing PRJNA834801 revealed severe baseline confounding in constipation (SMD = +0.735), sex (SMD = −0.703), and age (SMD = +0.329). Adjusting for age and sex in MaAsLin2 M2 attenuated 55 pathway associations and 594 global-FDR KO associations, and revealed independent sex effects in Faecalibacterium prausnitzii and Bifidobacterium adolescentis GEM models. Constipation was intentionally retained as a documented sensitivity target rather than a forced fixed effect in primary M2/GEM models because 31 participants lacked constipation records and constipation may operate both as a confounder (slow transit) and as a prodromal manifestation of PD.",
    )

    add_h1(doc, "5.4 Methodological and Scientific Limitations")
    add_bullet(
        doc,
        "Absence of Paired Metabolomics:",
        "Neither cohort provides matched fecal or serum metabolomics; consequently, GEM shadow-price contributions represent computational capacity predictions rather than experimentally measured metabolite concentrations.",
    )
    add_bullet(
        doc,
        "Absence of External ML Validation:",
        "The 16S machine learning benchmark (top AUROC 0.6775) reflects internal repeated cross-validation on 131 samples and requires testing on an independent external 16S cohort.",
    )
    add_bullet(
        doc,
        "16S Resolution and Compositional Sensitivity:",
        "In PRJEB27564, 71.36% of ASVs resolved to genus level, and all 49 ANCOM-BC2 nominal genera failed conservative sensitivity checks.",
    )
    add_bullet(
        doc,
        "Targeted GEM Scope and Script Consolidation:",
        "HC3 GEM modelling focused on three prioritized species–SCFA pairs out of 442 pan-species and 116 demand reactions, and the Wallen/GEM interactive R analyses remain to be consolidated into standalone numbered pipeline scripts.",
    )


def build_chapter_6(doc):
    add_chapter_heading(doc, "Chapter 6: Conclusion and Future Work", page_break=True)

    add_h1(doc, "6.1 Summary of Major Contributions")
    add_body(
        doc,
        "This Minor Project established a reproducible, multi-layer bioinformatics pipeline integrating 16S rRNA profiling, machine learning, shotgun metagenomics, and published genome-scale metabolic modelling outputs across two independent PD cohorts:",
    )
    add_bullet(
        doc,
        "16S Profiling and ML Benchmarking (PRJEB27564):",
        "Processed 131 baseline stool samples into 7,501 ASVs (315 genera), demonstrated subtle but date-robust beta-diversity shifts (PERMANOVA R² = 0.0241, p = 0.0002), evaluated 32 ML configurations (peak AUROC 0.6775 ± 0.0215), and identified consensus depletion of Blautia and Agathobacter.",
    )
    add_bullet(
        doc,
        "Shotgun Metadata Auditing and MaAsLin2 Modelling (PRJNA834801):",
        "Reconciled 724 shotgun subjects against BioSample XML and author metadata, quantified severe constipation/sex/age imbalances, and identified 38 robust PD-associated species and 168 robust pathways resilient to age and sex adjustment.",
    )
    add_bullet(
        doc,
        "GEM Quality Control and Cross-Layer Integration:",
        "Audited Hensen and Thiele (2025) shadow-price outputs across 724 subjects, reconciled the 654-sample GEM cohort (653 valid), and demonstrated highly significant HC3-adjusted reductions in predicted butyrate contributions from Blautia wexlerae and Faecalibacterium prausnitzii alongside elevated HUMAnN3 glutamate-to-propanoate pathway abundance.",
    )

    add_h1(doc, "6.2 Planned Future Extensions")
    add_bullet(
        doc,
        "Constipation-Adjusted Sensitivity Models:",
        "Extend MaAsLin2 and HC3 GEM regressions with complete-case constipation and Bristol stool chart covariates to disentangle slow-transit confounding from PD-associated microbial signals.",
    )
    add_bullet(
        doc,
        "Comprehensive 116-Metabolite GEM Screen:",
        "Systematically evaluate all 116 blood-circulation demand reactions—including dopamine, serotonin, kynurenine, and bile acid metabolites indexed during shadow-price QC—with full FDR control across prevalent pan-species.",
    )
    add_bullet(
        doc,
        "External 16S ML Validation and Pipeline Script Archival:",
        "Evaluate the 16S ML models on an independent validation cohort (e.g., PRJNA601994) and formalize all Wallen and GEM R scripts into numbered, end-to-end reproducible scripts.",
    )


def build_references(doc):
    add_chapter_heading(doc, "References", page_break=True)
    refs = [
        "1. Aho, V. T. E., Pereira, P. A. B., Voutilainen, S., Paulin, L., Pekkonen, E., Auvinen, P., & Scheperjans, F. (2019). Gut microbiota in Parkinson's disease: Temporal stability and relations to disease progression. EBioMedicine, 44, 691–707. (ENA Accession: PRJEB27564).",
        "2. Wallen, Z. D., Demirkan, A., Twa, G., Cohen, G., Dean, M. N., Standaert, D. G., Sampson, T. R., & Payami, H. (2022). Metagenomics of Parkinson's disease implicates the gut microbiome in multiple disease mechanisms. Nature Communications, 13, 6958. (BioProject Accession: PRJNA834801).",
        "3. Hensen, T., & Thiele, I. (2025). Microbiome-personalised whole-body metabolic modelling in Parkinson's disease (AGORA2/APOLLO and muWBM outputs, Harvard Dataverse DOI: 10.7910/DVN/PUTXL9 & 10.7910/DVN/JAXTWY).",
        "4. Romano, S., Wirbel, J., Ansorge, R., Schudoma, C., Ducarmon, Q. R., Narbad, A., & Zeller, G. (2025). Machine learning-based meta-analysis reveals gut microbiome alterations associated with Parkinson's disease. Nature Communications.",
        "5. Braak, H., Rüb, U., Gai, W. P., & Del Tredici, K. (2003). Idiopathic Parkinson's disease: Possible routes by which vulnerable neuronal types may be subject to neuroinvasion by an unknown pathogen. Journal of Neural Transmission, 110(5), 517–536.",
        "6. Callahan, B. J., McMurdie, P. J., Rosen, M. J., Han, A. W., Johnson, A. J. A., & Holmes, S. P. (2016). DADA2: High-resolution sample inference from Illumina amplicon data. Nature Methods, 13(7), 581–583.",
        "7. Quast, C., Pruesse, E., Yilmaz, P., Gerken, J., Schweer, T., Yarza, P., Peplies, J., & Glöckner, F. O. (2013). The SILVA ribosomal RNA gene database project: Improved data processing and web-based tools. Nucleic Acids Research, 41(D1), D590–D596. (SILVA v138.2).",
        "8. Martin, M. (2011). Cutadapt removes adapter sequences from high-throughput sequencing reads. EMBnet.journal, 17(1), 10–12.",
        "9. Lin, H., & Peddada, S. D. (2024). Multigroup analysis of compositions of microbiomes with covariate adjustments and repeated measures (ANCOM-BC2). Nature Methods, 21, 83–91.",
        "10. Wirbel, J., Zych, K., Essex, M., Karcher, N., Kartal, E., Salazar, G., Bork, P., Sunagawa, S., & Zeller, G. (2021). Microbiome meta-analysis and cross-disease comparison enabled by the SIAMCAT machine learning toolbox. Genome Biology, 22, 93.",
        "11. Mallick, H., Rahnavard, A., McIver, L. J., Ma, S., Zhang, Y., Nguyen, L. H., Tickle, T. L., Weingart, G., Ren, B., Schwager, E. H., Chatterjee, S., Thompson, K. N., Wilkinson, J. E., Subramanian, A., Lu, Y., Waldron, L., Paulson, J. N., Franzosa, E. A., Bravo, H. C., & Huttenhower, C. (2021). Multivariable association discovery in population-scale meta-omics studies (MaAsLin2). PLOS Computational Biology, 17(11), e1009442.",
        "12. Beghini, F., McIver, L. J., Blanco-Míguez, A., Dubois, L., Asnicar, F., Maharjan, S., Mailyan, A., Manghi, P., Scholz, M., Thomas, A. M., Valles-Colomer, M., Weingart, G., Zhang, Y., Zolfo, M., Huttenhower, C., Franzosa, E. A., & Segata, N. (2021). Integrating taxonomic, functional, and strain-level profiling of diverse microbial communities with bioBakery 3. eLife, 10, e65088.",
        "13. Oksanen, J., Simpson, G. L., Blanchet, F. G., Kindt, R., Legendre, P., Minchin, P. R., O'Hara, R. B., Solymos, P., Stevens, M. H. H., Szoecs, E., Wagner, H., et al. (2024). vegan: Community Ecology Package (R package version 2.7.8).",
        "14. Zeileis, A. (2004). Econometric computing with HC and HAC covariance matrix estimators (sandwich R package). Journal of Statistical Software, 11(10), 1–17.",
    ]
    for ref in refs:
        add_body(doc, ref, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=6)


def main():
    page_map = load_page_map()
    doc = configure_document()
    build_front_matter(doc, page_map)
    build_chapter_1(doc)
    build_chapter_2(doc)
    build_chapter_3(doc)
    build_chapter_4(doc)
    build_chapter_5(doc)
    build_chapter_6(doc)
    build_references(doc)
    os.makedirs(os.path.dirname(OUT_DOCX), exist_ok=True)
    doc.save(OUT_DOCX)
    print(f"Successfully generated: {OUT_DOCX} (page_map entries: {len(page_map)})")


if __name__ == "__main__":
    main()
