# -*- coding: utf-8 -*-
import sys, copy
sys.stdout.reconfigure(encoding="utf-8")
from p2_real_calc import *

def line(lab, r):
    print(f"{lab:46s} CA {r['sales']:6d} | RO {r['op']:6d} | RN {r['net_result']:6d} | treso {r['cash_end']:5d} | HS {r['ot']:4.1f}% | stock {r['stock_u']} | val {r['stock_value']} | cashin {r['cash_in']} out {r['cash_out']}")

print("=== A. Jeu de la section 2 (NO) ===")
for lab, dem in SC.items(): line("NO " + lab, period(P2_STATE, d2(), dem))
print("=== B. Variante YES 80 K, 103=5200, production inchangee ===")
for lab, dem in SC.items(): line("YES " + lab, period(P2_STATE, d2(recond=True, bills=5200), dem))
print("=== C. Presence 95.8 % au lieu de 94.8 (NO) ===")
line("NO central att 95.8", period(P2_STATE, d2(att=0.958), SC["central"]))
print("=== D. YES + production relevee (capacite 841) ===")
for prod in (dict(ATO=440, AMR=170, BTO=100, BMR=0), dict(ATO=480, AMR=170, BTO=100, BMR=0), dict(ATO=500, AMR=170, BTO=120, BMR=0)):
    for lab, dem in (("central", SC["central"]), ("central, BTO dem 90", dict(SC["central"], BTO=90)), ("bas", SC["bas"])):
        line(f"YES prod {prod['ATO']}/{prod['AMR']}/{prod['BTO']} {lab}", period(P2_STATE, d2(recond=True, bills=5200, prod=prod), dem))
print("=== E. NO + BTO 80 au lieu de 50 (heures sup) ===")
for lab, dem in (("central", SC["central"]), ("central, BTO dem 80", dict(SC["central"], BTO=80))):
    line("NO prod 440/170/80 " + lab, period(P2_STATE, d2(prod=dict(ATO=440, AMR=170, BTO=80, BMR=0)), dem))
    line("NO prod 440/170/50 " + lab, period(P2_STATE, d2(), dem))
print("=== F. AMR vendu 125 seulement ===")
line("NO central AMR=125", period(P2_STATE, d2(), dict(SC["central"], AMR=125)))
print("=== G. YES, 16 ou 17 lignes ===")
for L in (16, 17, 18):
    r = period(P2_STATE, d2(recond=True, bills=5200, lines=L), SC["central"]); line(f"YES {L} lignes central (chomage {r['unemp']}, saison {r['seas']})", r)
print("=== H. YES sans embauche (540), 16 lignes ===")
r = period(P2_STATE, d2(recond=True, bills=5200, lines=16, hire=0), SC["central"]); line(f"YES 16 l, hire 0 (chomage {r['unemp']}, saison {r['seas']})", r)
