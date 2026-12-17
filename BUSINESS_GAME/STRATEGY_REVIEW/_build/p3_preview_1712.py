# -*- coding: utf-8 -*-
"""17 Dec 2026: chain P2 -> P3 to compare the paths of the reconditioning. Hypotheses of the P3 preview of
DECISION/P3/ANALYSE_DOCUMENTS_P3.md: A at 0.68 of first-quarter sales, 21 % paid vacation, 20 retirements,
inflation 2 % in P2, B-TO 130 KU. Not a forecast of the game."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import p2_real_calc as m

N_USE = lambda qa: dict(ATO=5.0, AMR=5 * qa, BTO=3.5, BMR=3.5)
S_USE = lambda qa: dict(ATO=0.0, AMR=5 * (1 - qa), BTO=3.5, BMR=3.5)


def closing(st, d, dem):
    """re-run the stock part to get closing units and values per product and per fibre"""
    r = m.period(st, d, dem)
    n_u, n_v = st["N"][0] + d["n_qty"], st["N"][1] + d["n_qty"] * d["n_price"]
    s_u, s_v = st["S"][0], st["S"][1]
    qa = d["q_amr"] / 100
    nu = sum(d["prod"][k] * N_USE(qa)[k] for k in m.K)
    su = sum(d["prod"][k] * S_USE(qa)[k] for k in m.K)
    N = (n_u - nu, (n_u - nu) * n_v / n_u)
    S = (s_u - su, (s_u - su) * s_v / s_u)
    # finished goods: value split pro rata of the model total, per product at its own average cost
    fg = {}
    tot = sum(d["prod"].values())
    W = 919.05 * st["WI"] * 3 / 1000
    for k in m.K:
        fg[k] = [st["fg"][k][0] + d["prod"][k] - r["q"][k], 0.0]
    # values: recompute average costs with the unit costs returned by the model
    for k in m.K:
        u0, v0 = st["fg"][k]
        units = u0 + d["prod"][k]
        uc = (v0 + r["ucost"][k] * d["prod"][k]) / units if units else 0.0
        fg[k][1] = fg[k][0] * uc
    return r, {k: tuple(v) for k, v in fg.items()}, N, S


def p3_state(st2, d2, r2, fg, N, S, reconditioned):
    WI2 = st2["WI"]
    return dict(CI=1.2280 * 1.02, WI=WI2 * 1.02, WI_prev=WI2, ATT=0.948, workers=540 + d2["hire"], retire=20,
                vac=0.21, ot_factor=1.14, F=0.86, vac_prov=1 + 0.0825 - 0.21, storage=True, rd_cum=1200.0, fg=fg,
                N=N, S=S, fin_fixed=3100 * 0.025 + 2500 * 0.23 * 0.95 / 4, st_rate=0.21, fin_inc=29.6,
                bad=0.01 * r2["sales"] * 1.2, bad_cash=True, tax=0.34, receivables=r2["sales"] * 1.2 - d2["bills"],
                vat_refund=720.0, placed=0.0, lt_in=0.0, repay=350 + 312.5, rm_pay=2100 * 1.041 * 1.2,
                vat_out=0.2 * r2["sales"], cash=r2["cash_end"], reconditioned=reconditioned)


DEM3 = dict(ATO=453, AMR=127, BTO=130, BMR=0)
TARGET = dict(ATO=100, AMR=15, BTO=20, BMR=0)


def best_p3(st3, recond_now=False, dem=DEM3, extra_bmr=0):
    best = None
    prod = {k: max(0.0, dem[k] + TARGET[k] - st3["fg"][k][0]) for k in m.K}
    prod["BMR"] = extra_bmr
    d = dict(dem)
    for lines in range(6, 19):
        d3 = dict(prod=prod, lines=lines, recond=recond_now, pA=20.60, pB=21.00, rebA=15.0, rebB=7.3, hire=0,
                  pack=m.K, n_qty=2100, n_price=1.041, q_amr=40, b87=150, b88=100, surveys=20,
                  promo=dict(ATO=0.30, AMR=0.50, BTO=0.45, BMR=0.60), adv=460, rd=1000, bills=0, st=0, div=0)
        r = m.period(st3, d3, d)
        if r["ot"] > 30:
            continue
        if best is None or r["op"] > best[1]["op"]:
            best = (lines, r, prod)
    return best


def path(lab, d2, dem2, recond_p3=False, dem3=DEM3):
    r2, fg, N, S = closing(m.P2_STATE, d2, dem2)
    st3 = p3_state(m.P2_STATE, d2, r2, fg, N, S, reconditioned=d2["recond"])
    lines, r3, prod3 = best_p3(st3, recond_now=recond_p3, dem=dem3)
    print(f"{lab:44s} P2: CA {r2['sales']:6d} RO {r2['op']:6d} RN {r2['net_result']:6d} tr {r2['cash_end']:5d} | "
          f"P3: CA {r3['sales']:6d} RO {r3['op']:6d} RN {r3['net_result']:6d} tr {r3['cash_end']:5d} "
          f"({lines} l, prod {round(sum(prod3.values()))}, HS {r3['ot']}%, sais {r3['seas']}, chom {r3['unemp']}) | "
          f"cumul RO {r2['op'] + r3['op']:6d} RN {r2['net_result'] + r3['net_result']:6d}")
    return r2, r3


if __name__ == "__main__":
    C, B = m.SC["central"], m.SC["bas"]
    for nm, dem2 in (("CENTRAL", C), ("BAS", B)):
        dem3 = DEM3 if nm == "CENTRAL" else dict(ATO=410, AMR=100, BTO=90, BMR=0)
        print("=====", nm)
        path("1 NO en P2, jamais", m.d2(), dem2, dem3=dem3)
        path("2 NO en P2, YES en P3", m.d2(), dem2, recond_p3=True, dem3=dem3)
        path("3 YES P2, prod 440/170/50, 103=5200", m.d2(recond=True, bills=5200), dem2, dem3=dem3)
        path("4 YES P2, prod 480/170/100, 103=5400", m.d2(recond=True, bills=5400, prod=dict(ATO=480, AMR=170, BTO=100, BMR=0)), dem2, dem3=dem3)
        path("5 YES P2, prod 520/170/130, 103=5700", m.d2(recond=True, bills=5700, prod=dict(ATO=520, AMR=170, BTO=130, BMR=0)), dem2, dem3=dem3)
        path("6 YES P2, prod 540/170/131, 103=5800", m.d2(recond=True, bills=5800, prod=dict(ATO=540, AMR=170, BTO=131, BMR=0)), dem2, dem3=dem3)
        path("7 YES P2, hire 0, 16 l, 470/170/108", m.d2(recond=True, bills=5200, hire=0, lines=16, prod=dict(ATO=470, AMR=170, BTO=108, BMR=0)), dem2, dem3=dem3)
