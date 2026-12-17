# -*- coding: utf-8 -*-
"""Writes DECISION/P4/DECISION_FINAL_OFFICIAL.md from the decision set D4 and mirage_model.py (17 Dec 2026, 15:35).
Run from the folder BUSINESS_GAME:  python STRATEGY_REVIEW/_build/build_d4.py"""
import io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "STRATEGY_REVIEW/_build")
import mirage_model as m

PROD = dict(ATO=560, AMR=172, BTO=154, BMR=51)
ST = dict(m.P4_STATE, WI=m.WI3 * (1 + (126.51 / 125.26 - 1) + 0.02))          # decision 095 = 2.00
D = m.d4(prod=PROD, pA=21.00, pB=21.50, rebA=15.0, rebB=7.3, n_extra=(3100, 1.482), rd=800, b87=250, b88=150,
         adv=600, bills=0, div=200, hire=0, surveys=20)
CENTRAL = dict(ATO=580, AMR=172, BTO=154, BMR=229)
DEM = dict(bas={k: v * 0.9 for k, v in CENTRAL.items()}, central=CENTRAL,
           tresbas={k: v * 0.8 for k, v in CENTRAL.items()})
R = {k: m.period(ST, D, v) for k, v in DEM.items()}
b, c, tb = R["bas"], R["central"], R["tresbas"]
nocontract = m.period(ST, dict(D, n_extra=(600, 1.853)), CENTRAL)
withH = m.period(ST, dict(D, study_h=True), CENTRAL)
ot20 = m.period(ST, dict(D, prod=dict(ATO=560, AMR=172, BTO=154, BMR=136)), CENTRAL)
f = lambda x: f"{round(x):,}".replace(",", " ").replace("-", "−")
fr = lambda x: str(x).replace(".", ",")
r10 = lambda x: int(round(x, -1))

V = {"011": "21.00", "012": "0.30", "013": "560", "014": "100", "015": "YES", "021": "21.00", "022": "15.00",
     "023": "0.50", "024": "172", "025": "30", "026": "YES", "031": "21.50", "032": "0.45", "033": "154", "034": "60",
     "035": "YES", "041": "21.50", "042": "7.30", "043": "0.60", "044": "51", "045": "40", "046": "YES",
     "051": "0.00", "052": "0.00", "053": "0", "054": "0", "055": "NO", "061": "0.00", "062": "0.00", "063": "0.00",
     "064": "0", "065": "0", "066": "NO", "071": "35", "072": "0.50", "073": "N", "074": "G", "075": "12",
     "076": "600", "078": "450", "079": "150", "080": "3100", "081": "4", "082": "0", "083": "0", "086": "YES",
     "089": "18", "090": "0", "091": "0", "092": "4", "093": "2", "Recondition original M1": "NO", "094": "0",
     "095": "2.00", "087": "250", "088": "150", "096": "800", "Apply for EcoCert Label (Y/N)": "NO", "097": "0",
     "098": "0", "101": "0.00", "102": "0", "103": "0", "104": "0.00", "105": "200", "106": "NO", "107": "0",
     "108": "0.00", "109": "0", "110": "0.00", "121": str(r10(c["sales"])), "122": str(r10(c["net_result"])),
     "123": str(r10(c["cash_in"])), "124": str(r10(c["cash_out"])), "131": "0", "132": "0", "133": "0", "134": "0",
     "135": "0", "136": "0", "137": "0", "138": "0"}
assert sum(PROD.values()) == int(V["013"]) + int(V["024"]) + int(V["033"]) + int(V["044"]) == 937
CR = "Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3]"
OFF = "Ligne de l'export, absente de l'écran de saisie"
n_need = 560 * 5 + 172 * 1.5 + 154 * 4.2 + 51 * 2.8
s_need = 172 * 3.5 + 154 * 2.8 + 51 * 4.2
WHY = {
 "011": "**Choix de l'équipe [N33] : 21,00 €**, première hausse depuis P0 (+1,9 %). En P3 : F4 à 19,40 (668 KU), nous à 20,60 (506 KU), F3 à 20,50, F1 et F2 à 21,00, imports à 18,71 [screen Competition, P3]. L'indice des prix a pris 6,1 % depuis P0, et notre capacité est sous la demande",
 "012": "Inchangée. La promotion est le dernier critère en TO (étude D)",
 "013": "Stock de 20 KU + 560 = 580 KU, pour 580 KU de demande estimée : 506 KU en P3 × 1,25 de saison (le quatrième trimestre vaut 1,21 à 1,29 fois le troisième sur trois ans d'historique [§1.2.2.1 p.12]) = 635 KU, moins 9 % pour la hausse de prix (hypothèse : 5 % de volume par point de prix)",
 "014": "100 % de fibre N",
 "015": "RSE [U03]",
 "021": "Égal au prix catalogue de A-TO [§2.2.1 p.20]",
 "022": "Inchangée. Net 17,64 € au-delà de 100 KU vendus (17,30 € en P3). En P3 : imports à 17,06, F4 à 17,65, F3 à 18,00, F1 à 18,25 ; nous étions les moins chers des firmes et tout le stock est parti",
 "023": "Inchangée",
 "024": "Tout le stock vendu en P2 et en P3. 160 KU × 1,25 de saison = 200 KU, moins 14 % pour la hausse de 2 % (hypothèse : 7 % de volume par point de prix en grande surface)",
 "025": "Inchangée, choix de l'équipe [N30]. 1,5 unité de N et 3,5 de S par produit",
 "026": "RSE [U03]",
 "031": "**Choix de l'équipe [N33] : 21,50 €** (+2,4 %). En P3 : F4 à 20,40, imports à 20,82, F1 à 21,00, F2 à 21,49, F3 à 22,00. Égal à 041 [§2.2.1 p.20]",
 "032": "Inchangée",
 "033": "242 KU vendus en P3 (tout le stock, une partie venant des ruptures de F1 et F3) × 0,72 de saison (imports de B-TO de l'historique : le quatrième trimestre vaut 0,72 fois le troisième) = 175 KU, moins 12 % pour la hausse de prix",
 "034": "Inchangée [N29]. 4,2 unités de N et 2,8 de S par produit",
 "035": "RSE [U03]",
 "041": "Égal à 031 : un seul prix catalogue par produit [§2.2.1 p.20]",
 "042": "Inchangée. Net 19,93 € sous 100 KU vendus (aucun point de remise automatique [U36]) ; 18,84 € en P3. En P3 : F1 à 18,20, imports à 18,24, F4 à 18,77, F3 à 19,10. Il n'y a que 51 KU à vendre",
 "043": "Inchangée",
 "044": "Ce que la capacité laisse après les trois couples à meilleure marge (marges de P3 : A-TO 5,83 €, B-TO 5,00 €, A-MR 4,14 €, B-MR 3,75 € par unité). 328 KU vendus en P3 : le couple reste présent, avec peu de volume",
 "045": "Inchangée [N29]. 2,8 unités de N et 4,2 de S par produit",
 "046": "RSE [U03]",
 "071": "Inchangé",
 "072": "Inchangée",
 "073": "Aucune étude A à D. Saisir N, ne pas laisser vide [§7.2.8 p.75-76]",
 "074": "Étude de marché à chaque période [N4]. **Ne pas saisir H** : choix de l'équipe [N33], pas d'étude H en P4. Ne jamais ressaisir F [§7.2.6 p.75]",
 "075": "Inchangé",
 "076": "Inchangée : la prime se décide à chaque période [§2.1.2.3 p.19]",
 "078": "Niveau de P2 et P3 [N25]",
 "079": "Niveau saisi par l'équipe en P3 [N31]. La publicité est le 2e critère en MR (étude D)",
 "080": f"**Contrat de fibre N, choix de l'équipe après vérification [N33] : 3 100 KU par période.** Tarif : 1,482 € l'unité pour quatre périodes au-delà de 3 000 KU [screen Raw Materials, P3]. Besoin de P4 : {f(n_need)} KU pour 3 545 KU disponibles (stock 1 445 + dernière livraison de 2 100 de l'ancien contrat). 3 100 KU restent sous notre consommation (3 579 KU en P3). **À ne pas ressaisir en P5 : les livraisons s'ajouteraient** [§3.2.3.2 p.28]",
 "081": "Quatre périodes : livraisons en P4, P5, P6 et P7, au prix fixé à la signature [§3.2.3.2 p.28]. Première livraison payée en P5 : 5 513 K€ taxes comprises",
 "082": f"Aucun achat de S en P4 : 1 962 KU en stock pour {f(s_need)} KU de besoin. À commander en D5",
 "083": "Aucun contrat de S",
 "086": "Sans entretien, 5 % de capacité perdus par trimestre [§3.4.3.2 p.34]",
 "089": f"Les 18 lignes : {c['cap']} KU à 96 % de présence, pour 937 KU demandés, soit {fr(c['ot'])} % d'heures supplémentaires. **Choix de l'équipe [N33] : ne pas dépasser 10 %** ; au-delà, l'heure supplémentaire coûte environ trois heures normales (observé en P3)",
 "090": "Aucune machine M2 en service en P4",
 "091": "Aucune vente : 32 k€ pièce [MirageNews P4 p.2], et nous manquons de capacité",
 "092": "**Choix de l'équipe [N33] : 4 machines M1 neuves.** 380 K€ pièce pour une commande de P4 [MirageService Machine Purchases P3 §1], soit 1 520 K€ hors taxe, livrées et payées en P5. 65 000 unités par trimestre chacune [§3.4.2.2 p.33] : capacité de P5 portée à environ 1 100 KU",
 "093": "**Choix de l'équipe [N33] : 2 machines M2**, pour le produit C. 230 K€ pièce, soit 460 K€ hors taxe, livrées et payées en P5. 60 000 unités par trimestre chacune. Commandées avant de lire l'autorisation de produire C",
 "Recondition original M1": "Fait en P2, une seule fois [U15]",
 "094": f"Aucune embauche en P4 : 620 ouvriers, 392 disponibles pour 360 postes, soit {round(c['unemp'])} sans poste ce trimestre. Les embauches pour les 6 lignes neuves se décideront en D5 (environ 105)",
 "095": "**Choix de l'équipe [N33] : +2 %.** Notre salaire ouvrier moyen est le plus bas des cinq firmes (1 196 € contre 1 219 € pour F1, F2, F3 et 1 254 € pour F4 [Studies, P3]) ; les syndicats réclament du pouvoir d'achat [MirageNews P4 p.2]. Coût : environ 118 K€ de résultat opérationnel par trimestre, acquis",
 "087": "**Choix de l'équipe [N33] : 250.** 200 K€ en P3 ont porté « Waste management and recycling » de 53,24 à 57,48",
 "088": "**Choix de l'équipe [N33] : 150.** 125 K€ en P3 ont porté « Facilities and accessibility » de 72,54 à 82,14",
 "096": f"**Choix de l'équipe [N33] : 800 K€.** Cumul 3 800 K€ : indice estimé {fr(c['rd_index'][0])} à {fr(c['rd_index'][1])} (hypothèse, trois observations réelles), pour un seuil de 50. Amorti sur 16 trimestres [U04]",
 "Apply for EcoCert Label (Y/N)": OFF + ". Conditions et effet inconnus [U34]",
 "097": "Aucun emprunt long terme : la trésorerie de fin de P4 couvre les paiements de P5 (machines et fibre). Plafond : 10 601 K€ [screen Messages, P3] ; taux 17 % × 0,75",
 "098": "Aucun emprunt long terme",
 "101": "**Saisir 0.00 : les décisions s'additionnent** [§4.3.2 p.41]",
 "102": "Aucun crédit court terme",
 "103": "**Aucun escompte** : la P4 encaisse 26 822 K€ de créances clients [screen Detail of Balance Sheet, P3]. Économie : 4,05 % le trimestre",
 "104": "Pas d'escompte accordé aux clients",
 "105": "**Proposition de l'IA, approuvée avec le plan : 200 K€**, soit 0,27 € par action (0,13 € en P3). Objectif de cours [N27] ; en P3, les deux firmes qui versent un dividende sont celles dont le cours monte. Plafond : environ 2 576 K€ [Telex P3, TX31]. Aucun effet sur le résultat",
 "106": "Aucun remboursement anticipé",
 "107": "Aucune augmentation de capital",
 "108": "Aucune augmentation de capital",
 "109": OFF + ". Aucune offre d'achat",
 "110": OFF + ". Aucune offre d'achat",
 "121": f"Chiffre d'affaires du scénario central ({f(c['sales'])} K€)",
 "122": f"Résultat net du scénario central ({f(c['net_result'])} K€)",
 "123": f"Encaissements, connus d'avance : 26 822 − 293 + 437 + 30 = {f(c['cash_in'])}. Cette prévision et la suivante font le coefficient sur nos taux [U22]",
 "124": f"Décaissements du scénario central, {f(c['cash_out'])} ({f(b['cash_out'])} au bas)",
 "131": "Aucun achat d'actions",
 "132": "Aucun achat d'actions",
 "133": "Aucun achat d'actions",
 "134": "Aucun achat d'actions",
 "135": "Notre propre action : l'autocontrôle n'est pas autorisé [Telex P3, TX31]",
 "136": OFF + ". L'univers compte 5 firmes",
 "137": OFF + ". L'univers compte 5 firmes",
 "138": OFF + ". L'univers compte 5 firmes"}
for k in ("051", "052", "053", "054", "055", "061", "062", "063", "064", "065", "066"):
    WHY[k] = CR
OFFSCREEN = {"051", "052", "053", "054", "055", "061", "062", "063", "064", "065", "066",
             "Apply for EcoCert Label (Y/N)", "109", "110", "136", "137", "138"}

raw = subprocess.run(["iconv", "-f", "UTF-16", "-t", "UTF-8", "DECISION/P3/DECISION_P3_OFFICIAL.XLS"],
                     capture_output=True).stdout.decode("utf-8")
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
         "PRODUCT C": "PRODUCT C (11 lignes, absentes de l'écran de saisie)", "MARKETING": "MARKETING (8 lignes)",
         "SUPPLY & MAINTENANCE": "SUPPLY & MAINTENANCE (5 lignes)", "PRODUCTION": "PRODUCTION (8 lignes)",
         "CSR": "CSR (4 lignes, dont 1 absente de l'écran)",
         "FINANCES & STK MKT": "FINANCES & STK MKT (12 lignes, dont 2 absentes de l'écran)",
         "FORECASTS": "FORECASTS (4 lignes)",
         "PURCHASE OR SALE OF STOCKS": "PURCHASE OR SALE OF STOCKS (8 lignes, dont 3 absentes de l'écran)"}


def same(a, bb):
    try:
        return abs(float(a) - float(bb)) < 1e-9
    except ValueError:
        return a.strip() == bb.strip()


tables, changed, fiche, n_screen = [], 0, [], 0
fiche += ["## 0. Fiche de saisie : les 65 valeurs à taper, dans l'ordre de l'écran", "",
          "Une valeur par ligne de l'écran. ● = valeur différente de celle de P3. Les raisons sont en section 2.", ""]
for title, rows in blocks:
    t = [f"### {TITLE[title]}", "",
         "| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |", "|---|---|---|---:|---:|---|"]
    on = [r for r in rows if r[0] not in OFFSCREEN]
    if on:
        fiche += [f"**{title}**", "", "| N° | Libellé | À taper | P3 |", "|---|---|---:|---:|"]
    for code, name, p3 in rows:
        ch = not same(p3, V[code])
        changed += ch
        num = code if code[:3].isdigit() else "—"
        t.append(f"| {num} | {name} | {'hors écran' if code in OFFSCREEN else 'oui'} | {p3} | "
                 f"**{V[code]}**{' ●' if ch else ''} | {WHY[code]} |")
        if code not in OFFSCREEN:
            fiche.append(f"| {num} | {name} | **{V[code]}**{' ●' if ch else ''} | {p3} |")
            n_screen += 1
    if on:
        fiche.append("")
    tables.append("\n".join(t))
assert n_screen == 65, n_screen
fiche += ["Les 17 autres lignes de l'export ne sont pas à l'écran : les 11 lignes du produit C (051 à 055, 061 à 066), "
          "« Apply for EcoCert Label », 109, 110, 136, 137 et 138. Rien à saisir pour elles ; leurs valeurs (0 ou NO) sont en section 2. "
          "**Si l'écran de P4 montre d'autres lignes que celles de P3, le signaler avant de valider.**", ""]
FICHE = "\n".join(fiche) + "\n"
counts = " + ".join(str(len(x[1])) for x in blocks)
su = lambda r: f"{r['stock_u']['ATO']} / {r['stock_u']['AMR']} / {r['stock_u']['BTO']} / {r['stock_u']['BMR']}"
sq = lambda r, k: f(r["q"][k])

HEAD = f"""# Decisions Firm 5 — P4 (vrai jeu, D4) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D4, quatrième vraie décision**, à déposer le jeudi 17/12/2026 à 16:00
- Préparé le 17/12/2026 à 15:35, après lecture des résultats de la vraie P3 (`RESULTAT/P3/`) et des documents du trimestre 4 (`AI_CONTEXT/GAME_LOG/P4.md`)
- **Choix de l'équipe du 17/12 entre 15:20 et 15:26 [N33]** : pas d'étude H en P4 ; A à 21,00 € et B à 21,50 € ; R&D à 800 K€ ; 4 machines M1 et 2 machines M2 commandées ; contrat de fibre N de 3 100 KU sur quatre périodes ; 10 % d'heures supplémentaires au plus ; salaires +2 % ; budgets RSE à 250 et 150 K€
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** L'écran de saisie en montrait 65 en P3 ; les 17 autres portent la mention « hors écran ». La colonne P3 est relue dans l'export `DECISION/P3/DECISION_P3_OFFICIAL.XLS`. Les lignes qui changent par rapport à P3 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/mirage_model.py` (version du 17/12 à 15:00). Avec les ventes réelles, ce modèle retombe à 3, 9 et 2 K€ près sur le résultat opérationnel des vraies P1, P2 et P3. Les ventes de P4 sont des scénarios, pas des prévisions du jeu. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

{FICHE}## 1. Le plan en une page

Objectifs de l'équipe [N27, N33] : chiffre d'affaires et résultat net en croissance, indice R&D au-dessus de 50 pour produire C, RSE en hausse de 2 à 4 %, coûts de production en baisse, plus de volume et de capacité, cours de l'action, trésorerie vers 500 K€.

**L'idée du trimestre.** P4 est limitée par la capacité : il n'y a presque plus de stock et aucune machine neuve avant P5. On vend ce qu'on peut produire à 10 % d'heures supplémentaires, un peu plus cher, et on prépare P5 : machines, fibre, indice R&D.

| Produit-canal | Stock de début | Production | Disponible | Demande estimée | Prix | Qualité |
|---|---:|---:|---:|---:|---|---:|
| A-TO | 20 KU | **560 KU** | 580 KU | 580 KU | **21,00 €** | 100 |
| A-MR | 0 | **172 KU** | 172 KU | 172 KU | **17,64 € net** | 30 |
| B-TO | 0 | **154 KU** | 154 KU | 154 KU | **21,50 €** | 60 |
| B-MR | 0 | **51 KU** | 51 KU | 229 KU | **19,93 € net** | 40 |
| C-TO, C-MR | — | 0 | — | — | Non autorisés en P4 | — |

Production totale : **937 KU** (capacité de 852 KU en heures normales, plus 10 %).

Ce qui change par rapport à P3 :

| Sujet | P3 | P4 | Pourquoi |
|---|---|---|---|
| **Prix catalogue** | A 20,60 € ; B 21,00 € | **A 21,00 € ; B 21,50 €** | Demande au-dessus de la capacité ; première hausse de A depuis P0 [N33] |
| Production | 985 KU, avec 250 KU de stock à vendre | 937 KU, sans stock | 10 % d'heures supplémentaires au plus [N33] |
| B-MR | 290 KU produits | 51 KU | La capacité va d'abord aux trois couples à meilleure marge |
| **Machines** | Aucune commande | **4 M1 et 2 M2 commandées** | Capacité et produit C pour P5 [N33] |
| **Fibre N** | Contrat de P1 (2 100 KU à 1,041 €) | **Nouveau contrat : 3 100 KU × 4 à 1,482 €** | L'ancien s'arrête ; choc annoncé sur le coton [Telex P4, TX42] |
| R&D | 1 800 K€ | 800 K€ | Passer 50 [N33] |
| **Salaires** | Inflation seule | **+2 % de pouvoir d'achat** | Salaire le plus bas des cinq firmes [N33] |
| Budgets RSE | 200 et 125 K€ | 250 et 150 K€ | Objectif RSE [N33] |
| Ouvriers | +60 embauches | Aucune | Embauches pour les lignes neuves en D5 |
| Financement | 2 500 d'escompte | Aucun | La P4 encaisse les ventes de P3 |
| Dividende | 100 K€ | 200 K€ | Objectif de cours [N27] |

## 2. Les 82 lignes

"""

TAIL = f"""

Contrôle du nombre de lignes : {counts} = **{n_rows}**, dont 65 à l'écran et 17 hors écran. {changed} lignes changent par rapport à P3.

## 3. Contrôles avant de valider

1. **Production totale = 937** : 013 = 560, 024 = 172, 033 = 154, 044 = 51.
2. **021 = 011 = 21.00** et **041 = 031 = 21.50** : un seul prix catalogue par produit. Les quatre lignes de prix changent.
3. **022 = 15.00 et 042 = 7.30** : remises inchangées.
4. **025 = 30, 034 = 60, 045 = 40** : qualités inchangées ; tout écart de plus de 10 points ferait partir le stock chez un soldeur.
5. **080 = 3100 et 081 = 4** : le contrat de fibre N. **082 = 0, 083 = 0.**
6. **092 = 4 et 093 = 2** : ne pas inverser M1 et M2. **091 = 0.**
7. **089 = 18, 090 = 0.**
8. **Recondition original M1 = NO.**
9. **094 = 0. 095 = 2.00.**
10. **087 = 250, 088 = 150, 096 = 800.**
11. **073 = N, 074 = G** : ni F, ni H.
12. **101 = 0.00.**
13. **103 = 0, 102 = 0, 097 = 0, 098 = 0** : aucun financement.
14. **105 = 200.**
15. **078 = 450 et 079 = 150.**
16. **121 à 124 saisies** : {V['121']}, {V['122']}, {V['123']}, {V['124']}.
17. **131 à 135 = 0.**
18. Une deuxième personne relit les valeurs à l'écran. Après le dépôt, exporter les décisions dans `DECISION/P4/DECISION_P4_OFFICIAL.XLS`.

## 4. Ce que ces décisions devraient donner

| | Demande −20 % | Demande −10 % | Central | P3 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | {sq(tb, 'ATO')} | {sq(b, 'ATO')} | {sq(c, 'ATO')} | 506 |
| Ventes A-MR, KU | {sq(tb, 'AMR')} | {sq(b, 'AMR')} | {sq(c, 'AMR')} | 160 |
| Ventes B-TO, KU | {sq(tb, 'BTO')} | {sq(b, 'BTO')} | {sq(c, 'BTO')} | 242 |
| Ventes B-MR, KU | {sq(tb, 'BMR')} | {sq(b, 'BMR')} | {sq(c, 'BMR')} | 328 |
| **Chiffre d'affaires, K€** | {f(tb['sales'])} | {f(b['sales'])} | **{f(c['sales'])}** | 24 435 |
| **Résultat opérationnel, K€** | {f(tb['op'])} | {f(b['op'])} | **{f(c['op'])}** | 3 540 |
| **Résultat net, K€** | {f(tb['net_result'])} | {f(b['net_result'])} | **{f(c['net_result'])}** | 1 969 |
| **Trésorerie de fin, K€** | {f(tb['cash_end'])} | {f(b['cash_end'])} | **{f(c['cash_end'])}** | 24 |
| Stock fin A-TO / A-MR / B-TO / B-MR, KU | {su(tb)} | {su(b)} | {su(c)} | 20 / 0 / 0 / 0 |
| Valeur du stock, K€ | {f(tb['stock_value'])} | {f(b['stock_value'])} | {f(c['stock_value'])} | 3 052 |
| Fibre N / fibre S en fin de période, KU | {f(c['N'])} / {f(c['S'])} | {f(c['N'])} / {f(c['S'])} | {f(c['N'])} / {f(c['S'])} | 1 445 / 1 962 |
| Indice R&D estimé | {fr(c['rd_index'][0])} à {fr(c['rd_index'][1])} | {fr(c['rd_index'][0])} à {fr(c['rd_index'][1])} | {fr(c['rd_index'][0])} à {fr(c['rd_index'][1])} | 47,58 |

Il n'y a pas de scénario haut : au scénario central, tout ce qui est produit est vendu.

**Hypothèses de ventes.** Saison : A au quatrième trimestre = 1,25 fois le troisième (trois ans d'historique [§1.2.2.1 p.12]) ; B-TO = 0,72 fois et B-MR = 0,89 fois le troisième (imports de l'historique [`AI_CONTEXT/DATA/history_market_competition.md`]). Effet des prix : 5 % de volume par point de prix en traditionnel, 7 % en grande surface (ordres de grandeur tirés des écarts entre firmes en P1 à P3, pas des élasticités données par le jeu). Quota d'imports gelé à 20 % [Telex P4, TX49].

**Pourquoi le résultat est sous celui de P3.** Calcul : P3 a vendu 250 KU de stock et 1 235 KU en tout, contre 957 KU disponibles en P4 ; la reprise de congés payés allégeait la charge de personnel de P3 d'environ 0,9 M€ ; la fibre N du nouveau contrat relève le coût moyen du stock de 0,98 à {fr(c['n_cost'])} € l'unité ; s'y ajoutent les 2 % de salaires et 75 K€ de budgets RSE.

- Heures supplémentaires : {fr(c['ot'])} % à 96 % de présence (9,7 % à 96,3 % comme en P3 ; 11,2 % à 95 %). Chômage technique : {round(c['unemp'])} ouvriers, 5 % de l'effectif.
- Impôt compté à 34 %, comme en P1, P2 et P3.
- Coût de production calculé : A-TO {fr(c['ucost']['ATO'])} €, A-MR {fr(c['ucost']['AMR'])} €, B-TO {fr(c['ucost']['BTO'])} €, B-MR {fr(c['ucost']['BMR'])} € (12,66, 11,71, 13,85 et 13,47 € en P3).

## 5. Alertes

- **Chiffre d'affaires et résultat net seront sous ceux de P3** : environ {f(c['sales'])} K€ et {f(c['net_result'])} K€ au central, contre 24 435 et 1 969. L'objectif de croissance n'est pas tenu ce trimestre ; la capacité commandée et le produit C doivent le rétablir en P5.
- **Étude H non prise** (choix de l'équipe [N33]). Le calcul lui donnait un résultat opérationnel de {f(withH['op'])} K€ en P4 au lieu de {f(c['op'])}, avec 132 ouvriers sans poste. Elle peut se rediscuter en D5 : les machines neuves donneront alors un poste aux 100 ouvriers libérés. Son prix de P5 et le maintien de l'offre ne sont pas connus [U94].
- **Le contrat de fibre N coûte environ {f(nocontract['op'] - c['op'])} K€ de résultat opérationnel en P4** (coût moyen du stock). Sans lui, le résultat net central serait de {f(nocontract['net_result'])} K€. En échange, le prix est fixé à 1,482 € jusqu'en P7.
- **Machines M2 commandées avant l'autorisation.** L'indice estimé ({fr(c['rd_index'][0])} à {fr(c['rd_index'][1])}) repose sur trois observations ; une partie de la dépense peut être perdue [U04]. Si l'indice finit sous 50, les deux M2 attendent un trimestre.
- **Trésorerie de fin : environ {f(c['cash_end'])} K€**, au-dessus des 500 K€ visés. C'est voulu : la P5 paiera 2 376 K€ de machines et 8 136 K€ de fibre (5 513 du nouveau contrat, 2 623 de l'ancien), et le plafond d'escompte de P5 est en renégociation [MirageNews P4 p.2]. L'excédent est placé d'office en bons de caisse [§5.3.1 p.53].
- **{round(c['unemp'])} ouvriers sans poste** en P4 (5 %), payés à 50 % [§4.4.1.2 p.41-42]. Ils auront un poste en P5 sur les lignes neuves.
- **P5** : environ 105 embauches pour servir 6 lignes de plus ; commande de fibre S (il en restera {f(c['S'])} KU) ; prix et qualité de C à fixer ; la firme 4 le vend 56,00 € en traditionnel et 51,52 € net en grande surface.
- **B-MR à 51 KU** : la demande estimée est de 229 KU. Le couple est presque à l'arrêt un trimestre ; à 20 % d'heures supplémentaires, il aurait 136 KU, pour {f(c['op'] - ot20['op'])} K€ de résultat opérationnel en moins.
- **Demande.** Si elle est 10 % sous l'estimation, le chiffre d'affaires est de {f(b['sales'])} K€ et le résultat net de {f(b['net_result'])} K€ ; l'invendu de A-TO ({b['stock_u']['ATO']} KU) se vendra en P5, pic de saison de A.
- **Firme 4** : 920 ouvriers, A-TO à 19,40 €, produit C depuis P3, 25,65 % du marché.
- **Écarts de qualité** : 70 points entre A-TO et A-MR, 20 points entre B-TO et B-MR. Le manuel en autorise 10 [§3.2.2.2 p.27-28] ; le logiciel l'accepte et les concurrents le font [U74, U86]. Choix de l'équipe [N14, N29].

## 6. Contre les conseils du professeur

| Conseil | Ce que fait D4 |
|---|---|
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 18 lignes à 110 %, pas d'heures supplémentaires au-delà de 10 % |
| A2 : coût de revient | Suivi : coûts par produit de P3 lus, recalculés pour P4 |
| A3 : fonds de roulement | Le stock de fibre remonte ({f(c['stock_value'])} K€ en fin de P4) : c'est la première livraison du contrat |
| A4, A10 : nouvelles machines, améliorer les machines | Suivi : 4 M1 et 2 M2 commandées |
| A5 : cohérence des canaux, ne pas changer de stratégie | Quatre couples maintenus. Première hausse de prix depuis P0 |
| A7 : études qui améliorent la production, contrats d'avance | Contrat de fibre N sur quatre périodes : suivi. Étude H (qui améliore la production) : non prise, choix de l'équipe |
| A8 : masse salariale | Elle monte de 2 % |
| A9 : le cash ; long terme pour l'investissement | Aucun découvert, aucun emprunt : les machines seront payées par la trésorerie de P4. Écart possible : pas d'emprunt long pour un investissement de 1 980 K€ |
| A0 : RSE | Suivi : budgets 087 et 088 relevés, salaires, aucun saisonnier |
| N6 : pas de tour sacrifié | Respecté |
| N24, N27 : croissance à chaque période, trésorerie vers 500 K€ | **Non tenu en P4** pour le chiffre d'affaires, le résultat net et la trésorerie : voir les alertes |

## 7. Engagements pris par ces décisions

- Contrat de fibre N : 3 100 KU livrés en P4, P5, P6 et P7 à 1,482 €, soit 4 594 K€ hors taxe par trimestre.
- 4 machines M1 et 2 machines M2 : 1 980 K€ hors taxe à payer en P5 ; elles ne se revendent pas [§3.4.4 p.34].
- +2 % de pouvoir d'achat, acquis.
- Prix catalogue relevés : revenir en arrière serait une politique de prix irrégulière [§2.2.6 p.21-22].
- 800 K€ de R&D, amortis sur 16 trimestres.
- Dividende de 200 K€.

## 8. Ce qui est prévu pour la P5 (D5, jeudi 17:30)

- Lire l'indice R&D et l'autorisation de produire C. Si oui : prix, qualité, production et promotion de C ; 090 = 2.
- 089 = 22 lignes M1. Embauches pour les lignes neuves.
- Commande de fibre S ; complément de fibre N si le produit C en demande.
- Étude H : à rediscuter.
- Plafonds d'emprunt et d'escompte de P5 ; taux d'impôt de l'année 2.
- Ne pas ressaisir 080 et 081.
"""
io.open("DECISION/P4/DECISION_FINAL_OFFICIAL.md", "w", encoding="utf-8", newline="\n").write(HEAD + "\n\n".join(tables) + TAIL)
print("ecrit :", n_rows, "lignes,", changed, "changent")
for lab, r in R.items():
    print(lab, "CA", r["sales"], "RO", r["op"], "RN", r["net_result"], "treso", r["cash_end"], "ventes", r["q"], "stock", r["stock_u"])
print("121-124:", V["121"], V["122"], V["123"], V["124"], "| HS", c["ot"], "chom", c["unemp"], "N", c["N"], "S", c["S"], "coutN", c["n_cost"], "| sans contrat RN", nocontract["net_result"], "| avec H RO", withH["op"], "| HS20 RO", ot20["op"])
