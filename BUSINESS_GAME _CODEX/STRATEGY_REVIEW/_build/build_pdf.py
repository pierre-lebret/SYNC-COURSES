# -*- coding: utf-8 -*-
"""Builds the PDF of the strategy charter from its Markdown source.

Usage:  python STRATEGY_REVIEW/_build/build_pdf.py
The Markdown file is the reference. The PDF is only a laid-out copy for the team.
Same rendering method as BRIEF_EXECUTIF/build_brief.py (Playwright, A4, backgrounds printed).
"""
import re
import sys
from pathlib import Path

import markdown

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "MIRAGE_STRATEGY_U33_T05.md"
OUT_HTML = HERE / "strategy.html"
OUT_PDF = HERE.parent / "MIRAGE_STRATEGY_U33_T05.pdf"
TAGS = {"CALC": "calc", "ASSUMPTION": "hyp", "DECISION": "dec"}


def to_html(md_text: str) -> str:
    body = markdown.markdown(md_text, extensions=["tables", "sane_lists"])
    # status marks become coloured chips
    for word, cls in TAGS.items():
        body = body.replace(f"<strong>{word}</strong>", f'<span class="tag {cls}">{word}</span>')
        body = body.replace(f"<strong>{word}.</strong>", f'<span class="tag {cls}">{word}</span>')
        body = body.replace(f"<strong>{word}:</strong>", f'<span class="tag {cls}">{word}</span>')
        body = body.replace(f"({word})", f'<span class="tag {cls}">{word}</span>')
        body = body.replace(f"({word},", f'(<span class="tag {cls}">{word}</span>,')
    # references to the manual and to the screens in a lighter colour
    body = re.sub(r"(\[(?:§|screen|screens|Introduction|memo|p\.|U\d|Telex|`)[^\]]*\])", r'<span class="ref">\1</span>', body)

    # tables with many columns get a smaller font
    def mark(match):
        table = match.group(0)
        cols = table.split("</tr>")[0].count("<th")
        rows = table.count("<tr>")
        cls = "wide" if cols >= 7 else ("small" if rows <= 9 else "")
        return table.replace("<table>", f'<table class="{cls}">', 1) if cls else table

    body = re.sub(r"<table>.*?</table>", mark, body, flags=re.S)
    css = (HERE / "strategy.css").read_text(encoding="utf-8")
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            "<title>Mirage strategy, Universe 33, Team 05</title>"
            f"<style>{css}</style></head><body>{body}</body></html>")


def render(html_text: str):
    from playwright.sync_api import sync_playwright

    OUT_HTML.write_text(html_text, encoding="utf-8")
    footer = ('<div style="width:100%;font-family:Segoe UI,sans-serif;font-size:7pt;color:#666;'
              'padding:0 14mm;display:flex;justify-content:space-between;">'
              "<span>Mirage strategy · Universe 33, Team 05, firm 5 · v1.3, 16 Dec. 2026</span>"
              '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(OUT_HTML.as_uri())
        page.wait_for_load_state("networkidle")
        page.pdf(path=str(OUT_PDF), format="A4", print_background=True, prefer_css_page_size=True,
                 display_header_footer=True, header_template="<span></span>", footer_template=footer)
        browser.close()
    print("PDF:", OUT_PDF)


if __name__ == "__main__":
    render(to_html(SRC.read_text(encoding="utf-8")))
    try:
        import pymupdf
    except ImportError:          # optional: only used to count pages and to make page images
        sys.exit(0)
    doc = pymupdf.open(OUT_PDF)
    print("pages:", len(doc))
    shots = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
        for i, pg in enumerate(doc, start=1):
            pg.get_pixmap(dpi=80).save(shots / f"page_{i:02d}.png")
        print("page images:", shots)
