# -*- coding: utf-8 -*-
"""Graphiques SVG du brief. Données : écrans P-3 à P0 et manuel (références dans pages.py)."""

INK, MUTED, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
S1, S2, S3, S1L = "#257de0", "#f47230", "#00b894", "#9dc8f7"


def fr(x, d=0):
    """Nombre au format français : espace fine pour les milliers, virgule décimale."""
    s = f"{abs(x):,.{d}f}".replace(",", " ").replace(".", ",")
    return ("−" if x < 0 else "") + s


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">'
            f"{body}</svg>")


def tx(x, y, s, a="start", size=9, fill=INK, w=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{size}" '
            f'fill="{fill}" font-weight="{w}">{s}</text>')


def ln(x1, y1, x2, y2, stroke=GRID, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d}/>')


def col(x, y0, y1, w, fill=S1, r=4):
    """Colonne : extrémité arrondie côté donnée, carrée sur la ligne de base."""
    if abs(y1 - y0) < 0.6:
        return ""
    r = min(r, w / 2, abs(y1 - y0))
    s = 1 if y1 < y0 else -1
    d = (f"M{x:.1f},{y0:.1f} V{y1 + s * r:.1f} Q{x:.1f},{y1:.1f} {x + r:.1f},{y1:.1f} "
         f"H{x + w - r:.1f} Q{x + w:.1f},{y1:.1f} {x + w:.1f},{y1 + s * r:.1f} V{y0:.1f} Z")
    return f'<path d="{d}" fill="{fill}"/>'


def dot(x, y, fill=S1, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="2"/>'


def poly(pts, stroke=S1):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="2" '
            f'stroke-linejoin="round" stroke-linecap="round"/>')


def chart_result_div(w=318, h=170):
    L, R, T, B = 34, 4, 12, 20
    pw, ph = w - L - R, h - T - B
    lo, hi = -400, 500
    y = lambda v: T + ph * (hi - v) / (hi - lo)
    o = []
    for t in (-400, -200, 0, 200, 400):
        o.append(ln(L, y(t), w - R, y(t), AXIS if t == 0 else GRID))
        o.append(tx(L - 5, y(t) + 3, fr(t), "end", 8.5, MUTED))
    periods = ["P-3", "P-2", "P-1", "P0"]
    res, div = [18, -305, -168, 254], [300, 400, 400, 200]
    gw, bw = pw / 4, 19
    for i, p in enumerate(periods):
        cx = L + gw * (i + 0.5)
        x1, x2 = cx - bw - 1, cx + 1
        o.append(col(x1, y(0), y(res[i]), bw, S1))
        o.append(col(x2, y(0), y(div[i]), bw, S2))
        ry = y(res[i]) - 3.5 if res[i] >= 0 else y(res[i]) + 10
        o.append(tx(x1 + bw / 2, ry, fr(res[i]), "middle", 8.5, INK, 600))
        o.append(tx(x2 + bw / 2, y(div[i]) - 3.5, fr(div[i]), "middle", 8.5, INK, 600))
        o.append(tx(cx, h - 5, p, "middle", 8.5, MUTED))
    return svg(w, h, "".join(o))


def chart_share(w=318, h=170):
    L, R, T, B = 30, 18, 16, 20
    pw, ph = w - L - R, h - T - B
    lo, hi = 24, 36
    y = lambda v: T + ph * (hi - v) / (hi - lo)
    pts = [("fin P-4", 33.60), ("P-3", 31.00), ("P-2", 29.09), ("P-1", 27.33), ("P0", 26.76)]
    x = lambda i: L + 14 + (pw - 28) * i / (len(pts) - 1)
    o = []
    for t in (24, 28, 32, 36):
        o.append(ln(L, y(t), w - R, y(t), AXIS if t == 24 else GRID))
        o.append(tx(L - 5, y(t) + 3, str(t), "end", 8.5, MUTED))
    o.append(poly([(x(i), y(v)) for i, (_, v) in enumerate(pts)]))
    for i, (p, v) in enumerate(pts):
        o.append(dot(x(i), y(v)))
        o.append(tx(x(i), y(v) - 8, fr(v, 2), "middle", 8.5, INK, 600))
        o.append(tx(x(i), h - 5, p, "middle", 8.5, MUTED))
    return svg(w, h, "".join(o))


def chart_season(w=410, h=186):
    L, R, T, B = 30, 4, 22, 30
    pw, ph = w - L - R, h - T - B
    hi = 600
    y = lambda v: T + ph * (hi - v) / hi
    data = [("P-11", 505), ("P-10", 421), ("P-9", 338), ("P-8", 436), ("P-7", 532), ("P-6", 443),
            ("P-5", 354), ("P-4", 451), ("P-3", 568), ("P-2", 506), ("P-1", 385), ("P0", 467)]
    o = []
    for t in (0, 200, 400, 600):
        o.append(ln(L, y(t), w - R, y(t), AXIS if t == 0 else GRID))
        o.append(tx(L - 5, y(t) + 3, str(t), "end", 8.5, MUTED))
    gw, bw = pw / 12, 20
    totals = ["1 700", "1 780", "1 926"]
    for k in range(3):
        x0 = L + gw * 4 * k
        if k:
            o.append(ln(x0, T - 12, x0, h - 4, GRID))
        o.append(tx(x0 + gw * 2, T - 9, f"Année : {totals[k]} KU", "middle", 8, MUTED))
    for i, (p, v) in enumerate(data):
        q = i % 4
        cx = L + gw * (i + 0.5)
        o.append(col(cx - bw / 2, y(0), y(v), bw, S1 if q == 0 else S1L))
        o.append(tx(cx, y(v) - 3.5, str(v), "middle", 8.5, INK, 600 if q == 0 else 400))
        o.append(tx(cx, h - 17, p, "middle", 8, MUTED))
        o.append(tx(cx, h - 6, f"T{q + 1}", "middle", 8, INK if q == 0 else MUTED, 600 if q == 0 else 400))
    return svg(w, h, "".join(o))


def chart_inflation(w=262, h=150):
    L, R, T, B = 30, 44, 10, 20
    pw, ph = w - L - R, h - T - B
    lo, hi = 95, 125
    y = lambda v: T + ph * (hi - v) / (hi - lo)
    periods = ["P-3", "P-2", "P-1", "P0"]
    gpi = [103.00, 107.12, 112.48, 119.22]
    wage = [100.00, 103.00, 108.15, 115.72]
    x = lambda i: L + 16 + (pw - 32) * i / 3
    o = []
    for t in (100, 110, 120):
        o.append(ln(L, y(t), w - R, y(t), GRID))
        o.append(tx(L - 5, y(t) + 3, str(t), "end", 8.5, MUTED))
    o.append(ln(L, y(lo), w - R, y(lo), AXIS))
    o.append(poly([(x(i), y(v)) for i, v in enumerate(wage)], S2))
    o.append(poly([(x(i), y(v)) for i, v in enumerate(gpi)], S1))
    for i, p in enumerate(periods):
        o.append(tx(x(i), h - 5, p, "middle", 8.5, MUTED))
    o.append(dot(x(3), y(gpi[3]), S1))
    o.append(dot(x(3), y(wage[3]), S2))
    o.append(dot(x(0), y(gpi[0]), S1))
    o.append(dot(x(0), y(wage[0]), S2))
    o.append(tx(x(3) + 8, y(gpi[3]) + 3, fr(gpi[3], 2), "start", 8.5, INK, 600))
    o.append(tx(x(3) + 8, y(wage[3]) + 3, fr(wage[3], 2), "start", 8.5, INK, 600))
    o.append(tx(x(0), y(gpi[0]) - 8, fr(gpi[0], 2), "middle", 8.5, INK))
    o.append(tx(x(0), y(wage[0]) + 14, fr(wage[0], 2), "middle", 8.5, INK))
    return svg(w, h, "".join(o))


def chart_workers(w=410, h=186):
    L, R, T, B = 36, 4, 16, 42
    pw, ph = w - L - R, h - T - B
    hi = 20
    y = lambda v: T + ph * (hi - v) / hi
    data = [("P1", 540, 3.5), ("P2", 540, 4.0), ("P3", 520, 21.0), ("P4", 520, 4.5),
            ("P5", 500, 3.5), ("P6", 500, 4.0), ("P7", 480, 21.0), ("P8", 480, 4.5)]
    o = []
    for t in (0, 5, 10, 15, 20):
        o.append(ln(L, y(t), w - R, y(t), AXIS if t == 0 else GRID))
        o.append(tx(L - 5, y(t) + 3, str(t), "end", 8.5, MUTED))
    gw, bw = pw / 8, 22
    for i, (p, n, pv) in enumerate(data):
        v = (n * (1 - pv / 100) - 200) / 20
        cx = L + gw * (i + 0.5)
        o.append(col(cx - bw / 2, y(0), y(v), bw, S1))
        o.append(tx(cx, y(v) - 3.5, fr(v, 1), "middle", 8.5, INK, 600))
        o.append(tx(cx, h - 29, p, "middle", 8.5, INK, 600))
        o.append(tx(cx, h - 18, str(n), "middle", 8, MUTED))
        o.append(tx(cx, h - 7, f"{fr(pv, 1)} %", "middle", 8, MUTED))
    o.append(tx(L - 4, h - 18, "ouvriers", "end", 7.4, MUTED))
    o.append(tx(L - 4, h - 7, "congés", "end", 7.4, MUTED))
    o.append(ln(L, y(18), w - R, y(18), MUTED, 1.5, "6 4"))
    o.append(tx(w - R, y(18) - 4, "18 machines M1 possédées", "end", 8, MUTED))
    return svg(w, h, "".join(o))


def chart_rm_price(w=410, h=176):
    L, R, T, B = 30, 46, 10, 30
    pw, ph = w - L - R, h - T - B
    lo, hi = 0.4, 1.4
    y = lambda v: T + ph * (hi - v) / (hi - lo)
    n = [0.82, 0.78, 0.58, 0.68, 0.94, 0.80, 0.67, 0.78, 1.08, 1.02, 0.96, 1.00, 1.28, 1.24, 1.09, 1.22]
    s = [0.75, 0.76, 0.76, 0.76, 0.78, 0.77, 0.78, 0.78, 0.79, 0.79, 0.80, 0.80, 0.83, 0.87, 0.93, 1.02]
    x = lambda i: L + 10 + (pw - 20) * i / 15
    o = []
    for t in (0.4, 0.6, 0.8, 1.0, 1.2, 1.4):
        o.append(ln(L, y(t), w - R, y(t), AXIS if t == 0.4 else GRID))
        o.append(tx(L - 5, y(t) + 3, fr(t, 1), "end", 8.5, MUTED))
    o.append(poly([(x(i), y(v)) for i, v in enumerate(s)], S2))
    o.append(poly([(x(i), y(v)) for i, v in enumerate(n)], S1))
    for i in range(16):
        per = i - 15
        q = (i % 4) + 1  # P-15 est un 1er trimestre
        o.append(tx(x(i), h - 17, f"P{per}" if per else "P0", "middle", 7.2, MUTED))
        o.append(tx(x(i), h - 7, f"T{q}", "middle", 7.2, INK if q == 3 else MUTED, 600 if q == 3 else 400))
        if q == 3:
            o.append(dot(x(i), y(n[i]), S1))
            o.append(tx(x(i), y(n[i]) + 13, fr(n[i], 2), "middle", 8, INK))
    o.append(dot(x(15), y(n[15]), S1))
    o.append(dot(x(15), y(s[15]), S2))
    o.append(tx(x(15) + 8, y(n[15]) + 3, "N 1,22", "start", 8.5, INK, 600))
    o.append(tx(x(15) + 8, y(s[15]) + 3, "S 1,02", "start", 8.5, INK, 600))
    return svg(w, h, "".join(o))


def chart_contract(w=318, h=136):
    L, R, T, B = 30, 4, 14, 20
    pw, ph = w - L - R, h - T - B
    hi = 4000
    y = lambda v: T + ph * (hi - v) / hi
    data = [("Q", 1000), ("Q+1", 2000), ("Q+2", 3000), ("Q+3", 4000), ("Q+4", 3000), ("Q+5", 2000), ("Q+6", 1000)]
    o = []
    for t in (0, 2000, 4000):
        o.append(ln(L, y(t), w - R, y(t), AXIS if t == 0 else GRID))
        o.append(tx(L - 5, y(t) + 3, fr(t), "end", 8.5, MUTED))
    gw, bw = pw / 7, 22
    for i, (p, v) in enumerate(data):
        cx = L + gw * (i + 0.5)
        o.append(col(cx - bw / 2, y(0), y(v), bw, S1))
        o.append(tx(cx, y(v) - 3.5, fr(v), "middle", 8.5, INK, 600))
        o.append(tx(cx, h - 5, p, "middle", 8.5, MUTED))
    return svg(w, h, "".join(o))


def chart_discount(w=190, h=128):
    L, R, T, B = 28, 10, 12, 28
    pw, ph = w - L - R, h - T - B
    x = lambda v: L + pw * v / 8
    y = lambda v: T + ph * (40 - v) / 40
    o = []
    for t in (0, 10, 20, 30, 40):
        o.append(ln(L, y(t), w - R, y(t), AXIS if t == 0 else GRID))
        o.append(tx(L - 5, y(t) + 3, f"{t} %", "end", 8, MUTED))
    for t in (0, 2, 4, 6, 8):
        o.append(tx(x(t), h - 17, f"{t} %", "middle", 8, MUTED))
    o.append(tx(L + pw / 2, h - 4, "Taux d'escompte décidé", "middle", 8, MUTED))
    pts = [("P-2", 0, 0, 8, -5, "start"), ("P-3 · 17,6 %", 3.0, 17.6, 0, -9, "middle"),
           ("P-1 · 20,4 %", 4.5, 20.4, 4, 16, "middle"), ("P0 · 31,2 %", 7.5, 31.2, 6, -9, "end")]
    for lab, a, b, dx, dy, anchor in pts:
        o.append(dot(x(a), y(b), S1))
        o.append(tx(x(a) + dx, y(b) + dy, lab, anchor, 8.2, INK, 600))
    return svg(w, h, "".join(o))


CHARTS = {
    "RESULT_DIV": chart_result_div(),
    "SHARE": chart_share(),
    "SEASON": chart_season(),
    "INFLATION": chart_inflation(),
    "WORKERS": chart_workers(),
    "RM_PRICE": chart_rm_price(),
    "CONTRACT": chart_contract(),
    "DISCOUNT": chart_discount(),
}
