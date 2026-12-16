# -*- coding: utf-8 -*-
"""Period 2 of the TEST game (round DE2), starting from the state left by DE1 (AI_CONTEXT/GAME_LOG/DE1.md).

Costs: same formulas as p1_calc.py, which reproduce the DE1 result pages. Rates of the telex of test quarter 2
(ST 23 %, LT 21 %), coefficient 0.95 on new loans, storage service from this period [RULE_UPDATES U13, U22, U27].
Sales are inputs: they are scenarios, not forecasts of the game.
Run:  python STRATEGY_REVIEW/_build/p2_test_calc.py
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
CI, ATT, OLD_CAP = 1.2280, 0.952, 34.295


def storage_cost(v):
    return 70 + 0.01 * min(v, 6000) + 0.02 * max(0.0, min(v, 12000) - 6000) + 0.04 * max(0.0, v - 12000)


def p2(sA, sB, pA=19.50, promoA=0.30, prodA=600.0, pB=22.40, rebate=15.2, promoB=0.90, lines=16, recond=True,
       recond_price=80.0, b87=150.0, b88=0.0, rd=400.0, adv=400.0, surveys=82.0, buy_power=2.0, hire=0,
       bills=5000.0, st=2000.0, dividend=200.0, disc=3.0, disc_share=0.176):
    wi = 1.2266 * (1 + (122.80 / 119.22 - 1) + buy_power / 100)
    w = 919.05 * wi * 3 / 1000
    workers_n = 540 + hire
    na = workers_n * 0.96 - 200
    cap = lines * (OLD_CAP + (15 if recond else 0)) * ATT
    ot = max(0.0, prodA / cap - 1)
    qA, qB = min(sA, 318.92 + prodA), min(sB, 384.49)
    net_b = pB * (1 - rebate / 100 - 0.01 * int(qB // 100))
    sales_a, sales_b = qA * pA, qB * net_b
    sales = sales_a + sales_b
    unemp, seas = max(0.0, na - 20 * lines), max(0.0, 20 * lines - na)
    ot_pay = (20 * lines + 200) * w * (min(ot, 0.10) * 1.2 + max(0.0, ot - 0.10) * 1.3)
    workers = (workers_n - unemp) * w + unemp * 0.5 * w + seas * 1.5 * w + ot_pay + hire * 0.4 * CI
    sup, adm_sal = 292.553 * wi * 0.87, 752 * wi * 0.87          # survey F: 13 % in its second period
    dept = 59.08455 * wi + 35 * 1307.32 * wi * 3 / 1000 + 12 * 1.6 * 1307.32 * wi * 3 / 1000 + 0.005 * sales_a + 7.2
    salaries = workers + sup + adm_sal + dept
    pers_cash = salaries * 1.45 * 1.005
    pers_pl = pers_cash * (1 + 0.0825 - 0.04)
    maint = 9 * CI * lines
    royalties = 0.02 * sales
    recond_cost = 18 * recond_price if recond else 0.0
    n_u, n_v = 3494.09 + 1100, 3009.0 + 1100 * 1.102
    rm = prodA * 5 * n_v / n_u
    direct = (workers + sup) * 1.45 * 1.005 * (1 + 0.0825 - 0.04)
    prod_cost = rm + direct + 1.8 * CI * prodA + b87 + b88 + 370 + maint
    unit_a = (4572 + prod_cost) / (318.92 + prodA)
    fg_close = (318.92 + prodA - qA) * unit_a + (384.49 - qB) * 13.98
    stock_value = fg_close + (n_v - rm) + 4036
    storage = storage_cost(stock_value)
    tech = 160.8 * CI + 1.6 * CI * prodA + surveys * CI + maint + royalties + b87 + b88 + recond_cost + storage
    adm = adv + promoA * qA + promoB * qB + 96.6 * CI + 0.2 * CI * prodA + 2.4 * CI * 50
    transp = 3.6 * CI * 50 + 24 * CI + (0.24 * qA + 0.10 * qB) * CI
    duties = 55 * CI
    dep = 370 + 165 + (100 + rd) / 16
    expenses = rm + tech + adm + transp + duties + pers_pl + dep
    op = sales + fg_close - 9948 - expenses
    cash_sales = disc_share * sales * 1.2 if disc else 0.0
    fin = 2300 * 0.25 / 4 + 0.025 * 3200 + 2000 * 0.23 * 0.95 / 4 + 0.9 * 0.23 / 4 * bills + disc / 100 * cash_sales
    fin_income = 29.6 + 200 * 0.8 * 0.23 / 4
    bad = 0.01 * 15410
    pretax = op - bad - fin + fin_income
    tax = 0.42 * max(0.0, pretax - 618)                 # loss of period 1 carried within the fiscal year
    net = pretax - tax
    cash_in = (10010 - bad) + 763 + fin_income + 200 + 2000 + bills + st + cash_sales
    cash_out = 2300 + 350 + 3152 + pers_cash + adm + 2568 + duties + fin + tech + transp + rd + tax + dividend
    return dict(qA=round(qA), qB=round(qB), sales=round(sales), op=round(op), net=round(net), cap=round(cap),
                ot=round(ot * 100, 1), seasonal=round(seas, 1), unemp=round(unemp, 1), cash_in=round(cash_in),
                cash_out=round(cash_out), cash_end=round(559 + cash_in - cash_out), stockA=round(318.92 + prodA - qA),
                stockB=round(384.49 - qB), n_stock=round(n_u - prodA * 5), stock_value=round(stock_value),
                storage=round(storage), unit_cost=round(prod_cost / prodA, 2), bills_cap=round(0.5 * sales),
                net_b=round(net_b, 2), pers_cash=round(pers_cash), tech=round(tech), adm=round(adm),
                fin=round(fin), cash_sales=round(cash_sales))


if __name__ == "__main__":
    for lab, sA, sB in (("low", 500, 90), ("central", 650, 170), ("high", 780, 280)):
        print(lab, p2(sA, sB))
