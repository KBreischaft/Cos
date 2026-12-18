"""
Desert Sky Design: internal compensation overview for the independent sales rep.

Page 1: Julie's proposal vs. Kyle's plan, side by side at DSD price points, plus the
Preview (Consultation Fee) and Agent Presentation fees.
Page 2: paths to $4,000 a month under Kyle's plan, sales only and with $30/hour
operations work (staging, supervision, destaging, prep).

Kyle's plan (tiers, fees) is read from agreement_content.py so the sheet always matches
the agreement. Julie's tiers and the scenarios are defined below; edit them and rerun:

  python comp_sheet.py --assets <folder with fonts> [--out out/] [--date "Dec 18, 2026"]
"""
import argparse, os, sys, tempfile
import fitz
import agreement_content as C
from build import esc, font_face, print_pdf, IVORY_RGB

# Julie's proposal (email "Michelle's proposal discussion", Dec 15, 2026). No Preview or
# presentation fee. Rate applies to the whole contract value.
JULIE = [(0, 2999.99, .05, "Under $3,000"), (3000, 5999.99, .06, "$3,000 to $5,999"),
         (6000, 9999.99, .08, "$6,000 to $9,999"), (10000, 19999.99, .10, "$10,000 to $19,999"),
         (20000, None, .12, "$20,000 and above")]
PRICE_POINTS = [5750, 6750, 7750, 8750, 9750, 10750, 11750, 12750, 13750, 14750, 15750, 16750, 20750]
HOURLY = 30
DSD_2024_STAGING_MONTHLY = 309920 / 12   # 2024 P&L staging income, monthly average

# Sales-only scenarios: (name, [(deals, price)], previews, presentations, note)
SALES = [
    ("A. Steady volume", [(3, 9750)], 3, 6, "~1.5 presentations/week"),
    ("B. Bigger jobs", [(2, 11750)], 3, 7, "~1.5 presentations/week"),
    ("C. One big job", [(1, 16750)], 2, 4, "one 20% job carries it"),
    ("D. Today's pace", [(2, 7750)], 4, 8, "~2 presentations/week; short"),
]
# Sales + hourly operations work: (name, [(deals, price)], previews, presentations, hours, note)
MIXED = [
    ("E. Ops-led", [], 2, 4, 109, "~25 ops hrs/week"),
    ("F. Light sales + ops", [(1, 7750)], 2, 6, 82, "~19 ops hrs/week"),
    ("G. Balanced", [(2, 9750)], 2, 6, 38, "~9 ops hrs/week"),
    ("H. Today's pace + ops", [(2, 7750)], 4, 8, 44, "D plus ~10 hrs/week"),
]


def rate(tiers, fee):
    for lo, hi, r, _ in tiers:
        if fee >= lo and (hi is None or fee <= hi):
            return r


def m(n):
    return C.money(n)


def pct(r):
    return f"{r * 100:g}%"


def calc(deals, previews, pres, hours=0):
    comm = sum(n * p * C.rate_for(p) for n, p in deals)
    rev = sum(n * p for n, p in deals)
    fees = previews * C.CONSULT_FEE + pres * C.PRESENTATION_FEE
    wages = hours * HOURLY
    return comm, fees, wages, comm + fees + wages, rev


def deals_txt(deals):
    return " + ".join(f"{n} × {m(p)}" for n, p in deals) or "none"


def table(head, rows, cls=""):
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    tr = "".join("<tr" + (' class="em"' if r[0].startswith("!") else "") + ">"
                 + "".join(f"<td>{c.lstrip('!') if i == 0 else c}</td>" for i, c in enumerate(r)) + "</tr>"
                 for r in rows)
    return f'<table class="t {cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def page1():
    jt = table(["Contract value", "Rate"], [[esc(l), pct(r)] for _, _, r, l in JULIE])
    kt = table(["Initial staging fee", "Rate"], [[esc(l), pct(r)] for _, _, r, l in C.TIERS])
    rows = []
    for p in PRICE_POINTS:
        jr, kr = rate(JULIE, p), C.rate_for(p)
        diff = p * kr - p * jr
        sign = "+" if diff > 0 else "−" if diff < 0 else ""
        rows.append([m(p), pct(jr), m(p * jr), pct(kr), m(p * kr), f"{sign}{m(abs(diff))}" if diff else "same"])
    pp = table(["Price", "Julie rate", "Julie pays", "Kyle rate", "Kyle pays", "Kyle vs. Julie"], rows, "num")
    return f"""
<section class="page">
  <div class="kicker">Internal · Confidential</div>
  <h1>Sales Representative Compensation Overview</h1>
  <p class="sub">Julie's proposal compared with Kyle's plan, as written in the draft agreement.</p>

  <h2>1. Commission tiers</h2>
  <p class="note">Both plans apply the tier rate to the whole contract, not just the amount above the threshold.
  Kyle's thresholds sit at $X,500 so standard $X,750 prices land inside a tier, never just below one.</p>
  <div class="two">
    <div><div class="lbl">Julie's proposal</div>{jt}</div>
    <div><div class="lbl">Kyle's plan</div>{kt}</div>
  </div>

  <h2>2. Commission at DSD price points</h2>
  {pp}
  <p class="note">Commission only. "+" means Kyle's plan pays more. The $5,000 minimum applies under Kyle's plan;
  lower fees need approval and pay 5%.</p>

  <h2>3. Activity fees</h2>
  <div class="two boxes">
    <div class="box">
      <div class="lbl">Preview (Consultation Fee)</div>
      <div class="fee">{m(C.CONSULT_FEE)} <span>per completed Preview</span></div>
      <p><b>Definition.</b> The necessary calls and meetings with the prospective client (homeowner, seller, buyer or
      their agent), going to the residence, and completing the preview in DSD Studio (or an approved process):
      measurements, plus photos and videos of all areas inside and outside.</p>
      <p><b>Paid when</b> the client or agent is not a House Account (or DSD assigned the Preview on a House
      Account in advance), the Preview was logged in the CRM beforehand,
      the full Preview is uploaded within 1 business day, and no Preview fee was paid on that property in the prior
      12 months.</p>
      <p><b>Covers</b> all time, travel and travel costs. Paid whether or not the client signs. A commission does not
      require a Preview. <b>Julie's proposal:</b> no fee.</p>
    </div>
    <div class="box">
      <div class="lbl">Agent presentation / lunch and learn</div>
      <div class="fee">{m(C.PRESENTATION_FEE)} <span>per event · {m(C.LONG_EVENT_FEE)} fixed if over 90 minutes</span></div>
      <p><b>Definition.</b> A presentation or lunch and learn at a real estate office, scheduled and approved by DSD in
      advance, lasting at least 20 minutes, with at least 2 agents attending.</p>
      <p><b>Paid when</b> attendee names and contact details are logged in the CRM within 2 business days.</p>
      <p><b>Covers</b> all time, travel and travel costs. DSD pays for marketing collateral and pre-approved meals,
      snacks and sponsorships. <b>Julie's proposal:</b> no fee.</p>
    </div>
  </div>
</section>"""


def page2():
    srows, mrows = [], []
    for name, deals, pv, pr, note in SALES:
        comm, fees, _, tot, rev = calc(deals, pv, pr)
        flag = "!" if tot >= 4000 else ""
        srows.append([flag + esc(name), deals_txt(deals), str(pv), str(pr), m(comm), m(fees), f"<b>{m(tot)}</b>",
                      m(rev), f"{tot / rev:.0%}" if rev else "n/a", esc(note)])
    for name, deals, pv, pr, hrs, note in MIXED:
        comm, fees, wages, tot, rev = calc(deals, pv, pr, hrs)
        flag = "!" if tot >= 4000 else ""
        mrows.append([flag + esc(name), deals_txt(deals), str(pv), str(pr), str(hrs), m(comm + fees), m(wages),
                      f"<b>{m(tot)}</b>", m(rev), esc(note)])
    a_rev = calc(*[SALES[0][1], SALES[0][2], SALES[0][3]])[4]
    st = table(["Scenario", "Jobs closed", "Previews", "Presentations", "Commission", "Activity fees", "Monthly total",
                "New revenue", "Pay / revenue", "Notes"], srows, "num sc")
    mt = table(["Scenario", "Jobs closed", "Previews", "Presentations", "Ops hours", "Sales pay", f"Ops @ ${HOURLY}/hr",
                "Monthly total", "New revenue", "Notes"], mrows, "num sc")
    return f"""
<section class="page">
  <div class="kicker">Internal · Confidential</div>
  <h1>Paths to $4,000 a Month</h1>
  <p class="sub">Under Kyle's plan. Monthly figures. Previews are kept low (a commission does not require one); presentations run about 1.5 to 2 a week. "New revenue" is the staging fees she brings in.
  For scale: DSD's 2024 staging revenue averaged about {m(round(DSD_2024_STAGING_MONTHLY, -2))} a month.</p>

  <h2>1. Sales only</h2>
  {st}
  <ul class="tk">
    <li><b>Sales alone can get her to $4,000, but only at volume DSD hasn't had.</b> Scenario A means bringing in
    {m(a_rev)} of new staging fees a month, about {a_rev / DSD_2024_STAGING_MONTHLY:.0%} of DSD's entire 2024 monthly
    staging revenue.</li>
    <li><b>Job size does the work.</b> Two $11,750 jobs pay nearly the same commission as three $9,750
    jobs ($2,820 vs. $2,925) with one fewer install. One $16,750 job pays {m(16750 * C.rate_for(16750))} on its own.</li>
    <li><b>At today's pace she falls short.</b> Two mid-size jobs, 4 Previews and 8 presentations a month land near {m(calc(SALES[3][1], SALES[3][2], SALES[3][3])[3])}.</li>
  </ul>

  <h2>2. Sales plus ${HOURLY}/hour operations work</h2>
  <p class="note">Operations work means staging installs, supervision of installs, destaging and prep. Weekly hours
  assume 4.33 weeks a month.</p>
  {mt}
  <ul class="tk">
    <li><b>Hourly work makes $4,000 predictable.</b> About 38 to 44 hours a month (9 to 10 a week) on top of a
    modest sales month closes the gap; with almost no sales it takes a part-time schedule (about 25 hours a week).</li>
    <li><b>The real cost depends on what DSD pays for this labor today.</b> If ops hours replace work DSD already pays
    for, her net cost is the difference, not the full ${HOURLY} an hour.</li>
  </ul>

  <div class="box warn">
    <div class="lbl">Before adding hourly work: contractor status</div>
    <p>Hourly install and destage work that DSD schedules and directs is the kind of control that points to employee
    status. The sales agreement is built on her being an independent contractor. Three ways to handle it:</p>
    <p><b>1. Flat per-job fees as a contractor</b> (for example, a set fee per install or destage, her own schedule).
    Lowest cost and effort; workable only if she truly controls how and when the work gets done.<br>
    <b>2. Part-time W-2 for operations, contractor for sales.</b> Adds 7.65% employer FICA plus unemployment and
    workers' comp on ops wages; two relationships with one person invite questions about the sales side too.<br>
    <b>3. W-2 employee for everything</b> (hourly plus commission). Highest payroll cost and the agreement needs
    rework, but the cleanest if ops becomes a regular part of her week.</p>
  </div>
</section>"""


def build_html(assets, date):
    faces = "".join([font_face(assets, "Karla", "Karla-Regular.ttf", 400), font_face(assets, "Karla", "Karla-Medium.ttf", 500),
                     font_face(assets, "Karla", "Karla-Bold.ttf", 700),
                     font_face(assets, "Playfair Display", "PlayfairDisplay-Regular.ttf", 400),
                     font_face(assets, "Playfair Display", "PlayfairDisplay-SemiBold.ttf", 600)])
    css = """
@page{size:letter;margin:0.72in 0.68in 0.66in;background:#F8F3E8;
  @top-left{content:"DESERT SKY DESIGN";font-family:'Playfair Display';font-weight:600;font-size:8.5pt;letter-spacing:.32em;color:#101010;vertical-align:bottom;padding-bottom:8pt;}
  @top-right{content:"COMPENSATION OVERVIEW";font-family:'Karla';font-weight:500;font-size:6.5pt;letter-spacing:.24em;color:#9B948A;vertical-align:bottom;padding-bottom:9pt;}
  @bottom-center{content:"INTERNAL · CONFIDENTIAL · """ + date.upper() + """ · PAGE " counter(page) " OF " counter(pages);font-family:'Karla';font-weight:500;font-size:6.5pt;letter-spacing:.2em;color:#9B948A;}}
html,body{background:#F8F3E8;}
:root{--graphite:#3A3733;--ink:#101010;--stone:#9B948A;--brass:#B49B68;--bone:#E8E2D6;}
body{margin:0;font-family:'Karla',sans-serif;font-size:8.2pt;line-height:1.34;color:var(--graphite);-webkit-print-color-adjust:exact;}
.page{break-after:page;border-top:1px solid var(--brass);padding-top:6pt;}
.page:last-child{break-after:auto;}
.kicker{font-weight:500;font-size:6.5pt;letter-spacing:.24em;text-transform:uppercase;color:var(--brass);margin-top:4pt;}
h1{font-family:'Playfair Display';font-weight:600;font-size:16pt;color:var(--ink);margin:2pt 0 2pt;}
.sub{margin:0 0 4pt;color:var(--graphite);}
h2{font-family:'Playfair Display';font-weight:600;font-size:11pt;color:var(--ink);margin:7pt 0 2pt;padding-top:4pt;border-top:1px solid var(--bone);}
.note{margin:2pt 0 4pt;font-size:7.8pt;color:var(--stone);}
.lbl{font-weight:500;font-size:6.5pt;letter-spacing:.2em;text-transform:uppercase;color:var(--brass);margin-bottom:2pt;}
.two{display:flex;gap:18pt;}
.two>div{flex:1;}
table.t{width:100%;border-collapse:collapse;margin:2pt 0 4pt;}
table.t th{font-weight:500;font-size:6pt;letter-spacing:.14em;text-transform:uppercase;color:var(--stone);text-align:left;
  padding:3pt 5pt 3pt 0;border-bottom:1px solid var(--brass);vertical-align:bottom;}
table.t td{padding:1.3pt 5pt 1.3pt 0;border-bottom:1px solid var(--bone);}
table.t td:not(:first-child),table.t th:not(:first-child){text-align:right;}
table.sc td:last-child,table.sc th:last-child{text-align:left;padding-left:8pt;color:var(--stone);font-size:7.6pt;white-space:nowrap;}
table.sc td:first-child,table.sc td:nth-child(2){white-space:nowrap;}
tr.em td:first-child{color:var(--ink);font-weight:700;}
b{font-weight:700;color:var(--ink);}
.box{border:1px solid var(--bone);border-left:2px solid var(--brass);padding:4pt 8pt;background:#FBF8F1;}
.box p{margin:2pt 0;}
.fee{font-family:'Playfair Display';font-weight:600;font-size:13pt;color:var(--ink);margin:0 0 2pt;}
.fee span{font-family:'Karla';font-weight:400;font-size:7.8pt;color:var(--stone);}
ul.tk{margin:3pt 0 2pt;padding-left:12pt;}
ul.tk li{margin:1.5pt 0;}
.warn{margin-top:8pt;}
"""
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{faces}{css}</style></head><body>{page1()}{page2()}</body></html>"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", required=True)
    ap.add_argument("--out", default="out")
    ap.add_argument("--date", default="Dec 18, 2026")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    html_path = os.path.join(a.out, "comp-overview.html")
    open(html_path, "w", encoding="utf-8").write(build_html(a.assets, a.date))
    raw = os.path.join(tempfile.mkdtemp(), "raw.pdf")
    print_pdf(html_path, raw)
    d = fitz.open(raw)
    for pg in d:  # Ink frame, matching the contracts
        W, H = pg.rect.width, pg.rect.height
        pg.draw_rect(fitz.Rect(0.42 * 72, 0.42 * 72, W - 0.42 * 72, H - 0.42 * 72), color=(0x10 / 255,) * 3, width=0.6)
    out = os.path.join(a.out, f"DSD Sales Rep Compensation Overview - {C.REP_NAME} (INTERNAL).pdf")
    d.save(out)
    print("PDF:", out, "pages:", len(d))


if __name__ == "__main__":
    main()
