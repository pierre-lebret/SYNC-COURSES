# -*- coding: utf-8 -*-
"""Mirage strategy charter (Universe 33, Team 05): every computed figure of the document.

Run:  python STRATEGY/_build/model.py
Facts are copied from the AI_CONTEXT sheets (manual page in the comment).
Everything in ASSUMPTIONS is a working hypothesis of the team, not a rule of the game.
Units: KU = thousand units, K-EUR = thousand euros, prices in EUR per unit.
"""
import json
import math
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent

# --------------------------------------------------------------------------- FACTS
GPI_END = {-3: 103.00, -2: 107.12, -1: 112.48, 0: 119.22}      # screen General Infos p.106-133
WAGE_INDEX_P0 = 115.72                                         # screen General Infos p.133
WORKER_WAGE_P3 = 919.05                                        # EUR/month, P-3  [§4.2.2.2 p.40]
SUPERVISORS_P3 = 292.553                                       # K-EUR/quarter   [§4.2.2.2 p.40]
ADMIN_P3 = 752.0                                               # K-EUR/quarter   [§4.2.2.3 p.41]
SALES_MGMT_P3 = 59.08455                                       # K-EUR/quarter   [§4.2.2.1 p.40]
REP_TO_P3 = 1307.32                                            # EUR/month fixed [§2.1.2.2 p.18]
SOCIAL = 0.45                                                  # [§4.3.1 p.41]
VACATION_ALLOC = 0.0825                                        # [§6.1.1.3.3 p.59]
PVR = {1: .035, 2: .04, 3: .21, 4: .045, 5: .035, 6: .04, 7: .21, 8: .045}   # [§4.7 p.43]
OLD_CAP = 617.310 / 18                                         # 34.295 KU per old M1 [§3.4.5 p.35]
NEW_CAP = 65.0                                                 # KU per new M1 [§3.4.2.2 p.33]
M1_PRICE_P3 = 270.0                                            # K-EUR, P-3 [§3.4.2.2 p.33]
N_GRID_P1 = {  # EUR/unit, applicable to orders of P1 [screen Raw Materials, P0, p.135]
    1: [1.224, 1.194, 1.163, 1.133, 1.102, 1.071],
    2: [1.194, 1.163, 1.133, 1.102, 1.071, 1.041],
    3: [1.163, 1.133, 1.102, 1.071, 1.041, 1.010],
    4: [1.133, 1.102, 1.071, 1.041, 1.010, 0.979],
}
# N list price published at the end of each period, < 1000 KU, 1 period [§1.6.2 p.15-16]
N_HIST = {0: 1.22, -1: 1.09, -2: 1.24, -3: 1.28, -4: 1.00, -5: 0.96, -6: 1.02, -7: 1.08,
          -8: 0.78, -9: 0.67, -10: 0.80, -11: 0.94, -12: 0.68, -13: 0.58, -14: 0.78, -15: 0.82,
          -16: 0.59, -17: 0.52, -18: 0.70, -19: 0.74, -20: 0.55, -21: 0.48, -22: 0.64, -23: 0.68,
          -24: 0.50, -25: 0.43, -26: 0.58, -27: 0.62}

# --------------------------------------------------------------------------- ASSUMPTIONS
ASSUMPTIONS = {
    "inflation_per_quarter": 0.045,   # mean of +3, +4, +5, +6 % observed P-3..P0
    "attendance": 0.93,               # as in P0 [screen General Infos p.133]
    "st_rate": 0.24, "lt_rate": 0.22, # memo P0 kept constant [p.90]
    "new_machines_run_first": True,   # not stated by the manual [§3.4.2.3 p.33]
    "factoring_cap_share_of_sales": 0.5,  # 50 % of turnover [§5.2.2.2.1 p.49], taken on pre-tax sales
    "y2_N_contract_price": 1.05,      # EUR/unit, price of the contract signed in P4 (not known)
}
G = ASSUMPTIONS["inflation_per_quarter"]
ATT = ASSUMPTIONS["attendance"]

# Sales scenarios, KU per quarter P1..P8 (assumptions; the guide gives P1: 500 / 560 / 620)
A_CENTRAL = [560, 505, 385, 470, 577, 520, 397, 484]          # year 1 = last year, year 2 = +3 %
A_LOW = [500, 451, 344, 420, 500, 451, 344, 420]              # -10.7 %, flat in year 2
A_HIGH = [620, 559, 426, 520, 651, 587, 447, 546]             # +10.7 %, +5 % in year 2
BMR = {"low": [60, 70, 85, 65, 45, 50, 60, 0],
       "central": [90, 100, 120, 95, 30, 0, 0, 0],
       "high": [120, 130, 155, 30, 0, 0, 0, 0]}
BTO = {"low": [0, 10, 20, 14, 15, 22, 30, 22],
       "central": [0, 18, 40, 28, 30, 45, 60, 45],
       "high": [0, 25, 60, 45, 50, 80, 110, 80]}
A_SALES = {"low": A_LOW, "central": A_CENTRAL, "high": A_HIGH}
ADS = {"low": [400] * 8,
       "central": [400, 500, 600, 650, 700, 700, 700, 700],
       "high": [400, 500, 600, 700, 750, 750, 750, 750]}
K_STOCK_A = [0.594, 0.75, 0.55, 0.57, 0.58, 0.73, 0.54, 0.51]  # closing stock target / next quarter sales


def near(a, b, tol=1.0):
    return abs(a - b) <= tol


# --------------------------------------------------------------------------- 1. P0 reproduced
def check_p0():
    """The cost formulas of the manual must give back the P0 screens."""
    ci = GPI_END[-1] / 100            # costs of P0 follow the index of end P-1
    wi = WAGE_INDEX_P0 / 100
    prod, s_a, s_b = 540.0, 467.154, 93.722
    tech = (75.6 + 85.2 + 1.0 * prod + 0.6 * prod + 22) * ci + 17 * 9 * ci
    adm = 400 + 0.30 * s_a + 0.80 * s_b + 96.6 * ci + 0.2 * prod * ci + 2.4 * 50 * ci
    transp = 3.6 * 50 * ci + 24 * ci + (0.24 * s_a + 0.10 * s_b) * ci
    assert near(tech, 1349) and near(adm, 980) and near(transp, 366), (tech, adm, transp)
    workers = 560 * WORKER_WAGE_P3 * wi * 3 / 1000
    sales_dept = (SALES_MGMT_P3 * wi + 35 * REP_TO_P3 * wi * 3 / 1000 + 0.005 * s_a * 20.60
                  + 12 * 1.6 * REP_TO_P3 * wi * 3 / 1000 + 12 * 0.6)
    salaries = workers + SUPERVISORS_P3 * wi + ADMIN_P3 * wi + sales_dept
    assert near(salaries, 3365, 2), salaries
    k = (1 + SOCIAL) * (1 + VACATION_ALLOC - 0.0365)
    assert near((workers + SUPERVISORS_P3 * wi) * k, 3224, 3)      # direct labor
    assert near(sales_dept * k, 561, 2) and near(ADMIN_P3 * wi * k, 1320, 2)
    assert near(126.8 + 18 * 13.5, 370) and near(84 + 54.2 + 26.4, 165)
    assert near(0.025 * 3400 + 0.075 * 4341, 411)                    # financial expenses P0
    assert near(0.01 * 9662 * 1.2, 116)                              # bad debts P0
    assert near(4577 / 6, 763) and near(11576 * 1.2 - 4341, 9550)    # VAT refund, receivables
    assert near(0.5 * (6284 + 11557), 8921) and near(0.4 * 25382 - 4900, 5253)
    assert 474194 + 420000 - 467154 == 427040
    assert near(25382 + 4900 + 4577 + 2315 + 702, 37877)
    assert near(WAGE_INDEX_P0, 108.15 * (1 + (112.48 / 107.12 - 1) + 0.02), 0.02)  # indexation rule
    print("check_p0: the cost formulas reproduce the P0 screens  OK")


# --------------------------------------------------------------------------- 2. capacity
def workers_at(t):
    return 560 - 20 * ((t + 1) // 2)        # 20 retire at the start of each odd quarter [§3.3.2.2.2 p.31]


def capacity_table():
    rows = []
    for t in range(1, 9):
        n = workers_at(t)
        na = n * (1 - PVR[t]) - 200
        lines = na / 20
        old_only = math.floor(lines) * OLD_CAP * ATT
        with2 = (2 * NEW_CAP + max(0, math.floor(lines) - 2) * OLD_CAP) * ATT
        with4 = (4 * NEW_CAP + max(0, math.floor(lines) - 4) * OLD_CAP) * ATT
        rows.append(dict(t=t, workers=n, pvr=PVR[t], available=round(na, 1), lines=round(lines, 1),
                         old_only=round(old_only), with2=round(with2), with4=round(with4)))
    return rows


# --------------------------------------------------------------------------- 3. N price season
def n_season():
    """Ratio list price published at end of Q1 / end of previous Q4, and Q3 / Q4."""
    out = []
    for q4 in (-4, -8, -12, -16, -20, -24):
        out.append(dict(q4=q4, q1_over_q4=round(N_HIST[q4 + 1] / N_HIST[q4], 3),
                        q3_over_prev_q4=round(N_HIST[q4 + 3] / N_HIST[q4], 3)))
    return out


# --------------------------------------------------------------------------- 4. survey F
def survey_f():
    base = (SUPERVISORS_P3 + ADMIN_P3) * WAGE_INDEX_P0 / 100 * (1 + SOCIAL)   # P0 wage level
    cost = 500 * GPI_END[0] / 100
    cum = lambda start: sum((0.12 + 0.01 * (t - start)) * base for t in range(start, 9))
    return dict(cost=round(cost, 1), base=round(base), first=round(0.12 * base),
                cum_p1=round(cum(1)), cum_p2=round(cum(2)), wait_cost=round(cum(1) - cum(2)),
                payback_quarters=next(n for n in range(1, 9)
                                      if sum((0.12 + 0.01 * i) * base for i in range(n)) >= cost))


# --------------------------------------------------------------------------- 5. simulation
def simulate(sc="central", f_period=1, machines=None, n_contract_p1=1250, discount_104=0.0,
             prod_a_p1=433.0, detail=False):
    """Quarter by quarter P1..P8. machines = {delivery period: number of new M1}."""
    machines = {3: 2} if machines is None else machines
    sA, sBM, sBT, ads = A_SALES[sc], BMR[sc], BTO[sc], ADS[sc]
    gpi = dict(GPI_END)
    for t in range(1, 9):
        gpi[t] = gpi[t - 1] * (1 + G)
    wi = WAGE_INDEX_P0
    # state at the end of P0 [screens p.129-135]
    cash, equity = 0.0, 25382.0
    fg = {"A": [427.040, 5480.0], "BM": [434.681, 6077.0], "BT": [0.0, 0.0]}
    n_u, n_v, s_u, s_v = 4559.09, 3662.0, 3707.5, 2622.0
    lt_exc, lt_2000, lt_new = 3400.0, 1500.0, []
    prev_ht, prev_ti, prev_fact = 11576.0, 13891.0, 0.0
    receivable = 9550.0                       # P0 sales already net of the 4,341 paid cash
    rm_payable, rm_paid_prev, mach_paid_prev = 4577.0, 4577.0, 0.0
    vat_due, st_loan, st_interest_due, overdraft = 2315.0, 0.0, 0.0, 702.0
    placed = 0.0
    new_m, new_cost, pretax_ytd, tax_ytd, prev_net = 0, [], 0.0, 0.0, 254.0
    coef = 1.0
    pA, pB = 21.80, 23.70
    n_to, n_mr = 37, 10
    w_prev = WORKER_WAGE_P3 * wi / 100 * 3 / 1000
    out = []
    for t in range(1, 9):
        ci = gpi[t - 1] / 100
        wi = wi * (1 + (gpi[t - 1] / gpi[t - 2] - 1))             # decision 95 = 0
        if t > 1:
            pA, pB = pA * (1 + G), pB * (1 + G)
        n_workers, pvr = workers_at(t), PVR[t]
        w = WORKER_WAGE_P3 * wi / 100 * 3 / 1000
        # machines delivered this period: price at signing (t-1) plus inflation of that period
        if t in machines:
            price = M1_PRICE_P3 * gpi[t - 1] / 100
            new_m += machines[t]
            new_cost += [price] * machines[t]
            mach_ti = machines[t] * price * 1.2
            lt_new.append([machines[t] * price, machines[t] * price / 8, t])   # LT loan asked in t-1
            lt_in = machines[t] * price
        else:
            mach_ti, lt_in = 0.0, 0.0
        # production decided on the forecast (central for P1, then the scenario itself)
        fc = (lambda arr_c, arr_s, i: arr_c[i] if t == 1 else arr_s[i])
        nxt = lambda arr, i: arr[i + 1] if i + 1 < 8 else arr[4] * 1.03
        fA, fA1 = fc(A_CENTRAL, sA, t - 1), (nxt(A_CENTRAL, t - 1) if t == 1 else nxt(sA, t - 1))
        prodA = prod_a_p1 if t == 1 else max(0.0, fA + K_STOCK_A[t - 1] * fA1 - fg["A"][0])
        if t == 1:
            prodBT = 0.0
        elif t == 2:
            prodBT = 35.0
        else:
            prodBT = max(0.0, sBT[t - 1] + 0.5 * nxt(sBT, t - 1) - fg["BT"][0])
        rp = prodA + prodBT
        ln_new = min(new_m, math.ceil(rp / (NEW_CAP * ATT)))
        rest = max(0.0, rp - ln_new * NEW_CAP * ATT)
        ln_old = min(18, math.ceil(rest / (OLD_CAP * ATT) - 1e-9))
        na = n_workers * (1 - pvr) - 200
        min_lines = math.ceil((na - 0.10 * n_workers) / 20 - 1e-9)
        if ln_new + ln_old < min_lines:
            ln_old = min(18, min_lines - ln_new)
        lines = ln_new + ln_old
        # capacity limit: beyond real capacity, overtime up to 30 % [§3.5.3 p.36; §4.4.2 p.42]
        cap_rc = (ln_new * NEW_CAP + ln_old * OLD_CAP) * ATT
        ot = max(0.0, rp / cap_rc - 1) if cap_rc else 0.0
        if ot > 0.30:
            k_cut = 1.30 * cap_rc / rp
            prodA, prodBT, rp, ot = prodA * k_cut, prodBT * k_cut, rp * k_cut, 0.30
        if ot < 1e-9:
            ot = 0.0
        seasonal, unemp = max(0.0, 20 * lines - na), max(0.0, na - 20 * lines)
        # raw materials
        n_del = (n_contract_p1 if t <= 4 else 0.0)
        n_price = N_GRID_P1[4][1] if n_contract_p1 < 1500 else N_GRID_P1[4][3]
        n_buy_v = n_del * n_price
        y2 = 0.0
        if 4 <= t <= 7:
            y2 = 2600.0 if sc == "central" else (2300.0 if sc == "low" else 2900.0)
        n_buy_v += y2 * ASSUMPTIONS["y2_N_contract_price"]
        if t == 8:
            top = max(0.0, math.ceil((prodA_plan8(sA, fg) * 5 + 1000 - n_u) / 100) * 100)
            y2 += top
            n_buy_v += top * ASSUMPTIONS["y2_N_contract_price"] * (1 + G) ** 4
        s_del, s_buy_v = (2000.0, 1414.0) if t == 1 else (0.0, 0.0)   # last S delivery [§3.2.3.2 p.29]
        n_u, n_v = n_u + n_del + y2, n_v + n_buy_v
        s_u, s_v = s_u + s_del, s_v + s_buy_v
        n_use, s_use = prodA * 5 + prodBT * 7 * 0.6, prodBT * 7 * 0.4
        spot = max(0.0, n_use - n_u)
        rm_used = n_use * n_v / n_u + s_use * s_v / s_u
        rmA, rmBT = prodA * 5 * n_v / n_u, prodBT * (4.2 * n_v / n_u + 2.8 * s_v / s_u)
        n_v, n_u = n_v - n_use * n_v / n_u, n_u - n_use
        s_v, s_u = s_v - s_use * s_v / s_u, s_u - s_use
        # sales (limited by what is available)
        avail = {"A": fg["A"][0] + prodA, "BM": fg["BM"][0], "BT": fg["BT"][0] + prodBT}
        q = {"A": min(sA[t - 1], avail["A"]), "BM": min(sBM[t - 1], avail["BM"]),
             "BT": min(sBT[t - 1], avail["BT"])}
        extra = 0.01 * math.floor(q["BM"] / 100)                       # additional MR rebate [§2.2.2 p.21]
        net_bm = pB * (1 - 0.07 - extra)
        sales_a, sales_bt, sales_bm = q["A"] * pA, q["BT"] * pB, q["BM"] * net_bm
        sales_ht = sales_a + sales_bt + sales_bm
        # expenses
        surveys = (82 if t == 1 else (62 if t in (4, 8) else 42)) + (500 if t == f_period else 0)
        royalties = 0.02 * (sales_a + sales_bt)
        maint = 9 * ci * lines
        tech = (75.6 + 85.2) * ci + 1.6 * ci * rp + surveys * ci + maint + royalties
        promo = 0.30 * q["A"] + 0.80 * q["BM"] + 0.30 * q["BT"]
        adm = ads[t - 1] + promo + 96.6 * ci + 0.2 * ci * rp + 2.4 * ci * (n_to + n_mr + 3)
        transp = 3.6 * ci * (n_to + n_mr + 3) + 24 * ci + (0.24 * (q["A"] + q["BT"]) + 0.10 * q["BM"]) * ci
        duties = 55 * ci
        f_cut = (0.12 + 0.01 * (t - f_period)) if (f_period and t >= f_period) else 0.0
        ot_pay = (20 * lines + 200) * w * (min(ot, 0.10) * 1.2 + max(0.0, ot - 0.10) * 1.3)
        workers_pay = (n_workers - unemp) * w + unemp * 0.5 * w + seasonal * 1.5 * w + ot_pay
        retire = 20 * w_prev if t % 2 == 1 else 0.0
        sup, adm_sal = SUPERVISORS_P3 * wi / 100 * (1 - f_cut), ADMIN_P3 * wi / 100 * (1 - f_cut)
        sales_dept = (SALES_MGMT_P3 * wi / 100 + n_to * REP_TO_P3 * wi / 100 * 3 / 1000
                      + 0.005 * (sales_a + sales_bt)
                      + n_mr * 1.6 * REP_TO_P3 * wi / 100 * 3 / 1000 + n_mr * 0.6)
        salaries = workers_pay + retire + sup + adm_sal + sales_dept
        pers_cash = salaries * (1 + SOCIAL)
        kv = 1 + VACATION_ALLOC - pvr
        pers_pl = pers_cash * kv
        dep_equip = 126.8 + 18 * 13.5 + sum(0.05 * c for c in new_cost)
        depreciation = dep_equip + 164.6
        direct_labor = (workers_pay + retire + sup) * (1 + SOCIAL) * kv
        common = direct_labor + 1.8 * ci * rp + dep_equip + maint
        prod_cost = {"A": rmA + common * prodA / rp, "BT": rmBT + common * prodBT / rp, "BM": 0.0}
        prod_u = {"A": prodA, "BT": prodBT, "BM": 0.0}
        fg_open_v = sum(v for _, v in fg.values())
        for k in fg:
            units, val = fg[k][0] + prod_u[k], fg[k][1] + prod_cost[k]
            unit_cost = val / units if units else 0.0
            fg[k] = [units - q[k], val - q[k] * unit_cost]
        fg_close_v = sum(v for _, v in fg.values())
        expenses = rm_used + tech + adm + transp + duties + pers_pl + depreciation
        operating = sales_ht + (fg_close_v - fg_open_v) - expenses
        bad = 0.01 * prev_ti
        # financing and cash (small fixed point on tax and financing cost)
        lt_exc -= 100
        rep_lt = 100 + (250 if lt_2000 > 0 else 0)
        lt_2000 = max(0.0, lt_2000 - 250)
        int_new = 0.0
        for loan in lt_new:
            if t > loan[2]:
                rep_lt += loan[1]
                loan[0] -= loan[1]
                int_new += loan[0] * ASSUMPTIONS["lt_rate"] * coef / 4
        int_lt = 0.025 * lt_exc + int_new
        int_od = overdraft * 2 * ASSUMPTIONS["st_rate"] / 4
        cash_sales = discount_104_share(discount_104) * sales_ht * 1.2
        div = 0.3 * max(0.0, prev_net) if (t >= 3 and st_loan == 0) else 0.0
        fin_income = 29.6 + placed * 0.8 * ASSUMPTIONS["st_rate"] / 4
        inflow = (receivable - bad + (rm_paid_prev + mach_paid_prev) / 6 + fin_income
                  + lt_in + cash_sales + placed)
        base_out = (st_loan + overdraft + rep_lt + rm_payable + pers_cash + adm + vat_due + div
                    + mach_ti + duties + tech + transp + int_lt + int_od + st_interest_due
                    + discount_104 * cash_sales + spot * 1.5 * 1.5)
        fact, loan_new, tax = 0.0, 0.0, 0.0
        for _ in range(6):
            fin_exp = int_lt + int_od + st_interest_due + 0.054 * fact + discount_104 * cash_sales
            pretax = operating - bad - fin_exp + fin_income
            due = 0.34 * max(0.0, pretax_ytd + pretax)
            tax = max(due - tax_ytd, -tax_ytd if t in (4, 8) else 0.0)
            pre = cash + inflow - base_out - tax
            need = max(0.0, 400 - pre)
            cap = ASSUMPTIONS["factoring_cap_share_of_sales"] * sales_ht - cash_sales
            fact = min(need / (1 - 0.054), max(0.0, cap))
            loan_new = max(0.0, need - fact * (1 - 0.054))
        cash_end = pre + fact * (1 - 0.054) + loan_new
        placed = cash_end - 400 if cash_end - 400 > 200 else 0.0
        cash_end -= placed
        net = pretax - tax
        equity += net - div
        pretax_ytd += pretax
        tax_ytd += tax
        # balance sheet side used by the rating
        lt_debt = lt_exc + lt_2000 + sum(l[0] for l in lt_new)
        rm_deliv_ti = (n_buy_v + s_buy_v) * 1.2
        vac_prov = max(0.0, sum(o["pers_cash"] * (VACATION_ALLOC - PVR[o["t"]])
                                for o in out if (o["t"] - 1) // 4 == (t - 1) // 4)
                       + pers_cash * (VACATION_ALLOC - pvr))
        debts = lt_debt + loan_new + rm_deliv_ti + 0.2 * sales_ht + vac_prov
        r1 = equity / (equity + debts) * 100
        r2 = (fg_open_v + fg_close_v) / 2 / sales_ht * 100
        rating = (1 if r1 > 50 else 2 if r1 > 33 else 3) + (1 if r2 < 10 else 2 if r2 < 50 else 3) + 1.0
        coef_next = {3: .75, 4: .85, 5: .95, 6: 1.0, 7: 1.05, 8: 1.15, 9: 1.25}[int(rating)]
        if detail and t == 1:
            return dict(collections_P0_sales=round(receivable - bad), vat_refund=round(rm_paid_prev / 6),
                        financial_revenue=round(fin_income), total_in=round(inflow),
                        overdraft_and_interest=round(overdraft + int_od), loan_repayments=rep_lt,
                        raw_materials_P0=round(rm_payable), personnel=round(pers_cash),
                        admin_services=round(adm), vat_on_P0_sales=round(vat_due), duties=round(duties),
                        technical_services=round(tech), transport=round(transp), lt_interest=round(int_lt),
                        total_out=round(base_out + tax), before_financing=round(pre),
                        bills_discounted=round(fact), discount_cost=round(0.054 * fact),
                        st_loan=round(loan_new), cash_end=round(cash_end), sales_ht=round(sales_ht))
        out.append(dict(
            t=t, pA=round(pA, 2), pB=round(pB, 2), prodA=round(prodA), prodBT=round(prodBT),
            lines=lines, ln_new=ln_new, ln_old=ln_old, seasonal=round(seasonal, 1), unemp=round(unemp, 1),
            unemp_rate=round(unemp / n_workers * 100, 1), sA=round(q["A"]), sBM=round(q["BM"]),
            sBT=round(q["BT"]), sales_ht=round(sales_ht), sales_a=round(sales_a),
            stockA=round(fg["A"][0]), stockBM=round(fg["BM"][0]), stockBT=round(fg["BT"][0]),
            fg_units=round(sum(u for u, _ in fg.values())), fg_value=round(fg_close_v),
            n_stock=round(n_u), s_stock=round(s_u), n_use=round(n_use), spot=round(spot),
            operating=round(operating), fin_exp=round(fin_exp), pretax=round(pretax), tax=round(tax),
            net=round(net), div=round(div), cash=round(cash_end), placed=round(placed),
            fact=round(fact), st_loan=round(loan_new), st_need=round(fact + loan_new),
            lt_debt=round(lt_debt), equity=round(equity), r1=round(r1, 1), r2=round(r2, 1),
            rating=rating, pers_cash=pers_cash, w=w, ci=ci, ot=round(ot * 100, 1), ot_pay=ot_pay,
            cash_in=round(inflow), cash_out=round(base_out + tax), ads=ads[t - 1],
            royalties=round(royalties), tech=round(tech), adm=round(adm), transp=round(transp),
            pers=round(pers_cash), unit_cost_A=round(fg["A"][1] / fg["A"][0], 2) if fg["A"][0] else 0))
        # roll forward
        st_interest_due = loan_new * ASSUMPTIONS["st_rate"] * (coef if t >= 2 else 1.0) / 4
        st_loan, overdraft = loan_new, 0.0
        receivable = sales_ht * 1.2 - fact - cash_sales
        prev_ht, prev_ti, prev_fact = sales_ht, sales_ht * 1.2, fact
        rm_paid_prev, mach_paid_prev = rm_payable + spot * 1.5 * 1.5, mach_ti
        rm_payable, vat_due = rm_deliv_ti, 0.2 * sales_ht
        coef, prev_net, w_prev = coef_next, net, w
        if t == 4:
            pretax_ytd, tax_ytd = 0.0, 0.0
    return out


def prodA_plan8(sA, fg):
    """Upper bound of the N-consuming production of P8, used only to size the last order."""
    return max(0.0, sA[7] + K_STOCK_A[7] * sA[4] * 1.03 - fg["A"][0]) + 60


def discount_104_share(rate):
    """Share of sales paid cash observed for each discount rate of the past [screens Cash situation]."""
    return {0.0: 0.0, 0.03: 0.176, 0.045: 0.204, 0.075: 0.312}[rate]


def year(rows, y, key):
    return sum(r[key] for r in rows if (r["t"] - 1) // 4 == y - 1)


# --------------------------------------------------------------------------- 6. CSR levers (section 4.4)
S_VALUE_P1 = (2622.0 + 1414.0) / (3707.5 + 2000.0)   # EUR per unit of S after the last delivery of P1


def csr(rows, tax=0.34):
    """Cost of the CSR levers, K-EUR. Only the recycled packaging is inside the scenario figures."""
    pack = {y: year(rows, y, "royalties") for y in (1, 2)}
    rev = {y: year(rows, y, "sales_ht") for y in (1, 2)}
    # B-TO towards 100 % N, +10 points a quarter from the quarter after the B-MR stock is sold [§3.2.2.2 p.27-28]
    empty = [r["t"] for r in rows if r["t"] > 1 and r["stockBM"] == 0]
    start = empty[0] + 1 if empty and empty[0] < 8 else None
    steps = {t: min(4, t - start + 1) for t in range(start, 9)} if start else {}
    extra_n = sum(r["prodBT"] * 7 * 0.10 * steps[r["t"]] for r in rows if r["t"] in steps)   # KU of N
    n_price = ASSUMPTIONS["y2_N_contract_price"]
    path = dict(first_period=start, quality={t: 60 + 10 * s for t, s in steps.items()},
                extra_n_ku=round(extra_n), cash=round(extra_n * n_price),
                result_before_tax=round(extra_n * (n_price - S_VALUE_P1)))
    # decisions 87 and 88 at 50 K-EUR each per quarter (effect not documented)
    budgets = dict(per_quarter=100, pre_tax_year=400, net_year=round(400 * (1 - tax)))
    # social effort 0.5 % of the payroll from P2, cumulative and irreversible [§4.3.2 p.41]
    payroll = {r["t"]: r["pers_cash"] / (1 + SOCIAL) for r in rows}
    effort = {t: 0.005 * payroll[t] for t in range(2, 9)}
    social = dict(p2=round(effort[2], 1), p8=round(effort[8], 1), total_p2_p8=round(sum(effort.values())),
                  total_if_charged=round(sum(effort.values()) * (1 + SOCIAL)))
    # a 15th line in P1: 20 workers back at work instead of technical unemployment (50 % wage), plus maintenance
    r1 = rows[0]
    line15 = dict(unemp_14=round(r1["unemp"], 1), unemp_15=round(r1["unemp"] - 20, 1),
                  rate_14=round(r1["unemp"] / workers_at(1) * 100, 1),
                  rate_15=round((r1["unemp"] - 20) / workers_at(1) * 100, 1),
                  cost=round(20 * 0.5 * r1["w"] * (1 + SOCIAL) + 9 * r1["ci"]))
    # every lever funded: packaging, 87 and 88 over 8 quarters, social effort P2-P8, B-TO path
    all_in = sum(pack.values()) + 8 * budgets["per_quarter"] + sum(effort.values()) + path["result_before_tax"]
    # levers outside the scenario figures (87, 88 from P1, social effort from P2, B-TO path): effect on net result
    extra = {1: 400 + sum(effort[t] for t in (2, 3, 4)),
             2: 400 + sum(effort[t] for t in (5, 6, 7, 8)) + path["result_before_tax"]}
    net = {y: year(rows, y, "net") for y in (1, 2)}
    pre = {y: year(rows, y, "pretax") for y in (1, 2)}
    # tax is 34 % of the profit of the year, nothing when the year makes a loss
    tax_saved = {y: tax * (max(0.0, pre[y]) - max(0.0, pre[y] - extra[y])) for y in (1, 2)}
    return dict(packaging=pack, packaging_share={y: round(pack[y] / rev[y] * 100, 2) for y in (1, 2)},
                bto_path=path, budgets_87_88=budgets, social_effort=social, line15_p1=line15,
                all_levers_8q_before_tax=round(all_in),
                net_with_all_levers={y: round(net[y] - extra[y] + tax_saved[y]) for y in (1, 2)},
                net_without=net)


def summary(rows):
    s = {}
    for y in (1, 2):
        last = rows[4 * y - 1]
        s[y] = dict(revenue=year(rows, y, "sales_ht"), net=year(rows, y, "net"),
                    operating=year(rows, y, "operating"), sA=year(rows, y, "sA"),
                    sBT=year(rows, y, "sBT"), sBM=year(rows, y, "sBM"), fg_units=last["fg_units"],
                    r1=last["r1"], r2=last["r2"], rating=last["rating"], cash=last["cash"] + last["placed"],
                    st_need=last["st_need"], equity=last["equity"], div=year(rows, y, "div"),
                    fin_exp=year(rows, y, "fin_exp"))
    return s


def show(title, rows, keys):
    print("\n" + title)
    print("  " + " ".join(f"{k:>9}" for k in keys))
    for r in rows:
        print("  " + " ".join(f"{r[k]:>9}" for k in keys))


if __name__ == "__main__":
    check_p0()
    res = {}

    cap = capacity_table()
    show("CAPACITY  lines the permanent workers can serve, real capacity in KU at 93 % attendance",
         cap, ["t", "workers", "available", "lines", "old_only", "with2", "with4"])
    res["capacity"] = cap

    ns = n_season()
    show("N LIST PRICE  ratio to the price published at the end of the previous Q4", ns,
         ["q4", "q1_over_q4", "q3_over_prev_q4"])
    res["n_season"] = ns

    f = survey_f()
    print("\nSURVEY F", f)
    res["survey_f"] = f

    price_p1, price_p2 = M1_PRICE_P3 * 1.1922 * (1 + G), M1_PRICE_P3 * 1.1922 * (1 + G) ** 2
    print(f"\nNEW M1  ordered P1: {price_p1:.1f} K-EUR, ordered P2: {price_p2:.1f} K-EUR (list x index, no surcharge)")
    res["m1_price"] = dict(p1=round(price_p1, 1), p2=round(price_p2, 1))

    runs = {
        "central": simulate("central"), "low": simulate("low"), "high": simulate("high"),
        "central_noF": simulate("central", f_period=None),
        "central_F_P2": simulate("central", f_period=2),
        "central_no_machine": simulate("central", machines={}),
        "central_4_machines": simulate("central", machines={3: 2, 5: 2}),
        "low_no_machine": simulate("low", machines={}),
        "central_keep_discount": simulate("central", discount_104=0.075),
        "low_noF": simulate("low", f_period=None),
        "central_p1_510": simulate("central", prod_a_p1=510.0),
        "low_p1_510": simulate("low", prod_a_p1=510.0),
        "high_no_machine": simulate("high", machines={}),
    }
    keys1 = ["t", "pA", "prodA", "prodBT", "lines", "ln_new", "seasonal", "unemp", "sA", "sBM", "sBT",
             "stockA", "stockBM", "fg_units", "n_stock"]
    keys2 = ["t", "sales_ht", "operating", "fin_exp", "net", "div", "cash", "placed", "fact", "st_loan",
             "lt_debt", "equity", "r1", "r2", "rating"]
    for name in ("central", "low", "high"):
        show(f"{name.upper()}  volumes (KU), lines, workers, stocks", runs[name], keys1)
        show(f"{name.upper()}  K-EUR", runs[name], keys2)
    print("\nYEAR SUMMARIES (revenue, net result K-EUR; year-end values)")
    for name, rows in runs.items():
        s = summary(rows)
        print(f"  {name:<22} Y1 rev {s[1]['revenue']:>6} net {s[1]['net']:>6} | Y2 rev {s[2]['revenue']:>6} "
              f"net {s[2]['net']:>6} | P1 need {rows[0]['st_need']:>5} P2 need {rows[1]['st_need']:>5} "
              f"| P3 seasonal {rows[2]['seasonal']:>5} P7 seasonal {rows[6]['seasonal']:>5}")
        res[name] = dict(rows=[{k: v for k, v in r.items() if k not in ("pers_cash", "w", "ci", "ot_pay")}
                                   for r in rows], summary=s)

    # the N contract of P1: stock left at the end of each period without the year-2 contract
    print("\nN CONTRACT P1  1,250 KU x 4 at", N_GRID_P1[4][1], "EUR ->", 1250 * 4 * N_GRID_P1[4][1], "K-EUR;",
          "team draft 2,000 x 4 at", N_GRID_P1[4][3], "->", 2000 * 4 * N_GRID_P1[4][3])
    for name in ("low", "central", "high"):
        st, line = 4559.09, []
        for r in runs[name][:4]:
            st += 1250 - r["n_use"]
            line.append(round(st))
        print(f"  {name:<8} N stock end P1..P4 with the P1 contract only: {line}")
        res[f"n_path_{name}"] = line
    print("\nP1 CASH BUDGET (K-EUR), F ordered in P1, discount 104 = 0")
    for name in ("low", "central", "high"):
        d = simulate(name, detail=True)
        res[f"p1_cash_{name}"] = d
        print(f"  {name:<8}", d)
    d = simulate("low", f_period=None, detail=True)
    res["p1_cash_low_noF"] = d
    print("  low, no F", d)

    def saving(with_m, without_m):
        """Cash saved each quarter by the machines: seasonal staff, technical unemployment, overtime, maintenance."""
        cum, line = 0.0, []
        for a, b in zip(with_m, without_m):
            labour = ((b["seasonal"] - a["seasonal"]) * 1.5 + (a["unemp"] - b["unemp"]) * 0.5) * a["w"]
            labour += b["ot_pay"] - a["ot_pay"]
            cum += labour * (1 + SOCIAL) + (b["lines"] - a["lines"]) * 9 * a["ci"]
            line.append(round(cum))
        return line

    print("\nPAYBACK OF 2 NEW M1 (delivered P3, 2 x %.1f = %.0f K-EUR): cumulated cash saving before tax" % (price_p2, 2 * price_p2))
    for a, b in (("central", "central_no_machine"), ("low", "low_no_machine"), ("high", "high_no_machine")):
        line = saving(runs[a], runs[b])
        lost = sum(x["sA"] + x["sBT"] for x in runs[a]) - sum(x["sA"] + x["sBT"] for x in runs[b])
        print(f"  {a:<8}", line, "| units sold in addition over 8 quarters:", lost,
              "| net result gain Y1+Y2:", sum(x["net"] for x in runs[a]) - sum(x["net"] for x in runs[b]))
        res[f"payback_m1_{a}"] = line
    line = saving(runs["central_4_machines"], runs["central"])
    cost2 = round(2 * M1_PRICE_P3 * 1.1922 * (1 + G) ** 4)
    print("  second pair (ordered P4, delivered P5), central:", line, " cost", cost2)
    res["payback_m1_second_pair"] = dict(saving=line, cost=cost2)

    # one financing package for P1 that holds in the three scenarios (bills sized on the low sales)
    worst = min(res[f"p1_cash_{n}"]["before_financing"] for n in ("low", "central", "high"))
    bills = math.floor(0.9 * 0.5 * res["p1_cash_low"]["sales_ht"] / 100) * 100
    st = math.ceil((400 - worst - bills * (1 - 0.054)) / 100) * 100
    pack = dict(bills_103=bills, st_loan_102=st, discount_cost=round(0.054 * bills),
                st_interest_paid_P2=round(st * 0.06),
                cash_end={n: round(res[f"p1_cash_{n}"]["before_financing"] + bills * (1 - 0.054) + st)
                          for n in ("low", "central", "high")})
    print("\nP1 FINANCING PACKAGE", pack)
    res["p1_financing"] = pack

    # contribution of one more unit of A-TO in P1 (labour fixed while lines are not added)
    ci1 = 1.1922
    mc = dict(n_at_contract_price=5 * N_GRID_P1[4][1], energy_packaging_variable=1.8 * ci1,
              transport=0.24 * ci1, promotion=0.30, commission=0.005 * 21.80, royalty=0.02 * 21.80)
    marg = sum(mc.values())
    contrib = 21.80 - marg
    be_pack = 0.02 * 21.80 / (contrib)            # uplift that pays the 2 % royalty on all units
    be_ads = 100 / contrib                        # KU that pay 100 K-EUR of advertising
    seasonal_unit = 20 * 1.5 * (WORKER_WAGE_P3 * 1.22654 * 3 / 1000) * 1.45 / (OLD_CAP * ATT)
    print("\nUNIT ECONOMICS A-TO in P1:", {k: round(v, 2) for k, v in mc.items()},
          "marginal cost", round(marg, 2), "contribution", round(contrib, 2),
          "| packaging pays above +%.1f %% of sales" % (be_pack * 100),
          "| 100 K-EUR of ads pays above %.1f KU" % be_ads,
          "| labour of a unit made by seasonal staff on an old line %.2f" % seasonal_unit)
    res["unit_economics"] = dict(marginal_cost=round(marg, 2), contribution=round(contrib, 2),
                                 packaging_breakeven_pct=round(be_pack * 100, 1),
                                 ads_breakeven_ku_per_100k=round(be_ads, 1),
                                 seasonal_labour_per_unit=round(seasonal_unit, 2), detail=mc)
    for name in ("central", "low"):
        c = csr(runs[name])
        print(f"\nCSR LEVERS ({name})", c)
        res[f"csr_{name}"] = c

    (HERE / "model_output.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("\nwritten:", HERE / "model_output.json")
