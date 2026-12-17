# -*- coding: utf-8 -*-
"""Writes DECISION/P6/DECISION_FINAL_OFFICIAL.md from the decision set D6 and mirage_model.py (17 Dec 2026, 23:50).
Run from the folder BUSINESS_GAME:  python STRATEGY_REVIEW/_build/build_d6.py"""
import io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "STRATEGY_REVIEW/_build")
import mirage_model as m

EXPORT = "DECISION/P5/DECISION_P5_OFFICIAL.XLS"
PROD = dict(ATO=615, AMR=215, BTO=180, BMR=395, CTO=70, CMR=44)
RD, DIV, WAGE, SOC, HIRE, REPS = 290, 200, 3.00, 0.50, 92, 45
ADV_TO, ADV_MR, B87, B88 = 440, 440, 400, 250
PC, REBC, QA_MR = 55.00, 12.00, 35
S_NEW, M1_NEW, LT = (600, 1.170), 4, 1500
SHARES, SHARE_PRICE = 37500, 50.0                      # buyback: 5 % of 750 000 shares; execution price assumed
BUY = SHARES * SHARE_PRICE / 1000
ST = dict(m.P6_STATE, WI=1.3738 * (1 + (128.10 / 127.14 - 1) + WAGE / 100))
PROMO = dict(m.PROMO, CTO=1.00, CMR=1.00)


def dec(bills):
    return dict(prod=PROD, lines=26, m2=2, pA=21.00, pB=21.50, pC=PC, rebA=15.0, rebB=7.3, rebC=REBC, hire=HIRE,
                pack=m.ALL, n_qty=6200, n_price=(1.482 + 1.334) / 2, s_qty=2100, s_val=2100 * 1.030, s_extra=S_NEW,
                q_amr=QA_MR, q_bto=70, q_bmr=40, q_c=100, q_cmr=40, b87=B87, b88=B88, surveys=20, promo=PROMO,
                adv=ADV_TO + ADV_MR, rd=RD, bills=bills, st=0, div=DIV, reps_to=REPS, social_add=SOC / 100,
                buyback=BUY)


CENTRAL = dict(ATO=600, AMR=205, BTO=155, BMR=310, CTO=58, CMR=34)
DEM = dict(bas={k: v * 0.85 for k, v in CENTRAL.items()}, central=CENTRAL,
           haut={k: v * 1.10 for k, v in CENTRAL.items()})
# bills discounted: smallest amount (step 100) that leaves at least 450 in the central and high scenarios
BILLS = next(x for x in range(0, 12001, 100)
             if min(m.period(ST, dec(x), DEM[k])["cash_end"] for k in ("central", "haut")) >= 450)
D = dec(BILLS)
R = {k: m.period(ST, D, v) for k, v in DEM.items()}
b, c, h = R["bas"], R["central"], R["haut"]
nobills = m.period(ST, dec(0), CENTRAL)
p5pol = m.period(dict(m.P6_STATE, WI=1.3738 * (1 + (128.10 / 127.14 - 1) + 0.02)),
                 dict(dec(BILLS), adv=800, reps_to=40, social_add=0.0, b87=350, b88=150, rebC=9.0), CENTRAL)
strike = m.period(ST, dict(D, att=0.952 * 0.95), CENTRAL)
f = lambda x: f"{round(x):,}".replace(",", " ").replace("-", "−")
fr = lambda x: str(x).replace(".", ",")
r10 = lambda x: int(round(x, -1))
g = c["rd_gain"] / 100
n_need = (PROD["ATO"] * 5 + PROD["AMR"] * 5 * QA_MR / 100 + PROD["BTO"] * 4.9 + PROD["BMR"] * 2.8
          + PROD["CTO"] * 10 + PROD["CMR"] * 4) * (1 - g)
s_need = (PROD["AMR"] * 5 * (1 - QA_MR / 100) + PROD["BTO"] * 2.1 + PROD["BMR"] * 4.2 + PROD["CMR"] * 6) * (1 - g)
tot_ab = PROD["ATO"] + PROD["AMR"] + PROD["BTO"] + PROD["BMR"]
tot_c = PROD["CTO"] + PROD["CMR"]
r2 = lambda r: round((2015 + r["fg_close"]) / 2 / r["sales"] * 100, 1)
workers6 = 705 + HIRE
lines_p7 = round(((workers6 - 20) * 0.79 - 200) / 20, 1)
assert c["ot"] < 10 and c["seas"] == 0 and c["N"] > 0 and c["S"] > 0, (c["ot"], c["seas"], c["N"], c["S"])
assert 400 <= c["cash_end"] <= 1000 and h["cash_end"] >= 400, (c["cash_end"], h["cash_end"])
assert abs(n_need - (9297.6 - c["N"])) < 3 and abs(s_need - (3892.6 - c["S"])) < 3, (n_need, c["N"], s_need, c["S"])

V = {"011": "21.00", "012": "0.30", "013": str(PROD["ATO"]), "014": "100", "015": "YES", "021": "21.00",
     "022": "15.00", "023": "0.50", "024": str(PROD["AMR"]), "025": str(QA_MR), "026": "YES", "031": "21.50",
     "032": "0.45", "033": str(PROD["BTO"]), "034": "70", "035": "YES", "041": "21.50", "042": "7.30", "043": "0.60",
     "044": str(PROD["BMR"]), "045": "40", "046": "YES",
     "051": f"{PC:.2f}", "052": "1.00", "053": str(PROD["CTO"]), "054": "100", "055": "YES", "061": f"{PC:.2f}",
     "062": f"{REBC:.2f}", "063": "1.00", "064": str(PROD["CMR"]), "065": "40", "066": "YES", "071": str(REPS),
     "072": "0.50", "073": "N", "074": "G", "075": "12", "076": "600", "078": str(ADV_TO), "079": str(ADV_MR),
     "080": "0", "081": "0", "082": str(S_NEW[0]), "083": "2", "086": "YES", "089": "26", "090": "2", "091": "0",
     "092": str(M1_NEW), "093": "0", "Recondition original M1": "NO", "094": str(HIRE), "095": f"{WAGE:.2f}",
     "087": str(B87), "088": str(B88), "096": str(RD), "Apply for EcoCert Label (Y/N)": "YES", "097": str(LT),
     "098": "8", "101": f"{SOC:.2f}", "102": "0", "103": str(BILLS), "104": "0.00", "105": str(DIV), "106": "NO",
     "107": "0", "108": "0.00", "109": "0", "110": "0.00", "121": str(r10(c["sales"])),
     "122": str(r10(c["net_result"])), "123": str(r10(c["cash_in"])), "124": str(r10(c["cash_out"])), "131": "0",
     "132": "0", "133": "0", "134": "0", "135": str(SHARES), "136": "0", "137": "0", "138": "0"}
assert V["021"] == V["011"] and V["041"] == V["031"] and V["061"] == V["051"]
assert min(int(V[k]) for k in ("014", "025", "034", "045", "054", "065")) >= 35
OFF = "Ligne de l'export, absente de l'écran de saisie jusqu'en P5"
NOSH = "Aucun achat d'actions d'un concurrent : aucun effet sur le résultat opérationnel ni sur la RSE, et F1, F2, F3 sont sous le nominal (section 6)"
su = c["stock_u"]
WHY = {
 "011": "Inchangé. En P5 : F4 à 19,70 (1 087 KU), F1 à 20,80, nous à 21,00, F2 et F3 à 21,60, imports à 18,13 [screen Competition, P5]. 718 KU vendus sans rupture",
 "012": "Inchangée",
 "013": f"Demande centrale 600 KU : 718 KU vendus en P5 × 0,86 de saison (marchés réels de P1 et P2 [Study G(2)]), moins 5 % pour le retour des imports [Telex P6, TX62]. Stock de début : 52 KU. {PROD['ATO']} KU laissent environ {su['ATO']} KU pour P7. Marge sur marché la plus haute de A et B : 5,09 € [screen Profit/Product, P5]",
 "014": "100 % de fibre N, haut de gamme",
 "015": "RSE [U03]",
 "021": "Égal au prix catalogue de A-TO [§2.2.1 p.20]",
 "022": f"Inchangée. Net {fr(c['net']['AMR'])} € au-delà de 200 KU vendus (un point de remise automatique par 100 KU [U36]) ; 17,64 € en P5. En P5 : imports 16,53, F4 17,04, F3 17,89, F1 18,25",
 "023": "Inchangée",
 "024": f"195 KU vendus en P5 avec 2,25 % de rupture ; marché A-MR × 1,05 au deuxième trimestre : 205 KU. {PROD['AMR']} KU laissent {su['AMR']} KU pour P7",
 "025": f"**30 → {QA_MR}, exigence de l'équipe [N39]** : la première condition du label (« a minimum quality of 30% ») est tenue avec une marge. 5 points d'écart, stock nul : pas de solde [§3.2.2.2 p.27-28]. 1,75 unité de N et 3,25 de S par produit",
 "026": "RSE [U03]",
 "031": "Inchangé. En P5 : imports 20,18, F4 20,70, F1 21,40, nous 21,50, F2 21,90, F3 23,00",
 "032": "Inchangée",
 "033": f"100 KU vendus en P5 ; marché B-TO × 1,61 au deuxième trimestre (marchés réels de P1 et P2) : 155 KU. Stock de début : 15 KU. {PROD['BTO']} KU laissent environ {su['BTO']} KU pour le pic de P7",
 "034": "Inchangée : 70, saisie par l'équipe en P5 [N37]. 4,9 unités de N et 2,1 de S par produit",
 "035": "RSE [U03]",
 "041": "Égal à 031 : un seul prix catalogue par produit [§2.2.1 p.20]",
 "042": f"Inchangée. Net {fr(c['net']['BMR'])} € au-delà de 300 KU vendus (un point de remise automatique par 100 KU [U36]) ; 19,72 € en P5",
 "043": "Inchangée",
 "044": f"115 KU vendus en P5 avec 43,14 % de rupture, soit 165 KU de demande ; marché B-MR × 1,94 au deuxième trimestre : 310 KU retenus. {PROD['BMR']} KU laissent environ {su['BMR']} KU pour le pic de P7 (marché × 1,40). En rupture depuis trois trimestres",
 "045": "Inchangée : 40 [N29]. 2,8 unités de N et 4,2 de S par produit",
 "046": "RSE [U03]",
 "051": "**Choix de l'équipe [N40] : 55,00 € maintenu en TO.** En P5 : F4 et F2 à 52,00 €, imports à 56,43 € [screen Competition, P5]",
 "052": "Inchangée ; F4 et F2 sont à 1,00 €",
 "053": f"40 KU vendus en P5 (trimestre de lancement), 40 KU en stock. Demande centrale 58 KU (hypothèse : 20 à 25 % du marché après le lancement). {PROD['CTO']} KU laissent environ {su['CTO']} KU",
 "054": "Inchangée : 100 % de fibre N, 10 unités par produit",
 "055": "RSE [U03] : 1,10 € par unité vendue",
 "061": "Égal à 051 [§2.2.1 p.20]",
 "062": f"**9 % → {fr(REBC)} %, choix de l'équipe [N40].** Net {fr(c['net']['CMR'])} €, entre F4 (46,80 €) et F2 (49,40 €) ; imports 49,59 €. Nous étions les plus chers. Coût à ventes égales : environ 55 K€",
 "063": "Inchangée",
 "064": f"26 KU vendus en P5, 14 KU en stock ; demande centrale 34 KU. {PROD['CMR']} KU laissent environ {su['CMR']} KU",
 "065": "Inchangée : 40, saisie par l'équipe en P5 [N37] ; égale à celle du stock. Au-dessus des 35 demandés",
 "066": "RSE [U03]",
 "071": f"**40 → {REPS}, choix de l'équipe [N40].** Embauche libre, 1 000 € × indice par vendeur [§2.1.3.1 p.19]",
 "072": "Inchangée",
 "073": "Aucune étude A à D. Saisir N, ne pas laisser vide",
 "074": "Étude de marché à chaque période [N4]. **Pas d'étude H : exigence de l'équipe [N39].** Ne jamais ressaisir F",
 "075": "Inchangé",
 "076": "Inchangée",
 "078": f"**400 → {ADV_TO}.** Choix de l'équipe : 500 [N40], ramené à {ADV_TO} le 18/12 pour limiter à environ 400 K€ le coût des choix sociaux et commerciaux [N41]. Une unité vendue en plus rapporte 9 à 11 € avant main-d'œuvre",
 "079": f"**400 → {ADV_MR}** : même ajustement que 078 [N40, N41]",
 "080": f"**Saisir 0 : toute valeur ajouterait un troisième contrat** [§3.2.3.2 p.28]. Disponible en P6 : 3 098 KU en stock + 6 200 KU livrés par les deux contrats (1,482 € et 1,334 €) = 9 298 KU, pour {f(n_need)} KU de besoin. Au tarif de P6, la fibre N coûte 1,668 à 2,085 € [screen Raw Materials, P5]",
 "081": "Aucun nouveau contrat de N",
 "082": f"**Commande de fibre S, exigence « plus de matière » [N39].** Besoin de P6 : {f(s_need)} KU pour 1 193 KU en stock et 2 100 KU livrés par le contrat de P5. {S_NEW[0]} KU par période sur deux périodes à 1,170 € (moins de 1 000 KU, deux périodes) [screen Raw Materials, P5]. Couvre le pic de B en P7",
 "083": "Deux périodes : P6 et P7",
 "086": "Sans entretien, 5 % de capacité perdus par trimestre [§3.4.3.2 p.34]",
 "089": f"**Les 26 M1** : 1 407 KU théoriques [export P5], {c['cap']} KU à 95,2 % de présence, pour {tot_ab} KU demandés, soit {fr(c['ot'])} % d'heures supplémentaires. Pas plus : des grèves sont annoncées [MirageNews P6 p.1] et au-delà de 10 % l'heure coûte trois fois [U79 à U86]",
 "090": f"2 des 3 M2 : 114 KU en heures normales pour {tot_c} KU de C. La troisième reste à l'arrêt : la demande de C est d'environ 90 KU par trimestre",
 "091": "Aucune vente : 26 K€ pièce [MirageNews P6 p.1]",
 "092": f"**{M1_NEW} M1, choix de l'équipe [N40], exigence « investir dans de nouvelles machines » [N39].** 350 K€ pièce pour une commande de P6 [U69], soit {f(M1_NEW * 350)} K€ hors taxe, livrées et payées en P7. Capacité M1 de P7 : 1 667 KU théoriques",
 "093": "Aucune M2 : une ligne M2 est déjà à l'arrêt",
 "Recondition original M1": "Fait en P2, une seule fois [U15]",
 "094": f"**{HIRE} embauches.** 705 ouvriers + {HIRE} = {workers6} ; aucun départ en retraite au trimestre pair. Postes : 200 en atelier M + 28 lignes × 20 = 760 [§3.3.1 p.29]. À 4 % de congés (taux de P2), {fr(round(workers6 * 0.96, 1))} présents : 5 de marge pour ne pas avoir de saisonniers, qui feraient chuter la note RH",
 "095": f"**{fr(WAGE)} %, choix de l'équipe [N40]**, pour la note RH (objectif +5 à 10 % [N39]) et face aux grèves annoncées. Salaire moyen de P5 : 1 262 € chez nous et chez F1 à F3, 1 324 € chez F4 [Studies, P5]. Environ 65 K€ par point et par trimestre, acquis",
 "087": f"**350 → {B87} [N39].** « Waste management and recycling » : 76,24 en P5 (+19,8 % avec 350 K€). L'effectif passe de 705 à {workers6} : {B87} K€ gardent le budget par salarié. Attendu : environ 82,5, soit +8 % (calcul)",
 "088": f"**150 → {B88} [N39].** « Facilities and accessibility » a baissé de 90,79 à 87,26 à budget inchangé pendant que l'effectif montait. Attendu : entre −2 % (cible inchangée) et +6 % (cible de P4 retrouvée) ; relation non documentée",
 "096": f"**{RD}, exigence de l'équipe [N39].** L'indice suit l'actif net [U109] : estimé à {fr(c['rd_idx'])} (55,26 en P5 ; seuil du label : 50). Fibre consommée : −{fr(c['rd_gain'])} % sur tous les produits [U110]",
 "Apply for EcoCert Label (Y/N)": f"**YES, exigence de l'équipe [N39].** Conditions [Label notice P6 ; U127] et nos valeurs de fin de P5 : qualité d'au moins 30 partout ({QA_MR} au moins avec 025) ; RH 74,33 > 70 ; recyclage 76,24 > 60 ; adaptations 87,26 > 70 ; R&D 55,26 > 50. Effet à P+1 ; **à redemander à chaque période**. Si la ligne n'est pas à l'écran, le demander à l'animateur",
 "097": f"**{f(LT)} K€, proposition de l'IA approuvée avec le plan [N40]** : finance les {M1_NEW} M1 payées en P7 ({f(M1_NEW * 350 * 1.2)} K€ taxes comprises) [A9]. Reçu en P7 [§5.2.2.1.1 p.48]. Taux : 10 % × 0,75 = 7,5 % l'an. Plafond : 12 400 K€ à l'écran [screen Messages, P5], environ 9 380 K€ avec le ratio de 60 % de la newsletter. Repli : 0",
 "098": "8 trimestres. Repli : 0 si 097 = 0",
 "101": f"**{fr(SOC)}, choix de l'équipe [N40].** S'ajoute au 0,50 saisi en P1 : 1,0 % de la masse salariale au total. **Acquis : ne se retire pas** [§4.3.2 p.41]. Environ 26 K€ par trimestre. Effet sur la note RH jamais testé. **En P7, ressaisir 0.00 : les décisions s'additionnent**",
 "102": "Aucun crédit court terme",
 "103": f"**Escompte de {f(BILLS)} K€**, pour finir entre 400 et 1 000 K€ [N39]. Sans lui : {f(nobills['cash_end'])} K€ au central. P6 paie 13 074 K€ de fibre, 5 294 K€ de TVA, 1 980 K€ de machines et environ {f(BUY)} K€ d'actions. Coût : 0,9 × 9,5 % / 4 = 2,14 %, soit {f(BILLS * 0.021375)} K€. Plafond : 40 % des créances clients [MirageNews P5 p.1]",
 "104": "Pas d'escompte accordé aux clients",
 "105": f"Inchangé à {DIV} K€ (0,27 € par action). Le rachat d'actions prend déjà environ {f(BUY)} K€",
 "106": "Aucun remboursement anticipé",
 "107": "Aucune augmentation de capital",
 "108": "Aucune augmentation de capital",
 "109": OFF + ". Ligne de l'offre publique d'achat [U124]. **Aucune offre : interdites avant P7** [Telex P6, TX61]",
 "110": OFF + ". Prix offert dans une offre publique d'achat. Aucune offre",
 "121": f"Chiffre d'affaires du scénario central ({f(c['sales'])} K€)",
 "122": f"Résultat net du scénario central ({f(c['net_result'])} K€)",
 "123": f"Encaissements : 28 765 − 318 + 2 568 de TVA + 64 + 1 800 de bons de caisse + 4 000 d'emprunt long + {f(BILLS)} d'escompte = {f(c['cash_in'])} [screen Detail of Balance Sheet, Messages, P5]",
 "124": f"Décaissements du scénario central, rachat d'actions compris à {fr(SHARE_PRICE)} € : {f(c['cash_out'])}",
 "131": NOSH, "132": NOSH, "133": NOSH, "134": NOSH,
 "135": f"**{SHARES} : rachat de 5 % de nos actions, exigence de l'équipe [N39].** 5 % de 750 000 actions [§5.1.1.1.1 p.46]. Autorisé jusqu'à 10 % depuis P5 [Telex P5, TX56]. Unité : nombre d'actions (libellé « (Nb) » ; `01_DECISIONS.md` §8). Exécuté au cours de fin de P6, inconnu : {f(SHARES * 43.27 / 1000)} K€ à 43,27 €, {f(BUY)} K€ à {fr(SHARE_PRICE)} € (retenu ici), {f(SHARES * 60 / 1000)} K€ à 60 €. **Vérifier l'unité à l'écran avant de valider**",
 "136": OFF + ". L'univers compte 5 firmes",
 "137": OFF + ". L'univers compte 5 firmes",
 "138": OFF + ". L'univers compte 5 firmes"}
OFFSCREEN = {"109", "110", "136", "137", "138"}
NEWSCREEN = {"Apply for EcoCert Label (Y/N)"}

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
TITLE = {"PRODUCT A": "PRODUCT A (11 lignes)", "PRODUCT B": "PRODUCT B (11 lignes)", "PRODUCT C": "PRODUCT C (11 lignes)",
         "MARKETING": "MARKETING (8 lignes)", "SUPPLY & MAINTENANCE": "SUPPLY & MAINTENANCE (5 lignes)",
         "PRODUCTION": "PRODUCTION (8 lignes)", "CSR": "CSR (4 lignes)",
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
          "Une valeur par ligne de l'écran. ● = valeur différente de celle saisie en P5. Les raisons sont en section 2.", ""]
for title, rows in blocks:
    t = [f"### {TITLE[title]}", "",
         "| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |", "|---|---|---|---:|---:|---|"]
    on = [r for r in rows if r[0] not in OFFSCREEN]
    if on:
        fiche += [f"**{title}**", "", "| N° | Libellé | À taper | P5 |", "|---|---|---:|---:|"]
    for code, name, p5 in rows:
        ch = not same(p5, V[code])
        changed += ch
        num = code if code[:3].isdigit() else "—"
        scr = "hors écran" if code in OFFSCREEN else ("attendu à l'écran" if code in NEWSCREEN else "oui")
        t.append(f"| {num} | {name} | {scr} | {p5} | **{V[code]}**{' ●' if ch else ''} | {WHY[code]} |")
        if code not in OFFSCREEN:
            fiche.append(f"| {num} | {name} | **{V[code]}**{' ●' if ch else ''} | {p5} |")
            n_screen += 1
    if on:
        fiche.append("")
    tables.append("\n".join(t))
assert n_screen == 77, n_screen
fiche += ["77 lignes : les 76 de l'écran de P5 et la ligne « Apply for EcoCert Label », ouverte par la notice du label. "
          "Les 5 autres lignes de l'export (109, 110, 136, 137, 138) ne sont pas à l'écran ; leurs valeurs (0) sont en section 2. "
          "**Si une ligne manque ou si une ligne inconnue apparaît, le signaler à l'animateur avant de valider.**", ""]
FICHE = "\n".join(fiche) + "\n"
counts = " + ".join(str(len(x[1])) for x in blocks)
KS = ("ATO", "AMR", "BTO", "BMR", "CTO", "CMR")
sus = lambda r: " / ".join(str(r["stock_u"][k]) for k in KS)
sq = lambda r, k: f(r["q"][k])
tot_stock = lambda r: sum(r["stock_u"].values())
pct = lambda a, bb: fr(round((a / bb - 1) * 100, 1))

HEAD = f"""# Decisions Firm 5 — P6 (vrai jeu, D6) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D6, sixième vraie décision**, à déposer le vendredi 18/12/2026 à 9:00
- Préparé le 17/12/2026 à 23:55 et ajusté le 18/12 à 00:05, après lecture des résultats de la vraie P5 (`RESULTAT/P5/`) et des documents du trimestre 6 (`AI_CONTEXT/GAME_LOG/P6.md`) ; analyse préalable : `DECISION/P6/ANALYSE_DOCUMENTS_P6.md`
- **Exigences de l'équipe du 17/12 vers 23:00 [N39]** : produire plus et monter le stock de produits finis au coût le plus bas (conseil répété du professeur [A13]) ; investir dans des machines et dans la matière ; obtenir le label Mir'EcoCert ; RSE +5 à 10 % sur quatre notes ; R&D à 290 K€ ; rachat de 5 % de nos actions ; forte hausse du chiffre d'affaires et du résultat net ; trésorerie de fin entre 400 et 1 000 K€ ; pas d'étude H ; pas de délocalisation ; toutes les qualités à 35 au moins
- **Réponses de l'équipe aux quatre questions et plan approuvé [N40]** : 4 M1 commandées ; C à 55,00 € en TO avec remise MR à 12 % ; 095 = 3.00 et 101 = 0.50 ; publicité 500 + 500 et 45 vendeurs TO
- **Ajustement du 18/12 à 00:05 [N41]** : publicité ramenée de 500 + 500 à {ADV_TO} + {ADV_MR}, pour gagner environ 120 K€ de résultat opérationnel ; les 45 vendeurs, le social et les budgets RSE sont gardés
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** La colonne P5 est relue dans l'export `{EXPORT}`. Les lignes qui changent par rapport à P5 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/mirage_model.py` (version du 17/12 à 23:46). Avec les ventes réelles, ce modèle retombe à 3, 9, 2, 31 et 5 K€ près sur le résultat opérationnel des vraies P1 à P5. **Les ventes de P6 sont des scénarios**, sans effet compté pour la publicité, les vendeurs, la remise de C-MR ni le label. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

{FICHE}## 1. Le plan en une page

**L'idée du trimestre.** Faire tourner les 26 M1 au-dessus de la demande pour baisser le coût unitaire et constituer le stock de P7, demander le label, pousser la vente, racheter 5 % de nos actions, et financer le tout par l'escompte en gardant 400 à 1 000 K€ en caisse.

| Produit-canal | Stock de début | Production | Demande centrale (hypothèse) | Stock de fin central | Prix | Qualité |
|---|---:|---:|---:|---:|---|---:|
| A-TO | 52 KU | **{PROD['ATO']} KU** (770 en P5) | 600 KU | {su['ATO']} KU | 21,00 € | 100 |
| A-MR | 0 | **{PROD['AMR']} KU** (195) | 205 KU | {su['AMR']} KU | {fr(c['net']['AMR'])} € net | **{QA_MR}** |
| B-TO | 15 KU | **{PROD['BTO']} KU** (115) | 155 KU | {su['BTO']} KU | 21,50 € | 70 |
| B-MR | 0 | **{PROD['BMR']} KU** (115) | 310 KU | {su['BMR']} KU | {fr(c['net']['BMR'])} € net | 40 |
| C-TO | 40 KU | **{PROD['CTO']} KU** (80) | 58 KU | {su['CTO']} KU | 55,00 € | 100 |
| C-MR | 14 KU | **{PROD['CMR']} KU** (40) | 34 KU | {su['CMR']} KU | **{fr(c['net']['CMR'])} € net** | 40 |

Production totale : **{tot_ab + tot_c} KU** contre 1 315 en P5 (+{pct(tot_ab + tot_c, 1315)} %). Stock de produits finis en fin de P6 au central : **{tot_stock(c)} KU** contre 121 KU.

Comment chaque exigence est traduite :

| Exigence [N39] | Lignes | Ce que le calcul en dit |
|---|---|---|
| Produire plus, stock élevé au coût le plus bas | 013, 024, 033, 044, 053, 064, 089 = 26, 090 = 2, 094 = {HIRE} | +{pct(tot_ab + tot_c, 1315)} % de production ; coût de production calculé de A-TO : {fr(c['ucost']['ATO'])} € (13,79 € en P5) |
| Nouvelles machines, plus de matière | 092 = {M1_NEW}, 082 = {S_NEW[0]} sur 2 périodes | Les M1 arrivent en P7 ; la fibre N est déjà en excédent ({f(c['N'])} KU en fin de P6) |
| Label Mir'EcoCert | Apply = YES, 025 = {QA_MR} | Les cinq conditions sont remplies en fin de P5 |
| RSE +5 à 10 % | 095 = {WAGE:.2f}, 101 = {SOC:.2f}, 087 = {B87}, 088 = {B88}, aucun saisonnier | Recyclage environ +8 % ; RH +4,5 à +6 % ; adaptations −2 à +6 % ; éthique financière +0,8 % au plus (section 5) |
| R&D à 290 K€ | 096 = {RD} | Indice estimé {fr(c['rd_idx'])} |
| Rachat de 5 % de nos actions | 135 = {SHARES} | Environ {f(BUY)} K€ à {fr(SHARE_PRICE)} € |
| Forte hausse du chiffre d'affaires et du résultat net | 071, 078, 079, 062 | Central : +{pct(c['sales'], 26471)} % et +{pct(c['net_result'], 2316)} % sur P5 |
| Trésorerie entre 400 et 1 000 K€ | 103 = {BILLS} | {f(c['cash_end'])} K€ au central, {f(h['cash_end'])} au haut, {f(b['cash_end'])} au bas |
| Pas d'étude H, pas de délocalisation | 074 = G ; aucun contrat avec la firme 0 | — |

## 2. Les 82 lignes

"""

TAIL = f"""

Contrôle du nombre de lignes : {counts} = **{n_rows}**, dont 77 attendues à l'écran et 5 hors écran. {changed} lignes changent par rapport à P5.

## 3. Contrôles avant de valider

1. **Production** : 013 = {PROD['ATO']}, 024 = {PROD['AMR']}, 033 = {PROD['BTO']}, 044 = {PROD['BMR']} (total {tot_ab}) ; 053 = {PROD['CTO']}, 064 = {PROD['CMR']} (total {tot_c}).
2. **021 = 011 = 21.00, 041 = 031 = 21.50, 061 = 051 = {PC:.2f}.**
3. **Qualités : 014 = 100, 025 = {QA_MR}, 034 = 70, 045 = 40, 054 = 100, 065 = 40.** Seule 025 change.
4. **062 = {REBC:.2f}** (remise de C-MR). 022 = 15.00 et 042 = 7.30 inchangées.
5. **Apply for EcoCert Label = YES.**
6. **089 = 26 et 090 = 2.** 092 = {M1_NEW}, 093 = 0, 091 = 0. Recondition = NO.
7. **094 = {HIRE}. 095 = {WAGE:.2f}. 101 = {SOC:.2f}.**
8. **080 = 0 et 081 = 0** (ne pas laisser 3100 et 4). **082 = {S_NEW[0]} et 083 = 2** (ne pas laisser 2100 et 4).
9. **071 = {REPS}, 075 = 12, 078 = {ADV_TO}, 079 = {ADV_MR}.**
10. **087 = {B87}, 088 = {B88}, 096 = {RD}.**
11. **073 = N, 074 = G** : ni H, ni F.
12. **103 = {BILLS}. 097 = {LT}, 098 = 8. 102 = 0.**
13. **105 = {DIV}.**
14. **135 = {SHARES}** : vérifier que l'écran attend un nombre d'actions. 131 à 134 = 0.
15. **121 à 124** : {V['121']}, {V['122']}, {V['123']}, {V['124']}.
16. Une deuxième personne relit à l'écran. Après le dépôt, exporter les décisions dans `DECISION/P6/DECISION_P6_OFFICIAL.XLS`.

**Piège de ce tour : les lignes 080 à 083.** L'écran peut reprendre les valeurs de P5 (3100, 4, 2100, 4). Les laisser signerait deux contrats de plus.

## 4. Ce que ces décisions devraient donner

| | Bas (−15 %) | Central | Haut (+10 %) | P5 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | {sq(b, 'ATO')} | {sq(c, 'ATO')} | {sq(h, 'ATO')} | 718 |
| Ventes A-MR, KU | {sq(b, 'AMR')} | {sq(c, 'AMR')} | {sq(h, 'AMR')} | 195 |
| Ventes B-TO, KU | {sq(b, 'BTO')} | {sq(c, 'BTO')} | {sq(h, 'BTO')} | 100 |
| Ventes B-MR, KU | {sq(b, 'BMR')} | {sq(c, 'BMR')} | {sq(h, 'BMR')} | 115 |
| Ventes C-TO, KU | {sq(b, 'CTO')} | {sq(c, 'CTO')} | {sq(h, 'CTO')} | 40 |
| Ventes C-MR, KU | {sq(b, 'CMR')} | {sq(c, 'CMR')} | {sq(h, 'CMR')} | 26 |
| **Chiffre d'affaires, K€** | {f(b['sales'])} | **{f(c['sales'])}** | {f(h['sales'])} | 26 471 |
| **Résultat opérationnel, K€** | {f(b['op'])} | **{f(c['op'])}** | {f(h['op'])} | 3 832 |
| **Résultat net, K€** | {f(b['net_result'])} | **{f(c['net_result'])}** | {f(h['net_result'])} | 2 316 |
| **Trésorerie de fin, K€** | {f(b['cash_end'])} | **{f(c['cash_end'])}** | {f(h['cash_end'])} | 2 288 |
| Stock de produits finis, KU | {tot_stock(b)} | **{tot_stock(c)}** | {tot_stock(h)} | 121 |
| Stock fin A-TO / A-MR / B-TO / B-MR / C-TO / C-MR, KU | {sus(b)} | {sus(c)} | {sus(h)} | 52 / 0 / 15 / 0 / 40 / 14 |
| Stock de produits finis, K€ | {f(b['fg_close'])} | {f(c['fg_close'])} | {f(h['fg_close'])} | 2 015 |
| Fibre N / fibre S en fin de période, KU | {f(c['N'])} / {f(c['S'])} | {f(c['N'])} / {f(c['S'])} | {f(c['N'])} / {f(c['S'])} | 3 098 / 1 193 |
| Indice R&D estimé | {fr(c['rd_idx'])} | {fr(c['rd_idx'])} | {fr(c['rd_idx'])} | 55,26 |

**Hypothèses de ventes.** Notre part de la demande de P5 appliquée au marché de P5 [Study G(2), P5], multiplié par la saison observée l'an dernier entre les mêmes trimestres (A-TO 0,86 ; A-MR 1,05 ; B-TO 1,61 ; B-MR 1,94 ; C-TO 0,89 ; C-MR 0,81), moins 5 % pour le retour des imports [Telex P6, TX62] et la campagne GreenWarriors [MirageNews P6 p.1]. C : 20 à 25 % du marché après le trimestre de lancement. **Aucun gain de ventes n'est compté** pour la publicité, les 5 vendeurs, la remise de C-MR et le label (effet à P+1) : s'ils portent, le résultat est au-dessus du central. En P5, le scénario central s'était trompé de 53 KU sur le produit C.

- Présence 95,2 % et congés payés 4 % (taux de P2). Heures supplémentaires : {fr(c['ot'])} %. Saisonniers : {fr(c['seas'])}. Ouvriers sans poste : {fr(c['unemp'])}.
- Coût de production calculé : A-TO {fr(c['ucost']['ATO'])} €, A-MR {fr(c['ucost']['AMR'])} €, B-TO {fr(c['ucost']['BTO'])} €, B-MR {fr(c['ucost']['BMR'])} €, C-TO {fr(c['ucost']['CTO'])} €, C-MR {fr(c['ucost']['CMR'])} € (13,79 / 12,38 / 15,62 / 14,78 / 20,48 / 18,07 € en P5).
- Impôt 34 %. Rachat d'actions compté à {fr(SHARE_PRICE)} € : il ne touche que la trésorerie.
- Une grève de 5 % en P6 porterait les heures supplémentaires à {fr(strike['ot'])} % et le résultat opérationnel central à {f(strike['op'])} K€.

## 5. Alertes

- **« Financial ethics » ne peut pas gagner 5 %.** Elle est à 98,44 sur 100 et a toujours gagné la moitié de l'écart restant : environ 99,2 en P6, soit +0,8 %.
- **RSE attendue** (calcul sur les cinq périodes ; le jeu ne donne aucune formule) : « Waste management and recycling » environ 82,5 (+8 %) ; « Ethical human resources management » 77,5 à 78,8 (+4,5 à +6 %), sous réserve qu'il n'y ait aucun saisonnier ; « Facilities and accessibility » entre 85,5 (−2 %) et 93 (+6 %) ; « Ecological impact (machines) » environ 61,5 (+3 %). L'objectif de +5 à 10 % est probable pour le recyclage, possible pour la RH, incertain pour les adaptations.
- **Label** : demandé sur les valeurs ci-dessus. La note RH doit rester au-dessus de 70 : pas de saisonniers, en P6 comme en P7. Le label se redemande à chaque période.
- **Rachat d'actions** : le prix d'exécution est le cours de fin de P6, inconnu. Chaque euro de cours en plus coûte 37,5 K€ de trésorerie ; à 60 €, la trésorerie centrale serait de {f(c['cash_end'] - SHARES * 10 / 1000)} K€. Il est financé par l'escompte (environ {f(BUY * 0.021375)} K€ de frais). Aucun document ne dit son effet sur le cours ni sur la note « Financial ethics » ; le telex parle d'une mesure « the object of sometimes harsh criticism » [Telex P5, TX56].
- **Les 4 M1 commandées ne tourneront pas en P7.** Avec {workers6 - 20} ouvriers et 21 % de congés payés, {fr(lines_p7)} lignes seulement seront servies, pour 26 M1 et 3 M2 déjà en place. Elles serviront en P8, avec environ 85 embauches.
- **Coût des choix sociaux et commerciaux de P6** : avec la politique de P5 (publicité 400 + 400, 40 vendeurs, +2 %, pas d'effort social, budgets 350 et 150, remise C-MR 9 %), le résultat opérationnel central serait de {f(p5pol['op'])} K€ au lieu de {f(c['op'])}, soit {f(p5pol['op'] - c['op'])} K€ d'écart. Il faut environ {f((p5pol['op'] - c['op']) / 10)} KU vendus en plus pour le couvrir.
- **Stock de produits finis** : {f(c['fg_close'])} K€ au central, {f(b['fg_close'])} K€ au bas. Le ratio FIN007 « Circulation of Finished Goods Stock » serait de {fr(r2(c))} % au central et {fr(r2(b))} % au bas ; au-dessus de 10 %, la note perd un cran et le coefficient sur les taux de nos prochains emprunts monte [§5.2.2.3 p.50-51]. L'escompte n'est pas concerné.
- **Fibre N** : {f(c['N'])} KU en stock fin P6 et 6 200 KU livrés en P7. Aucune commande à passer avant P8.
- **P7** : pic de B et 21 % de congés. Même avec {tot_stock(c)} KU de stock, il faudra embaucher ou accepter des saisonniers ; à décider en D7 avec les ventes de P6.
- **Grèves annoncées** [MirageNews P6 p.1] : aucun taux n'est donné. La production est réglée à {fr(c['ot'])} % d'heures supplémentaires pour garder de la marge sous 10 %.
- **Écarts de qualité entre canaux** : 65 points pour A, 30 pour B, 60 pour C. Le manuel en autorise 10 [§3.2.2.2 p.27-28] ; le logiciel l'accepte [U113]. Choix de l'équipe [N14, N29, N37].
- **Sous-traitance** : aucun contrat de vente ou d'achat de produits finis n'est compté en P6. Un contrat se signe par écrit entre les deux firmes et se remet au professeur [Telex P6, TX60B].

## 6. Offres publiques d'achat : lecture du manuel et opportunités

Source : `BLACKBOARD_CONTENT/P6 EN - Man_OPA.pdf`, copié dans `AI_CONTEXT/GAME_LOG/P6.md` section 2.3 ; règles U123 et U124.

| Règle | Ce qu'elle dit | Conséquence |
|---|---|---|
| Date | Offres autorisées « from period 7 onwards » [Telex P6, TX61] | **Rien à saisir en D6** (109 = 0, 110 = 0.00) |
| Calendrier | Décision en T, offre publique pendant T+1, résultat avec les résultats de T+1 [§12 p.11] | Une offre décidée en D7 aboutit avec les résultats de P8 |
| Majorité | La moitié des actions plus une, par un seul actionnaire ; 30 % au plus par achats en bourse [ch.1 p.10] | Il faut une offre pour contrôler une firme |
| Prix | L'offre échoue si le cours de la cible dépasse le prix offert ; elle est irrévocable et sans limite de quantité [§12 p.11] | Un cours élevé protège ; une offre trop généreuse peut coûter très cher |
| Autorisation | Capacité de financement d'au moins 55 % de la valeur boursière de la cible [§133 p.12] | Voir le tableau ci-dessous |
| Frais | 6 % de la moitié du capital nominal de la cible, en services administratifs, même en cas d'échec [§151 p.13] | 450 K€ sur le résultat opérationnel pour une cible au capital de 15 000 K€ |
| Après | Comptes séparés, aucun transfert de capitaux sauf dividendes ; la firme contrôlée ne décide rien sans l'accord de l'actionnaire [§22 p.16] | Aucun gain d'exploitation pour l'initiateur d'ici P8 |

| | Cours P5 | Valeur boursière, K€ | 55 % à financer, K€ | Moitié des actions au cours de P5, K€ |
|---|---:|---:|---:|---:|
| F1 | 14,79 | 11 093 | 6 101 | 5 546 |
| F2 | 14,09 | 10 568 | 5 812 | 5 284 |
| F3 | 17,80 | 13 350 | 7 343 | 6 675 |
| F4 (900 000 actions) | 68,15 | 61 335 | 33 734 | 30 668 |
| **Nous** | 43,27 | 32 453 | 17 849 | 16 226 |

- **Lancer une offre (en D7) : non conseillé.** F1, F2 ou F3 sont à notre portée, mais le calcul ne montre aucun gain avant la fin du jeu, pour 450 K€ de résultat opérationnel en moins et 5 à 7 M€ d'actions de firmes que les banques disent « condemned » [MirageNews P6 p.1].
- **Acheter des actions de concurrents en P6** (lignes 131 à 134, 15 % par période) : possible, sans effet sur le résultat opérationnel ni sur la RSE. Sans intérêt.
- **Être la cible** : seule F4 a la taille. Chaque euro de cours renchérit une offre sur nous de 375 K€. Le rachat de 5 % retire 37 500 actions du marché ; le manuel ne dit pas si elles comptent dans la majorité. Si une offre réussissait, notre cours de P8 prendrait le prix de l'offre [§12 p.11].
- **À demander à la conférence de vendredi 9:00** : une offre décidée en P7 compte-t-elle dans la note, pour l'initiateur et pour la cible ?

## 7. Contre les conseils du professeur

| Conseil | Ce que fait D6 |
|---|---|
| A13 : produire plus, le marché peut absorber plus | Suivi : {tot_ab + tot_c} KU produits (+{pct(tot_ab + tot_c, 1315)} %), stock porté à environ {tot_stock(c)} KU |
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 28 lignes en service ; coût de A-TO calculé à {fr(c['ucost']['ATO'])} € |
| A2 : coût de revient | Suivi : coûts par produit de P5 lus et recalculés |
| A3 : fonds de roulement | Le stock monte ({f(c['stock_value'])} K€ de stocks en fin de P6) : choix de l'équipe |
| A4, A10 : nouvelles machines | Suivi : 4 M1 commandées |
| A5 : cohérence, deux canaux | Suivi : six couples sur les deux canaux, prix catalogue inchangés |
| A7 : contrats d'avance, études utiles | Contrat de fibre S. Étude H non prise : choix de l'équipe |
| A8 : masse salariale | Elle monte : {HIRE} embauches, +{fr(WAGE)} %, effort social |
| A9 : le cash ; long terme pour l'investissement | Suivi : escompte pour le besoin de P6, emprunt long de {f(LT)} K€ pour les machines |
| A11 : priorité à C-TO | Suivi : prix TO maintenu, {PROD['CTO']} KU produits |
| A12 : l'indice R&D se déprécie | Suivi : 290 K€ pour tenir l'indice |
| A0 : RSE | Suivi : budgets relevés, salaires, label demandé, aucun licenciement |
| N6 : pas de tour sacrifié | Respecté |

## 8. Engagements pris par ces décisions

- 4 machines M1 : {f(M1_NEW * 350)} K€ hors taxe à payer en P7 ; elles ne se revendent pas [§3.4.4 p.34].
- Contrat de fibre S : {S_NEW[0]} KU en P6 et en P7 à 1,170 €.
- {HIRE} ouvriers et 5 vendeurs embauchés ; +{fr(WAGE)} % de pouvoir d'achat et {fr(SOC)} point d'effort social, acquis.
- Emprunt long de {f(LT)} K€ reçu en P7, remboursé sur 8 trimestres.
- {SHARES} actions rachetées, portées en immobilisations financières.
- Label : à redemander en D7 et en D8.

## 9. Ce qui est prévu pour D7

- Lire les ventes de P6, les ruptures, les notes RSE, le label et le taux de grève.
- **Effectifs de P7** : 20 départs en retraite, 21 % de congés ; embauches ou saisonniers.
- 089 et 090 selon les lignes servies ; les 4 M1 neuves attendent P8.
- **Ressaisir 0 en 080 à 083 et 0.00 en 101** ; « Apply for EcoCert Label » = YES.
- Fibre S du pic de B ; aucune fibre N avant P8.
- OPA : lignes 109 et 110 ouvertes ; suivre la conférence de 9:00.
"""
io.open("DECISION/P6/DECISION_FINAL_OFFICIAL.md", "w", encoding="utf-8", newline="\n").write(HEAD + "\n\n".join(tables) + TAIL)
print("ecrit :", n_rows, "lignes,", changed, "changent ; escompte", BILLS)
for lab, r in R.items():
    print(lab, "CA", r["sales"], "RO", r["op"], "RN", r["net_result"], "treso", r["cash_end"], "stock", tot_stock(r), "KU", r["fg_close"], "K R2", r2(r))
print("121-124:", V["121"], V["122"], V["123"], V["124"], "| HS", c["ot"], "seas", c["seas"], "chom", c["unemp"], "N", c["N"], "S", c["S"], "| besoin N", round(n_need), "S", round(s_need), "| RD", c["rd_idx"], "| sans escompte", nobills["cash_end"], "| politique P5 RO", p5pol["op"], "| greve 5% RO", strike["op"], "HS", strike["ot"], "| ucost", c["ucost"], "| net", c["net"], "| cash_in", c["cash_in"], "cash_out", c["cash_out"], "| lignes P7", lines_p7)
