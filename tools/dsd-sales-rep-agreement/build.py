# -*- coding: utf-8 -*-
"""
Build the Desert Sky Design Independent Sales Representative Agreement as a branded PDF,
in the same look as the client staging agreements (Document System contract v2.x,
CONTRACT-DESIGN-SPEC.md): cover photo edge to edge with the logo, framed lower half,
italic Playfair title; inside pages on Ivory with the thin Ink Frame, the wordmark
letterhead on a Brass hairline, Playfair 600 headings, Karla 10.5 pt body, brass clause
numbers in a margin column, "Confidential & Proprietary . Page X of Y" footer with an
initials line on every inside page except the signature page.

  python build.py --assets <folder> [--out out/] [--date "December 16, 2026"] [--draft]

<assets> must hold (all from Dropbox .../Desert Sky Design/Marketing/Document System/assets):
  Karla-Regular.ttf Karla-Medium.ttf Karla-Bold.ttf PlayfairDisplay-Regular.ttf
  PlayfairDisplay-SemiBold.ttf PlayfairDisplay-Italic.ttf   (fonts/complete/)
  logo.jpg   (logo/logo_current.jpg)      cover.jpg  (photos/contract-cover.jpg)

Needs: Chrome/Chromium 131+ (CSS @page margin boxes), PyMuPDF (pip install pymupdf).
Outputs <out>/DSD Independent Sales Representative Agreement - <name>.pdf and a page-image
folder for visual QC. Wording lives in agreement_content.py.
"""
import argparse, base64, html, os, re, shutil, subprocess, sys, tempfile
import fitz  # PyMuPDF
import agreement_content as C

M_TOP, M_SIDE, M_BOTTOM, FRAME_INSET = 1.25, 0.95, 1.05, 0.42
HEAD_GAP_PT = 16
GUTTER_IN = 0.48
IVORY_RGB = (0xF8 / 255, 0xF3 / 255, 0xE8 / 255)
FOOTER_CONF = "Confidential & Proprietary"
FOOTER_INIT = "Representative Initials"


def esc(s):
    return html.escape(s, quote=False)


def rich(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(s))


def font_face(assets, fam, fname, weight, style="normal"):
    b64 = base64.b64encode(open(os.path.join(assets, fname), "rb").read()).decode()
    return (f"@font-face{{font-family:'{fam}';font-weight:{weight};font-style:{style};"
            f"src:url(data:font/ttf;base64,{b64}) format('truetype');}}")


def img(path):
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else ext
    return f"data:image/{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


def cover_title_pt(assets, text, max_w_in=7.0, start=28.0):
    """One line, always (design standard v3.4): measure, shrink only if needed."""
    f = fitz.Font(fontfile=os.path.join(assets, "PlayfairDisplay-Italic.ttf"))
    pt = start
    while f.text_length(text, fontsize=pt) > max_w_in * 72 and pt > 14:
        pt -= 0.5
    return pt


def table_html(head, rows, cls=""):
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="t {cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def sig_html(date_label):
    def row(label, value="", line=True):
        v = f'<span class="sig-val">{esc(value)}</span>' if value else ""
        cls = "sig-line" if line else "sig-plain"
        return f'<div class="sig-row"><span>{label}</span><span class="{cls}">{v}</span></div>'
    left = ('<div class="sig-col"><div class="sig-head">DESERT SKY DESIGN AZ, LLC</div>'
            '<div class="sig-row by"><span>By:</span><span class="sig-line"></span></div>'
            + row("Name:", "Kyle Breischaft", False) + row("Title:", "Partner, Business Affairs", False)
            + row("Date:") + row("Email:", "kyle@desertskydesignaz.com", False) + "</div>")
    right = ('<div class="sig-col"><div class="sig-head">REPRESENTATIVE</div>'
             '<div class="sig-row by"><span>Signature:</span><span class="sig-line"></span></div>'
             + row("Printed Name:", C.REP_NAME, False) + row("Date:")
             + row("Email:") + row("Phone:") + "</div>")
    return f'<p class="witness">IN WITNESS WHEREOF, the Parties have signed this Agreement on the dates below.</p><div class="sig-block">{left}{right}</div>'


def receipt_html():
    return ('<div class="sig-block receipt"><div class="sig-col">'
            '<div class="sig-row by"><span>Signature:</span><span class="sig-line"></span></div>'
            f'<div class="sig-row"><span>Printed Name:</span><span class="sig-plain"><span class="sig-val">{esc(C.REP_NAME)}</span></span></div>'
            '<div class="sig-row"><span>Date received:</span><span class="sig-line"></span></div>'
            '</div><div class="sig-col"></div></div>')


def body_html():
    out = []
    for b in C.BLOCKS:
        k = b[0]
        if k == "h3":
            cls = ' class="newpage"' if b[1].endswith("Execution") else ""
            out.append(f"<h3{cls}>{esc(b[1])}</h3>")
        elif k == "p":
            out.append(f"<p>{rich(b[1])}</p>")
        elif k == "cl":
            _, num, title, text = b
            t = f"<b>{esc(title)}</b> " if title else ""
            out.append(f'<p class="cl"><span class="cn">{esc(num)}</span>{t}{rich(text)}</p>')
        elif k == "ul":
            out.append('<ul class="terms-list">' + "".join(f"<li>{rich(x)}</li>" for x in b[1]) + "</ul>")
        elif k == "table":
            _, head, src = b
            if isinstance(src, list):
                out.append(table_html(head, src, "decl"))
                continue
            rows = (C.tier_rows() if src == "TIERS" else C.example_rows() if src == "EXAMPLES"
                    else [[""] * len(head) for _ in range(8)])
            out.append(table_html(head, rows, "blank" if src.startswith("BLANK") else ""))
        elif k == "initials":
            out.append(f'<div class="ack"><p>{rich(b[1])}</p><div class="ack-init">Representative initials'
                       '<span class="ack-line"></span></div></div>')
        elif k == "exhibit":
            out.append(f'<section class="exhibit"><div class="ex-label">{esc(b[1])}</div><h2>{esc(b[2])}</h2></section>')
        elif k == "sig":
            out.append(sig_html(""))
        elif k == "receipt":
            out.append(receipt_html())
        else:
            raise ValueError(k)
    return "".join(out)


def page_html(assets, date_value, draft):
    faces = "".join([
        font_face(assets, "Karla", "Karla-Regular.ttf", 400), font_face(assets, "Karla", "Karla-Medium.ttf", 500),
        font_face(assets, "Karla", "Karla-Bold.ttf", 700),
        font_face(assets, "Playfair Display", "PlayfairDisplay-Regular.ttf", 400),
        font_face(assets, "Playfair Display", "PlayfairDisplay-SemiBold.ttf", 600),
        font_face(assets, "Playfair Display", "PlayfairDisplay-Italic.ttf", 400, "italic"),
    ])
    title_pt = cover_title_pt(assets, C.TITLE)
    mb = "font-family:'Karla';font-weight:500;font-size:6.8pt;letter-spacing:.2em;text-transform:uppercase;color:#9B948A;"
    lh_right = esc(C.REP_NAME) + "\\A Independent Sales Representative"
    facts = (("Prepared for", C.REP_NAME), ("Agreement date", date_value), ("Term", "Ongoing"))
    facts_html = "".join(f"<div><div class='k'>{esc(k)}</div><div class='v'>{esc(v)}</div></div>" for k, v in facts)
    kicker = "<div class='cv-kicker'>Draft for review</div>" if draft else ""
    cover = (f"<section class='cover'><div class='cv-photo'><img src='{img(os.path.join(assets, 'cover.jpg'))}'></div>"
             f"<img class='cv-logo' src='{img(os.path.join(assets, 'logo.jpg'))}'><div class='cv-frame'></div>"
             f"<div class='cv-band'>{kicker}<div class='cv-title'>{esc(C.TITLE)}</div>"
             "<div class='cv-addr'>Home Staging Sales \u00b7 Independent Contractor</div>"
             f"<div class='cv-rule'></div><div class='cv-facts'>{facts_html}</div></div>"
             "<div class='cv-wm'>DESERT SKY DESIGN</div></section>")
    css = f"""
@page{{size:Letter;margin:{M_TOP}in {M_SIDE}in {M_BOTTOM}in {M_SIDE}in;background:#F8F3E8;
  @top-left{{content:'DESERT SKY DESIGN';font-family:'Playfair Display';font-weight:600;font-size:9.5pt;letter-spacing:.3em;
    color:#101010;vertical-align:bottom;padding-bottom:6pt;border-bottom:1px solid #B49B68;margin-bottom:{HEAD_GAP_PT}pt;}}
  @top-right{{content:'{lh_right}';white-space:pre;text-align:right;line-height:1.7;{mb}vertical-align:bottom;padding-bottom:6pt;border-bottom:1px solid #B49B68;margin-bottom:{HEAD_GAP_PT}pt;}}
  @bottom-center{{content:'{FOOTER_CONF} \\00B7  Page ' counter(page) ' of ' counter(pages);
    white-space:pre;text-align:center;line-height:1.9;{mb}vertical-align:top;padding-top:12pt;}}
}}
@page:first{{margin:0;@top-left{{content:none;border:none;}}@top-right{{content:none;border:none;}}@bottom-center{{content:none;}}}}
:root{{--ivory:#F8F3E8;--graphite:#3A3733;--ink:#101010;--stone:#9B948A;--brass:#B49B68;--bone:#E8E2D6;}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#F8F3E8;}}
body{{margin:0;font-family:'Karla',sans-serif;font-size:10.5pt;line-height:1.5;color:var(--graphite);}}
b{{font-weight:700;color:var(--ink);}}
p{{margin:0 0 7pt;break-inside:avoid;page-break-inside:avoid;}}
.cover{{position:relative;width:8.5in;height:11in;overflow:hidden;background:#F8F3E8;break-after:page;page-break-after:always;}}
.cv-photo{{position:absolute;left:0;right:0;top:0;height:5.667in;overflow:hidden;}}
.cv-photo img{{width:100%;height:100%;object-fit:cover;display:block;}}
.cv-logo{{position:absolute;left:0.55in;top:0.5in;width:1.2in;height:1.2in;}}
.cv-frame{{position:absolute;left:0.42in;right:0.42in;top:6.0in;bottom:0.42in;border:1px solid var(--ink);}}
.cv-band{{position:absolute;left:0.72in;right:0.72in;top:6.35in;bottom:1.25in;display:flex;flex-direction:column;
  justify-content:center;text-align:center;}}
.cv-kicker{{font-family:'Karla';font-weight:500;font-size:7.5pt;letter-spacing:.24em;text-transform:uppercase;color:var(--brass);margin-bottom:12pt;}}
.cv-title{{font-family:'Playfair Display';font-style:italic;font-weight:400;font-size:{title_pt}pt;line-height:1.15;color:var(--ink);white-space:nowrap;}}
.cv-addr{{font-family:'Playfair Display';font-weight:400;font-size:15pt;color:var(--graphite);margin-top:10pt;}}
.cv-rule{{width:64px;border-top:1px solid var(--brass);margin:22pt auto 22pt;}}
.cv-facts{{display:flex;}}
.cv-facts>div{{flex:1;padding:2pt 0;border-left:1px solid var(--bone);}}
.cv-facts>div:first-child{{border-left:none;}}
.cv-facts .k{{font-family:'Karla';font-weight:500;font-size:7.5pt;letter-spacing:.24em;text-transform:uppercase;color:var(--stone);margin-bottom:4pt;}}
.cv-facts .v{{font-family:'Karla';font-size:11pt;color:var(--ink);}}
.cv-wm{{position:absolute;left:0.72in;right:0.72in;bottom:0.72in;border-top:1px solid var(--brass);padding-top:9pt;text-align:center;
  font-family:'Playfair Display';font-weight:600;font-size:11pt;letter-spacing:.32em;color:var(--ink);}}
h1.doc-title{{font-family:'Playfair Display';font-weight:600;font-size:15pt;color:var(--ink);text-align:center;margin:10pt 0 16pt;}}
h3{{font-family:'Playfair Display';font-weight:600;font-size:15pt;color:var(--ink);margin:16pt 0 6pt;padding-top:9pt;
   border-top:1px solid var(--bone);break-after:avoid;page-break-after:avoid;}}
h3+p,h3+table{{break-before:avoid;}}
.body p,.body ul.terms-list,.body table.t,.body .ack{{margin-left:{GUTTER_IN}in;}}
p.cl{{text-indent:-{GUTTER_IN}in;}}
.cn{{display:inline-block;width:{GUTTER_IN}in;text-indent:0;font-family:'Karla';font-weight:500;font-size:9.5pt;color:var(--brass);}}
p.cl:has(+ul){{break-after:avoid;}}
ul.terms-list{{margin:2pt 0 9pt 0.2in;padding-left:0.15in;break-before:avoid;break-inside:avoid;}}
.body ul.terms-list{{margin-left:{GUTTER_IN + 0.2}in;}}
ul.terms-list li{{margin:0 0 2pt;line-height:1.5;break-inside:avoid;}}
table.t{{width:calc(100% - {GUTTER_IN}in);border-collapse:collapse;margin-top:4pt;margin-bottom:12pt;break-inside:avoid;font-size:10pt;}}
table.t th{{font-family:'Karla';font-weight:500;font-size:7.5pt;letter-spacing:.2em;text-transform:uppercase;color:var(--stone);
  text-align:left;padding:4pt 8pt 5pt 0;border-bottom:1px solid var(--brass);}}
table.t td{{padding:5pt 8pt 5pt 0;border-bottom:1px solid var(--bone);color:var(--graphite);}}
table.t td:not(:first-child),table.t th:not(:first-child){{text-align:right;}}
table.t.blank td{{height:20pt;}}
table.t.blank td:not(:first-child),table.t.blank th:not(:first-child){{text-align:left;}}
.ack{{border-left:1px solid var(--brass);padding:2pt 0 2pt 12pt;margin-top:6pt;margin-bottom:10pt;break-inside:avoid;}}
.body .ack p{{margin-left:0;font-style:normal;}}
.ack-init{{display:flex;justify-content:flex-end;align-items:flex-end;gap:8pt;font-family:'Karla';font-weight:500;font-size:7.5pt;
  letter-spacing:.2em;text-transform:uppercase;color:var(--stone);margin-top:6pt;}}
.ack-line{{display:inline-block;width:1.1in;border-bottom:1px solid var(--graphite);height:16pt;}}
p.witness{{margin-left:0 !important;border-top:1px solid var(--brass);padding-top:14pt;margin-top:22pt;break-after:avoid;}}
.sig-block{{display:flex;gap:0.5in;margin-top:20pt;break-inside:avoid;page-break-inside:avoid;}}
.sig-col{{flex:1;}}
.sig-head{{font-family:'Karla';font-weight:700;color:var(--ink);margin-bottom:4pt;}}
.sig-row{{display:flex;align-items:flex-end;gap:6pt;margin:0 0 8pt;height:24pt;white-space:nowrap;}}
.sig-line{{flex:1;border-bottom:1px solid var(--graphite);height:24pt;position:relative;}}
.sig-plain{{flex:1;height:24pt;position:relative;}}
.sig-val{{position:absolute;left:2pt;bottom:0;color:var(--ink);}}
.sig-row.by{{height:40pt;}} .sig-row.by .sig-line{{height:40pt;}}
.exhibit{{break-before:page;page-break-before:always;padding-top:10pt;}}
.ex-label{{font-family:'Karla';font-weight:700;font-size:10pt;color:var(--brass);margin-bottom:2pt;}}
.exhibit h2{{font-family:'Playfair Display';font-weight:600;font-size:17pt;color:var(--ink);margin:2pt 0 12pt;line-height:1.25;}}
.receipt{{margin-top:24pt;}}
.exhibit ~ table.t td{{padding:3.5pt 8pt 3.5pt 0;}}
.exhibit ~ table.t{{margin-bottom:8pt;}}
table.t.decl{{break-inside:auto;}}
h3.newpage{{break-before:page;}}
table.t.decl td{{font-size:9.5pt;vertical-align:bottom;}}
table.t.decl td:last-child{{width:1in;white-space:nowrap;color:var(--stone);}}
table.t.decl tr{{break-inside:avoid;}}
"""
    body = (cover + f'<div class="body"><h1 class="doc-title">DESERT SKY DESIGN AZ, LLC<br>'
            f'{esc(C.TITLE.upper())}</h1>' + body_html() + "</div>")
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{faces}{css}</style></head><body>{body}</body></html>"


def find_browser():
    for c in [os.environ.get("DSD_BROWSER", ""), "/opt/pw-browsers/chromium", "/usr/bin/chromium",
              "/usr/bin/google-chrome", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]:
        if c and os.path.exists(c):
            return c
    sys.exit("ERROR: Chrome/Chromium not found (set DSD_BROWSER).")


def print_pdf(html_path, raw_pdf):
    udd = tempfile.mkdtemp(prefix="dsd_chrome_")
    subprocess.run([find_browser(), "--headless=new", "--no-sandbox", "--disable-gpu", "--no-first-run",
                    "--user-data-dir=" + udd, "--no-pdf-header-footer", "--print-to-pdf=" + raw_pdf,
                    "file://" + os.path.abspath(html_path)], check=False,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.rmtree(udd, ignore_errors=True)
    if not os.path.exists(raw_pdf):
        sys.exit("ERROR: the browser did not produce a PDF.")


def finish(raw, out_pdf, assets):
    """Ink Frame on every inside page; paint out a divider that lands at a page top;
    'Representative Initials' line on every inside page except the signature page and
    the receipt page (both carry a full signature)."""
    d = fitz.open(raw)
    font = fitz.Font(fontfile=os.path.join(assets, "Karla-Regular.ttf"))
    stone, ink = (0.608, 0.580, 0.541), (0.063, 0.063, 0.063)
    for i, pg in enumerate(d):
        if i == 0:
            continue
        pg.wrap_contents()
        W_, H_ = pg.rect.width, pg.rect.height
        m = FRAME_INSET * 72
        pg.draw_rect(fitz.Rect(m, m, W_ - m, H_ - m), color=ink, width=0.6)
        top = M_TOP * 72
        for dr in pg.get_drawings():
            r, col = dr["rect"], dr.get("color") or dr.get("fill")
            bone = col and abs(col[0] - 0.910) < 0.02 and abs(col[1] - 0.886) < 0.02
            if bone and r.height < 2 and r.width > 200 and top - 3 < r.y0 < top + 20:
                pg.draw_rect(fitz.Rect(r.x0 - 1, r.y0 - 1, r.x1 + 1, r.y1 + 1), color=None, fill=IVORY_RGB, width=0)
        txt = pg.get_text()
        if "Printed Name:" in txt:
            continue
        x_end = W_ - M_SIDE * 72
        x_start = x_end - 54
        y = 737.2 * H_ / 792
        lw = font.text_length(FOOTER_INIT, fontsize=7)
        tw = fitz.TextWriter(pg.rect)
        tw.append((x_start - lw - 6, y), FOOTER_INIT, font=font, fontsize=7)
        tw.write_text(pg, color=stone)
        pg.draw_line((x_start, y + 1.5), (x_end, y + 1.5), color=stone, width=0.5)
    d.save(out_pdf, garbage=3, deflate=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", required=True)
    ap.add_argument("--out", default="out")
    ap.add_argument("--date", default="Upon signature")
    ap.add_argument("--draft", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    name = f"DSD Independent Sales Representative Agreement - {C.REP_NAME}" + (" (DRAFT)" if a.draft else "")
    h = os.path.join(a.out, name + ".html")
    open(h, "w", encoding="utf-8").write(page_html(a.assets, a.date, a.draft))
    raw = os.path.join(a.out, "_raw.pdf")
    print_pdf(h, raw)
    pdf = os.path.join(a.out, name + ".pdf")
    finish(raw, pdf, a.assets)
    os.remove(raw)
    # page images for visual QC
    qc = os.path.join(a.out, "qc-pages")
    shutil.rmtree(qc, ignore_errors=True)
    os.makedirs(qc)
    d = fitz.open(pdf)
    for i, pg in enumerate(d):
        pg.get_pixmap(dpi=80).save(os.path.join(qc, f"p{i + 1:02d}.png"))
    print(f"PDF: {pdf}  pages: {len(d)}")


if __name__ == "__main__":
    main()
