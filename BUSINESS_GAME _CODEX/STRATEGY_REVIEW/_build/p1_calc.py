# -*- coding: utf-8 -*-
"""Period 1 calculator, calibrated on the result of the test round DE1 (16 Dec. 2026).

Costs: formulas of model.py, which reproduce the DE1 result pages (personnel, services, transport, financial
charges within 2 K-EUR; decisions 087 and 088 counted in the production cost, as observed).
Demand: ASSUMPTION drawn from one quarter of observation, competitors behaving as in DE1:
  A-TO  q = 541.12 KU x (price / 21.80) ^ -eA          (eA = 4.6: firm 2 against firm 3)
  B-MR  q = 50.19 KU x ((net - promotion) / 20.03) ^ -eB   (eB = 18: firms 3 and 4 against firm 1)
Run:  python STRATEGY_REVIEW/_build/p1_calc.py
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
CI, WI, ATT = 1.1922, 1.2266, 0.952
W, W_PREV = 919.05 * WI * 3 / 1000, 919.05 * 1.1572 * 3 / 1000
OLD_CAP = 34.295


def demand(pA, net_b, promo_b, eA=4.6, eB=18.0):
    return 541.12 * (pA / 21.80) ** -eA, 50.19 * ((net_b - promo_b) / 20.03) ** -eB


def p1(pA=21.80, promoA=0.30, prodA=433.0, pB=22.40, rebate=7.0, promoB=0.80, lines=16, recond=False,
       n_qty=1100.0, n_price=1.102, b87=75.0, b88=75.0, rd=100.0, adv=400.0, bills=5400.0, st=2300.0,
       sA=None, sB=None, eA=4.6, eB=18.0, buy_power=0.0, surveys=520.0):
    net_b0 = pB * (1 - rebate / 100)
    dA, dB = demand(pA, net_b0, promoB, eA, eB)
    dA = dA if sA is None else sA
    dB = dB if sB is None else sB
    cap = lines * (OLD_CAP + (15 if recond else 0)) * ATT
    prodA = min(prodA, cap * 1.30)                       # overtime ceiling 30 %
    ot = max(0.0, prodA / cap - 1)
    qA, qB = min(dA, 427.04 + prodA), min(dB, 434.681)
    net_b = pB * (1 - rebate / 100 - 0.01 * int(qB // 100))   # additional rebate per 100 KU [§2.2.2 p.21]
    sales_a, sales_b = qA * pA, qB * net_b
    sales = sales_a + sales_b
    w = W * (1 + buy_power / 100)
    na = 540 * 0.965 - 200
    unemp, seas = max(0.0, na - 20 * lines), max(0.0, 20 * lines - na)
    ot_pay = (20 * lines + 200) * w * (min(ot, 0.10) * 1.2 + max(0.0, ot - 0.10) * 1.3)
    workers = (540 - unemp) * w + unemp * 0.5 * w + seas * 1.5 * w + ot_pay
    retire = 20 * W_PREV
    k = 1 + buy_power / 100
    sup, adm_sal = 292.553 * WI * 0.88 * k, 752 * WI * 0.88 * k
    dept = (59.08455 * WI + 35 * 1307.32 * WI * 3 / 1000 + 12 * 1.6 * 1307.32 * WI * 3 / 1000) * k + 0.005 * sales_a + 7.2
    salaries = workers + retire + sup + adm_sal + dept
    pers_cash = salaries * 1.45 * 1.005
    pers_pl = pers_cash * 1.0475
    royalties = 0.02 * sales
    maint = 9 * CI * lines
    recond_cost = 1440.0 if recond else 0.0
    tech = 160.8 * CI + 1.6 * CI * prodA + surveys * CI + maint + royalties + b87 + b88 + recond_cost
    adm = adv + promoA * qA + promoB * qB + 96.6 * CI + 0.2 * CI * prodA + 2.4 * CI * 50
    transp = 3.6 * CI * 50 + 24 * CI + (0.24 * qA + 0.10 * qB) * CI
    duties = 55 * CI
    n_u, n_v = 4559.09 + n_qty, 3662.0 + n_qty * n_price
    rm = prodA * 5 * n_v / n_u
    direct = (workers + retire + sup) * 1.45 * 1.005 * 1.0475
    prod_cost = rm + direct + 1.8 * CI * prodA + b87 + b88 + 370 + maint
    unit_a = (5480 + prod_cost) / (427.04 + prodA)
    fg_close = (427.04 + prodA - qA) * unit_a + (434.681 - qB) * 13.98
    dep = 370 + 165 + rd / 16
    expenses = rm + tech + adm + transp + duties + pers_pl + dep
    op = sales + fg_close - 11557 - expenses
    fin = 170 + 0.05625 * bills
    pretax = op - 139 - fin + 30
    tax = 0.42 * max(0.0, pretax)
    net = pretax - tax
    cash_in = 9411 + 763 + 30 + bills + st
    cash_out = 702 + 350 + 4577 + pers_cash + adm + 2315 + duties + fin + tech + transp + rd + tax
    stock_value = fg_close + (n_v - rm) + 4036
    return dict(qA=round(qA, 1), qB=round(qB, 1), dA=round(dA), dB=round(dB), cap=round(cap), prodA=round(prodA),
                ot=round(ot * 100, 1), seasonal=round(seas, 1), unemp=round(unemp, 1), sales=round(sales),
                op=round(op), net=round(net), cash_in=round(cash_in), cash_out=round(cash_out),
                cash_end=round(cash_in - cash_out), stockA=round(427.04 + prodA - qA), stockB=round(434.681 - qB),
                n_stock=round(n_u - prodA * 5), unit_a=round(unit_a, 2), stock_value=round(stock_value),
                prod_cost_unit=round(prod_cost / prodA, 2), bills_cap=round(0.5 * sales), net_b=round(net_b, 2),
                pers_cash=round(pers_cash), tech=round(tech), adm=round(adm), transp=round(transp))


if __name__ == "__main__":
    a = p1(sA=541.12, sB=50.191)
    print("CHECK against DE1 (actual: op -35, net -618, cash out 17 145, personnel 4 975, tech 2 218, adm 964, transp 404, cost A 15,82, stock A 14,34)")
    print("  ", a)
