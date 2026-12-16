# -*- coding: utf-8 -*-
"""Génère le brief exécutif Mirage : brief.html puis un PDF A4.

Usage : python build_brief.py
Les faits viennent des fiches AI_CONTEXT/ (manuel et écrans P-3 à P0).
Les calculs sont revérifiés par les assertions de check_numbers().
"""
import re
from pathlib import Path

from pages import PAGES
from charts import CHARTS

HERE = Path(__file__).resolve().parent
OUT_HTML = HERE / "brief.html"
OUT_PDF = HERE / "Mirage - Brief executif.pdf"


def check_numbers():
    """Recalcule les chiffres marqués « Calcul » dans le brief."""
    near = lambda a, b, tol=1.0: abs(a - b) <= tol
    # Identité de stock, P0
    assert 474194 + 420000 - 467154 == 427040
    assert 408403 + 120000 - 93722 == 434681
    # Matière consommée, P0
    assert 420000 * 5 + 120000 * 7 // 2 == 2520000
    assert 120000 * 7 // 2 == 420000
    # Plafonds d'emprunt affichés
    assert near(0.5 * (6284 + 11557), 8921)
    assert near(0.4 * 25382 - 4900, 5253)
    assert near(0.4 * 25328 - 5250, 4881)
    # Financial expenses = 2,5 % du prêt exceptionnel + escompte client
    for outstanding, rate, cash, shown in [
        (3700, 0.03, 2155, 157), (3600, 0.0, 0, 90),
        (3500, 0.045, 2371, 194), (3400, 0.075, 4341, 411),
    ]:
        assert near(0.025 * outstanding + rate * cash, shown)
    # Ratios FIN007 affichés
    assert near((11682 + 11557) / 2 / 11576 * 100, 100.38, 0.01)
    assert near(25382 / 37877 * 100, 67.01, 0.01)
    # Capacité réelle P0 et effectifs
    assert near(583015 * 0.93, 542204)
    assert near(560 * (1 - 0.036) - 200, 339.84, 0.01)
    # Indexation : maintenance P0 et salaire ouvrier P0
    assert near(17 * 9000 * 1.1248 / 1000, 172)
    assert near(919.05 * 1.1572, 1063)
    # Créances : encaissement P0 = créances P-1 moins 1 % des ventes TTC de P-1
    assert near(9222 - 0.01 * 9662 * 1.2, 9106)
    assert near(11576 * 1.2 - 4341, 9550)
    # Remise MR
    assert near(22.40 * (1 - 0.07), 20.83, 0.005)
    assert near(93722 * 22.40 * 0.07 / 1000, 147)
    # Marché de A sur P-3 à P0
    firm = 568487 + 505850 + 385018 + 467154
    imports = 208051 + 176400 + 167462 + 244608 + 52013 + 44100 + 41866 + 61152
    assert firm == 1926509 and imports == 995652
    assert 5 * firm + imports == 10628197
    print("check_numbers : OK")


TAG_RE = re.compile(r"(<[^>]+>)")


def expand(src: str) -> str:
    """Mini-balisage : [[réf]], {C}, {H}, @@GRAPHIQUE@@."""
    src = re.sub(r"\[\[(.+?)\]\]", r'<span class="ref">[\1]</span>', src)
    src = src.replace("{C}", '<span class="tag c">Calcul</span>')
    src = src.replace("{H}", '<span class="tag h">Hypothèse</span>')
    src = src.replace("{h}", '<span class="tag h">Hyp.</span>')
    for name, svg in CHARTS.items():
        src = src.replace(f"@@{name}@@", svg)
    left = re.findall(r"@@\w+@@", src)
    assert not left, f"graphique inconnu : {left}"
    return src


def typo(src: str) -> str:
    """Typographie française sur les nœuds de texte uniquement."""
    out = []
    for part in TAG_RE.split(src):
        if part.startswith("<"):
            out.append(part)
            continue
        t = part
        for _ in range(2):  # milliers puis millions
            t = re.sub(r"(\d) (\d{3})(?!\d)", "\\1\u202f\\2", t)
        t = re.sub(r"(\d) (K€|KU|M€|€|%|U\b)", "\\1\u00a0\\2", t)
        t = re.sub(r" ([:;?!])", "\u00a0\\1", t)
        t = t.replace("« ", "«\u00a0").replace(" »", "\u00a0»")
        out.append(t)
    return "".join(out)


def build_html() -> str:
    css = (HERE / "brief.css").read_text(encoding="utf-8")
    n = len(PAGES)
    body = []
    for i, page in enumerate(PAGES, start=1):
        cover = page.get("cover", False)
        head = "" if cover else (
            f'<header class="ph"><div class="pnum">{i:02d}</div>'
            f'<div><h1>{page["title"]}</h1><p class="lead">{page["lead"]}</p></div></header>'
        )
        foot = (
            '<footer><span>Mirage · Brief exécutif · Univers 33, Team 05</span>'
            '<span class="lg"><span class="ref">[réf.]</span> fait du manuel ou d\'un écran '
            '<span class="tag c">Calcul</span> formule donnée '
            '<span class="tag h">Hypothèse</span> à confirmer</span>'
            f'<span class="pn">{i} / {n}</span></footer>'
        )
        cls = "page cover" if cover else "page"
        body.append(f'<section class="{cls}">{head}<main>{page["html"]}</main>{foot}</section>')
    body_html = typo(expand("\n".join(body)))
    return (
        '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
        "<title>Mirage - Brief exécutif</title>"
        f"<style>{css}</style></head><body>{body_html}</body></html>"
    )


def render(html_text: str):
    from playwright.sync_api import sync_playwright

    OUT_HTML.write_text(html_text, encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        pg = browser.new_page()
        pg.goto(OUT_HTML.as_uri())
        pg.wait_for_load_state("networkidle")
        over = pg.evaluate(
            """() => [...document.querySelectorAll('.page main')].map((m, i) =>
                 [i + 1, m.scrollHeight - m.clientHeight, m.clientHeight - m.lastElementChild.getBoundingClientRect().bottom + m.getBoundingClientRect().top])"""
        )
        for num, overflow, free in over:
            flag = "  <-- DÉBORDE" if overflow > 1 else ""
            print(f"page {num:>2} : débordement {overflow:>4.0f}px, libre {free:>4.0f}px{flag}")
        pg.pdf(path=str(OUT_PDF), width="210mm", height="297mm",
               print_background=True, prefer_css_page_size=True)
        browser.close()
    print("PDF :", OUT_PDF)


if __name__ == "__main__":
    check_numbers()
    render(build_html())
