# -*- coding: utf-8 -*-
"""Mirage strategy (Universe 33, Team 05, firm 5), version 1.0: every computed figure of the document.

Run:  python STRATEGY_REVIEW/_build/model.py
Facts are copied from the AI_CONTEXT sheets (manual page or RULE_UPDATES row in the comment).
Everything in ASSUMPTIONS and in the scenario arrays is a working hypothesis of the team, not a rule.
Units: KU = thousand units, K-EUR = thousand euros, prices in EUR per unit.

Version 1.0 (16 Dec. 2026) replaces version 0.2: two product-channels only (A-TO and B-MR),
rules of Quarter 1 (tax 42 %, rates 23 / 25 %, new M1 at 550 K-EUR, reconditioning, storage
costs from P2, decisions 87 / 88 / 96 documented), operating result as first indicator.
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
PVR = {1: .035, 2: .04, 3: .21, 4: .045, 5: .035, 6: .04, 7: .21, 8: .045}   # paid vacation [§4.7 p.43]
OLD_CAP = 617.310 / 18                                         # 34.295 KU per original M1 [§3.4.5 p.35]
NEW_CAP = 65.0                                                 # KU per new M1 [§3.4.2.2 p.33]
RECOND_GAIN = 15.0                                             # KU per original M1 [RULE_UPDATES U15]
RECOND_PRICE = 80.0                                            # K-EUR per original M1, quarter 1 [U15]
M1_PRICE = 550.0                                               # K-EUR, orders of quarter 1 [U14]
TAX = 0.42                                                     # [U09]
ST_RATE, LT_RATE = 0.25, 0.23                                  # annual, telex TX17 [U08]
N_GRID_P1 = {  # EUR/unit, applicable to orders of P1 [screen Raw Materials, P0, p.135]
    1: [1.224, 1.194, 1.163, 1.133, 1.102, 1.071],
    2: [1.194, 1.163, 1.133, 1.102, 1.071, 1.041],
    3: [1.163, 1.133, 1.102, 1.071, 1.041, 1.010],
    4: [1.133, 1.102, 1.071, 1.041, 1.010, 0.979],
}


def storage_cost(value):
    """'Inventory management' service from P2: 70 K-EUR + 1 / 2 / 4 % by slice of stock value [U13]."""
    return (70 + 0.01 * min(value, 6000) + 0.02 * max(0.0, min(value, 12000) - 6000)
            + 0.04 * max(0.0, value - 12000))


# --------------------------------------------------------------------------- ASSUMPTIONS
ASSUMPTIONS = {
    "inflation_per_quarter": 0.045,   # mean of +3, +4, +5, +6 % observed P-3..P0
    "attendance": 0.93,               # as in P0 [screen General Infos p.133]
    "new_machines_run_first": True,   # not stated by the manual [§3.4.2.3 p.33]
    "factoring_cap_share_of_sales": 0.5,  # 50 % of turnover [§5.2.2.2.1 p.49], taken on pre-tax sales
    "st_cap_share_of_stocks": 0.5,    # manual; the newsletter of quarter 1 says 60 % [U06], not resolved
    "y2_N_contract_price": 1.05,      # EUR/unit, price of the contract signed in P4 (not known)
    "social_effort_with_charges": True,   # prudent: social charges apply to decision 101
    "rd_amortization_quarters": 16,   # 4 years, straight line [U04]
}
G = ASSUMPTIONS["inflation_per_quarter"]
ATT = ASSUMPTIONS["attendance"]
FACT_COST = 0.9 * ST_RATE / 4         # bank discount of bills, per quarter [§5.2.2.2.1 p.49]

# Sales scenarios, KU per quarter P1..P8 (assumptions)
A_SALES = {"central": [560, 505, 385, 470, 577, 520, 397, 484],     # year 1 = last year, year 2 = +3 %
           "low": [500, 451, 344, 420, 500, 451, 344, 420],          # -10.7 %, flat in year 2
           "high": [620, 559, 426, 520, 651, 587, 447, 546]}         # +10.7 %, +5 % in year 2
B_SALES = {"central": [90, 100, 120, 95, 95, 105, 125, 100],        # P0 pace, +5 % in year 2
           "low": [60, 70, 85, 65, 60, 70, 85, 65],
           "high": [120, 130, 155, 120, 125, 135, 160, 125]}
ADS = {"low": [400] * 8,
       "central": [400, 450, 500, 500, 550, 550, 600, 600],
       "high": [400, 450, 500, 550, 600, 600, 650, 650]}
K_STOCK_A = [0.594, 0.60, 0.50, 0.50, 0.50, 0.65, 0.50, 0.55]   # closing stock target / next quarter sales
K_STOCK_B = 0.35
N_Y2_CONTRACT = {"central": 2850.0, "low": 2350.0, "high": 3250.0}   # KU per period, P5 to P8 (signed in P5)

PLAN = dict(f_period=1, recond=2, machines=None, b87=75.0, b88=75.0, rd=(100, 100, 100, 100, 100, 0, 0, 0),
            social=0.005, social_from=1, max_unemp=0.02, pack_b=True, b_prod=True, lt_for_recond=2000.0)


def near(a, b, tol=1.0):
    return abs(a - b) <= tol


# --------------------------------------------------------------------------- 1. P0 reproduced
def check_p0():
    """The cost formulas of the manual must give back the P0 screens."""
    ci = GPI_END[-1] / 100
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
    assert near((workers + SUPERVISORS_P3 * wi) * k, 3224, 3)
    assert near(126.8 + 18 * 13.5, 370) and near(84 + 54.2 + 26.4, 165)
    assert near(0.025 * 3400 + 0.075 * 4341, 411)
    assert near(0.5 * (6284 + 11557), 8921) and near(0.4 * 25382 - 4900, 5253)
    assert 474194 + 420000 - 467154 == 427040
    assert near(storage_cost(9600), 202)                           # example of telex TX19bis [U13]
    assert near(18 * (OLD_CAP + RECOND_GAIN), 887.310, 0.01)       # example of the reconditioning notice [U15]
    print("check_p0: the cost formulas reproduce the P0 screens and the examples of quarter 1  OK")


# --------------------------------------------------------------------------- 2. capacity and paid vacation
def workers_at(t):
    return 560 - 20 * ((t + 1) // 2)        # 20 retire at the start of each odd quarter [§3.3.2.2.2 p.31]


def capacity_table():
    rows = []
    for t in range(1, 9):
        n = workers_at(t)
        na = n * (1 - PVR[t]) - 200             # workers present for the M1 lines [§3.5.1 p.36]
        lines = na / 20
        whole = min(18, math.floor(lines + 1e-9))
        rows.append(dict(t=t, workers=n, pvr=round(PVR[t] * 100, 1), on_leave=round(n * PVR[t]),
                         available=round(na, 1), lines=round(lines, 1),
                         old=round(whole * OLD_CAP * ATT),
                         recond=round(whole * (OLD_CAP + RECOND_GAIN) * ATT),
                         two_new=round((2 * NEW_CAP + max(0, whole - 2) * OLD_CAP) * ATT)))
    return rows


# --------------------------------------------------------------------------- 3. survey F
def survey_f():
    base = (SUPERVISORS_P3 + ADMIN_P3) * WAGE_INDEX_P0 / 100 * (1 + SOCIAL)
    cost = 500 * GPI_END[0] / 100
    cum = lambda start: sum((0.12 + 0.01 * (t - start)) * base for t in range(start, 9))
    return dict(cost=round(cost, 1), base=round(base), first=round(0.12 * base),
                cum_p1=round(cum(1)), cum_p2=round(cum(2)), wait_cost=round(cum(1) - cum(2)),
                payback_quarters=next(n for n in range(1, 9)
                                      if sum((0.12 + 0.01 * i) * base for i in range(n)) >= cost))


# --------------------------------------------------------------------------- 4. simulation
def simulate(sc="central", f_period=1, recond=2, machines=None, b87=75.0, b88=75.0,
             rd=(100, 100, 100, 100, 100, 0, 0, 0), social=0.005, social_from=1, max_unemp=0.02,
             pack_b=True, b_prod=True, lt_for_recond=2000.0, n_contract_p1=1100.0, prod_a_p1=433.0,
             k_stock_a=None, price_b_p1=22.40, b_mult=1.0, detail=False):
    """Quarter by quarter P1..P8.
    recond = period of the reconditioning of the 18 original M1 (None = never).
    machines = {delivery period: number of new M1}, ordered the quarter before at 550 K-EUR.
    max_unemp = highest share of permanent workers left on technical unemployment."""
    machines = machines or {}
    k_a = k_stock_a or K_STOCK_A
    sA, sB, ads = A_SALES[sc], [x * b_mult for x in B_SALES[sc]], ADS[sc]
    gpi = dict(GPI_END)
    for t in range(1, 9):
        gpi[t] = gpi[t - 1] * (1 + G)
    wi = WAGE_INDEX_P0
    # state at the end of P0 [screens p.129-135; RES_F05.XLS]
    cash, equity = 0.0, 25382.0
    fg = {"A": [427.040, 5480.0], "B": [434.681, 6077.0]}
    n_u, n_v, s_u, s_v = 4559.09, 3662.0, 3707.5, 2622.0
    stock_value_prev = 5480.0 + 6077.0 + 3662.0 + 2622.0
    lt_exc, lt_2000, lt_new = 3400.0, 1500.0, []
    prev_ti = 13891.0
    receivable = 9550.0
    rm_payable, rm_paid_prev, mach_paid_prev = 4577.0, 4577.0, 0.0
    vat_due, st_loan, st_interest_due, overdraft = 2315.0, 0.0, 0.0, 702.0
    placed = 0.0
    new_m, new_cost, pretax_ytd, tax_ytd = 0, [], 0.0, 0.0
    rd_spent, effort = [], 0.0
    coef = 1.0
    pA, pB = 21.80, price_b_p1
    n_to, n_mr = 35, 12
    w_prev = WORKER_WAGE_P3 * wi / 100 * 3 / 1000
    out = []
    for t in range(1, 9):
        ci = gpi[t - 1] / 100
        wi = wi * (1 + (gpi[t - 1] / gpi[t - 2] - 1))             # decision 95 = 0
        if t > 1:
            pA, pB = pA * (1 + G), pB * (1 + G)
        n_workers, pvr = workers_at(t), PVR[t]
        w = WORKER_WAGE_P3 * wi / 100 * 3 / 1000
        lt_in = 0.0
        if t in machines:
            new_m += machines[t]
            new_cost += [M1_PRICE] * machines[t]
            mach_ti = machines[t] * M1_PRICE * 1.2
            lt_new.append([machines[t] * M1_PRICE, machines[t] * M1_PRICE / 8, t])
            lt_in += machines[t] * M1_PRICE
        else:
            mach_ti = 0.0
        recond_cost = RECOND_PRICE * 18 if recond == t else 0.0
        if recond == t and lt_for_recond and t >= 2:                # long-term loan asked the quarter before
            lt_new.append([lt_for_recond, lt_for_recond / 8, t])
            lt_in += lt_for_recond
        old_cap = OLD_CAP + (RECOND_GAIN if (recond and t >= recond) else 0.0)
        # production decided on the forecast (central for P1, then the scenario itself)
        nxt = lambda arr, i: arr[i + 1] if i + 1 < 8 else arr[4] * 1.03
        fA = A_SALES["central"][0] if t == 1 else sA[t - 1]
        fA1 = nxt(A_SALES["central"], 0) if t == 1 else nxt(sA, t - 1)
        prodA = prod_a_p1 if t == 1 else max(0.0, fA + k_a[t - 1] * fA1 - fg["A"][0])
        prodB = 0.0
        if b_prod:
            fB = B_SALES["central"][0] * b_mult if t == 1 else sB[t - 1]
            want = fB + K_STOCK_B * nxt(sB, t - 1) - fg["B"][0]
            prodB = want if (want >= 15 or fg["B"][0] < fB) else 0.0
            prodB = max(0.0, prodB)
        rp = prodA + prodB
        na = n_workers * (1 - pvr) - 200
        ln_new = min(new_m, math.ceil(rp / (NEW_CAP * ATT)))
        rest = max(0.0, rp - ln_new * NEW_CAP * ATT)
        ln_old = min(18, math.ceil(rest / (old_cap * ATT) - 1e-9))
        # full-employment policy: every whole crew of 20 permanent workers runs a line (less than one crew idle);
        # otherwise technical unemployment is accepted up to max_unemp of the permanent workers
        if max_unemp <= 0.04:
            min_lines = math.floor(na / 20 + 1e-9)
        else:
            min_lines = math.ceil((na - max_unemp * n_workers) / 20 - 1e-9)
        if ln_new + ln_old < min_lines:
            ln_old = min(18, min_lines - ln_new)
        lines = ln_new + ln_old
        cap_rc = (ln_new * NEW_CAP + ln_old * old_cap) * ATT
        ot = max(0.0, rp / cap_rc - 1) if cap_rc else 0.0
        if ot > 0.30:                                              # overtime ceiling [§4.4.2 p.42]
            k_cut = 1.30 * cap_rc / rp
            prodA, prodB, rp, ot = prodA * k_cut, prodB * k_cut, rp * k_cut, 0.30
        if ot < 1e-9:
            ot = 0.0
        seasonal, unemp = max(0.0, 20 * lines - na), max(0.0, na - 20 * lines)
        # raw materials: contract of P1 (P1-P4), contract of P5 (P5-P8), one-period top-up when short
        n_del = n_contract_p1 if t <= 4 else 0.0
        n_price = N_GRID_P1[4][1] if n_contract_p1 < 1500 else N_GRID_P1[4][3]
        n_buy_v = n_del * n_price
        y2 = N_Y2_CONTRACT[sc] if t >= 5 else 0.0
        n_buy_v += y2 * ASSUMPTIONS["y2_N_contract_price"]
        n_use, s_use = prodA * 5 + prodB * 3.5, prodB * 3.5        # B at 50 % N [§3.2.2 p.27]
        top = max(0.0, math.ceil((n_use + 200 - n_u - n_del - y2) / 100) * 100)
        y2 += top                                                   # one-period order, 15 % dearer (assumption)
        top_price = ASSUMPTIONS["y2_N_contract_price"] * 1.15
        if t <= 4 and ASSUMPTIONS.get("topup_price_y1"):       # one-period orders of year 1, when no contract covers them
            top_price = ASSUMPTIONS["topup_price_y1"][t]
        n_buy_v += top * top_price
        s_del, s_buy_v = (2000.0, 1414.0) if t == 1 else (0.0, 0.0)   # last S delivery [§3.2.3.2 p.29]
        n_u, n_v = n_u + n_del + y2, n_v + n_buy_v
        s_u, s_v = s_u + s_del, s_v + s_buy_v
        spot = max(0.0, n_use - n_u)
        rm_used = n_use * n_v / n_u + s_use * s_v / s_u
        rmA, rmB = prodA * 5 * n_v / n_u, prodB * 3.5 * (n_v / n_u + s_v / s_u)
        n_v, n_u = n_v - n_use * n_v / n_u, n_u - n_use
        s_v, s_u = s_v - s_use * s_v / s_u, s_u - s_use
        # sales (limited by what is available)
        q = {"A": min(sA[t - 1], fg["A"][0] + prodA), "B": min(sB[t - 1], fg["B"][0] + prodB)}
        extra = 0.01 * math.floor(q["B"] / 100)                    # additional MR rebate [§2.2.2 p.21]
        net_b = pB * (1 - 0.07 - extra)
        sales_a, sales_b = q["A"] * pA, q["B"] * net_b
        sales_ht = sales_a + sales_b
        # expenses
        surveys = 20 + (500 if t == f_period else 0)               # G every period, F once
        royalties = 0.02 * (sales_a + (sales_b if pack_b else 0.0))
        maint = 9 * ci * lines
        csr_budgets = b87 + b88
        fg_open_v = sum(v for _, v in fg.values())
        promo = 0.30 * q["A"] + 0.80 * q["B"]
        adm = ads[t - 1] + promo + 96.6 * ci + 0.2 * ci * rp + 2.4 * ci * (n_to + n_mr + 3)
        transp = 3.6 * ci * (n_to + n_mr + 3) + 24 * ci + (0.24 * q["A"] + 0.10 * q["B"]) * ci
        duties = 55 * ci
        f_cut = (0.12 + 0.01 * (t - f_period)) if (f_period and t >= f_period) else 0.0
        if social and t == social_from:
            effort = social
        ot_pay = (20 * lines + 200) * w * (min(ot, 0.10) * 1.2 + max(0.0, ot - 0.10) * 1.3)
        workers_pay = (n_workers - unemp) * w + unemp * 0.5 * w + seasonal * 1.5 * w + ot_pay
        retire = 20 * w_prev if t % 2 == 1 else 0.0
        sup, adm_sal = SUPERVISORS_P3 * wi / 100 * (1 - f_cut), ADMIN_P3 * wi / 100 * (1 - f_cut)
        sales_dept = (SALES_MGMT_P3 * wi / 100 + n_to * REP_TO_P3 * wi / 100 * 3 / 1000 + 0.005 * sales_a
                      + n_mr * 1.6 * REP_TO_P3 * wi / 100 * 3 / 1000 + n_mr * 0.6)
        salaries = workers_pay + retire + sup + adm_sal + sales_dept
        social_cost = effort * salaries * ((1 + SOCIAL) if ASSUMPTIONS["social_effort_with_charges"] else 1.0)
        pers_cash = salaries * (1 + SOCIAL) + social_cost
        kv = 1 + VACATION_ALLOC - pvr
        pers_pl = pers_cash * kv
        rd_t = rd[t - 1] if rd else 0.0
        rd_spent.append(rd_t)
        rd_amort = sum(rd_spent) / ASSUMPTIONS["rd_amortization_quarters"]
        dep_equip = 126.8 + 18 * 13.5 + sum(0.05 * c for c in new_cost)
        depreciation = dep_equip + 164.6 + rd_amort
        direct_labor = (workers_pay + retire + sup) * (1 + SOCIAL) * kv
        common = direct_labor + 1.8 * ci * rp + dep_equip + maint
        prod_u = {"A": prodA, "B": prodB}
        prod_cost = {"A": rmA + (common * prodA / rp if rp else 0.0), "B": rmB + (common * prodB / rp if rp else 0.0)}
        for k in fg:
            units, val = fg[k][0] + prod_u[k], fg[k][1] + prod_cost[k]
            unit_cost = val / units if units else 0.0
            fg[k] = [units - q[k], val - q[k] * unit_cost]
        fg_close_v = sum(v for _, v in fg.values())
        stock_value = fg_close_v + n_v + s_v
        storage = storage_cost(stock_value) if t >= 2 else 0.0
        tech = ((75.6 + 85.2) * ci + 1.6 * ci * rp + surveys * ci + maint + royalties + csr_budgets
                + recond_cost + storage)
        expenses = rm_used + tech + adm + transp + duties + pers_pl + depreciation
        operating = sales_ht + (fg_close_v - fg_open_v) - expenses
        bad = 0.01 * prev_ti
        # financing and cash
        lt_exc -= 100
        rep_lt = 100 + (250 if lt_2000 > 0 else 0)
        lt_2000 = max(0.0, lt_2000 - 250)
        int_new = 0.0
        for loan in lt_new:
            if t > loan[2]:
                rep_lt += loan[1]
                loan[0] -= loan[1]
            if t >= loan[2]:
                int_new += loan[0] * LT_RATE * coef / 4
        int_lt = 0.025 * lt_exc + int_new
        int_od = overdraft * 2 * ST_RATE / 4
        fin_income = 29.6 + placed * 0.8 * ST_RATE / 4
        inflow = receivable - bad + (rm_paid_prev + mach_paid_prev) / 6 + fin_income + lt_in + placed
        base_out = (st_loan + overdraft + rep_lt + rm_payable + pers_cash + adm + vat_due + mach_ti + duties
                    + tech + transp + int_lt + int_od + st_interest_due + rd_t + spot * 1.5 * 1.5)
        fact, loan_new, tax = 0.0, 0.0, 0.0
        for _ in range(6):
            fin_exp = int_lt + int_od + st_interest_due + FACT_COST * fact
            pretax = operating - bad - fin_exp + fin_income
            due = TAX * max(0.0, pretax_ytd + pretax)
            tax = max(due - tax_ytd, -tax_ytd if t in (4, 8) else 0.0)
            pre = cash + inflow - base_out - tax
            need = max(0.0, 400 - pre)
            cap = ASSUMPTIONS["factoring_cap_share_of_sales"] * sales_ht
            fact = min(need / (1 - FACT_COST), max(0.0, cap))
            loan_new = max(0.0, need - fact * (1 - FACT_COST))
        st_cap = ASSUMPTIONS["st_cap_share_of_stocks"] * stock_value_prev
        cash_end = pre + fact * (1 - FACT_COST) + loan_new
        placed = cash_end - 400 if cash_end - 400 > 200 else 0.0
        cash_end -= placed
        net = pretax - tax
        equity += net
        pretax_ytd += pretax
        tax_ytd += tax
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
                        rd=round(rd_t), total_out=round(base_out + tax), before_financing=round(pre),
                        sales_ht=round(sales_ht), operating=round(operating), st_cap=round(st_cap))
        out.append(dict(
            t=t, pA=round(pA, 2), pB=round(pB, 2), prodA=round(prodA), prodB=round(prodB),
            lines=lines, ln_new=ln_new, ln_old=ln_old, seasonal=round(seasonal, 1), unemp=round(unemp, 1),
            unemp_rate=round(unemp / n_workers * 100, 1), cap=round(cap_rc),
            sA=round(q["A"]), sB=round(q["B"]), sales_ht=round(sales_ht), sales_a=round(sales_a),
            stockA=round(fg["A"][0]), stockB=round(fg["B"][0]),
            fg_units=round(sum(u for u, _ in fg.values())), fg_value=round(fg_close_v),
            n_stock=round(n_u), s_stock=round(s_u), n_top=round(top), stock_value=round(stock_value), storage=round(storage),
            n_use=round(n_use), spot=round(spot), operating=round(operating), fin_exp=round(fin_exp),
            pretax=round(pretax), tax=round(tax), net=round(net), cash=round(cash_end), placed=round(placed),
            fact=round(fact), st_loan=round(loan_new), st_need=round(fact + loan_new), st_cap=round(st_cap),
            lt_debt=round(lt_debt), equity=round(equity), r1=round(r1, 1), r2=round(r2, 1), rating=rating,
            pers_cash=pers_cash, w=w, ci=ci, ot=round(ot * 100, 1), ot_pay=ot_pay, ads=ads[t - 1],
            royalties=round(royalties), csr=round(csr_budgets + social_cost + royalties),
            social_cost=round(social_cost, 1), rd=rd_t, rd_amort=round(rd_amort, 1),
            seasonal_cost=round(seasonal * 1.5 * w * (1 + SOCIAL)),
            unit_cost_A=round(fg["A"][1] / fg["A"][0], 2) if fg["A"][0] else 0))
        # roll forward
        st_interest_due = loan_new * ST_RATE * (coef if t >= 2 else 1.0) / 4
        st_loan, overdraft = loan_new, 0.0
        receivable = sales_ht * 1.2 - fact
        prev_ti = sales_ht * 1.2
        rm_paid_prev, mach_paid_prev = rm_payable + spot * 1.5 * 1.5, mach_ti
        rm_payable, vat_due = rm_deliv_ti, 0.2 * sales_ht
        coef, w_prev, stock_value_prev = coef_next, w, stock_value
        if t == 4:
            pretax_ytd, tax_ytd = 0.0, 0.0
    return out


def year(rows, y, key):
    return sum(r[key] for r in rows if (r["t"] - 1) // 4 == y - 1)


def summary(rows):
    s = {}
    for y in (1, 2):
        last = rows[4 * y - 1]
        s[y] = dict(revenue=year(rows, y, "sales_ht"), operating=year(rows, y, "operating"),
                    net=year(rows, y, "net"), sA=year(rows, y, "sA"), sB=year(rows, y, "sB"),
                    storage=year(rows, y, "storage"), csr=year(rows, y, "csr"),
                    seasonal_cost=year(rows, y, "seasonal_cost"),
                    fg_units=last["fg_units"], stock_value=last["stock_value"], r1=last["r1"], r2=last["r2"],
                    rating=last["rating"], cash=last["cash"] + last["placed"], st_need=last["st_need"],
                    equity=last["equity"], lt_debt=last["lt_debt"], fin_exp=year(rows, y, "fin_exp"))
    s["op8"] = s[1]["operating"] + s[2]["operating"]
    s["net8"] = s[1]["net"] + s[2]["net"]
    s["max_st"] = max(r["st_need"] for r in rows)
    s["min_cash"] = min(r["cash"] for r in rows)
    s["st_over_cap"] = [r["t"] for r in rows if r["st_loan"] > r["st_cap"] + 1]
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
    show("CAPACITY  paid vacation, lines the permanent workers can serve, real capacity in KU at 93 % attendance",
         cap, ["t", "workers", "pvr", "on_leave", "available", "lines", "old", "recond", "two_new"])
    res["capacity"] = cap

    f = survey_f()
    print("\nSURVEY F", f)
    res["survey_f"] = f

    variants = {
        "plan": {},
        "no_recond": dict(recond=None),
        "recond_P1": dict(recond=1),
        "recond_P3": dict(recond=3),
        "recond_P5": dict(recond=5),
        "two_new_M1_P3": dict(recond=None, machines={3: 2}),
        "four_new_M1": dict(recond=None, machines={3: 2, 5: 2}),
        "no_F": dict(f_period=None),
        "F_in_P2": dict(f_period=2),
        "no_csr_budgets": dict(b87=0.0, b88=0.0, social=0.0, rd=None),
        "csr_50_each": dict(b87=50.0, b88=50.0),
        "csr_150_each": dict(b87=150.0, b88=150.0),
        "csr_100_each": dict(b87=100.0, b88=100.0),
        "b_price_23_70": dict(price_b_p1=23.70),
        "b_volume_plus_12": dict(b_mult=1.12),
        "b_volume_plus_20": dict(b_mult=1.20),
        "no_rd": dict(rd=None),
        "no_pack_on_B": dict(pack_b=False),
        "tech_unemp_10pct": dict(max_unemp=0.10),
        "b_run_off_only": dict(b_prod=False),
        "prebuild_stock": dict(k_stock_a=[0.594, 0.75, 0.55, 0.57, 0.58, 0.73, 0.54, 0.51]),
        "lean_stock": dict(k_stock_a=[0.594, 0.45, 0.40, 0.40, 0.40, 0.45, 0.40, 0.40]),
        "mid_stock": dict(k_stock_a=[0.594, 0.55, 0.45, 0.45, 0.45, 0.55, 0.45, 0.45]),
        "v02_logic": dict(recond=None, b_prod=False, b87=0.0, b88=0.0, social=0.0, rd=None, pack_b=False,
                          max_unemp=0.10, price_b_p1=23.70),
        "prudent_response": dict(b87=50.0, b88=50.0, rd=(100, 0, 0, 0, 0, 0, 0, 0), max_unemp=0.10),
    }
    runs = {}
    for sc in ("central", "low", "high"):
        for name, kw in variants.items():
            runs[(sc, name)] = simulate(sc, **{**PLAN, **kw})
    keys1 = ["t", "pA", "prodA", "prodB", "lines", "cap", "seasonal", "unemp", "ot", "sA", "sB",
             "stockA", "stockB", "n_stock", "n_top", "s_stock"]
    keys2 = ["t", "sales_ht", "operating", "net", "storage", "csr", "stock_value", "cash", "placed", "fact",
             "st_loan", "st_cap", "lt_debt", "r1", "r2", "rating"]
    for sc in ("central", "low", "high"):
        show(f"{sc.upper()} PLAN  volumes (KU), lines, workers, stocks", runs[(sc, "plan")], keys1)
        show(f"{sc.upper()} PLAN  K-EUR", runs[(sc, "plan")], keys2)
    print("\nVARIANTS  operating result (K-EUR) year 1, year 2, 8 quarters; net 8 quarters; highest short-term "
          "financing; seasonal cost 8 quarters")
    for sc in ("central", "low", "high"):
        base = summary(runs[(sc, "plan")])
        for name in variants:
            rows = runs[(sc, name)]
            s = summary(rows)
            seas = s[1]["seasonal_cost"] + s[2]["seasonal_cost"]
            print(f"  {sc:<8}{name:<18} op Y1 {s[1]['operating']:>6} Y2 {s[2]['operating']:>6} 8Q {s['op8']:>6} "
                  f"({s['op8'] - base['op8']:>+6}) | net 8Q {s['net8']:>6} | rev {s[1]['revenue']:>6} {s[2]['revenue']:>6} "
                  f"| max ST {s['max_st']:>5} over cap {s['st_over_cap']} | seasonal {seas:>5} "
                  f"| storage {s[1]['storage'] + s[2]['storage']:>5}")
            res[f"{sc}_{name}"] = dict(rows=[{k: v for k, v in r.items() if k not in ("pers_cash", "w", "ci", "ot_pay")}
                                             for r in rows], summary=s)

    print("\nRECONDITIONING IN P2 against none: operating result gained each quarter, cumulated (K-EUR)")
    for sc in ("central", "low", "high"):
        cum, line = 0, []
        for a, b in zip(runs[(sc, "plan")], runs[(sc, "no_recond")]):
            cum += a["operating"] - b["operating"]
            line.append(cum)
        print(f"  {sc:<8}", line)
        res[f"recond_payback_{sc}"] = line

    print("\nP1 CASH BUDGET (K-EUR), plan")
    for sc in ("low", "central", "high"):
        d = simulate(sc, **{**PLAN, "detail": True})
        res[f"p1_cash_{sc}"] = d
        print(f"  {sc:<8}", d)
    worst = min(res[f"p1_cash_{n}"]["before_financing"] for n in ("low", "central", "high"))
    bills = math.floor(0.9 * 0.5 * res["p1_cash_low"]["sales_ht"] / 100) * 100
    st = math.ceil((400 - worst - bills * (1 - FACT_COST)) / 100) * 100
    pack = dict(bills_103=bills, st_loan_102=st, discount_cost=round(FACT_COST * bills),
                st_interest_paid_P2=round(st * ST_RATE / 4), st_cap=res["p1_cash_low"]["st_cap"],
                cash_end={n: round(res[f"p1_cash_{n}"]["before_financing"] + bills * (1 - FACT_COST) + st)
                          for n in ("low", "central", "high")})
    print("P1 FINANCING PACKAGE", pack)
    res["p1_financing"] = pack

    ci1 = 1.1922
    mc = dict(n_at_contract_price=5 * N_GRID_P1[4][1], energy_packaging_variable=1.8 * ci1,
              transport=0.24 * ci1, promotion=0.30, commission=0.005 * 21.80, royalty=0.02 * 21.80)
    contrib = 21.80 - sum(mc.values())
    net_b = 22.40 * 0.93
    mcb = dict(n=3.5 * N_GRID_P1[4][1], s_already_paid=0.0, energy_packaging_variable=1.8 * ci1,
               transport=0.10 * ci1, promotion=0.80, royalty=0.02 * net_b)
    contrib_b = net_b - sum(mcb.values())
    w1 = WORKER_WAGE_P3 * 1.22654 * 3 / 1000
    seas_old = 20 * 1.5 * w1 * 1.45 / (OLD_CAP * ATT)
    seas_rec = 20 * 1.5 * w1 * 1.45 / ((OLD_CAP + RECOND_GAIN) * ATT)
    res["unit_economics"] = dict(a_marginal_cost=round(sum(mc.values()), 2), a_contribution=round(contrib, 2),
                                 b_marginal_cost=round(sum(mcb.values()), 2), b_contribution=round(contrib_b, 2),
                                 packaging_breakeven_pct=round(0.02 * 21.80 / contrib * 100, 1),
                                 ads_breakeven_ku_per_100k=round(100 / contrib, 1),
                                 seasonal_labour_per_unit_old=round(seas_old, 2),
                                 seasonal_labour_per_unit_recond=round(seas_rec, 2),
                                 recond_per_ku=round(RECOND_PRICE * 18 / (18 * RECOND_GAIN), 2),
                                 new_m1_per_ku=round(M1_PRICE / NEW_CAP, 2),
                                 new_m1_per_ku_gained=round(M1_PRICE / (NEW_CAP - OLD_CAP), 2))
    print("\nUNIT ECONOMICS", res["unit_economics"])
    print("STORAGE on the P0 stock value 17,841:", round(storage_cost(17841), 1))
    res["storage_p0_stock"] = round(storage_cost(17841), 1)

    (HERE / "model_output.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print("\nwritten:", HERE / "model_output.json")
