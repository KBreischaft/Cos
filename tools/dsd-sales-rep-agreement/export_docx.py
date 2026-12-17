# -*- coding: utf-8 -*-
"""Editable Word copy of the agreement (plain, for redlines). The branded PDF from
build.py is the signing copy. Usage: python export_docx.py [--out out/]"""
import argparse, os, re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
import agreement_content as C

INK, GRAPHITE, BRASS = RGBColor(0x10, 0x10, 0x10), RGBColor(0x3A, 0x37, 0x33), RGBColor(0xB4, 0x9B, 0x68)


def runs(p, text, bold_all=False):
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        r = p.add_run(part)
        r.bold = bold_all or i % 2 == 1


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="out"); a = ap.parse_args()
    d = Document()
    st = d.styles["Normal"]; st.font.name = "Karla"; st.font.size = Pt(10.5); st.font.color.rgb = GRAPHITE
    for s in d.sections:
        s.left_margin = s.right_margin = Inches(1); s.top_margin = s.bottom_margin = Inches(0.9)
    h = d.add_paragraph(); h.alignment = 1
    r = h.add_run("DESERT SKY DESIGN AZ, LLC\n" + C.TITLE.upper()); r.bold = True; r.font.name = "Playfair Display"; r.font.size = Pt(14); r.font.color.rgb = INK
    for b in C.BLOCKS:
        k = b[0]
        if k == "h3":
            p = d.add_paragraph(); p.paragraph_format.space_before = Pt(12); p.paragraph_format.keep_with_next = True
            r = p.add_run(b[1]); r.bold = True; r.font.name = "Playfair Display"; r.font.size = Pt(13); r.font.color.rgb = INK
        elif k == "p":
            runs(d.add_paragraph(), b[1])
        elif k == "cl":
            p = d.add_paragraph(); p.paragraph_format.left_indent = Inches(0.45); p.paragraph_format.first_line_indent = Inches(-0.45)
            r = p.add_run(b[1] + "\t"); r.font.color.rgb = BRASS
            if b[2]:
                p.add_run(b[2] + " ").bold = True
            runs(p, b[3])
        elif k == "ul":
            for x in b[1]:
                p = d.add_paragraph(style="List Bullet"); p.paragraph_format.left_indent = Inches(0.8); runs(p, x)
        elif k == "table":
            _, head, src = b
            rows = (src if isinstance(src, list) else C.tier_rows() if src == "TIERS"
                    else C.example_rows() if src == "EXAMPLES" else [[""] * len(head)] * 8)
            t = d.add_table(rows=1, cols=len(head)); t.style = "Table Grid"
            for i, x in enumerate(head):
                t.rows[0].cells[i].text = x; t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
            for row in rows:
                cells = t.add_row().cells
                for i, x in enumerate(row):
                    cells[i].text = x
            d.add_paragraph()
        elif k == "initials":
            runs(d.add_paragraph(), b[1])
            p = d.add_paragraph("Representative initials: __________"); p.alignment = 2
        elif k == "exhibit":
            d.add_page_break()
            p = d.add_paragraph(); r = p.add_run(b[1]); r.bold = True; r.font.color.rgb = BRASS
            p = d.add_paragraph(); r = p.add_run(b[2]); r.bold = True; r.font.name = "Playfair Display"; r.font.size = Pt(15)
        elif k == "sig":
            d.add_paragraph("IN WITNESS WHEREOF, the Parties have signed this Agreement on the dates below.")
            t = d.add_table(rows=1, cols=2)
            t.rows[0].cells[0].text = ("DESERT SKY DESIGN AZ, LLC\n\nBy: ______________________________\nName: Kyle Breischaft\n"
                                       "Title: Partner, Business Affairs\nDate: ____________________________\nEmail: kyle@desertskydesignaz.com")
            t.rows[0].cells[1].text = (f"REPRESENTATIVE\n\nSignature: _________________________\nPrinted Name: {C.REP_NAME}\n"
                                       "Date: ____________________________\nEmail: ___________________________\nPhone: ___________________________")
        elif k == "receipt":
            d.add_paragraph(f"\nSignature: _________________________\nPrinted Name: {C.REP_NAME}\nDate received: ______________________")
    os.makedirs(a.out, exist_ok=True)
    out = os.path.join(a.out, f"DSD Independent Sales Representative Agreement - {C.REP_NAME} (DRAFT, editable).docx")
    d.save(out); print("DOCX:", out)


if __name__ == "__main__":
    main()
