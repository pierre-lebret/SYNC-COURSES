"""Generate the Markdown tables of AI_CONTEXT/DATA from history.csv (the CSV is the source of truth).

Usage: python gen_history_md.py <history.csv> <output_dir>
"""
import csv
import os
import re
import sys

SRC, OUT = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(SRC, encoding="utf-8")))
P = ["-3", "-2", "-1", "0"]
BASE = {"-3": 102, "-2": 111, "-1": 120, "0": 129}


def fmt(v):
    if v is None:
        return "—"
    if re.fullmatch(r"-?\d{4,}", v):
        return f"{int(v):,}"
    return v


def table(screen, section, with_unit=True):
    """One row per (item, column); four period columns."""
    sel = [r for r in rows if r["screen"] == screen and r["section"] == section]
    keys, cells, units = [], {}, {}
    for r in sel:
        k = (r["item"], r["column"])
        if k not in cells:
            keys.append(k)
            cells[k] = {}
        cells[k][r["period"]] = r["value"]
        units[k] = r["unit"]
    has_col = any(c for _, c in keys)
    head = ["Item"] + (["Column"] if has_col else []) + (["Unit"] if with_unit else []) + ["P-3", "P-2", "P-1", "P0"]
    lines = ["| " + " | ".join(head) + " |", "|" + "|".join(["---"] * (len(head) - 4) + ["---:"] * 4) + "|"]
    for k in keys:
        line = [k[0]] + ([k[1]] if has_col else []) + ([units[k]] if with_unit else []) + [fmt(cells[k].get(p)) for p in P]
        lines.append("| " + " | ".join(line) + " |")
    return "\n".join(lines)


def sections(screen):
    seen = []
    for r in rows:
        if r["screen"] == screen and r["section"] not in seen:
            seen.append(r["section"])
    return seen


def pages(screen):
    pg = {}
    for r in rows:
        if r["screen"] == screen:
            pg.setdefault(r["period"], r["page"])
    return ", ".join(f"P{p} p.{pg[p]}" for p in P if p in pg)


def screen_block(screen, title=None, skip=()):
    out = [f"## {title or screen}", "", f"Source: screen \"{screen}\" of the results listing. Manual pages: {pages(screen)}.", ""]
    for sec in sections(screen):
        if sec in skip:
            continue
        out += [f"### {sec}", "", table(screen, sec), ""]
    return out


COMMON = """Conventions used in this file
- Columns P-3, P-2, P-1, P0 are game periods -3 to 0. Period 0 runs from October 1st to December 31st and the fiscal year from January 1st to December 31st [§1.1 p.11]. The manual names periods -3, 1, 5 as first quarters, -2, 2, 6 as second quarters, 3, 7 as third quarters and 0, 4, 8 as last quarters [§4.7 p.43].
- Values are copied from the printed result screens, which are headed "Firm 1". The manual states that at period 0 all the competing firms are in a strictly identical commercial, financial and operating situation [Introduction p.4].
- Amounts are in K€ (the screens write KE) unless the Unit column says otherwise. Units (U) are product or raw material units.
- The screens print a unit only where a label carries (U), (KE), (E) or (%). The other entries of the Unit column come from the manual's description of the same figures (for example quality = % of raw material N [§3.2.2.1 p.27]), not from the screen.
- "—" means the line is not displayed on that period's screen.
- Displayed totals can differ by 1 from the sum of displayed lines: the manual explains that screens show rounded figures while the computer keeps all decimals [§6.5.1 p.67; Appendix 3 note 1 p.83].
- Generated from `history.csv` (same folder) by `_tools/gen_history_md.py`. Do not edit by hand: correct the CSV, then run `python _tools/gen_history_md.py history.csv .` from this folder. `python _tools/check_history.py history.csv` re-runs the consistency checks.
"""

os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------------------------ 1. financial statements
doc = ["# History P-3 to P0 — financial statements", "",
       "Verbatim transcription of the result screens \"Income Statement\", \"Expenses\", \"Incomes\", \"Balance Sheet\", \"Detail of Balance Sheet\" and \"Cash situation\" for periods -3 to 0 (manual p.102-104, 111-113, 120-122, 129-131). Facts only, no derived figures.", "",
       COMMON]
for sc in ["Income Statement", "Expenses", "Incomes", "Balance Sheet", "Detail of Balance Sheet", "Cash situation"]:
    doc += screen_block(sc)
open(os.path.join(OUT, "history_financial_statements.md"), "w", encoding="utf-8", newline="\n").write("\n".join(doc).rstrip() + "\n")

# ------------------------------------------------------------------ 2. costs, stocks, production
doc = ["# History P-3 to P0 — costs, stocks, production, raw materials", "",
       "Verbatim transcription of the result screens \"Operating/Product\", \"Profit/Product\", \"Stocks\", \"General Infos\" and \"Raw Materials\" for periods -3 to 0 (manual p.105-106, 108, 114-115, 117, 123-124, 126, 132-133, 135). Facts only, no derived figures.", "",
       COMMON,
       "- Product-channel screens have seven columns: A-TO, B-TO, C-TO, A-MR, B-MR, C-MR, TOTAL. Columns B-TO, C-TO, A-MR and C-MR display 0 or 0.00 on every line in all four periods and are not repeated here.",
       "- On \"Operating/Product\" and \"Profit/Product\", product-channel columns are in € per unit and the TOTAL column is in K€.", ""]
for sc in ["Operating/Product", "Profit/Product", "Stocks", "General Infos"]:
    doc += screen_block(sc)
sc = "Raw Materials"
grid_sec = "Price (ex VAT) at end of period for raw materials/ applicable next period"
doc += screen_block(sc, skip=(grid_sec,))
doc += [f"### {grid_sec}", "",
        "One grid per period, as displayed. Rows: raw material (N or S) and contract duration in periods. Columns: order size in KU per period. Values in € per unit, ex VAT.", ""]
cols = []
for r in rows:
    if r["screen"] == sc and r["section"] == grid_sec and r["column"] not in cols:
        cols.append(r["column"])
for p in P:
    sel = [r for r in rows if r["screen"] == sc and r["section"] == grid_sec and r["period"] == p]
    items = []
    for r in sel:
        if r["item"] not in items:
            items.append(r["item"])
    doc += [f"Grid displayed at end of P{p} (p.{BASE[p] + 6}):", "",
            "| Orders in KU/Per. | " + " | ".join(c.replace(" (KU/Per.)", "") for c in cols) + " |",
            "|---|" + "---:|" * len(cols)]
    for it in items:
        vals = {r["column"]: r["value"] for r in sel if r["item"] == it}
        doc.append(f"| {it} | " + " | ".join(vals[c] for c in cols) + " |")
    doc.append("")
open(os.path.join(OUT, "history_costs_stocks_production.md"), "w", encoding="utf-8", newline="\n").write("\n".join(doc).rstrip() + "\n")

# ------------------------------------------------------------------ 3. market, competition, financing information
doc = ["# History P-3 to P0 — market, competition, stock market, memos", "",
       "Verbatim transcription of the result screens \"Messages\", \"Competition\", \"Stock Market\" and \"Studies + ABC\" for periods -3 to 0 (manual p.107-109, 116-118, 125-127, 134-136), plus the technical information of the memos on the economic situation (p.87-90). Facts only, no derived figures.", "",
       COMMON,
       "- On \"Competition\" and \"Studies + ABC\" the five firm columns (1 to 5) display identical values in all four periods; they are given once. IMPOR is the imports column of the \"Competition\" screen.",
       "- On \"Stock Market\" the five lines F1 to F5 display identical values in all four periods; they are given once.", ""]
for sc in ["Messages", "Competition", "Stock Market", "Studies + ABC"]:
    doc += screen_block(sc)
sc = "Memo on the economic situation"
doc += ["## Memo on the economic situation — technical information", "",
        "Source: \"Technical information on the period\" paragraph of each memo. Manual pages: P-3 p.87, P-2 p.88, P-1 p.89, P0 p.90.", "",
        table(sc, "Technical information on the period"), "",
        "Note: the P-1 memo prints the machine price as \"64 000 K€ per unit\"; the other memos print Euros, and §3.4.5 p.35 gives the proceeds of the two machines sold as 128 KE (2X64)."]
open(os.path.join(OUT, "history_market_competition.md"), "w", encoding="utf-8", newline="\n").write("\n".join(doc).rstrip() + "\n")

# ------------------------------------------------------------------ 4. Appendix 1
doc = ["# Appendix 1 — Figures of period -3 (manual p.78-80)", "",
       "Verbatim transcription of Appendix 1. Facts only. Generated from `history.csv`.", "",
       "How to read it",
       "- \"Varies with\": GPI = General price index, GCI = General company index (the company wage index), sit. = General economic situation, i.e. the value is given by the memo on the economic situation [note p.80].",
       "- \"Decision n° (as printed)\": Appendix 1 uses decision numbers that do not all match the decision sheet. Use `../01_DECISIONS.md` for the real numbers; see `../05_KNOWN_ISSUES.md`.",
       "- Values are those of period -3 only. Values marked GPI or GCI change every period with the index.",
       "- Three values of this appendix conflict with other parts of the manual (pre-tax sales, salespeople hired, residual book value of an M1 machine): see `../05_KNOWN_ISSUES.md`.", ""]
a1 = [r for r in rows if r["screen"] == "Appendix 1"]
secs = []
for r in a1:
    if r["section"] not in secs:
        secs.append(r["section"])
for sec in secs:
    sel = [r for r in a1 if r["section"] == sec]
    doc += [f"## {sec}", "", "| § | Decision n° (as printed) | Varies with | Wording | Value | Unit | Page |", "|---|---|---|---|---:|---|---|"]
    for r in sel:
        note = r["note"]
        par = re.search(r"§([\d.]+)", note).group(1)
        dec = re.search(r"decision n°(\d+)", note)
        var = re.search(r"varies with ([\w.]+)", note)
        doc.append(f"| {par} | {dec.group(1) if dec else ''} | {var.group(1) if var else ''} | {r['item']} | {fmt(r['value'])} | {r['unit']} | p.{r['page']} |")
    doc.append("")
open(os.path.join(OUT, "appendix1_period-3_parameters.md"), "w", encoding="utf-8", newline="\n").write("\n".join(doc).rstrip() + "\n")

for f in sorted(os.listdir(OUT)):
    print(f"{f}: {os.path.getsize(os.path.join(OUT, f)):,} bytes")
