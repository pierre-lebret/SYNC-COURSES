# -*- coding: utf-8 -*-
"""P6 pre-decision scenarios (17 Dec 22:50). Sales are assumptions."""
import sys, math
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "STRATEGY_REVIEW/_build")
import mirage_model as m
ST = dict(m.P6_STATE)
PROMO = dict(m.PROMO, CTO=1.00, CMR=1.00)
def dec(prod, lines, m2, hire, **kw):
    d = dict(prod=prod, lines=lines, m2=m2, pA=21.00, pB=21.50, pC=55.00, rebA=15.0, rebB=7.3, rebC=9.0, hire=hire,
             pack=m.ALL, n_qty=6200, n_price=(1.482 + 1.334) / 2, s_qty=2100, s_val=2100 * 1.030, q_amr=30, q_bto=70,
             q_bmr=40, q_c=100, q_cmr=40, b87=350, b88=150, surveys=20, promo=PROMO, adv=800, rd=500, bills=0, st=0,
             div=200, reps_to=40)
    d.update(kw)
    return d
CEN = dict(ATO=600, AMR=205, BTO=155, BMR=310, CTO=58, CMR=34)
LOW = {k: v * 0.85 for k, v in CEN.items()}
HIGH = {k: v * 1.10 for k, v in CEN.items()}
def show(lab, d, dem=CEN):
    r = m.period(ST, d, dem)
    print(f"{lab:34s} CA {r['sales']:6d} RO {r['op']:5d} RN {r['net_result']:5d} treso {r['cash_end']:6d} HS {r['ot']:4.1f} seas {r['seas']:5.1f} chom {r['unemp']:5.1f} "
          f"stockPF {sum(r['stock_u'].values()):4d} KU ({r['fg_close']} K) N {r['N']} S {r['S']} stock {r['stock_value']} RD {r['rd_idx']} tax {r['tax']}")
    return r
print("capacity 26 M1 at 95.2 %:", round(m.capacity(26, 0.952, True, 8)), "| 25:", round(m.capacity(25, 0.952, True, 8)), "| 24:", round(m.capacity(24, 0.952, True, 8)), "| M2 one line:", 60 * 0.952)
print("workers present at 4 % vacation: 705 ->", 705 * 0.96 - 200, "posts for lines")
# A. lean: produce to demand, 24 M1 + 1 M2
A = dec(dict(ATO=550, AMR=205, BTO=140, BMR=310, CTO=25, CMR=22), 24, 1, 25)
# B. reference: 26 M1 at normal hours + 1 M2, stock for P7
B = dec(dict(ATO=600, AMR=205, BTO=170, BMR=365, CTO=30, CMR=25), 26, 1, 66)
# C. 26 M1 at +9 % overtime, stock for P7
C = dec(dict(ATO=630, AMR=215, BTO=200, BMR=415, CTO=30, CMR=25), 26, 1, 66)
for lab, d in (("A lean 24+1, to demand", A), ("B 26+1 normal hours", B), ("C 26+1 with 9 % overtime", C)):
    for sl, dem in (("central", CEN), ("low -15%", LOW), ("high +10%", HIGH)):
        show(f"{lab} / {sl}", d, dem)
print("--- B variants (central)")
show("B no hire (seasonal fills)", dict(B, hire=0))
show("B + R&D 800", dict(B, rd=800))
show("B + R&D 300", dict(B, rd=300))
show("B + 087=400, 088=200", dict(B, b87=400, b88=200))
show("B + 095 +1 %", B) if False else None
st1 = dict(ST, WI=1.3738 * (1 + (128.10 / 127.14 - 1) + 0.01))
r = m.period(st1, B, CEN); print("B + 095 = 1.00: RO", r["op"], "treso", r["cash_end"])
show("B + A-MR quality 40", dict(B, q_amr=40))
show("B C price 52 same sales", dict(B, pC=52.0))
show("B C price 52, C sales +30 %", dict(B, pC=52.0), dict(CEN, CTO=58 * 1.3, CMR=34 * 1.3))
r = show("B bills 0, div 400", dict(B, div=400))
# what a strike of 5 % does: attendance 95.2 % -> 90.4 %
show("B strike 5 % (att 90.4 %)", dict(B, att=0.904))
# P7 arithmetic: workers needed at 21 % vacation
for w in (705, 750, 771, 813):
    print("P7 with", w - 20, "workers (20 retire):", round(((w - 20) * 0.79 - 200) / 20, 1), "lines manned at 21 % vacation")
print("--- study H (cost 7 000 x 1.281 = 8 967 excl. tax; gain 10 / 17.5 / 25 %)")
for g in (0.10, 0.175, 0.25):
    show(f"B + study H gain {g:.3f}, hire 0", dict(B, hire=0, study_h=True, h_gain=g, h_cost_ht=8967.0))
show("B + study H 17.5 %, low demand", dict(B, hire=0, study_h=True, h_gain=0.175, h_cost_ht=8967.0), LOW)
r0 = m.period(ST, B, CEN)
print("B detail: pers_cash", r0["pers_cash"], "rm", r0["rm"], "tech", r0["tech"], "adm", r0["adm"], "transp", r0["transp"], "cash_in", r0["cash_in"], "cash_out", r0["cash_out"], "ucost", r0["ucost"], "workers", r0["workers"])
