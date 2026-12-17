"""Build the PDF of a decision file of DECISION/<period>/ from its Markdown.

Usage: python DECISION/_build/build_final_pdf.py P1 DECISION_FINAL_OFFICIAL
The second argument is the file name without extension (default: DECISIONS_FINAL, the name used in the test rounds,
whose files are now in JOUR_1_TEST/DECISION_TEST/).
Needs the packages markdown and playwright (Chromium). The Markdown file is the reference.
"""
import sys
from pathlib import Path

import markdown
from playwright.sync_api import sync_playwright

period = sys.argv[1] if len(sys.argv) > 1 else "P1"
name = sys.argv[2] if len(sys.argv) > 2 else "DECISIONS_FINAL"
base = Path(__file__).resolve().parents[1]
folder = base / period
css = (base.parent / "STRATEGY_REVIEW" / "_build" / "strategy.css").read_text(encoding="utf-8")
body = markdown.markdown((folder / f"{name}.md").read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])
html = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
        f"<title>Decisions Firm 5 - {period}</title>"
        f"<style>{css} td strong {{ color: #0e3d7e; font-size: 1.08em; }}</style></head><body>{body}</body></html>")
tmp = folder / "_decisions_final.html"
tmp.write_text(html, encoding="utf-8")
footer = ('<div style="width:100%;font-family:Segoe UI,sans-serif;font-size:7pt;color:#666;padding:0 14mm;'
          'display:flex;justify-content:space-between;">'
          f"<span>Mirage · Firm 5 · Decisions {period}</span>"
          '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(tmp.as_uri())
    page.pdf(path=str(folder / f"{name}.pdf"), format="A4", print_background=True, prefer_css_page_size=True,
             display_header_footer=True, header_template="<span></span>", footer_template=footer)
    browser.close()
tmp.unlink()
print("PDF:", folder / f"{name}.pdf")
