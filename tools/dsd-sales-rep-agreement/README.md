# DSD Independent Sales Representative Agreement

Builds Desert Sky Design's agreement for commission-based independent sales reps as a branded PDF.
It uses the same look as the client staging agreements (Document System contract v2.x, `CONTRACT-DESIGN-SPEC.md`).
It also writes a plain editable Word copy for redlines.

| File | What it does |
|---|---|
| `agreement_content.py` | All wording, the rep's name, the commission ladder, and the fees. Edit here. |
| `build.py` | Renders the branded PDF with Chromium and PyMuPDF, and writes page images to `out/qc-pages/` for a visual check. |
| `export_docx.py` | Writes a plain, editable `.docx` from the same wording. |

## Origin

The base is the Company's Non-Compete, Non-Disclosure, and Non-Solicitation Agreement (Kyle, 2026-12-16).
Its sections are kept word for word, now numbered 7 to 10 and 13 to 15, with "Recipient" renamed "Representative".
Added sections: engagement and contractor status, compensation (ladder commission, $165 consultation fee, $100/$150 agent presentation fee), house and win-back accounts, conduct, and a call and meeting recording acknowledgment.

## Build

```bash
pip install pymupdf python-docx
python build.py --assets <assets folder> --out out --date "Draft, Dec 16, 2026" --draft
python export_docx.py --out out
```

The assets folder needs these files, copied from Dropbox `Desert Sky Design/Marketing/Document System/assets/`:
- From `fonts/complete/`: `Karla-Regular.ttf`, `Karla-Medium.ttf`, `Karla-Bold.ttf`, `PlayfairDisplay-Regular.ttf`, `PlayfairDisplay-SemiBold.ttf`, `PlayfairDisplay-Italic.ttf`
- `logo/logo_current.jpg`, renamed `logo.jpg`
- `photos/contract-cover.jpg`, renamed `cover.jpg`

Needs Chrome or Chromium 131 or later, for CSS `@page` margin boxes.
On Windows, set `DSD_BROWSER` to the path of `chrome.exe`.

## Checks before sending

- Look at every image in `out/qc-pages/`.
- No em dashes. No leftover names from the base agreement.
- The examples table math matches `TIERS`.
- Have an Arizona attorney review the agreement before it is signed.

## Compensation overview (internal)

`comp_sheet.py` builds a 2-page internal sheet: Julie's proposal vs. Kyle's plan at DSD price points,
the Preview and agent-presentation fees, and paths to $4,000 a month (sales only, and with $30/hour
operations work). Kyle's tiers and fees come from `agreement_content.py`; Julie's tiers and the
scenarios are defined at the top of the script.

    python comp_sheet.py --assets <folder with fonts> --out out --date "Dec 18, 2026"
