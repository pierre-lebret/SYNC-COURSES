# -*- coding: utf-8 -*-
"""Real period 1 (D1), four product-channels: A-TO, A-MR, B-TO, B-MR.

Costs: formulas of p1_calc.py (they reproduce the result of the test round DE1 within 1 K-EUR), with production
costs shared per unit produced, as in the DE2 result pages. Sales are scenario inputs, not forecasts of the game.
Run:  python STRATEGY_REVIEW/_build/p1_real_calc.py
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
CI, WI, ATT, OLD_CAP = 1.1922, 1.2266, 0.952, 34.295
W, W_PREV = 919.05 * WI * 3 / 1000, 919.05 * 1.1572 * 3 / 1000


def p1(s, prod, pA=20.60, pB=22.40, reb_a=15.0, reb_b=15.2, promo=None, q_amr=20, lines=18, recond=False,
       n_qty=2100.0, n_price=1.041, b87=100.0, b88=75.0, rd=200.0, adv=400.0, surveys=540.0, bills=6000.0,
       st=3000.0, pack=("ATO", "AMR", "BTO", "BMR")):
    """s = sales demand KU, prod = production KU, both dicts with keys ATO, AMR, BTO, BMR."""
    promo = promo or dict(ATO=0.30, AMR=0.50, BTO=0.45, BMR=0.90)
    stock0 = dict(ATO=(427.04, 5480.0), AMR=(0.0, 0.0), BTO=(0.0, 0.0), BMR=(434.681, 6077.0))
    tot = sum(prod.values())
    cap = lines * (OLD_CAP + (15 if recond else 0)) * ATT
    ot = max(0.0, tot / cap - 1)
    q = {k: min(s[k], stock0[k][0] + prod[k]) for k in s}
    net = dict(ATO=pA, AMR=pA * (1 - reb_a / 100 - 0.01 * int(q["AMR"] // 100)), BTO=pB,
               BMR=pB * (1 - reb_b / 100 - 0.01 * int(q["BMR"] // 100)))
    rev = {k: q[k] * net[k] for k in q}
    sales = sum(rev.values())
    na = 540 * 0.965 - 200
    unemp, seas = max(0.0, na - 20 * lines), max(0.0, 20 * lines - na)
    ot_pay = (20 * lines + 200) * W * (min(ot, 0.10) * 1.2 + max(0.0, ot - 0.10) * 1.3)
    workers = (540 - unemp) * W + unemp * 0.5 * W + seas * 1.5 * W + ot_pay
    retire = 20 * W_PREV
    sup, adm_sal = 292.553 * WI * 0.88, 752 * WI * 0.88
    dept = (59.08455 * WI + 35 * 1307.32 * WI * 3 / 1000 + 12 * 1.6 * 1307.32 * WI * 3 / 1000
            + 0.005 * (rev["ATO"] + rev["BTO"]) + 7.2)
    pers_cash = (workers + retire + sup + adm_sal + dept) * 1.45 * 1.005
    pers_pl = pers_cash * 1.0475
    royalties = 0.02 * sum(rev[k] for k in pack)
    maint = 9 * CI * lines
    recond_cost = 1440.0 if recond else 0.0
    tech = 160.8 * CI + 1.6 * CI * tot + surveys * CI + maint + royalties + b87 + b88 + recond_cost
    adm = adv + sum(promo[k] * q[k] for k in q) + 96.6 * CI + 0.2 * CI * tot + 2.4 * CI * 50
    transp = 3.6 * CI * 50 + 24 * CI + (0.24 * (q["ATO"] + q["BTO"]) + 0.10 * (q["AMR"] + q["BMR"])) * CI
    duties = 55 * CI
    n_u, n_v = 4559.09 + n_qty, 3662.0 + n_qty * n_price
    s_u, s_v = 5707.5, 4036.0
    cn, cs = n_v / n_u, s_v / s_u
    n_use = {"ATO": 5.0, "AMR": 5 * q_amr / 100, "BTO": 3.5, "BMR": 3.5}
    s_use = {"ATO": 0.0, "AMR": 5 * (1 - q_amr / 100), "BTO": 3.5, "BMR": 3.5}
    rm_k = {k: prod[k] * (n_use[k] * cn + s_use[k] * cs) for k in prod}
    rm = sum(rm_k.values())
    common = (workers + retire + sup) * 1.45 * 1.005 * 1.0475 + 1.8 * CI * tot + b87 + b88 + 370 + maint
    fg_close, units_close, ucost = 0.0, {}, {}
    for k in prod:
        u0, v0 = stock0[k]
        cost_k = rm_k[k] + (common * prod[k] / tot if tot else 0.0)
        units = u0 + prod[k]
        uc = (v0 + cost_k) / units if units else 0.0
        ucost[k] = round(cost_k / prod[k], 2) if prod[k] else 0.0
        units_close[k] = round(units - q[k])
        fg_close += (units - q[k]) * uc
    dep = 370 + 165 + rd / 16
    op = sales + fg_close - 11557 - (rm + tech + adm + transp + duties + pers_pl + dep)
    fin = 170 + 0.05625 * bills
    pretax = op - 139 - fin + 30
    tax = 0.42 * max(0.0, pretax)
    cash_in = 9411 + 763 + 30 + bills + st
    cash_out = 702 + 350 + 4577 + pers_cash + adm + 2315 + duties + fin + tech + transp + rd + tax
    return dict(q={k: round(v) for k, v in q.items()}, net={k: round(v, 2) for k, v in net.items()},
                sales=round(sales), op=round(op), net_result=round(pretax - tax), cash_in=round(cash_in),
                cash_out=round(cash_out), cash_end=round(cash_in - cash_out), stock=units_close, ucost=ucost,
                ot=round(ot * 100, 1), seasonal=round(seas, 1), cap=round(cap),
                n_stock=round(n_u - sum(prod[k] * n_use[k] for k in prod)),
                s_stock=round(s_u - sum(prod[k] * s_use[k] for k in prod)), bills_cap=round(0.5 * sales),
                stock_value=round(fg_close + n_v + s_v - rm))


if __name__ == "__main__":
    check = p1(dict(ATO=541.12, AMR=0, BTO=0, BMR=50.191), dict(ATO=433, AMR=0, BTO=0, BMR=0), pA=21.80,
               reb_b=7.0, promo=dict(ATO=0.30, AMR=0, BTO=0, BMR=0.80), lines=16, n_qty=1100, n_price=1.102,
               b87=75, b88=75, rd=100, surveys=520, bills=5400, st=2300, pack=("ATO", "BMR"))
    print("CHECK DE1 (actual op -35, net -618, cash out 17 145):", check["op"], check["net_result"], check["cash_out"])
