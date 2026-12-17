# -*- coding: utf-8 -*-
"""Rebuild of the period calculation (17 Dec 2026, 09:40), from the formulas of p1_real_calc.py / p2_test_calc.py
(git d1a511f^) and the corrections recorded in RULE_UPDATES U51, U52, U57, U58. Checked on the real P1 below.
Sales are scenario inputs."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
OLD_CAP = 34.295
K = ("ATO", "AMR", "BTO", "BMR")


def storage_cost(v):
    return 70 + 0.01 * min(v, 6000) + 0.02 * max(0.0, min(v, 12000) - 6000) + 0.04 * max(0.0, v - 12000)


def period(st, d, dem):
    """st = opening state, d = decisions, dem = demand KU per product-channel."""
    CI, WI, ATT = st["CI"], st["WI"], d.get("att", st["ATT"])
    W = 919.05 * WI * 3 / 1000
    prod, tot = d["prod"], sum(d["prod"].values())
    lines = d["lines"]
    cap = lines * (OLD_CAP + (15 if (d["recond"] or st.get("reconditioned")) else 0)) * ATT
    ot = max(0.0, tot / cap - 1)
    q = {k: min(dem[k], st["fg"][k][0] + prod[k]) for k in K}
    extra = lambda u: 0.01 * int(u // 100)
    net = dict(ATO=d["pA"], AMR=d["pA"] * (1 - d["rebA"] / 100 - extra(q["AMR"])), BTO=d["pB"],
               BMR=d["pB"] * (1 - d["rebB"] / 100 - extra(q["BMR"])))
    rev = {k: q[k] * net[k] for k in K}
    sales = sum(rev.values())
    workers_n = st["workers"] + d["hire"] - st["retire"]
    na = workers_n * (1 - st["vac"]) - 200
    unemp, seas = max(0.0, na - 20 * lines), max(0.0, 20 * lines - na)
    ot_pay = (20 * lines + 200) * W * (min(ot, 0.10) * 1.2 + max(0.0, ot - 0.10) * 1.3) * st["ot_factor"]
    workers = (workers_n - unemp) * W + unemp * 0.5 * W + seas * 1.5 * W + ot_pay + d["hire"] * 0.4 * CI
    retire = st["retire"] * 919.05 * st["WI_prev"] * 3 / 1000
    sup, adm_sal = 292.553 * WI * st["F"], 752 * WI * st["F"]
    dept = (59.08455 * WI + 35 * 1307.32 * WI * 3 / 1000 + 12 * 1.6 * 1307.32 * WI * 3 / 1000
            + 0.005 * (rev["ATO"] + rev["BTO"]) + 7.2)
    pers_cash = (workers + retire + sup + adm_sal + dept) * 1.45 * 1.005
    pers_pl = pers_cash * st["vac_prov"]
    cat = dict(ATO=d["pA"], AMR=d["pA"], BTO=d["pB"], BMR=d["pB"])
    royalties = 0.02 * sum(q[k] * cat[k] for k in d["pack"])
    maint = 9 * CI * lines
    recond_cost = 18 * d.get("recond_price", 80.0) if d["recond"] else 0.0
    n_u, n_v = st["N"][0] + d["n_qty"], st["N"][1] + d["n_qty"] * d["n_price"]
    s_u, s_v = st["S"][0] + d.get("s_qty", 0), st["S"][1] + d.get("s_val", 0)
    cn, cs = n_v / n_u, s_v / s_u
    qa = d["q_amr"] / 100
    n_use = dict(ATO=5.0, AMR=5 * qa, BTO=3.5, BMR=3.5)
    s_use = dict(ATO=0.0, AMR=5 * (1 - qa), BTO=3.5, BMR=3.5)
    rm_k = {k: prod[k] * (n_use[k] * cn + s_use[k] * cs) for k in K}
    rm = sum(rm_k.values())
    dl = (workers + retire + sup) * 1.45 * 1.005 * st["vac_prov"]
    common = dl + 1.8 * CI * tot + d["b87"] + d["b88"] + 370 + maint
    fg_close, units_close, ucost, fg_state = 0.0, {}, {}, {}
    for k in K:
        u0, v0 = st["fg"][k]
        cost_k = rm_k[k] + (common * prod[k] / tot if tot else 0.0)
        units = u0 + prod[k]
        uc = (v0 + cost_k) / units if units else 0.0
        ucost[k] = round(cost_k / prod[k], 2) if prod[k] else 0.0
        units_close[k] = round(units - q[k])
        fg_close += (units - q[k]) * uc
        fg_state[k] = (units - q[k], (units - q[k]) * uc)
    fg_open = sum(v for _, v in st["fg"].values())
    rm_close = n_v + s_v - rm
    stock_value = fg_close + rm_close
    storage = storage_cost(stock_value) if st["storage"] else 0.0
    tech = (160.8 * CI + 1.6 * CI * tot + d["surveys"] * CI + maint + royalties + d["b87"] + d["b88"]
            + recond_cost + storage)
    promo = sum(d["promo"][k] * q[k] for k in K)
    adm = d["adv"] + promo + 96.6 * CI + 0.2 * CI * tot + 2.4 * CI * 50
    transp = 3.6 * CI * 50 + 24 * CI + (0.24 * (q["ATO"] + q["BTO"]) + 0.10 * (q["AMR"] + q["BMR"])) * CI
    duties = 55 * CI
    dep = 370 + 165 + (st["rd_cum"] + d["rd"]) / 16
    op = sales + fg_close - fg_open - (rm + tech + adm + transp + duties + pers_pl + dep)
    fin = st["fin_fixed"] + 0.9 * st["st_rate"] / 4 * d["bills"]
    fin_inc = st["fin_inc"]
    bad = st["bad"]
    pretax = op - bad - fin + fin_inc
    tax = st["tax"] * max(0.0, pretax)
    cash_in = st["receivables"] - (bad if st["bad_cash"] else 0) + st["vat_refund"] + fin_inc + st["placed"] \
        + st["lt_in"] + d["bills"] + d["st"]
    cash_out = (st["repay"] + st["rm_pay"] + pers_cash + adm + st["vat_out"] + duties + tax + fin + tech + transp
                + d["rd"] + d["div"])
    return dict(q={k: round(v, 1) for k, v in q.items()}, net={k: round(v, 2) for k, v in net.items()},
                sales=round(sales), op=round(op), pretax=round(pretax), net_result=round(pretax - tax),
                cash_in=round(cash_in), cash_out=round(cash_out), cash_end=round(st["cash"] + cash_in - cash_out),
                stock_u=units_close, ucost=ucost, ot=round(ot * 100, 1), seas=round(seas, 1), unemp=round(unemp, 1),
                cap=round(cap), N=round(n_u - sum(prod[k] * n_use[k] for k in K)),
                S=round(s_u - sum(prod[k] * s_use[k] for k in K)), stock_value=round(stock_value),
                storage=round(storage), dl=round(dl), pers_pl=round(pers_pl), pers_cash=round(pers_cash),
                tech=round(tech), adm=round(adm), transp=round(transp), rm=round(rm), fin=round(fin),
                bills_cap=round(0.5 * sales), tax=round(tax), fg_close=round(fg_close))


# ---------- real P1: check ----------
P1_STATE = dict(CI=1.1922, WI=1.2266, WI_prev=1.1572, ATT=0.948, workers=560, retire=20, vac=0.035, ot_factor=1.14,
                F=0.88, vac_prov=1.0475, storage=False, rd_cum=0.0,
                fg=dict(ATO=(427.04, 5480.0), AMR=(0.0, 0.0), BTO=(0.0, 0.0), BMR=(434.681, 6077.0)),
                N=(4559.09, 3662.0), S=(3707.5, 2622.0), fin_fixed=170.0, st_rate=0.25, fin_inc=30.0, bad=139.0,
                bad_cash=False, tax=0.34, receivables=9411.0, vat_refund=763.0, placed=0.0, lt_in=0.0,
                repay=702 + 350, rm_pay=4577.0, vat_out=2315.0, cash=0.0)
P1_DEC = dict(prod=dict(ATO=485, AMR=100, BTO=0, BMR=0), lines=18, recond=False, pA=20.60, pB=22.40, rebA=15.0,
              rebB=15.2, hire=0, pack=("ATO", "AMR", "BMR"), n_qty=2100, n_price=1.041, s_qty=2000, s_val=1414,
              q_amr=20, b87=100, b88=75, surveys=540, promo=dict(ATO=0.30, AMR=0.50, BTO=0, BMR=0.90), adv=400,
              rd=200, bills=6000, st=3500, div=0)

# ---------- real P2 ----------
P2_STATE = dict(CI=1.2280, WI=1.2266 * (1 + (122.80 / 119.22 - 1) + 0.01), WI_prev=1.2266, ATT=0.948, workers=540,
                retire=0, vac=0.04, ot_factor=1.14, F=0.87, vac_prov=1.0425, storage=True, rd_cum=200.0,
                fg=dict(ATO=(245.782, 3316.0), AMR=(8.236, 110.0), BTO=(0.0, 0.0), BMR=(273.268, 3821.0)),
                N=(4134.09, 3630.0), S=(5307.5, 3753.0),
                fin_fixed=3200 * 0.025 + 3500 * 0.25 / 4, st_rate=0.23,
                fin_inc=29.6 + 800 * 0.8 * 0.23 / 4, bad=0.01 * 18362 * 1.2, bad_cash=True, tax=0.34,
                receivables=16034.0, vat_refund=763.0, placed=800.0, lt_in=2500.0, repay=3500 + 350,
                rm_pay=4320.0, vat_out=3672.0, cash=402.0)


def d2(**kw):
    d = dict(prod=dict(ATO=440, AMR=170, BTO=50, BMR=0), lines=18, recond=False, pA=20.60, pB=21.00, rebA=15.0,
             rebB=7.3, hire=40, pack=K, n_qty=2100, n_price=1.041, q_amr=30, b87=150, b88=100, surveys=30,
             promo=dict(ATO=0.30, AMR=0.50, BTO=0.45, BMR=0.60), adv=460, rd=1000, bills=4300, st=0, div=100)
    d.update(kw)
    return d


SC = dict(bas=dict(ATO=520, AMR=120, BTO=25, BMR=220), central=dict(ATO=573, AMR=160, BTO=40, BMR=273),
          haut=dict(ATO=613, AMR=178, BTO=50, BMR=273))


def show(lab, r, keys=("sales", "op", "net_result", "cash_in", "cash_out", "cash_end", "ot", "seas", "unemp", "cap",
                       "stock_u", "stock_value", "storage", "N", "S", "ucost")):
    print(f"{lab:38s}", {k: r[k] for k in keys})


if __name__ == "__main__":
    r = period(P1_STATE, P1_DEC, dict(ATO=666.258, AMR=91.764, BTO=0, BMR=161.413))
    print("CHECK P1  model :", {k: r[k] for k in ("sales", "rm", "tech", "adm", "transp", "dl", "pers_pl",
                                                  "pers_cash", "op", "fin", "net_result", "cash_in", "cash_out",
                                                  "stock_value")})
    print("CHECK P1  actual: sales 18362, rm 2500, tech 2704, adm 1189, transp 464, dl 3668, pers_pl 5529, "
          "pers_cash 5278, op 1052, fin 508, net 287, cash_in 19704, cash_out 18501, stock 14630")
    print()
    for lab, dem in SC.items():
        show("D2 NO  " + lab, period(P2_STATE, d2(), dem))
    print()
    for lab, dem in SC.items():
        show("D2 YES 80K, bills 5200  " + lab, period(P2_STATE, d2(recond=True, bills=5200), dem))
