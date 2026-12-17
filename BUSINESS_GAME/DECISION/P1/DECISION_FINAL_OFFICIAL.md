# Decisions Firm 5 — P1 (vrai jeu, D1) — DÉCISION OFFICIELLE, TELLE QUE SAISIE

- Univers 33, équipe 05, firme 5
- Tour : **D1, première vraie décision**, déposée le 16/12/2026 (dépôt de 17:30). Le jeu est reparti de la période 0 [U26]
- **Source des valeurs : l'export du jeu** `DECISION_P1_OFFICIAL.XLS`, dans ce dossier (« DECISIONS Firm 5 », édité le 16/12/2026 à 21:03:45). En cas d'écart avec ce fichier, c'est l'export qui fait foi
- Mis à jour le 16/12/2026 à 21:50. Ce fichier remplace la version préparée à 17:15, qui reste dans l'historique git. **Trois lignes saisies diffèrent de cette version : 025, 121 et 122** (section 3)
- Les **82 lignes** de l'export sont reprises une par une, dans l'ordre de l'export, sans regroupement. L'écran de saisie de P1 en montrait 65 [U17] ; les 17 autres portent la mention « hors écran P1 »
- Résultat obtenu : `RESULTAT/P1/RESULTAT_P1_OFFICIAL.XLS`. Analyse : `RESULTAT/P1/ANALYSE_P1_REEL.md`

Les références [U..] renvoient à `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] à `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] au manuel. L'export affiche `-N-` pour NO : la colonne P1 écrit NO.

## 1. Le plan en une page

| Produit-canal | Rôle | Production | Prix | Qualité |
|---|---|---:|---|---:|
| A-TO (traditionnel) | Cœur de l'activité | 485 KU | 20,60 €, le prix de P0 | 100 |
| A-MR (grande surface) | Lancement | 100 KU | 17,51 € net (catalogue 20,60 €, remise 15 %) | **20** |
| B-TO (traditionnel) | Non lancé : spécialisation sur A | 0 | — | — |
| B-MR (grande surface) | Aucune production. Écoulement du stock de 435 KU | 0 | Catalogue 22,40 €, remise 15,2 % | 50 |
| C-TO, C-MR | Non lancés : indice R&D inférieur à 50 | 0 | — | — |

Les 18 lignes M1 ont produit 585 KU : 485 KU de A-TO et 100 KU de A-MR.

Deux rappels sur le portefeuille :

- **Le stock de B est un stock de grande surface.** Il ne peut pas être vendu en traditionnel : un produit fabriqué pour un canal ne se vend que sur ce canal [§1.3.1 p.12-13].
- **Pas de B-TO.** Il n'existe aucun stock de B en traditionnel : en vendre obligerait à en produire. L'équipe a choisi la spécialisation sur A [N9].

## 2. Les 82 lignes, telles que saisies


### PRODUCT A (11 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 011 | A TO Cat. Price (E/Unity) | 20.60 | **20.60** | Prix de P0. Au niveau de la moyenne des concurrents dans les deux essais (20,63 à 20,85 €) |
| 012 | Promotion (E/Unity) | 0.30 | **0.30** | Inchangée par rapport à P0 |
| 013 | Production (KU) | 420 | **485** | 690 KU de ventes prévues + 222 KU de stock final visé − 427 KU de stock initial |
| 014 | Produced Quality (%) | 100 | **100** | 100 % de fibre naturelle N |
| 015 | Recy. Packaging(Y/N) | NO | **YES** | RSE, et environ +5 % de ventes observé à l'essai DE1 |
| 021 | A MR Cat. Price (E/Unity) | 0.00 | **20.60** | Égal au prix catalogue de A-TO [§2.2.1 p.20] |
| 022 | Rebate MR (%) | 0.00 | **15.00** | Prix net 17,51 €. Les concurrents étaient entre 16,80 et 18,90 € net à l'essai DE2 |
| 023 | Promotion (E/Unity) | 0.00 | **0.50** | Niveau des concurrents à l'essai (0,45 à 0,55 €) |
| 024 | Production (KU) | 0 | **100** | Lancement : la demande est réduite le premier trimestre [§2.5 p.23] |
| 025 | Produced Quality (%) | 0 | **20** | **Saisi : 20. Le fichier préparé à 17:15 indiquait 90** (écart de 10 points au plus avec A-TO [§3.2.2.2 p.27-28], choix N10). La raison du changement à la saisie n'est pas enregistrée. Effet : 1 unité de N et 4 unités de S par produit |
| 026 | Recy. Packaging(Y/N) | NO | **YES** | RSE : le poids de l'emballage recyclé dépend du nombre de produits-canaux couverts [U03] |

### PRODUCT B (11 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 031 | B TO Cat. Price (E/Unity) | 0.00 | **0.00** | B-TO non lancé : spécialisation sur A [N9] |
| 032 | Promotion (E/UnitY) | 0.00 | **0.00** | B-TO non lancé [N9] |
| 033 | Production (KU) | 0 | **0** | Aucune production de B-TO [N9] |
| 034 | Produced Quality (%) | 0 | **0** | B-TO non lancé [N9] |
| 035 | Recy. Packaging(Y/N) | NO | **NO** | B-TO non lancé [N9] |
| 041 | B MR Cat. Price (E/Unity) | 22.40 | **22.40** | Inchangé par rapport à P0 |
| 042 | Rebate MR (%) | 7.00 | **15.20** | Prix net visé 19,00 €, environ 5 % sous les concurrents de l'essai DE2 (19,95 €). Prix net affiché au résultat : 18,77 € |
| 043 | Promotion (E/Unity) | 0.80 | **0.90** | 0,80 € en P0. Niveau des concurrents à l'essai (0,60 à 1,00 €) |
| 044 | Production (KU) | 120 | **0** | Aucune production : 435 KU en stock à écouler [N8] |
| 045 | Produced Quality (%) | 50 | **50** | Inchangée par rapport à P0 |
| 046 | Recy. Packaging(Y/N) | NO | **YES** | RSE [U03] |

### PRODUCT C (11 lignes, hors écran de saisie de P1)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 051 | C TO Cat. Price (E/Unity) | 0.00 | **0.00** | Produit C non lancé : il faut un indice R&D supérieur à 50 [U05]. Hors écran P1 |
| 052 | Promotion (E/Unity) | 0.00 | **0.00** | Produit C non lancé [U05]. Hors écran P1 |
| 053 | Production (KU) | 0 | **0** | Produit C non lancé [U05]. Hors écran P1 |
| 054 | Produced Quality (%) | 0 | **0** | Produit C non lancé [U05]. Hors écran P1 |
| 055 | Recy. Packaging(Y/N) | NO | **NO** | Produit C non lancé [U05]. Hors écran P1 |
| 061 | C MR Cat. Price (E/Unity) | 0.00 | **0.00** | Produit C non lancé [U05]. Hors écran P1 |
| 062 | Rebate MR (%) | 0.00 | **0.00** | Produit C non lancé [U05]. Hors écran P1 |
| 063 | Promotion (E/Unity) | 0.00 | **0.00** | Produit C non lancé [U05]. Hors écran P1 |
| 064 | Production (KU) | 0 | **0** | Produit C non lancé [U05]. Hors écran P1 |
| 065 | Produced Quality (%) | 0 | **0** | Produit C non lancé [U05]. Hors écran P1 |
| 066 | Recy. Packaging(Y/N) | NO | **NO** | Produit C non lancé [U05]. Hors écran P1 |

### MARKETING (8 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | 35 | **35** | Inchangé par rapport à P0 |
| 072 | Commission (% Sales) | 0.50 | **0.50** | Inchangée par rapport à P0 |
| 073 | Coded Studies (A..D) or N | ABC | **D** | Étude D : ce qui pèse dans l'achat (prix, promotion, qualité, publicité). A, B et C abandonnées |
| 074 | Coded Studies (E..H) or N | N | **FG** | F : 596 K€ une seule fois, environ 235 K€ d'économie par trimestre [§7.2.6 p.75]. G : étude de marché [N4] |
| 075 | Nb. of Salesmen M.R. | 12 | **12** | Inchangé. Ils vendent A-MR et B-MR |
| 076 | Quaterly bonus(E/Salesm.) | 600 | **600** | Inchangée par rapport à P0 |
| 078 | Advertising TO (K€) | 400 | **400** | Inchangée par rapport à P0 |
| 079 | Advertising MR (K€) | 0 | **0** | Aucune publicité en grande surface, comme en P0 |

### SUPPLY & MAINTENANCE (5 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | 0 | **2100** | Quantité par période. 1,041 € l'unité, contre 1,54 à 1,97 € aux tarifs suivants de l'essai |
| 081 | Contract Duration 1 to 4 | 0 | **4** | Quatre périodes : livraisons de P1 à P4 |
| 082 | Raw Mat. S order (KU/per) | 0 | **0** | Aucun achat de S : 5 708 KU disponibles après la livraison de P1 |
| 083 | Contract Duration 1 to 4 | 0 | **0** | Aucun contrat de S |
| 086 | Maintenance (Y/N) | YES | **YES** | Sans entretien, chaque machine perd 5 % de capacité par trimestre [U15] |

### PRODUCTION (8 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | 17 | **18** | Les 18 lignes, pour produire 585 KU. **L'écran a accepté 18** |
| 090 | Nb of active Mach. M2 (U) | 0 | **0** | Aucune machine M2 |
| 091 | Old Machines M1 sold (U) | 0 | **0** | Aucune vente : prix d'occasion de 5 k€ en P1 [U07] |
| 092 | Machines M1 to buy (U) | 0 | **0** | Aucun achat : 550 K€ la machine en P1 [U14] |
| 093 | Machines M2 to buy (U) | 0 | **0** | Aucun achat : le produit C n'est pas lancé |
| — | Recondition original M1 | NO | **NO** | Non demandé en P1. Envisagé pour P2 |
| 094 | Hiring/Dism. workers (U) | 0 | **0** | Ni embauche ni licenciement |
| 095 | Variat. Purch. Power (%) | 2.00 | **0.00** | Les salaires suivent déjà l'inflation [§4.2.1 p.40] |

### CSR (4 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 087 | Recycling Budget (KE) | 0 | **100** | Indicateur « recyclage » le plus faible dans les deux essais (42 puis 35) |
| 088 | Adapted facilities (KE) | 0 | **75** | Indicateur « accessibilité » à 64 avec 75 K€ à l'essai DE1 |
| 096 | Research and Develop.(KE) | 0 | **200** | Choix de l'équipe [N8] |
| — | Apply for EcoCert Label (Y/N) | NO | **NO** | Ligne sans numéro de l'export, hors écran P1. Non demandé. Conditions et effet du label non documentés [U19, U34] |

### FINANCES & STK MKT (12 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 097 | Long Term Loan (KE) | 0 | **2500** | Reçu en P2. Prévu pour le reconditionnement et la R&D |
| 098 | Nb of quarters 2 to 8 | 0 | **8** | Durée maximale |
| 101 | Social Effort (%) | 0.00 | **0.50** | RSE. Ne peut pas être réduit ensuite [§4.3.2 p.41] |
| 102 | Short Term Loan (KE) | 0 | **3500** | Besoin en fonds de roulement [A9]. Plafond de P1 : 8 921 K€ |
| 103 | Invoic.Fact.To BanK (KE) | 0 | **6000** | Sous 50 % du chiffre d'affaires dans tous les scénarios [§5.2.2.2.1 p.49] |
| 104 | Commercial Discount (%) | 7.50 | **0.00** | Fin de l'escompte accordé aux clients (7,50 % en P0) |
| 105 | Dividends (KE) | 200 | **0** | Aucun dividende (200 K€ en P0) |
| 106 | Early repay./LT Loan(Y/N) | NO | **NO** | Aucun remboursement anticipé |
| 107 | Nb new shares issued (KU) | 0 | **0** | Augmentation de capital interdite de P1 à P3 [U12] |
| 108 | Offered Price N.S. (E) | 0.00 | **0.00** | Augmentation de capital interdite de P1 à P3 [U12] |
| 109 | No Firm to buy | 0 | **0** | Ligne de l'export, hors écran P1. Aucune offre d'achat : règles non annoncées (conférence du vendredi 9:00) |
| 110 | Offered Price (E) | 0.00 | **0.00** | Ligne de l'export, hors écran P1. Aucune offre d'achat |

### FORECASTS (4 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 121 | Sales Forecast (WT) (KE) | 0 | **21000** | **Saisi : 21000. Le fichier préparé à 17:15 indiquait 20100.** Réalisé : 18 362 K€ |
| 122 | Result Forecast (KE) | 0 | **400** | **Saisi : 400. Le fichier préparé à 17:15 indiquait 410.** Réalisé : 287 K€ |
| 123 | Cash In Forecast (KE) | 0 | **19700** | Connu d'avance : 10 204 + 6 000 + 3 500 |
| 124 | Cash Out Forecast (KE) | 0 | **18800** | Scénario central du calcul de 17:18 |

### PURCHASE OR SALE OF STOCKS (8 lignes)

| N° | Libellé de l'export | P0 | **P1 saisi** | Raison ou remarque |
|---|---|---:|---:|---|
| 131 | Purch/Sale Shares F1 (Nb) | 0 | **0** | Achats et ventes d'actions interdits en P1 et P2 [U11] |
| 132 | Purch/Sale Shares F2 (Nb) | 0 | **0** | Interdit en P1 et P2 [U11] |
| 133 | Purch/Sale Shares F3 (Nb) | 0 | **0** | Interdit en P1 et P2 [U11] |
| 134 | Purch/Sale Shares F4 (Nb) | 0 | **0** | Interdit en P1 et P2 [U11] |
| 135 | Purch/Sale Shares F5 (Nb) | 0 | **0** | Notre propre action [U16]. Interdit en P1 et P2 [U11] |
| 136 | Purch/Sale Shares F6 (Nb) | 0 | **0** | Ligne de l'export, hors écran P1. L'univers compte 5 firmes : sans objet |
| 137 | Purch/Sale Shares F7 (Nb) | 0 | **0** | Ligne de l'export, hors écran P1. L'univers compte 5 firmes : sans objet |
| 138 | Purch/Sale Shares F8 (Nb) | 0 | **0** | Ligne de l'export, hors écran P1. L'univers compte 5 firmes : sans objet |

Contrôle du nombre de lignes : 11 + 11 + 11 + 8 + 5 + 8 + 4 + 12 + 4 + 8 = **82**.

## 3. Écarts entre le jeu préparé à 17:15 et la saisie

| N° | Libellé | Préparé à 17:15 | **Saisi** | Ce que cela change |
|---|---|---:|---:|---|
| 025 | A MR Produced Quality (%) | 90 | **20** | A-MR a consommé 100 KU de N et 400 KU de S, au lieu de 450 et 50. Stock de fin : N 4 134 KU (3 784 prévus), S 5 308 KU (5 658 prévus). Coût de production unitaire de A-MR : 13,39 € au lieu de 13,98 € (calcul). L'écart de qualité avec A-TO est de 80 points : le manuel en interdit plus de 10 sous la même marque [§3.2.2.2 p.27-28], le logiciel l'a accepté [U35] |
| 121 | Sales Forecast (WT) (KE) | 20100 | **21000** | Aucun usage observé de cette prévision [U22]. Réalisé : 18 362 K€ |
| 122 | Result Forecast (KE) | 410 | **400** | Aucun usage observé de cette prévision [U22]. Réalisé : 287 K€ |

Les 79 autres lignes sont saisies comme préparé. Deux points que le fichier de 17:15 laissait ouverts sont tranchés par l'export : **089 = 18 a été accepté**, et **073 = D, 074 = FG** sont bien enregistrés.

À confirmer par l'équipe : la valeur 20 en ligne 025 est-elle un choix (dans ce cas la règle « le manuel prévaut » [N10] ne s'applique plus à la qualité de A-MR) ou une erreur de saisie ? La réponse décide de la ligne 025 de D2.

## 4. Ce que ces décisions ont donné

Scénarios : calcul du 16/12 à 17:18 avec `STRATEGY_REVIEW/_build/p1_real_calc.py`, fait avec 025 = 90. Réalisé : export `RESULTAT/P1/RESULTAT_P1_OFFICIAL.XLS`.

| | Scénario bas | Central | Haut | **Réalisé** |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 616 | 690 | 720 | **666** |
| Ventes A-MR, KU | 50 | 90 | 100 | **92** |
| Ventes B-MR, KU | 116 | 230 | 268 | **161** |
| Chiffre d'affaires, K€ | 15 743 | 20 056 | 21 533 | **18 362** |
| Résultat opérationnel, K€ | 451 | 1 331 | 1 635 | **1 052** |
| Résultat net, K€ | −166 | 414 | 591 | **287** |
| Trésorerie de fin, K€ | 1 528 | 946 | 722 | **1 202** |
| Stock fin A-TO / A-MR / B-MR, KU | 296 / 50 / 319 | 222 / 10 / 205 | 192 / 0 / 167 | **246 / 8 / 273** |

Pour mémoire, l'essai DE1 avait donné : chiffre d'affaires 12 842, résultat opérationnel −35, résultat net −618.

Le modèle, relancé avec les ventes réelles et 025 = 20, donne un résultat opérationnel de 1 066 K€ pour 1 052 réalisés, une valeur de stock de 14 630 K€ pour 14 630, et des coûts unitaires de 14,07 € et 13,39 € pour 14,07 € et 13,39 € (calcul).

## 5. Engagements pris par ces décisions

- Contrat de fibre N : 2 100 KU par période de P1 à P4 à 1,041 €, soit 8 744 K€ sur quatre trimestres.
- Étude F : 596 K€, une seule fois. Elle ne se recommande pas.
- Emprunt long terme : 2 500 K€ sur 8 périodes, reçu en P2.
- Court terme de 3 500 K€ à rembourser en P2, et 6 000 K€ d'effets escomptés qui ne seront pas encaissés en P2.
- Effort social : 0,5 % de la masse salariale, non réductible.
- Un nouveau couple produit-canal, A-MR, lancé à la qualité 20. Changer cette qualité de plus de 10 points fait vendre le stock existant par un soldeur [§3.2.2.3 p.28] : il reste 8 236 unités de A-MR en stock, pour 110 K€.

## 6. Suite

Ce qui est à décider pour D2 est dans `ETAT_ACTUEL.md` (section 5) et dans `DECISION/P2/ANALYSE_DOCUMENTS_P2.md`.
