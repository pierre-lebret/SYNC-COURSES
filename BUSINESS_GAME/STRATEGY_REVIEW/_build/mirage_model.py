# -*- coding: utf-8 -*-
"""Mirage, firm 5 of universe 33: calculation of a period. Version of 17 Dec 2026, 15:00 (after the real P3).

period(state, decisions, demand) -> accounts, cash and stocks of the period.
Checked at the bottom on the real P1, P2 and P3 (decisions as entered, real sales).

What each real result corrected:
  P1  recycled packaging = 2 % of the catalogue price on units sold; tax 34 %; VAT on purchases refunded two
      periods after delivery; budgets 087 and 088 inside the production cost.
  P2  hiring fees are administrative services, not payroll; reconditioning inside technical services and outside
      the production cost; attendance 96.2 %.
  P3  OVERTIME COSTS FAR MORE THAN THE +20 % / +30 % OF THE MANUAL ABOVE 10 %. Direct labour was 4 530 for 4 363
      computed. Fitted on the two periods with overtime (test DE2: 11.4 %, real P3: 15.3 %):
      overtime pay = base wages x [1.131 x min(ot, 10 %) + 3.162 x max(0, ot - 10 %)]. Empirical, two points.
      Paid vacation of the third quarter: P&L payroll = 0.8725 x cash payroll (confirmed: 6 155 for 7 054).
      The long term loan of P1 bears 23 % a year without the FIN007 coefficient (interest 340 as computed).
  R&D index: 11.83 / 29.46 / 47.58 for 200 / 1 200 / 3 000 K-EUR cumulated. Power law through the last two real
      points: index = 47.58 x (cum / 3000) ** 0.523; low estimate 0.8365 x sqrt(cum).
Sales are scenario inputs: assumptions, not forecasts of the game.
Run:  python STRATEGY_REVIEW/_build/mirage_model.py
"""
import math
import sys
sys.stdout.reconfigure(encoding="utf-8")
OLD_CAP, RECOND, NEW_M1 = 34.295, 15.0, 65.0
K = ("ATO", "AMR", "BTO", "BMR")
KC = ("CTO", "CMR")            # product C, M2 lines (added 17 Dec 17:10, not yet checked on a real period)
ALL = K + KC
NEW_M2 = 60.0
OT1, OT2 = 1.131, 3.162          # cost of an overtime hour, in normal hours: up to 10 %, above 10 %


def storage_cost(v):
    return 70 + 0.01 * min(v, 6000) + 0.02 * max(0.0, min(v, 12000) - 6000) + 0.04 * max(0.0, v - 12000)


RD_K = 0.8642                    # real P4: 53.27 for 3 800 K-EUR cumulated -> index = 0.8642 x sqrt(cum)
# Real P5 (55.26 for a gross 4 300, net asset 3 518.75): the index follows the NET R&D asset (gross less the
# amortisation over 16 quarters): 0.9291 x sqrt(net) in P4, 0.9316 x sqrt(net) in P5. The gross law gave 56.67.
RD_KN = 0.9316


def rd_index(cum, low=False):
    return 0.8365 * math.sqrt(cum) if low else 47.58 * (cum / 3000.0) ** 0.5232


def capacity(lines, att, reconditioned=True, new_m1=0):
    old = min(lines, 18)
    return (old * (OLD_CAP + (RECOND if reconditioned else 0)) + min(max(0, lines - 18), new_m1) * NEW_M1) * att


def period(st, d, dem):
    CI, WI, ATT = st["CI"], st["WI"], d.get("att", st["ATT"])
    W = 919.05 * WI * 3 / 1000
    prod = {k: d["prod"].get(k, 0) for k in ALL}
    tot = sum(prod.values())
    m1, m2 = d["lines"], d.get("m2", 0)
    lines = m1 + m2
    fg0 = {k: st["fg"].get(k, (0.0, 0.0)) for k in ALL}
    dem = {k: dem.get(k, 0) for k in ALL}
    recond = bool(d.get("recond") or st.get("reconditioned"))
    study_h = bool(d.get("study_h") or st.get("study_h"))
    m_pos = 100 if study_h else 200                       # workers of workshop M
    gain = d.get("h_gain", st.get("h_gain", 0.175)) if study_h else 0.0
    cap = capacity(m1, ATT, recond, st.get("new_m1", 0))
    cap2 = m2 * NEW_M2 * ATT
    tot_ab, tot_c = sum(prod[k] for k in K), sum(prod[k] for k in KC)
    ot = max(0.0, tot_ab / cap - 1, (tot_c / cap2 - 1) if cap2 else 0.0)
    q = {k: min(dem[k], fg0[k][0] + prod[k]) for k in ALL}
    extra = lambda u: 0.01 * int(u // 100)
    pA_mr, pB_mr = d.get("pA_mr", d["pA"]), d.get("pB_mr", d["pB"])
    pC = d.get("pC", 0.0)
    net = dict(ATO=d["pA"], AMR=pA_mr * (1 - d["rebA"] / 100 - extra(q["AMR"])), BTO=d["pB"],
               BMR=pB_mr * (1 - d["rebB"] / 100 - extra(q["BMR"])), CTO=pC,
               CMR=pC * (1 - d.get("rebC", 0.0) / 100 - extra(q["CMR"])))
    rev = {k: q[k] * net[k] for k in ALL}
    sales = sum(rev.values())
    workers_n = st["workers"] + d["hire"] - st["retire"]
    na = workers_n * (1 - st["vac"]) - m_pos
    unemp, seas = max(0.0, na - 20 * lines), max(0.0, 20 * lines - na)
    ot_pay = (20 * lines + m_pos) * W * (OT1 * min(ot, 0.10) + OT2 * max(0.0, ot - 0.10))
    workers = (workers_n - unemp) * W + unemp * 0.5 * W + seas * 1.5 * W + ot_pay
    retire = st["retire"] * 919.05 * st["WI_prev"] * 3 / 1000
    sup, adm_sal = 292.553 * WI * st["F"], 752 * WI * st["F"]
    dept = (59.08455 * WI + d.get("reps_to", 35) * 1307.32 * WI * 3 / 1000 + d.get("reps_mr", 12) * 1.6 * 1307.32 * WI * 3 / 1000
            + 0.005 * (rev["ATO"] + rev["BTO"] + rev["CTO"]) + 7.2)
    # social charges: 45 % plus the social effort (0.5 point entered in P1; decision 101 adds to it, for good)
    soc = 1.45 * 1.005 + d.get("social_add", 0.0)
    pers_cash = (workers + retire + sup + adm_sal + dept) * soc
    pers_pl = pers_cash * st["vac_prov"]
    cat = dict(ATO=d["pA"], AMR=pA_mr, BTO=d["pB"], BMR=pB_mr, CTO=pC, CMR=pC)
    royalties = 0.02 * sum(q[k] * cat[k] for k in d["pack"])
    maint = 9 * CI * lines
    recond_cost = 18 * d.get("recond_price", 80.0) if d.get("recond") else 0.0
    # raw materials: contract delivery plus orders of the period (delivered at once, paid next period)
    n_new, s_new = d.get("n_extra", (0, 0)), d.get("s_extra", (0, 0))
    n_u = st["N"][0] + d["n_qty"] + n_new[0]
    n_v = st["N"][1] + d["n_qty"] * d["n_price"] + n_new[0] * n_new[1]
    s_u = st["S"][0] + d.get("s_qty", 0) + s_new[0]
    s_v = st["S"][1] + d.get("s_val", 0) + s_new[0] * s_new[1]
    cn, cs = n_v / n_u, s_v / s_u
    qa, qbt, qbm = d["q_amr"] / 100, d.get("q_bto", 50) / 100, d.get("q_bmr", 50) / 100
    # R&D index above 50: 0.2 % less fibre per point, ON ALL PRODUCTS, C included (real P4: 0.654 % at 53.27;
    # real P5: 1.052 % at 55.26, on N and on S alike)
    rd_net = st.get("rd_net", st["rd_cum"]) + d["rd"] - (st["rd_cum"] + d["rd"]) / 16
    rd_idx = RD_KN * math.sqrt(max(rd_net, 0.0)) if "rd_net" in st else RD_K * math.sqrt(st["rd_cum"] + d["rd"])
    rd_gain = st.get("rd_gain")
    if rd_gain is None:
        rd_gain = 0.0
    elif rd_gain == "auto":
        rd_gain = max(0.0, rd_idx - 50) * 0.002
    g = (1 - gain) * (1 - rd_gain)
    qc = d.get("q_c", 100) / 100
    qcm = d.get("q_cmr", d.get("q_c", 100)) / 100
    n_use = dict(ATO=5.0 * g, AMR=5 * qa * g, BTO=7 * qbt * g, BMR=7 * qbm * g, CTO=10 * qc * g, CMR=10 * qcm * g)
    s_use = dict(ATO=0.0, AMR=5 * (1 - qa) * g, BTO=7 * (1 - qbt) * g, BMR=7 * (1 - qbm) * g,
                 CTO=10 * (1 - qc) * g, CMR=10 * (1 - qcm) * g)
    rm_k = {k: prod[k] * (n_use[k] * cn + s_use[k] * cs) for k in ALL}
    rm = sum(rm_k.values())
    h_ht = d.get("h_cost_ht", 9170.0) if d.get("study_h") else 0.0
    equip_dep = 370 + st.get("extra_dep", 0.0) + 0.05 * (h_ht if d.get("study_h") else st.get("h_ht", 0.0))
    dl = (workers + retire + sup) * soc * st["vac_prov"]
    common = dl + 1.8 * CI * tot + d["b87"] + d["b88"] + equip_dep + maint
    fg_close, units_close, ucost, fg_state = 0.0, {}, {}, {}
    for k in ALL:
        u0, v0 = fg0[k]
        cost_k = rm_k[k] + (common * prod[k] / tot if tot else 0.0)
        units = u0 + prod[k]
        uc = (v0 + cost_k) / units if units else 0.0
        ucost[k] = round(cost_k / prod[k], 2) if prod[k] else 0.0
        units_close[k] = round(units - q[k])
        fg_close += (units - q[k]) * uc
        fg_state[k] = (units - q[k], (units - q[k]) * uc)
    fg_open = sum(v for _, v in fg0.values())
    n_left = n_u - sum(prod[k] * n_use[k] for k in ALL)
    s_left = s_u - sum(prod[k] * s_use[k] for k in ALL)
    stock_value = fg_close + n_v + s_v - rm
    storage = storage_cost(stock_value) if st["storage"] else 0.0
    tech = (160.8 * CI + 1.6 * CI * tot + d["surveys"] * CI + maint + royalties + d["b87"] + d["b88"]
            + recond_cost + storage)
    promo = sum(d["promo"].get(k, 0) * q[k] for k in ALL)
    adm = (d["adv"] + promo + 96.6 * CI + 0.2 * CI * tot + 2.4 * CI * 50 + d["hire"] * 0.4 * CI
           + max(0, d.get("reps_to", 35) - 35) * 1.0 * CI)
    transp = 3.6 * CI * 50 + 24 * CI + (0.24 * (q["ATO"] + q["BTO"] + q["CTO"]) + 0.10 * (q["AMR"] + q["BMR"] + q["CMR"])) * CI
    duties = 55 * CI
    dep = equip_dep + 165 + (st["rd_cum"] + d["rd"]) / 16
    op = sales + fg_close - fg_open - (rm + tech + adm + transp + duties + pers_pl + dep)
    fin = st["fin_fixed"] + 0.9 * st["st_rate"] / 4 * d["bills"]
    pretax = op - st["bad"] - fin + st["fin_inc"]
    tax = st["tax"] * max(0.0, pretax)
    machines_pay = st.get("machines_pay", 0.0)             # machines ordered the period before, tax included
    cash_in = (st["receivables"] - (st["bad"] if st["bad_cash"] else 0) + st["vat_refund"] + st["fin_inc"]
               + st["placed"] + st["lt_in"] + d["bills"] + d["st"])
    cash_out = (st["repay"] + st["rm_pay"] + pers_cash + adm + st["vat_out"] + duties + tax + fin + tech + transp
                + d["rd"] + d["div"] + h_ht * 1.2 + machines_pay + d.get("buyback", 0.0))   # buyback: own shares, cash only
    return dict(q={k: round(v, 1) for k, v in q.items()}, net={k: round(v, 2) for k, v in net.items()},
                sales=round(sales), op=round(op), pretax=round(pretax), tax=round(tax),
                net_result=round(pretax - tax), cash_in=round(cash_in), cash_out=round(cash_out),
                cash_end=round(st["cash"] + cash_in - cash_out), stock_u=units_close, ucost=ucost,
                ot=round(ot * 100, 1), seas=round(seas, 1), unemp=round(unemp, 1), cap=round(cap),
                workers=workers_n, N=round(n_left), S=round(s_left), n_cost=round(cn, 3), s_cost=round(cs, 3),
                stock_value=round(stock_value), storage=round(storage), dl=round(dl), pers_pl=round(pers_pl),
                pers_cash=round(pers_cash), tech=round(tech), adm=round(adm), transp=round(transp), rm=round(rm),
                fin=round(fin), bills_cap=round(0.5 * sales), fg_close=round(fg_close), fg_state=fg_state,
                ot_pay=round(ot_pay), rd_net=round(rd_net, 1), rd_idx=round(rd_idx, 2),
                rd_gain=round(rd_gain * 100, 3), rev={k: round(v) for k, v in rev.items()}, rd_index=(round(rd_index(st["rd_cum"] + d["rd"], True), 1),
                                                 round(rd_index(st["rd_cum"] + d["rd"]), 1)))


PROMO = dict(ATO=0.30, AMR=0.50, BTO=0.45, BMR=0.60)
# ---------------- real P1 ----------------
P1_STATE = dict(CI=1.1922, WI=1.2266, WI_prev=1.1572, ATT=0.948, workers=560, retire=20, vac=0.035, F=0.88,
                vac_prov=1.0475, storage=False, rd_cum=0.0, reconditioned=False,
                fg=dict(ATO=(427.04, 5480.0), AMR=(0.0, 0.0), BTO=(0.0, 0.0), BMR=(434.681, 6077.0)),
                N=(4559.09, 3662.0), S=(3707.5, 2622.0), fin_fixed=170.0, st_rate=0.25, fin_inc=30.0, bad=139.0,
                bad_cash=False, tax=0.34, receivables=9411.0, vat_refund=763.0, placed=0.0, lt_in=0.0,
                repay=702 + 350, rm_pay=4577.0, vat_out=2315.0, cash=0.0)
P1_DEC = dict(prod=dict(ATO=485, AMR=100, BTO=0, BMR=0), lines=18, recond=False, pA=20.60, pB=22.40, rebA=15.0,
              rebB=15.2, hire=0, pack=("ATO", "AMR", "BMR"), n_qty=2100, n_price=1.041, s_qty=2000, s_val=1414,
              q_amr=20, b87=100, b88=75, surveys=540, promo=dict(ATO=0.30, AMR=0.50, BTO=0, BMR=0.90), adv=400,
              rd=200, bills=6000, st=3500, div=0)
P1_SALES = dict(ATO=666.258, AMR=91.764, BTO=0, BMR=161.413)
# ---------------- real P2 ----------------
WI2 = 1.2266 * (1 + (122.80 / 119.22 - 1) + 0.01)          # 1.2757, printed 127.57
P2_STATE = dict(CI=1.2280, WI=WI2, WI_prev=1.2266, ATT=0.962, workers=540, retire=0, vac=0.04, F=0.87,
                vac_prov=1.0425, storage=True, rd_cum=200.0, reconditioned=False,
                fg=dict(ATO=(245.782, 3316.0), AMR=(8.236, 110.0), BTO=(0.0, 0.0), BMR=(273.268, 3821.0)),
                N=(4134.09, 3630.0), S=(5307.5, 3753.0), fin_fixed=3200 * 0.025 + 3500 * 0.25 / 4, st_rate=0.23,
                fin_inc=29.6 + 800 * 0.8 * 0.23 / 4, bad=0.01 * 18362 * 1.2, bad_cash=True, tax=0.34,
                receivables=16034.0, vat_refund=763.0, placed=800.0, lt_in=2500.0, repay=3500 + 350,
                rm_pay=4320.0, vat_out=3672.0, cash=402.0)
P2_DEC = dict(prod=dict(ATO=520, AMR=170, BTO=130, BMR=0), lines=18, recond=True, pA=20.60, pB=21.00, rebA=15.0,
              rebB=7.3, hire=40, pack=K, n_qty=2100, n_price=1.041, q_amr=30, b87=150, b88=100, surveys=30,
              promo=PROMO, adv=510, rd=1000, bills=5700, st=0, div=100)
P2_SALES = dict(ATO=590.119, AMR=178.236, BTO=73.298, BMR=235.621)
# ---------------- real P3 ----------------
WI3 = WI2 * (1 + (125.26 / 122.80 - 1))                      # 1.3013, printed 130.12
P3_STATE = dict(CI=1.2526, WI=WI3, WI_prev=WI2, ATT=0.963, workers=580, retire=20, vac=0.21, F=0.86,
                vac_prov=1 + 0.0825 - 0.21, storage=True, rd_cum=1200.0, reconditioned=True,
                fg=dict(ATO=(175.663, 2225.0), AMR=(0.0, 0.0), BTO=(56.702, 757.0), BMR=(37.647, 526.0)),
                N=(2924.09, 2728.0), S=(4257.5, 3011.0), fin_fixed=3100 * 0.025 + 2500 * 0.23 / 4, st_rate=0.21,
                fin_inc=29.6 + 200 * 0.8 * 0.21 / 4, bad=0.01 * 21268 * 1.2, bad_cash=True, tax=0.34,
                receivables=19821.0, vat_refund=720.0, placed=200.0, lt_in=0.0, repay=350 + 312.5, rm_pay=2623.0,
                vat_out=4254.0, cash=485.0)
P3_DEC = dict(prod=dict(ATO=350, AMR=160, BTO=185, BMR=290), lines=18, pA=20.60, pB=21.00, rebA=15.0, rebB=7.3,
              hire=60, pack=K, n_qty=2100, n_price=1.041, q_amr=30, q_bto=60, q_bmr=40, b87=200, b88=125,
              surveys=20, promo=PROMO, adv=600, rd=1800, bills=2500, st=0, div=100)
P3_SALES = dict(ATO=505.779, AMR=160.0, BTO=241.702, BMR=327.647)
# ---------------- opening of P4: export and result pages of the real P3 ----------------
WI4 = WI3 * (1 + (126.51 / 125.26 - 1))                      # before decision 095 of P4
P4_STATE = dict(CI=1.2651, WI=WI4, WI_prev=WI3, ATT=0.96, workers=620, retire=0, vac=0.045, F=0.85,
                vac_prov=1 + 0.0825 - 0.045, storage=True, rd_cum=3000.0, reconditioned=True,
                fg=dict(ATO=(19.884, 252.0), AMR=(0.0, 0.0), BTO=(0.0, 0.0), BMR=(0.0, 0.0)),
                N=(1445.09, 1413.0), S=(1961.5, 1387.0), fin_fixed=3000 * 0.025 + 2187.5 * 0.23 / 4, st_rate=0.18,
                fin_inc=29.6, bad=0.01 * 24435 * 1.2, bad_cash=True, tax=0.34, receivables=26822.0,
                vat_refund=437.0, placed=0.0, lt_in=0.0, repay=350 + 312.5, rm_pay=2623.0, vat_out=4887.0,
                cash=24.0)

# ---------------- real P4 (decisions as entered, real sales) ----------------
P4R_STATE = dict(P4_STATE, WI=WI3 * (1 + (126.51 / 125.26 - 1) + 0.02), ATT=0.954, vac=0.011,
                 vac_prov=1 + 0.0825 - 0.011, rd_gain=0.00654)
P4_DEC = dict(prod=dict(ATO=560, AMR=172, BTO=154, BMR=51), lines=18, pA=21.00, pB=21.50, rebA=15.0, rebB=7.3,
              hire=0, pack=K, n_qty=2100, n_price=1.041, n_extra=(3100, 1.482), q_amr=30, q_bto=60, q_bmr=40,
              b87=250, b88=150, surveys=20, promo=PROMO, adv=600, rd=800, bills=0, st=0, div=200)
P4_SALES = dict(ATO=579.884, AMR=172.0, BTO=154.0, BMR=51.0)
# ---------------- opening of P5: export and result pages of the real P4 ----------------
# vac: 3.5 % was the rate of P1 (first quarter); P4 printed 1.1 % where 4.5 % was expected -> assumption.
# placed: 5 600 of cash put in short term receipts at the end of P4 (cash 524 + 5 600 = 6 124).
P5_STATE = dict(CI=1.2714, WI=1.3403 * (1 + (127.14 / 126.51 - 1)), WI_prev=1.3403, ATT=0.955, workers=620,
                retire=20, vac=0.035, F=0.84, vac_prov=1 + 0.0825 - 0.035, storage=True, rd_cum=3800.0,
                reconditioned=True, new_m1=4, extra_dep=0.05 * 1980.0, rd_gain="auto",
                fg=dict(ATO=(0.0, 0.0), AMR=(0.0, 0.0), BTO=(0.0, 0.0), BMR=(0.0, 0.0)),
                N=(2822.634, 3480.0), S=(722.252, 511.0), fin_fixed=2650 * 0.025 + 1875 * 0.23 / 4, st_rate=0.14,
                fin_inc=29.6 + 5600 * 0.8 * 0.14 / 4, bad=0.01 * 19539 * 1.2, bad_cash=True, tax=0.34,
                receivables=23447.0, vat_refund=437.0, placed=5600.0, lt_in=0.0, repay=350 + 312.5,
                rm_pay=8137.0, vat_out=3908.0, machines_pay=1980.0 * 1.2, cash=524.0)

# ---------------- real P5 (decisions as entered, real sales) ----------------
P5R_STATE = dict(P5_STATE, WI=1.3403 * (1 + (127.14 / 126.51 - 1) + 0.02), ATT=0.952, rd_net=3287.5,
                 rd_gain=0.01052, vat_refund=875.0)
P5_DEC = dict(prod=dict(ATO=770, AMR=195, BTO=115, BMR=115, CTO=80, CMR=40), lines=22, m2=2, pA=21.00, pB=21.50,
              pC=55.00, rebA=15.0, rebB=7.3, rebC=9.0, hire=105, pack=ALL, n_qty=3100, n_price=1.482,
              n_extra=(3100, 1.334), s_extra=(2100, 1.030), q_amr=30, q_bto=70, q_bmr=40, q_c=100, q_cmr=40,
              b87=350, b88=150, surveys=20, promo=dict(PROMO, CTO=1.00, CMR=1.00), adv=800, rd=500, bills=3000,
              st=0, div=200, reps_to=40)
P5_SALES = dict(ATO=717.659, AMR=195.0, BTO=99.706, BMR=115.0, CTO=40.417, CMR=26.498)
# ---------------- opening of P6: export and result pages of the real P5 ----------------
# vac 4 % = rate of P2 (second quarter). VAT refund: 75 % of the VAT paid in P5 (1 314) + 50 % of the VAT paid in
# P6 on the purchases of P5 and on the machines (2 179 + 330) [Telex P4, TX44; observed in P5: 437 + 25 % x 1 752].
P6_STATE = dict(CI=1.2810, WI=1.3738 * (1 + (128.10 / 127.14 - 1)), WI_prev=1.3738, ATT=0.952, workers=705,
                retire=0, vac=0.04, F=0.83, vac_prov=1 + 0.0825 - 0.04, storage=True, rd_cum=4300.0,
                rd_net=3518.75, reconditioned=True, new_m1=8, extra_dep=0.05 * (1980.0 + 1650.0), rd_gain="auto",
                fg=dict(ATO=(52.341, 722.0), AMR=(0.0, 0.0), BTO=(15.294, 239.0), BMR=(0.0, 0.0),
                        CTO=(39.583, 811.0), CMR=(13.502, 244.0)),
                N=(3097.629, 4192.0), S=(1192.578, 1130.0), fin_fixed=2300 * 0.025 + 1562.5 * 0.23 / 4,
                st_rate=0.095, fin_inc=29.6 + 1800 * 0.8 * 0.095 / 4, bad=0.01 * 26471 * 1.2, bad_cash=True,
                tax=0.34, receivables=28765.0, vat_refund=1314.0 + 0.5 * (2179.0 + 330.0), placed=1800.0,
                lt_in=4000.0, repay=350 + 312.5, rm_pay=13074.0, vat_out=5294.0, machines_pay=1650.0 * 1.2,
                cash=488.0)


def d4(**kw):
    """Starting point for D4: prices and qualities of P3; production to be set."""
    d = dict(prod=dict(ATO=0, AMR=0, BTO=0, BMR=0), lines=18, pA=20.60, pB=21.00, rebA=15.0, rebB=7.3, hire=0,
             pack=K, n_qty=2100, n_price=1.041, q_amr=30, q_bto=60, q_bmr=40, b87=200, b88=125, surveys=20,
             promo=PROMO, adv=600, rd=1000, bills=0, st=0, div=100)
    d.update(kw)
    return d


def check():
    out = []
    for lab, st, dec, sales, act in (
            ("P1", P1_STATE, P1_DEC, P1_SALES, dict(sales=18362, rm=2500, tech=2704, adm=1189, transp=464, dl=3668,
                                                    pers_pl=5529, pers_cash=5278, op=1052, fin=508, net_result=287,
                                                    cash_out=18501, stock_value=14630)),
            ("P2", P2_STATE, P2_DEC, P2_SALES, dict(sales=21268, rm=3830, tech=4376, adm=1438, transp=497, dl=3612,
                                                    pers_pl=5519, pers_cash=5294, op=1194, fin=595, net_result=293,
                                                    cash_out=25360, stock_value=9248, storage=195)),
            ("P3", P3_STATE, P3_DEC, P3_SALES, dict(sales=24435, rm=5124, tech=3342, adm=1685, transp=541, dl=4530,
                                                    pers_pl=6155, pers_cash=7054, op=3540, fin=340, net_result=1969,
                                                    cash_out=23485, cash_end=24, stock_value=3052, storage=101)),
            ("P4", P4R_STATE, P4_DEC, P4_SALES, dict(sales=19539, rm=5590, tech=3191, adm=1471, transp=509, dl=4407,
                                                     pers_pl=6441, pers_cash=6017, op=1244, fin=201, net_result=514,
                                                     cash_out=20896, cash_end=6124, stock_value=3991, storage=110)),
            ("P5", P5R_STATE, P5_DEC, P5_SALES, dict(sales=26471, rm=9563, tech=4284, adm=1978, transp=587, dl=5172,
                                                     pers_pl=7269, pers_cash=6939, op=3832, fin=275, net_result=2316,
                                                     cash_out=31110, cash_end=2288, stock_value=7338, storage=157,
                                                     N=3098, S=1193))):
        r = period(st, dec, sales)
        out.append(r)
        print(f"CHECK {lab}: " + ", ".join(f"{k} {r[k]} ({r[k] - v:+d})" for k, v in act.items()))
    return out


if __name__ == "__main__":
    check()
    print("R&D index, low / power law:", {c: (round(rd_index(c, True), 1), round(rd_index(c), 1))
                                         for c in (3300, 3500, 3700, 4000)})
