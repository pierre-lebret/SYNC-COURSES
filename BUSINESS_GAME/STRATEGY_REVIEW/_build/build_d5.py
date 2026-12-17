# -*- coding: utf-8 -*-
"""Writes DECISION/P5/DECISION_FINAL_OFFICIAL.md from the decision set D5 and mirage_model.py (17 Dec 2026, 17:10).
Run from the folder BUSINESS_GAME:  python STRATEGY_REVIEW/_build/build_d5.py"""
import io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "STRATEGY_REVIEW/_build")
import mirage_model as m

EXPORT = "DECISION/P4/DECISION_P4_OFFICIAL.XLS"
PROD = dict(ATO=770, AMR=195, BTO=115, BMR=115, CTO=80, CMR=40)
RD, DIV, WAGE, HIRE, REPS = 800, 200, 2.00, 110, 40
BILLS, LT = 3000, 4000
ADV_TO, ADV_MR, B87, B88 = 650, 200, 350, 150
PC, QC = 55.00, 100
N_NEW, S_NEW = (3100, 1.334), (2100, 1.030)
ST = dict(m.P5_STATE, WI=1.3403 * (1 + (127.14 / 126.51 - 1) + WAGE / 100))
PROMO = dict(m.PROMO, CTO=1.00, CMR=1.00)
D = dict(prod=PROD, lines=22, m2=2, pA=21.00, pB=21.50, pC=PC, rebA=15.0, rebB=7.3, rebC=9.0, hire=HIRE,
         pack=("ATO", "AMR", "BTO", "BMR", "CTO", "CMR"), n_qty=3100, n_price=1.482, n_extra=N_NEW, s_extra=S_NEW,
         q_amr=30, q_bto=60, q_bmr=40, q_c=QC, b87=B87, b88=B88, surveys=20, promo=PROMO, adv=ADV_TO + ADV_MR,
         rd=RD, bills=BILLS, st=0, div=DIV, reps_to=REPS)
CENTRAL = dict(ATO=750, AMR=195, BTO=115, BMR=115, CTO=90, CMR=40)
DEM = dict(bas=dict({k: v * 0.9 for k, v in CENTRAL.items()}, CTO=60, CMR=25), central=CENTRAL,
           haut=dict({k: v * 1.1 for k, v in CENTRAL.items()}, CTO=120, CMR=40))
R = {k: m.period(ST, D, v) for k, v in DEM.items()}
b, c, h = R["bas"], R["central"], R["haut"]
noC = m.period(ST, dict(D, prod=dict(PROD, CTO=0, CMR=0), m2=0, hire=HIRE - 40), dict(CENTRAL, CTO=0, CMR=0))
ALLTO = {k: m.period(ST, dict(D, prod=dict(PROD, CTO=120, CMR=0)), dict(v, CMR=0)) for k, v in DEM.items()}
tot_c = PROD["CTO"] + PROD["CMR"]
vac1 = m.period(dict(ST, vac=0.011, vac_prov=1.0715), D, CENTRAL)
f = lambda x: f"{round(x):,}".replace(",", " ").replace("-", "−")
fr = lambda x: str(x).replace(".", ",")
r10 = lambda x: int(round(x, -1))
n_need = sum(PROD[k] * u for k, u in dict(ATO=5, AMR=1.5, BTO=4.2, BMR=2.8, CTO=10 * QC / 100, CMR=10 * QC / 100).items())
s_need = PROD["AMR"] * 3.5 + PROD["BTO"] * 2.8 + PROD["BMR"] * 4.2
tot_ab = PROD["ATO"] + PROD["AMR"] + PROD["BTO"] + PROD["BMR"]
idx = round(m.RD_K * (3800 + RD) ** 0.5, 1)

V = {"011": "21.00", "012": "0.30", "013": str(PROD["ATO"]), "014": "100", "015": "YES", "021": "21.00",
     "022": "15.00", "023": "0.50", "024": str(PROD["AMR"]), "025": "30", "026": "YES", "031": "21.50", "032": "0.45",
     "033": str(PROD["BTO"]), "034": "60", "035": "YES", "041": "21.50", "042": "7.30", "043": "0.60",
     "044": str(PROD["BMR"]), "045": "40", "046": "YES",
     "051": f"{PC:.2f}", "052": "1.00", "053": str(PROD["CTO"]), "054": str(QC), "055": "YES", "061": f"{PC:.2f}",
     "062": "9.00", "063": "1.00", "064": str(PROD["CMR"]), "065": str(QC), "066": "YES", "071": str(REPS), "072": "0.50", "073": "N",
     "074": "G", "075": "12", "076": "600", "078": str(ADV_TO), "079": str(ADV_MR), "080": str(N_NEW[0]), "081": "4",
     "082": str(S_NEW[0]), "083": "4", "086": "YES", "089": "22", "090": "2", "091": "0", "092": "4", "093": "1",
     "Recondition original M1": "NO", "094": str(HIRE), "095": f"{WAGE:.2f}", "087": str(B87), "088": str(B88),
     "096": str(RD), "Apply for EcoCert Label (Y/N)": "NO", "097": str(LT), "098": "8", "101": "0.00", "102": "0",
     "103": str(BILLS), "104": "0.00", "105": str(DIV), "106": "NO", "107": "0", "108": "0.00", "109": "0", "110": "0.00",
     "121": str(r10(c["sales"])), "122": str(r10(c["net_result"])), "123": str(r10(c["cash_in"])),
     "124": str(r10(c["cash_out"])), "131": "0", "132": "0", "133": "0", "134": "0", "135": "0", "136": "0",
     "137": "0", "138": "0"}
OFF = "Ligne de l'export, absente de l'écran de saisie jusqu'en P4"
CMR_NO = "Pas de C-MR en P5 : tout le produit C va au réseau traditionnel, consigne de l'équipe [N34]. À rediscuter en D6 selon le stock de C-TO restant"
WHY = {
 "011": "Inchangé depuis la hausse de P4. En P4 : F4 à 19,40 (897 KU), F1 à 20,40, F2 et nous à 21,00, F3 à 21,80, imports à 18,40 [screen Competition, P4]. Nous avons vendu tout le stock (580 KU) avec 3,15 % de rupture [Study G(1), P4]",
 "012": "Inchangée. La promotion est le dernier critère en TO (étude D)",
 "013": f"Demande de P4 : 580 KU vendus × 1,0315 de rupture = 598 KU [Study G(1), P4]. Saison : le premier trimestre vaut 1/0,84 = 1,19 fois le quatrième sur trois ans d'historique [§1.2.2.1 p.12], soit 712 KU ; publicité et vendeurs en plus, ruptures de F1 (16,7 %) et F2 (23,3 %) en P4 : central à 750 KU (hypothèse). Marge par unité la plus haute de A et B (4,68 € en P4 [screen Profit/Product, P4])",
 "014": "100 % de fibre N, positionnement haut de gamme",
 "015": "RSE [U03]",
 "021": "Égal au prix catalogue de A-TO [§2.2.1 p.20]",
 "022": "Inchangée : net 17,64 € au-delà de 100 KU. En P4 : imports 16,78, nous 17,64, F4 17,65, F1 18,25, F3 19,17 ; tout vendu (172 KU), aucune rupture",
 "023": "Inchangée",
 "024": "172 KU vendus en P4 (21,3 % du marché) × 1,19 de saison = 205 KU ; 195 KU retenus car la capacité va d'abord à A-TO (marge A-MR : 2,75 € en P4)",
 "025": "Inchangée, choix de l'équipe [N30]. 1,5 unité de N et 3,5 de S par produit",
 "026": "RSE [U03]",
 "031": "Inchangé depuis P4. En P4 : F4 20,40, imports 20,48, F1 21,40, nous 21,50, F2 21,90, F3 23,00. Égal à 041",
 "032": "Inchangée",
 "033": "154 KU vendus en P4 sans rupture. B est à contre-saison et le premier trimestre est son creux : marché B-TO de 580 KU en P1 contre 838 en P4 [Study G(2)] ; 154 × 0,74 = 114 KU (hypothèse de saison)",
 "034": "Inchangée [N29]. 4,2 unités de N et 2,8 de S par produit",
 "035": "RSE [U03]",
 "041": "Égal à 031 : un seul prix catalogue par produit [§2.2.1 p.20]",
 "042": "Inchangée. Net 19,72 € au-delà de 100 KU vendus (un point de remise automatique par 100 KU [U36])",
 "043": "Inchangée",
 "044": "Demande de P4 : 51 KU vendus × 4,1757 (rupture de 317,57 % [Study G(1), P4]) = 213 KU. Creux de saison au premier trimestre : marché B-MR de 949 KU en P1 contre 1 733 en P4, soit 213 × 0,55 à 0,59 = 117 à 126 KU. 51 KU en P4 → 115 KU",
 "045": "Inchangée [N29]. 2,8 unités de N et 4,2 de S par produit",
 "046": "RSE [U03]",
 "051": "**Lancement de C-TO, priorité de l'équipe et du professeur [N34].** En P4 : F4 à 54,00 € (126 KU, 27 % de rupture), imports à 57,27 € (48 KU, 142 % de rupture) [screen Competition, Study G(1), P4]. 55,00 € : entre les deux, haut de gamme. **Proposition de l'IA, à confirmer**",
 "052": "Niveau de F4 (1,00 € en TO) [screen Competition, P4]. Proposition de l'IA",
 "053": f"**Deux tiers du produit C en TO [A11].** Les 2 machines M2 font 120 KU théoriques [§3.4.2.2 p.33] ({fr(round(120 * 0.955, 1))} KU à 95,5 % de présence, soit 4,7 % d'heures supplémentaires) : 80 KU en TO, 40 KU en MR. Marché C-TO de P4 : 240 KU de potentiel, 174 KU vendus [Study G(2), P4]. La demande d'un trimestre de lancement est réduite : 80 KU ont plus de chances de partir en entier que 120",
 "054": "100 % de fibre N : 10 unités de N par produit [§3.2.1 p.26]. Positionnement haut de gamme [N13]. Proposition de l'IA",
 "055": "RSE [U03] : 2 % du prix catalogue, soit 1,10 € par unité vendue",
 "061": "**Lancement de C-MR, sur la question de l'équipe à 17:20 [N36].** Égal à 051 : un seul prix catalogue par produit [§2.2.1 p.20]",
 "062": "Net 50,05 € : entre F4 (49,68 € net) et les imports (50,33 € net) [screen Competition, P4]. Aucun point de remise automatique sous 100 KU [U36]. Proposition de l'IA",
 "063": "Niveau de F4 en MR (1,00 €) [screen Competition, P4]",
 "064": "Un tiers du produit C. Marché C-MR de P4 : 135 KU de potentiel, 74 KU vendus par F4 sans rupture, imports en rupture de 196 %, soit 53 KU non servis [Study G(1), G(2), P4]. Marge calculée : environ 27 € par unité, contre 32 € en TO",
 "065": "Égale à 054 : le manuel autorise 10 points d'écart au plus entre les deux canaux d'un produit [§3.2.2.2 p.27-28]",
 "066": "RSE [U03]",
 "071": f"**+5 vendeurs TO (35 → {REPS}), proposition de l'IA sur la demande de l'équipe [N34]** : un produit de plus à placer en TO et 30 % de volume en plus. Embauche libre, 1 000 € × indice par vendeur [§2.1.3.1 p.19] ; coût : environ 45 K€ par trimestre. L'effet sur les ventes n'est pas chiffré par le manuel",
 "072": "Inchangée",
 "073": "Aucune étude A à D. Saisir N, ne pas laisser vide [§7.2.8 p.75-76]",
 "074": "Étude de marché à chaque période [N4]. Étude H : non prise en P4 [N33] ; voir l'alerte. Ne jamais ressaisir F",
 "075": "Inchangé",
 "076": "Inchangée : la prime se décide à chaque période [§2.1.2.3 p.19]",
 "078": f"**450 → {ADV_TO}** : lancement de C-TO et objectif de volume [N34]. Proposition de l'IA",
 "079": f"**150 → {ADV_MR}** : la publicité est le 2e critère en MR (étude D). Proposition de l'IA",
 "080": f"**Second contrat de fibre N, qui s'ajoute à celui de P4 [§3.2.3.2 p.28].** Besoin de P5 : {f(n_need)} KU (dont {f(tot_c * 10 * QC / 100)} pour C) pour 5 923 KU disponibles (stock 2 823 + livraison de 3 100). Tarif de P5 : 1,334 € au-delà de 3 000 KU sur quatre périodes [screen Raw Materials, P4], moins cher que notre contrat de P4 (1,482 €). Avec 26 lignes M1 et le produit C, la consommation passe à environ 7 000 KU par trimestre",
 "081": "Quatre périodes : livraisons en P5, P6, P7 et P8. Première livraison payée en P6 : 4 962 K€ taxes comprises",
 "082": f"**Contrat de fibre S.** Besoin de P5 : {f(s_need)} KU pour 722 KU en stock. Hausse annoncée du prix de S après +20 % sur le pétrole [Telex P5, TX59]. 2 100 KU : tarif 1,030 € entre 2 000 et 2 500 KU sur quatre périodes [screen Raw Materials, P4] ; B monte en P6 et P7 (pic de saison)",
 "083": "Quatre périodes : prix fixé jusqu'en P8",
 "086": "Sans entretien, 5 % de capacité perdus par trimestre [§3.4.3.2 p.34]",
 "089": f"18 lignes d'origine + 4 M1 neuves confirmées [screen Messages, P4] : 1 147 KU théoriques [export P4], {c['cap']} KU à 95,5 % de présence, pour {tot_ab} KU demandés, soit {fr(c['ot'])} % d'heures supplémentaires. Plafond de 10 % [N33]",
 "090": "**Les 2 machines M2 confirmées** [screen Messages, P4] ; produit C autorisé [screen CSR, P4]",
 "091": "Aucune vente : 30 k€ pièce [MirageNews P5 p.1], et nous manquons de capacité",
 "092": "**4 M1 de plus pour P6, proposition de l'IA sur la demande de l'équipe [N34].** 360 K€ pièce pour une commande de P5 [MirageService Machine Purchases P3], soit 1 440 K€ hors taxe, livrées et payées en P6. Capacité M1 de P6 : 1 407 KU théoriques. Marchés en manque d'offre en P4 : A-TO 3 391 KU de potentiel pour 2 885 vendus, B-MR 1 733 pour 815 [Study G(2), P4]",
 "093": "**1 M2 de plus pour P6, proposition de l'IA.** 210 K€ hors taxe. Capacité C de P6 : 180 KU. Marché C de P4 : 375 KU de potentiel, 200 KU vendus",
 "Recondition original M1": "Fait en P2, une seule fois [U15]",
 "094": f"**{HIRE} embauches, consigne de l'équipe [N34] ; 5 de plus que le strict besoin, pour ne pas avoir de saisonniers si le taux de congés dépasse 3,5 %** (aucun saisonnier jusqu'à 4,2 %). 620 ouvriers − 20 départs en retraite du trimestre impair + {HIRE} = {620 - 20 + HIRE}. Postes : 200 en atelier M + 24 lignes × 20 = 680 [§3.3.1 p.29]. À 3,5 % de congés (taux de P1), {fr(round((600 + HIRE) * 0.965, 1))} présents. Frais : 400 € × indice par embauche",
 "095": f"**+{fr(WAGE)} %.** Salaire ouvrier moyen de P4 : 1 232 € chez nous, 1 243 € chez F1, F2, F3, 1 292 € chez F4 [Studies, P4] ; un écart de salaire avec les concurrents peut coûter en productivité ou en grèves [§4.2.1 p.40]. **Effet sur « Ethical human resources management » : faible.** Historique de la note : 55,47 / 58,79 / 60,75 / 68,84 avec 095 = 0, 1, 0, 2 ; la hausse de P4 vient surtout de l'absence de saisonniers (11,3 % en P3, 0 en P4) [screen CSR et General Infos, P1 à P4]. Attendu en P5 : environ +6 %, à 1.00 comme à 2.00 (calcul des vérificateurs, non documenté par le jeu). **Repli : 1.00**, qui économise environ 75 K€ par trimestre. Coût de 2.00 : environ 150 K€ par trimestre, acquis",
 "087": f"**250 → {B87}, demande de l'équipe [N35] : +10 à 20 % sur « Waste management and recycling » (63,66).** Historique : 47,00 / 53,24 / 57,48 / 63,66 pour 100 / 150 / 200 / 250 K€ [screen CSR, P1 à P4]. Attendu avec {B87} K€ : +10 à +18 % selon la courbe retenue (calcul, aucune formule donnée par le jeu [U01]). Pour plus de marge sur les +10 % : 400",
 "088": f"Inchangé à {B88}. « Facilities and accessibility » : 90,79 [screen CSR, P4]",
 "096": f"**{RD} K€.** Cumul {3800 + RD} K€ : indice estimé {fr(idx)} (53,27 pour 3 800 K€). Au-dessus de 50, la consommation de fibre de A et B baisse : 0,65 % en P4 pour 3,27 points, soit 0,2 % par point (calcul sur les matières consommées de P4). **Le professeur indique que l'indice se déprécie [A12]** : si l'indice suit la valeur nette de l'actif (amorti sur 16 trimestres [U04]), il faut environ 250 K€ par trimestre pour ne pas reculer ; {RD} K€ couvrent les deux lectures",
 "Apply for EcoCert Label (Y/N)": OFF + ". Label non acquis [screen CSR, P4] ; conditions inconnues [U34]. **À demander à l'animateur**",
 "097": f"**Emprunt long de {f(LT)} K€, proposition de l'IA, à confirmer (repli : 0).** Demandé en P5, il arrive en P6 [§5.2.2.1.1 p.48], quand il faudra payer environ 13 070 K€ de fibre et 1 980 K€ de machines. Il finance les machines : 1 980 K€ payés en P5 et 1 650 K€ commandés [A9]. Taux : 14 % × 0,75 = 10,5 % l'an, soit 2,6 % le trimestre contre 3,15 % pour l'escompte. Plafond : 11 452 K€ [screen Messages, P4]",
 "098": "8 trimestres. Repli : 0 si 097 = 0",
 "101": "**Saisir 0.00 : les décisions s'additionnent** [§4.3.2 p.41]",
 "102": "Aucun crédit court terme",
 "103": f"**Escompte de {f(BILLS)} K€.** Sans lui, la fin de P5 serait à {f(c['cash_end'] - BILLS * (1 - 0.9 * 0.14 / 4 * 0.66))} K€ : P5 paie 8 137 K€ de fibre, 2 376 K€ de machines et l'impôt du trimestre. Coût : 0,9 × 14 % / 4 = 3,15 %, soit {f(BILLS * 0.0315)} K€. Plafond de l'année : 40 % des créances [MirageNews P5 p.1]",
 "104": "Pas d'escompte accordé aux clients",
 "105": f"Inchangé à {DIV} K€, soit {fr(round(DIV / 750, 2))} € par action (750 000 actions). Objectif de cours [N27]. Pas de hausse : P5 a besoin d'escompte",
 "106": "Aucun remboursement anticipé",
 "107": "Aucune augmentation de capital",
 "108": "Aucune augmentation de capital",
 "109": OFF + ". Aucune offre d'achat",
 "110": OFF + ". Aucune offre d'achat",
 "121": f"Chiffre d'affaires du scénario central ({f(c['sales'])} K€)",
 "122": f"Résultat net du scénario central ({f(c['net_result'])} K€)",
 "123": f"Encaissements : 23 447 − 234 + 437 + 186 + 5 600 de bons de caisse + {f(BILLS)} d'escompte = {f(c['cash_in'])} [screen Cash situation, P4]",
 "124": f"Décaissements du scénario central, {f(c['cash_out'])}",
 "131": "Aucun achat d'actions",
 "132": "Aucun achat d'actions",
 "133": "Aucun achat d'actions",
 "134": "Aucun achat d'actions",
 "135": "**Rachat d'actions demandé par l'équipe « s'il reste de la trésorerie » [N35] : il n'en reste pas en P5** (fin de période vers −2 200 K€ sans escompte). Autocontrôle autorisé jusqu'à 10 % depuis P5 [Telex P5, TX56]. **Option si l'équipe le veut quand même : 135 = 22500** (3 % des 750 000 actions [§5.1.1.1.1 p.46], unité : nombre d'actions [`01_DECISIONS.md` §8]), **avec 103 = 4200** et 123 et 124 relevées de 1 200 et de 1 000. L'achat se fait au cours de fin de P5, inconnu [`01_DECISIONS.md` §10] : 776 K€ à 34,48 €, 990 K€ à 44 €, 1 215 K€ à 54 €. Aucun document n'établit l'effet sur le cours. Vérifier l'unité à l'écran et demander à l'animateur si la ligne accepte nos propres actions",
 "136": OFF + ". L'univers compte 5 firmes",
 "137": OFF + ". L'univers compte 5 firmes",
 "138": OFF + ". L'univers compte 5 firmes"}
OFFSCREEN = {"Apply for EcoCert Label (Y/N)", "109", "110", "136", "137", "138"}
CLINES = {"051", "052", "053", "054", "055", "061", "062", "063", "064", "065", "066"}

raw = subprocess.run(["iconv", "-f", "UTF-16", "-t", "UTF-8", EXPORT], capture_output=True).stdout.decode("utf-8")
blocks, cur = [], None
for line in raw.split("\n"):
    p = [x.strip() for x in line.rstrip("\r").split("\t")]
    if len(p) >= 2 and p[0] == "" and p[1].isupper() and len(p[1]) > 2 and "MIRAGE" not in p[1] and len(p) < 4:
        cur = [p[1], []]
        blocks.append(cur)
    elif len(p) > 4 and p[0].startswith("V0"):
        lab = p[1]
        vals = [x for x in p[2:] if x != ""]
        code = lab[:3] if lab[:3].isdigit() else lab
        name = lab[4:].strip() if lab[:3].isdigit() else lab
        cur[1].append((code, name, vals[-1].replace("-N-", "NO")))
n_rows = sum(len(x[1]) for x in blocks)
assert n_rows == 82, n_rows
TITLE = {"PRODUCT A": "PRODUCT A (11 lignes)", "PRODUCT B": "PRODUCT B (11 lignes)",
         "PRODUCT C": "PRODUCT C (11 lignes, à l'écran si le produit C est autorisé)",
         "MARKETING": "MARKETING (8 lignes)", "SUPPLY & MAINTENANCE": "SUPPLY & MAINTENANCE (5 lignes)",
         "PRODUCTION": "PRODUCTION (8 lignes)", "CSR": "CSR (4 lignes, dont 1 absente de l'écran)",
         "FINANCES & STK MKT": "FINANCES & STK MKT (12 lignes, dont 2 absentes de l'écran)",
         "FORECASTS": "FORECASTS (4 lignes)",
         "PURCHASE OR SALE OF STOCKS": "PURCHASE OR SALE OF STOCKS (8 lignes, dont 3 absentes de l'écran)"}


def same(a, bb):
    try:
        return abs(float(a) - float(bb)) < 1e-9
    except ValueError:
        return a.strip() == bb.strip()


tables, changed, fiche, n_screen = [], 0, [], 0
fiche += ["## 0. Fiche de saisie : les valeurs à taper, dans l'ordre de l'écran", "",
          "Une valeur par ligne de l'écran. ● = valeur différente de celle de P4. Les raisons sont en section 2.", ""]
for title, rows in blocks:
    t = [f"### {TITLE[title]}", "",
         "| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |", "|---|---|---|---:|---:|---|"]
    on = [r for r in rows if r[0] not in OFFSCREEN]
    if on:
        fiche += [f"**{title}**", "", "| N° | Libellé | À taper | P4 |", "|---|---|---:|---:|"]
    for code, name, p4 in rows:
        ch = not same(p4, V[code])
        changed += ch
        num = code if code[:3].isdigit() else "—"
        scr = "hors écran" if code in OFFSCREEN else ("nouveau à l'écran" if code in CLINES else "oui")
        t.append(f"| {num} | {name} | {scr} | {p4} | **{V[code]}**{' ●' if ch else ''} | {WHY[code]} |")
        if code not in OFFSCREEN:
            fiche.append(f"| {num} | {name} | **{V[code]}**{' ●' if ch else ''} | {p4} |")
            n_screen += 1
    if on:
        fiche.append("")
    tables.append("\n".join(t))
assert n_screen == 76, n_screen
fiche += ["76 lignes : les 65 de l'écran de P4 et les 11 lignes du produit C, qui doivent apparaître maintenant que C est autorisé. "
          "Les 6 autres lignes de l'export (« Apply for EcoCert Label », 109, 110, 136, 137, 138) n'étaient pas à l'écran ; leurs valeurs (0 ou NO) sont en section 2. "
          "**Si les lignes du produit C ne sont pas à l'écran, ou si une ligne inconnue apparaît, le signaler à l'animateur avant de valider.**", ""]
FICHE = "\n".join(fiche) + "\n"
counts = " + ".join(str(len(x[1])) for x in blocks)
su = lambda r: " / ".join(str(r["stock_u"][k]) for k in ("ATO", "AMR", "BTO", "BMR", "CTO", "CMR"))
sq = lambda r, k: f(r["q"][k])

HEAD = f"""# Decisions Firm 5 — P5 (vrai jeu, D5) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D5, cinquième vraie décision**, jeudi 17/12/2026
- Préparé le 17/12/2026 à 17:15, après lecture des résultats de la vraie P4 (`RESULTAT/P4/`) et des documents du trimestre 5 (newsletter, telex TX56 à TX59, manuel des contrats de produits finis)
- **Version de 17:30**, après l'avis de quatre vérificateurs indépendants (aucun point bloquant) : 094 = 110 ; attentes RSE corrigées
- **Version de 17:25** : produit C vendu sur les deux canaux (80 KU en TO, 40 KU en MR), après la question de l'équipe [N36] ; 087 = 350 et 095 = 2.00 après la demande [N35]
- **Consignes de l'équipe du 17/12 vers 16:55 [N34]** : priorité à C-TO (conseil du professeur) ; embaucher pour les machines neuves ; production adaptée à la saison et aux ruptures de P4 (étude G) ; plus de machines et de moyens de vente ; spécialisation TO ; trésorerie de fin de période entre 500 et 1 000 K€
- **Faute de temps avant le dépôt, les choix qui reviennent à l'équipe n'ont pas été posés en questions** : ils sont marqués « proposition de l'IA » dans les raisons et listés en section 1
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** La colonne P4 est relue dans l'export `{EXPORT}`. Les lignes qui changent par rapport à P4 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/mirage_model.py` (version du 17/12 à 17:10). Avec les ventes réelles, ce modèle retombe à 3, 9, 2 et 31 K€ près sur le résultat opérationnel des vraies P1, P2, P3 et P4. **Le produit C y est ajouté sans vérification sur un tour réel** : même main-d'œuvre et mêmes coûts directs par unité que A et B (hypothèse). Les ventes de P5 sont des scénarios. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

{FICHE}## 1. Le plan en une page

**L'idée du trimestre.** P5 est le pic de saison de A et le premier trimestre du produit C. On met en service les 6 machines livrées, on lance C-TO, on pousse la vente (publicité, vendeurs) et on commande la capacité de P6 à P8.

| Produit-canal | Production | Demande centrale (hypothèse) | Prix | Qualité |
|---|---:|---:|---|---:|
| A-TO | **{PROD['ATO']} KU** (560 en P4) | 750 KU | 21,00 € | 100 |
| A-MR | **{PROD['AMR']} KU** (172) | 195 KU | 17,64 € net | 30 |
| B-TO | **{PROD['BTO']} KU** (154) | 115 KU | 21,50 € | 60 |
| B-MR | **{PROD['BMR']} KU** (51) | 115 KU | 19,72 € net | 40 |
| **C-TO** | **{PROD['CTO']} KU** (nouveau) | 60 à 120 KU, central 90 | **{fr(f"{PC:.2f}")} €** | {QC} |
| **C-MR** | **{PROD['CMR']} KU** (nouveau) | 25 à 40 KU, central 40 | **50,05 € net** | {QC} |

Production totale : **{tot_ab + tot_c} KU** ({tot_ab} sur 22 lignes M1, {tot_c} sur 2 lignes M2), contre 937 KU en P4.

**Où va la trésorerie de 6 124 K€. Il n'y a pas d'excédent.** P5 paie 8 137 K€ de fibre achetée en P4, 2 376 K€ de machines, 3 908 K€ de TVA et l'impôt du trimestre [screen Detail of Balance Sheet, Messages, P4]. Calcul : sans financement, la fin de P5 serait vers −2 200 K€. Avec {f(BILLS)} K€ d'escompte, elle est à **{f(c['cash_end'])} K€** au central ({f(h['cash_end'])} au haut, {f(b['cash_end'])} au bas : plus on vend, plus l'impôt et les frais de vente sortent).

**Propositions de l'IA à confirmer par l'équipe** (une ligne chacune, valeur de repli entre parenthèses) :

| Sujet | Proposé | Repli |
|---|---|---|
| Prix et qualité de C-TO (051, 054) | 55,00 € ; 100 % N | 54,00 € comme F4 |
| Produit C sur deux canaux (053 = 80, 064 = 40) | Vendre plus dès le lancement [N36] | Tout en TO : 053 = 120, 061 = 0.00, 062 = 0.00, 063 = 0.00, 064 = 0, 065 = 0, 066 = NO |
| Machines pour P6 (092, 093) | 4 M1 + 1 M2, 1 650 K€ hors taxe payés en P6 | 0 et 0 |
| Vendeurs TO (071) | {REPS} | 35 |
| Publicité (078, 079) | {ADV_TO} et {ADV_MR} | 450 et 150 |
| Salaires (095) | +{fr(WAGE)} % [N35] | 1.00 |
| Rachat d'actions (135) | 0 : pas de trésorerie disponible | 22500 avec 103 = 4200 |
| R&D (096) | {RD} K€ | 400 |
| Emprunt long pour P6 (097, 098) | {f(LT)} K€ sur 8 trimestres | 0 et 0 |
| Fibre N et S (080 à 083) | 3 100 × 4 et 2 100 × 4 | Minimum pour produire ce jeu : 080 = 300 avec 081 = 1, et 082 = 880 avec 083 = 1 |

## 2. Les 82 lignes

"""

TAIL = f"""

Contrôle du nombre de lignes : {counts} = **{n_rows}**, dont 76 attendues à l'écran et 6 hors écran. {changed} lignes changent par rapport à P4.

## 3. Contrôles avant de valider

1. **Production** : 013 = {PROD['ATO']}, 024 = {PROD['AMR']}, 033 = {PROD['BTO']}, 044 = {PROD['BMR']} (total {tot_ab}) ; **053 = {PROD['CTO']}, 064 = {PROD['CMR']}** (total {tot_c}).
2. **021 = 011 = 21.00** et **041 = 031 = 21.50**. **061 = 051 = {PC:.2f}**, 062 = 9.00.
3. **025 = 30, 034 = 60, 045 = 40, 054 = 065 = {QC}.**
4. **089 = 22 et 090 = 2** : sans cela, les machines neuves ne tournent pas.
5. **094 = {HIRE}.**
6. **080 = {N_NEW[0]}, 081 = 4, 082 = {S_NEW[0]}, 083 = 4.**
7. **092 = 4 et 093 = 1** : ne pas inverser. 091 = 0. Recondition = NO.
8. **071 = {REPS}, 075 = 12, 078 = {ADV_TO}, 079 = {ADV_MR}.**
9. **095 = {WAGE:.2f}, 087 = {B87}, 088 = {B88}, 096 = {RD}.**
10. **073 = N, 074 = G.**
11. **103 = {BILLS}** (escompte). **097 = {LT}, 098 = 8** (ou 0 et 0 si l'équipe refuse l'emprunt). 101 = 0.00, 102 = 0.
12. **105 = {DIV}.**
13. **121 à 124** : {V['121']}, {V['122']}, {V['123']}, {V['124']}.
14. **131 à 135 = 0.**
15. Une deuxième personne relit à l'écran. Après le dépôt, exporter les décisions dans `DECISION/P5/DECISION_P5_OFFICIAL.XLS`.

## 4. Ce que ces décisions devraient donner

| | Bas (−10 %, C-TO 60) | Central | Haut (+10 %, C-TO 120) | P4 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | {sq(b, 'ATO')} | {sq(c, 'ATO')} | {sq(h, 'ATO')} | 580 |
| Ventes A-MR, KU | {sq(b, 'AMR')} | {sq(c, 'AMR')} | {sq(h, 'AMR')} | 172 |
| Ventes B-TO, KU | {sq(b, 'BTO')} | {sq(c, 'BTO')} | {sq(h, 'BTO')} | 154 |
| Ventes B-MR, KU | {sq(b, 'BMR')} | {sq(c, 'BMR')} | {sq(h, 'BMR')} | 51 |
| **Ventes C-TO, KU** | {sq(b, 'CTO')} | {sq(c, 'CTO')} | {sq(h, 'CTO')} | 0 |
| **Ventes C-MR, KU** | {sq(b, 'CMR')} | {sq(c, 'CMR')} | {sq(h, 'CMR')} | 0 |
| **Chiffre d'affaires, K€** | {f(b['sales'])} | **{f(c['sales'])}** | {f(h['sales'])} | 19 539 |
| **Résultat opérationnel, K€** | {f(b['op'])} | **{f(c['op'])}** | {f(h['op'])} | 1 244 |
| **Résultat net, K€** | {f(b['net_result'])} | **{f(c['net_result'])}** | {f(h['net_result'])} | 514 |
| **Trésorerie de fin, K€** | {f(b['cash_end'])} | **{f(c['cash_end'])}** | {f(h['cash_end'])} | 6 124 |
| Stock fin A-TO / A-MR / B-TO / B-MR / C-TO / C-MR, KU | {su(b)} | {su(c)} | {su(h)} | 0 |
| Fibre N / fibre S en fin de période, KU | {f(c['N'])} / {f(c['S'])} | {f(c['N'])} / {f(c['S'])} | {f(c['N'])} / {f(c['S'])} | 2 823 / 722 |
| Indice R&D estimé | {fr(idx)} | {fr(idx)} | {fr(idx)} | 53,27 |

**Hypothèses.** Saison de A : premier trimestre = 1,19 fois le quatrième [§1.2.2.1 p.12]. Saison de B : creux au premier trimestre, coefficient 0,55 à 0,74 tiré des marchés réels de P1 et P4 [Study G(2)]. C-TO : la demande d'un trimestre de lancement est réduite (observé sur A-MR en P1) ; les ruptures de F4 et des imports en P4 laissaient 102 KU de demande non servie. Présence 95,5 % (95,4 % en P4). Congés payés 3,5 % comme en P1 (1,1 % imprimé en P4 : à 1,1 %, le résultat opérationnel central serait de {f(vac1['op'])} K€). Impôt 34 %. Amortissement des machines neuves : 5 % par trimestre (hypothèse).

- Heures supplémentaires : {fr(c['ot'])} % au central. Saisonniers : {fr(c['seas'])} ; chômage technique : {fr(c['unemp'])} ouvriers.
- Coût de production calculé : A-TO {fr(c['ucost']['ATO'])} €, A-MR {fr(c['ucost']['AMR'])} €, B-TO {fr(c['ucost']['BTO'])} €, B-MR {fr(c['ucost']['BMR'])} €, C-TO {fr(c['ucost']['CTO'])} € (14,09, 12,26, 15,08 et 14,35 € en P4).
- Sans le produit C (2 lignes M2 à l'arrêt, 40 embauches de moins), le résultat opérationnel central serait de {f(noC['op'])} K€ : le produit C apporte environ {f(c['op'] - noC['op'])} K€ pour {f(c['q']['CTO'] + c['q']['CMR'])} KU vendus.
- **Deux canaux contre tout en TO** (120 KU en C-TO, pas de C-MR), résultat opérationnel : bas {f(b['op'])} contre {f(ALLTO['bas']['op'])} K€ ; central {f(c['op'])} contre {f(ALLTO['central']['op'])} ; haut {f(h['op'])} contre {f(ALLTO['haut']['op'])}. Deux canaux gagnent tant que C-TO ne se vend pas à 120 KU dès le lancement ; ils perdent environ 5 € par unité passée en MR si C-TO se vendait en entier.

## 5. Alertes

- **Étude H** (réorganisation de l'atelier M, 100 postes au lieu de 200, 10 à 25 % de fibre en moins, environ 11 000 K€ taxes comprises [U94]). Non prise en P4 par choix de l'équipe [N33], non reprise ici. Calcul : avec 8 à 9 M€ de fibre consommée par trimestre, elle vaudrait de l'ordre de 1,5 M€ de résultat opérationnel par trimestre de P6 à P8, et les 100 ouvriers libérés auraient un poste sur les lignes neuves (105 embauches évitées). Elle demanderait environ 10 M€ d'escompte et de crédit en P5. Son prix de P5 et le maintien de l'offre ne sont pas connus : **à demander à l'animateur si l'équipe veut la reconsidérer**.
- **Fibre.** Sans commande, il manque {f(n_need - 5923)} KU de N et {f(s_need - 722)} KU de S pour produire ce jeu. Les deux contrats proposés engagent 4 135 + 2 163 = 6 298 K€ hors taxe par trimestre jusqu'en P8, en plus des 4 594 K€ du contrat de P4 jusqu'en P7. Paiement de P6 pour la fibre : environ 13 070 K€ taxes comprises.
- **P6 : besoin de financement probable.** P6 paiera la fibre (13 070 K€) et les machines (1 980 K€ taxes comprises) et encaissera les ventes de P5. L'escompte (40 % des créances) suffit ; l'emprunt long de {f(LT)} K€ proposé en 097 arrive en P6 et coûte moins cher [§5.2.2.1.1 p.48]. Estimation, non passée par le modèle : P6 manquerait d'environ 5 000 à 6 000 K€ sans financement.
- **C-TO : la demande du trimestre de lancement n'est pas connue.** Fourchette de 60 à 120 KU. L'invendu reste en stock et se vend en P6 ; il ne se perd pas.
- **Modèle du produit C non vérifié** : coût de production de C calculé à {fr(c['ucost']['CTO'])} €, dont {fr(round(10 * c['n_cost'], 2))} € de fibre N. À recaler sur le résultat de P5.
- **Congés payés.** Si le taux de P5 est de 1,1 % comme en P4 et non 3,5 %, une quinzaine d'ouvriers seront sans poste ; ils serviront les 5 lignes de P6.
- **TVA sur achats.** Le telex TX44 annonce un remboursement anticipé de 25 % en P5 [U90]. Le calcul ne compte que les 437 K€ habituels ; si l'anticipation porte sur la TVA des achats de P4 (1 356 K€), environ 340 K€ de plus entreront en P5.
- **RSE, demande de +10 à 20 % sur trois notes [N35].** Lecture des quatre périodes (calcul, non documenté par le jeu) : chaque note fait la moitié du chemin vers une cible fixée par les décisions du trimestre ; « Financial ethics » suit exactement 75 / 87,5 / 93,75 / 96,88. Attendu en P5 : **« Waste management and recycling » +10 à +18 %** avec 087 = {B87} ; **« Ethical human resources management » environ +6 %** (72,9 à 73,7), la cible dépendant surtout de l'absence de saisonniers, d'où 094 = {HIRE} ; **« Ecological impact (machines) » +3 à +13 %** : aucune ligne ne l'adresse, la cible est restée à 52,5 de P1 à P3 puis 59,7 en P4, trimestre de la commande des 6 machines et du passage de l'indice R&D au-dessus de 50. Les +10 % ne sont probables que pour le recyclage.
- **Plafonds de P5** : court terme 60 % des stocks, long terme 70 % des capitaux propres ; taux 14 % × 0,75 [MirageNews P5 p.1 ; screen Messages, P4].
- **Écarts de qualité** : 70 points entre A-TO et A-MR, 20 points entre B-TO et B-MR. Le manuel en autorise 10 [§3.2.2.2 p.27-28] ; le logiciel l'accepte [U74, U86]. Choix de l'équipe [N14, N29].
- **Firme 4** : cours 54,11 €, 27,9 % du marché, 920 ouvriers, 72 % du marché de C, augmentation de capital de 150 actions à 30,00 [screen Stock Market, P4]. F1, F2, F3 reculent (cours 15,67 à 18,08 €).

## 6. Contre les conseils du professeur

| Conseil | Ce que fait D5 |
|---|---|
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 24 lignes en service, {tot_ab + tot_c} KU contre 937 |
| A2 : coût de revient | Suivi : coûts par produit de P4 lus ; C estimé |
| A3 : fonds de roulement | Le stock de fibre monte ({f(c['stock_value'])} K€ de stocks en fin de P5) : prix fixés avant la hausse annoncée de S |
| A4, A10 : nouvelles machines | Suivi : 6 mises en service, 5 commandées |
| A5 : cohérence, deux canaux au plus | Suivi : C lancé sur les deux canaux déjà servis |
| A11 : priorité à C-TO | Suivi : deux tiers du produit C en TO, prix catalogue fixé sur le TO |
| A7 : contrats d'avance, études utiles | Contrats de fibre sur quatre périodes. Étude H non prise |
| A8 : masse salariale | Elle monte : 105 embauches, +{fr(WAGE)} % |
| A9 : le cash ; long terme pour l'investissement | Suivi : escompte pour le besoin de P5, emprunt long de {f(LT)} K€ pour 3 630 K€ de machines |
| A0 : RSE | Suivi : budget 087 relevé, salaires, embauches, aucun licenciement |
| N6 : pas de tour sacrifié | Respecté |
| N34 : priorité C-TO, trésorerie 500 à 1 000 K€ | Suivi : fin de P5 à {f(c['cash_end'])} K€ au central |

## 7. Engagements pris par ces décisions

- Second contrat de fibre N : 3 100 KU en P5, P6, P7, P8 à 1,334 €. Contrat de fibre S : 2 100 KU en P5, P6, P7, P8 à 1,030 €.
- 4 machines M1 et 1 machine M2 : 1 650 K€ hors taxe à payer en P6 ; elles ne se revendent pas [§3.4.4 p.34].
- {HIRE} ouvriers et 5 vendeurs embauchés ; +{fr(WAGE)} % de salaire, acquis.
- Produit C lancé à {fr(f"{PC:.2f}")} € : revenir en arrière serait une politique de prix irrégulière [§2.2.6 p.21-22].
- {RD} K€ de R&D, amortis sur 16 trimestres. Dividende de {DIV} K€.
- Emprunt long de {f(LT)} K€ reçu en P6 : environ {f(LT * 0.02625)} K€ d'intérêts par trimestre à partir de P7, remboursé sur 8 trimestres.

## 8. Ce qui est prévu pour la P6

- 089 = 26, 090 = 3 ; environ 100 embauches pour les 5 lignes neuves.
- **Ne pas ressaisir 080 à 083** : les trois contrats de fibre courent.
- Lire les ventes et les ruptures de C-TO et de C-MR ; ajuster le partage.
- B monte (deuxième trimestre) : B-MR et B-TO en hausse, A en baisse de 14 %.
- Financement de P6 : escompte ou emprunt.
- Étude H, label EcoCert, rachat d'actions [Telex P5, TX56] : à trancher.
"""
io.open("DECISION/P5/DECISION_FINAL_OFFICIAL.md", "w", encoding="utf-8", newline="\n").write(HEAD + "\n\n".join(tables) + TAIL)
print("ecrit :", n_rows, "lignes,", changed, "changent")
for lab, r in R.items():
    print(lab, "CA", r["sales"], "RO", r["op"], "RN", r["net_result"], "treso", r["cash_end"], "ventes", r["q"], "stock", r["stock_u"])
print("121-124:", V["121"], V["122"], V["123"], V["124"], "| HS", c["ot"], "seas", c["seas"], "chom", c["unemp"], "N", c["N"], "S", c["S"], "coutN", c["n_cost"], "coutS", c["s_cost"], "| ucost", c["ucost"], "| sansC RO", noC["op"], "| vac1.1 RO", vac1["op"], "cap", c["cap"], "pers", c["pers_cash"], "stockval", c["stock_value"], "cash_in", c["cash_in"], "cash_out", c["cash_out"])
