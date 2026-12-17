# Decisions Firm 5 — P2 (vrai jeu, D2) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D2, deuxième vraie décision**, à déposer le jeudi 17/12/2026 à 10:30
- Préparé le 16/12/2026 à 22:40, après lecture des résultats complets de la vraie P1 (`RESULTAT/P1/RESULTAT_P1_COMPLET.pdf`) et des documents du trimestre 2
- **Révisé le 16/12/2026 à 23:10**, après lecture des documents de la période 3 reçus en avance (`AI_CONTEXT/GAME_LOG/P3.md`) : **lancement de B-TO et salaires +1 %**, pour préparer la P3. Dix lignes changent par rapport à la version de 22:40 : 013, 024, 031, 032, 033, 034, 035, 041, 042, 095, plus 103 et les prévisions 121 à 124 (section 9)
- Complété le 16/12/2026 à 23:20, sans changer aucune des 82 valeurs : **variante prête si l'animateur donne le prix du reconditionnement** (section 10) et **arbitrage sur la fibre N** (section 11)
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** L'écran de saisie de P2 en montre 65 ; les 17 autres portent la mention « hors écran » et il n'y a rien à saisir pour elles. La colonne P1 est relue dans l'export `DECISION/P1/DECISION_P1_OFFICIAL.XLS`. Les lignes qui changent par rapport à P1 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/p2_real_calc.py`. Ce modèle retombe à 3 K€ près sur la vraie P1 et à 2 K€ près sur l'essai DE2, qui est une période 2. Les ventes sont des scénarios, pas des prévisions du jeu. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

## 1. Le plan en une page

Objectifs donnés par l'équipe [N13] : faire monter ensemble le résultat net, le chiffre d'affaires, l'indicateur RSE et l'indice R&D, finir entre 500 et 1 000 K€ de trésorerie, verser un petit dividende.

| Produit-canal | Rôle en P2 | Production | Prix | Qualité |
|---|---|---:|---|---:|
| A-TO | Cœur. Prix tenu, saison basse | 440 KU | 20,60 € | 100 |
| A-MR | Montée en volume après le lancement | 170 KU | 17,51 € net, 17,30 € au-delà de 100 KU | **30** |
| **B-TO** | **Lancement**, pour vendre à plein en P3, haute saison de B | **50 KU** | **21,00 €** | **50** |
| B-MR | Vente du stock de 273 KU en haute saison | 0 | 19,05 € net au-delà de 200 KU | 50 |
| C-TO, C-MR | Non autorisés | 0 | — | — |

Ce qui change par rapport à P1 :

| Sujet | P1 | P2 | Pourquoi |
|---|---|---|---|
| **B en traditionnel** | Absent | **Lancé : 50 KU à 21,00 €** | B est contre-saisonnier : il vend quand A est au creux. Le lancer en P2 fait passer le trimestre de lancement avant la P3 [N19] |
| Prix catalogue de B | 22,40 € | 21,00 € | Un seul prix catalogue par produit. La remise de B-MR passe de 15,2 % à 7,3 % : son prix net reste à 19,05 € |
| **Salaires** | Inflation seule | **+1 % de pouvoir d'achat** | Salaire ouvrier le plus bas des cinq firmes ; mouvements sociaux annoncés pour P3 [N19] |
| Qualité de A-MR | 20 | 30 | Remontée de 10 points par période, sans braderie [N14] |
| Ouvriers | 540, avec 7,2 % de saisonniers | 580, presque sans saisonniers | Moins cher que des saisonniers à 150 %, et composante RSE des ressources humaines [N17] |
| R&D | 200 K€ | 1 000 K€ | Viser l'autorisation de produire C [N15] |
| Budgets RSE | 100 et 75 K€ | 150 et 100 K€ | Les deux composantes pilotées par un budget |
| Promotion de B-MR | 0,90 € | 0,60 € | La promotion pèse peu en MR (étude D) |
| Publicité MR | 0 | 60 K€ | 2e critère d'achat en MR (étude D) |
| Études | D, F, G | B, G | F ne s'achète qu'une fois ; D est connue |
| Financement | 3 500 de court terme, 6 000 d'escompte | 4 300 d'escompte | Le besoin baisse : 2 500 K€ d'emprunt long arrivent |
| Dividende | 0 | 100 K€ | Objectif de l'équipe [N13] |

## 2. Les 82 lignes


### PRODUCT A (11 lignes)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 011 | A TO Cat. Price (E/Unity) | oui | 20.60 | **20.60** | Prix tenu depuis P0 [N5, N7]. En P1 : F4 à 19,40, F3 à 20,80, F1 et F2 à 21,30 ; nous sommes 2e en volume avec 17,6 % du marché. Le prix est le premier critère en TO (étude D) |
| 012 | Promotion (E/Unity) | oui | 0.30 | **0.30** | Inchangée. La promotion est le critère le moins important en TO (0,29 dans l'étude D) |
| 013 | Production (KU) | oui | 485 | **440** ● | Stock de 246 KU + 440 KU = 686 KU pour 573 KU de ventes au scénario central (666 KU en P1 × 0,86 de saison). Reste environ 113 KU pour P3, trimestre des congés |
| 014 | Produced Quality (%) | oui | 100 | **100** | 100 % de fibre N. La qualité est le 2e critère en TO (0,71 dans l'étude D) |
| 015 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE. Redevance : 2 % du prix catalogue par unité vendue [U52] |
| 021 | A MR Cat. Price (E/Unity) | oui | 20.60 | **20.60** | Égal au prix catalogue de A-TO [§2.2.1 p.20] |
| 022 | Rebate MR (%) | oui | 15.00 | **15.00** | Inchangée. Net 17,51 €, et 17,30 € au-delà de 100 KU vendus (un point de remise automatique [U36]). En P1 : F4 à 16,88, imports à 16,92, F3 à 17,82, F1 à 19,17 |
| 023 | Promotion (E/Unity) | oui | 0.50 | **0.50** | Inchangée. Concurrents entre 0,30 et 0,55 en P1 |
| 024 | Production (KU) | oui | 100 | **170** ● | Fin de l'effet de lancement, qui divise la demande par deux le premier trimestre [§2.5 p.23] : 92 KU en P1 × 2 × 0,86 de saison, soit environ 160 KU. Stock 8 KU + 170 KU |
| 025 | Produced Quality (%) | oui | 20 | **30** ● | **Choix de l'équipe [N14] : +10 points par période.** Une variation de 10 points exactement ne déclenche pas de braderie [§3.2.2.3 p.28]. 1,5 unité de N et 3,5 unités de S par produit. La qualité pèse 0,25 en MR (étude D) |
| 026 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE : le poids de l'emballage recyclé dépend du nombre de produits-canaux couverts [U03] |

### PRODUCT B (11 lignes)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 031 | B TO Cat. Price (E/Unity) | oui | 0.00 | **21.00** ● | **Lancement de B-TO, choix de l'équipe [N19].** En P1 : F4 à 20,40, F2 à 20,50, imports à 20,65, F3 à 21,70. Doit être égal au prix catalogue de B-MR (041) [§2.2.1 p.20] |
| 032 | Promotion (E/UnitY) | oui | 0.00 | **0.45** ● | Niveau des trois firmes présentes en P1 (0,40 à 0,50) |
| 033 | Production (KU) | oui | 0 | **50** ● | Trimestre de lancement : demande divisée par deux [§2.5 p.23]. Environ 40 KU attendus (hypothèse) ; le reste sert la P3, haute saison de B [§1.3.2.1 p.13] |
| 034 | Produced Quality (%) | oui | 0 | **50** ● | Même qualité que le stock de B-MR : pas plus de 10 points d'écart entre deux produits de même nature [§3.2.2.2 p.27-28]. 3,5 unités de N et 3,5 unités de S par produit |
| 035 | Recy. Packaging(Y/N) | oui | NO | **YES** ● | RSE : un quatrième couple couvert par l'emballage recyclé [U03] |
| 041 | B MR Cat. Price (E/Unity) | oui | 22.40 | **21.00** ● | **22,40 en P1. Ramené à 21,00 pour être égal au prix de B-TO (031)** : un même produit a un seul prix catalogue [§2.2.1 p.20]. Le prix net de B-MR ne change pas : voir 042 |
| 042 | Rebate MR (%) | oui | 15.20 | **7.30** ● | Net 19,05 € avec deux points de remise automatique au-delà de 200 KU [U36] (18,77 € en P1). C'est le même prix net qu'avec 22,40 € et 13 %. Le 2e trimestre est la haute saison de B. En P1 : F3 à 18,90, F4 à 18,97, F2 à 19,27, F1 à 20,18 |
| 043 | Promotion (E/Unity) | oui | 0.90 | **0.60** ● | 0,90 en P1. La promotion pèse 0,25 en MR (étude D) ; concurrents entre 0,40 et 0,80. Économie d'environ 80 K€ sur 273 KU |
| 044 | Production (KU) | oui | 0 | **0** | Aucune production de B-MR [N8]. Les 273 KU en stock sont à vendre ce trimestre |
| 045 | Produced Quality (%) | oui | 50 | **50** | Inchangée : c'est la qualité du stock |
| 046 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT C (11 lignes, absentes de l'écran de saisie)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 051 | C TO Cat. Price (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 052 | Promotion (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 053 | Production (KU) | hors écran | 0 | **0** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 054 | Produced Quality (%) | hors écran | 0 | **0** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 055 | Recy. Packaging(Y/N) | hors écran | NO | **NO** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 061 | C MR Cat. Price (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 062 | Rebate MR (%) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 063 | Promotion (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 064 | Production (KU) | hors écran | 0 | **0** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 065 | Produced Quality (%) | hors écran | 0 | **0** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |
| 066 | Recy. Packaging(Y/N) | hors écran | NO | **NO** | Produit C non autorisé : indice R&D à 11,83, il faut plus de 50 [U05, U53] |

### MARKETING (8 lignes)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | oui | 35 | **35** | Inchangé. Ils vendent maintenant A-TO et B-TO. Un vendeur recruté n'est opérationnel qu'au 3e mois [§2.1.3.1 p.19] |
| 072 | Commission (% Sales) | oui | 0.50 | **0.50** | Inchangée |
| 073 | Coded Studies (A..D) or N | oui | D | **B** ● | Étude B, une fois : qualité des produits des concurrents (10 K€ de P-3, soit environ 12 K€). La qualité est le 2e critère en TO, et l'étude éclaire la règle des 10 points entre TO et MR. Exception à A7, comme D et G. D n'est pas rachetée : ses résultats sont connus |
| 074 | Coded Studies (E..H) or N | oui | FG | **G** ● | Étude de marché à chaque période [N4]. **Ne jamais ressaisir F** : elle ne s'achète qu'une fois [§7.2.6 p.75] |
| 075 | Nb. of Salesmen M.R. | oui | 12 | **12** | Inchangé. Ils vendent A-MR et B-MR |
| 076 | Quaterly bonus(E/Salesm.) | oui | 600 | **600** | Inchangée : la prime se décide à chaque période [§2.1.2.3 p.19] |
| 078 | Advertising TO (K€) | oui | 400 | **400** | Inchangée. La publicité est le 4e critère en TO (0,43 dans l'étude D) ; elle sert aussi B-TO |
| 079 | Advertising MR (K€) | oui | 0 | **60** ● | **Nouveau.** La publicité est le 2e critère en MR (0,50 dans l'étude D) et nous étions à 0. Montant proche du ratio publicité / ventes du canal TO |

### SUPPLY & MAINTENANCE (5 lignes)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | oui | 2100 | **0** ● | **Ne rien saisir** : le contrat de P1 livre 2 100 KU à chaque période jusqu'en P4. Une nouvelle saisie s'ajouterait [§3.2.3.2 p.28]. **Arbitrage du 16/12 à 23:20 : pas de contrat supplémentaire en P2**, malgré la hausse annoncée [MirageNews P3 p.1]. Le tarif du jour est celui de fin de premier trimestre, le plus haut de l'année sept ans sur sept [§1.6.2 p.15-16] ; le contrat de l'année 2 est visé en P4 |
| 081 | Contract Duration 1 to 4 | oui | 4 | **0** ● | Aucun nouveau contrat de N |
| 082 | Raw Mat. S order (KU/per) | oui | 0 | **0** | Aucun achat de S : 5 308 KU en stock, prix en baisse [Telex P2, TX27] |
| 083 | Contract Duration 1 to 4 | oui | 0 | **0** | Aucun contrat de S |
| 086 | Maintenance (Y/N) | oui | YES | **YES** | Sans entretien, chaque machine perd 5 % de capacité par trimestre [§3.4.3.2 p.34] |

### PRODUCTION (8 lignes)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | oui | 18 | **18** | Les 18 lignes : capacité 585 KU à 94,8 % de présence, pour 660 KU demandés, soit environ 13 % d'heures supplémentaires |
| 090 | Nb of active Mach. M2 (U) | oui | 0 | **0** | Aucune machine M2 |
| 091 | Old Machines M1 sold (U) | oui | 0 | **0** | Aucune vente : 10 k€ pièce [Telex P2, TX23] pour 121,5 K€ de valeur comptable |
| 092 | Machines M1 to buy (U) | oui | 0 | **0** | Aucun achat de M1 : prix de P2 non publié [U47] |
| 093 | Machines M2 to buy (U) | oui | 0 | **0** | Aucun achat de M2 : le produit C n'est pas autorisé |
| — | Recondition original M1 | oui | NO | **NO** | **Choix de l'équipe [N16] : NO tant que le prix de P2 n'est pas connu** [U47]. Si l'animateur le donne avant le dépôt et qu'il ne dépasse pas 120 K€ par machine, passer à YES : voir la variante de la section 10 |
| 094 | Hiring/Dism. workers (U) | oui | 0 | **40** ● | **Choix de l'équipe [N17] : +40 permanents.** 580 ouvriers, soit 18 lignes presque sans saisonniers (0,6 % au lieu de 7,2 % en P1). Frais d'embauche de 400 € de P-3 par ouvrier [§3.3.2.2.1 p.31] |
| 095 | Variat. Purch. Power (%) | oui | 0.00 | **1.00** ● | **Choix de l'équipe [N19] : +1 %.** Notre salaire ouvrier moyen (1 127 €) est le plus bas des cinq firmes (1 138 à 1 149 €), et la note de P3 évoque des « mouvements sociaux de grande ampleur » [MirageNews P3 p.2]. Coût : environ 50 K€ par trimestre, durable |

### CSR (4 lignes, dont 1 absente de l'écran)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 087 | Recycling Budget (KE) | oui | 100 | **150** ● | 100 en P1. « Waste management and recycling » est la composante RSE la plus basse (47,00) [U53] |
| 088 | Adapted facilities (KE) | oui | 75 | **100** ● | 75 en P1. « Facilities and accessibility » est à 61,77 [U53] |
| 096 | Research and Develop.(KE) | oui | 200 | **1000** ● | **Choix de l'équipe [N15] : 1 000 K€ par période.** Indice attendu fin P2 : 29 à 32 (hypothèse, calée sur trois observations). Dépense immobilisée, amortie sur 16 trimestres [U04] |
| — | Apply for EcoCert Label (Y/N) | hors écran | NO | **NO** | Ligne de l'export, absente de l'écran de P2. Conditions et effet inconnus [U34] |

### FINANCES & STK MKT (12 lignes, dont 2 absentes de l'écran)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 097 | Long Term Loan (KE) | oui | 2500 | **0** ● | Aucun emprunt long terme : le taux baisse à 19 % en P3 [MirageNews P3 p.2], et la P3 finit au-dessus de 1 500 K€ dans l'aperçu calculé. Plafond disponible : 5 784 K€ [U49] |
| 098 | Nb of quarters 2 to 8 | oui | 8 | **0** ● | Aucun emprunt long terme |
| 101 | Social Effort (%) | oui | 0.50 | **0.00** ● | **Saisir 0.00 : les décisions s'additionnent** [§4.3.2 p.41]. Les 0,5 % de P1 restent acquis ; ressaisir 0.50 porterait l'effort à 1 % |
| 102 | Short Term Loan (KE) | oui | 3500 | **0** ● | Aucun crédit court terme : l'escompte coûte moins cher (5,175 % contre 5,46 % le trimestre). Plafond : 8 778 K€ [U49] |
| 103 | Invoic.Fact.To BanK (KE) | oui | 6000 | **4300** ● | Pour finir entre 500 et 1 000 K€ de trésorerie [N13]. Sous 50 % du chiffre d'affaires du scénario bas (8 752 K€) [§5.2.2.2.1 p.49] |
| 104 | Commercial Discount (%) | oui | 0.00 | **0.00** | Pas d'escompte accordé aux clients |
| 105 | Dividends (KE) | oui | 0 | **100** ● | **Objectif de l'équipe [N13].** 0,13 € par action, soit 35 % du résultat net de P1. Plafond : 10 % des réserves, soit plus de 1 000 K€ [§5.1.1.1.4 p.46] |
| 106 | Early repay./LT Loan(Y/N) | oui | NO | **NO** | Aucun remboursement anticipé |
| 107 | Nb new shares issued (KU) | oui | 0 | **0** | Augmentation de capital interdite de P1 à P3 [U12] |
| 108 | Offered Price N.S. (E) | oui | 0.00 | **0.00** | Augmentation de capital interdite de P1 à P3 [U12] |
| 109 | No Firm to buy | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de P2. Aucune offre d'achat |
| 110 | Offered Price (E) | hors écran | 0.00 | **0.00** | Ligne de l'export, absente de l'écran de P2. Aucune offre d'achat |

### FORECASTS (4 lignes)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 121 | Sales Forecast (WT) (KE) | oui | 21000 | **20600** ● | Chiffre d'affaires du scénario central |
| 122 | Result Forecast (KE) | oui | 400 | **350** ● | Résultat net du scénario central |
| 123 | Cash In Forecast (KE) | oui | 19700 | **24240** ● | Encaissements, connus d'avance : 16 034 − 220 + 763 + 66 + 800 + 2 500 + 4 300. Cette prévision et la suivante font le coefficient sur nos taux [U22] |
| 124 | Cash Out Forecast (KE) | oui | 18800 | **23900** ● | Décaissements du scénario central (23 629 au bas, 24 115 au haut) |

### PURCHASE OR SALE OF STOCKS (8 lignes, dont 3 absentes de l'écran)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 131 | Purch/Sale Shares F1 (Nb) | oui | 0 | **0** | Achats et ventes d'actions interdits en P1 et P2 [U11] ; ouverts en P3 [U65] |
| 132 | Purch/Sale Shares F2 (Nb) | oui | 0 | **0** | Interdit en P1 et P2 [U11] |
| 133 | Purch/Sale Shares F3 (Nb) | oui | 0 | **0** | Interdit en P1 et P2 [U11] |
| 134 | Purch/Sale Shares F4 (Nb) | oui | 0 | **0** | Interdit en P1 et P2 [U11] |
| 135 | Purch/Sale Shares F5 (Nb) | oui | 0 | **0** | Notre propre action [U16]. Interdit en P1 et P2 [U11] |
| 136 | Purch/Sale Shares F6 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de P2. L'univers compte 5 firmes |
| 137 | Purch/Sale Shares F7 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de P2. L'univers compte 5 firmes |
| 138 | Purch/Sale Shares F8 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de P2. L'univers compte 5 firmes |

Contrôle du nombre de lignes : 11 + 11 + 11 + 8 + 5 + 8 + 4 + 12 + 4 + 8 = **82**, dont 65 à l'écran et 17 hors écran. 31 lignes changent par rapport à P1.

## 3. Contrôles avant de valider

1. **Production totale = 660** : 013 = 440, 024 = 170, 033 = 50, 044 = 0.
2. **021 = 011 = 20.60** : un seul prix catalogue pour A.
3. **041 = 031 = 21.00** : un seul prix catalogue pour B. Si 041 reste à 22.40, B-TO et B-MR n'ont plus le même prix catalogue.
4. **042 = 7.30**, et non 13.00 : avec un catalogue à 21,00 €, 13 % donnerait un prix net de 17,85 €.
5. **034 = 50** : même qualité que le stock de B-MR.
6. **025 = 30.** Ni 20, ni 90 : un écart de plus de 10 points avec P1 ferait partir le stock chez un soldeur.
7. **074 = G seulement.** F ne doit plus jamais apparaître. 073 = B.
8. **080, 081, 082, 083 = 0.** Le contrat de fibre N court tout seul : le ressaisir doublerait les livraisons.
9. **101 = 0.00.** Les 0,5 % de P1 sont acquis ; une nouvelle saisie s'ajouterait.
10. **095 = 1.00** et **094 = 40**, en positif.
11. **096 = 1000**, en K€.
12. **103 = 4300, 102 = 0, 097 = 0, 098 = 0.**
13. **105 = 100.**
14. **Recondition original M1 = NO.**
15. **043 = 0.60** sur la ligne B-MR, **032 = 0.45** sur la ligne B-TO.
16. **121 à 124 saisies** : 20600, 350, 24240, 23900.
17. Une deuxième personne relit les 65 valeurs à l'écran. Après le dépôt, exporter les décisions et déposer le fichier dans `DECISION/P2/DECISION_P2_OFFICIAL.XLS`.

## 4. Ce que ces décisions devraient donner

| | Scénario bas | Central | Haut | P1 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 520 | 573 | 613 | 666 |
| Ventes A-MR, KU | 120 | 160 | 178 | 92 |
| Ventes B-TO, KU | 25 | 40 | 50 | 0 |
| Ventes B-MR, KU | 220 | 273 | 273 | 161 |
| **Chiffre d'affaires, K€** | 17 504 | **20 612** | 21 962 | 18 362 |
| **Résultat opérationnel, K€** | 502 | **1 204** | 1 526 | 1 052 |
| **Résultat net, K€** | −174 | **349** | 562 | 287 |
| **Trésorerie de fin, K€** | 1 016 | **698** | 530 | 1 202 |
| Stock fin A-TO / A-MR / B-TO / B-MR, KU | 166 / 58 / 25 / 53 | 113 / 18 / 10 / 0 | 73 / 0 / 0 / 0 | 246 / 8 / 0 / 273 |
| Valeur du stock, K€ | 10 837 | 8 570 | 7 601 | 14 630 |
| Coût de stockage, K€ | 227 | 181 | 162 | 0 |
| Fibre N / fibre S en fin de période, KU | 3 604 / 4 538 | 3 604 / 4 538 | 3 604 / 4 538 | 4 134 / 5 308 |

- **Central** : A-TO à 0,86 de ses ventes de P1 (saison lue aux essais et sur l'historique), A-MR sorti de son trimestre de lancement, 40 KU de B-TO en trimestre de lancement, tout le stock de B-MR vendu.
- **Bas** : A-TO à 0,78 (saison forte et effet du doublement du quota d'imports), A-MR à 120 KU, B-TO à 25 KU, 53 KU de B-MR invendus.
- **Haut** : A-TO à 0,92, A-MR et B-TO limités par le stock disponible.
- Heures supplémentaires : environ 13 % dans les trois cas. Saisonniers : 0,6 %.
- Impôt compté à 34 %, le taux appliqué en P1 [U51]. À 42 %, le résultat net central serait de 307 K€.
- La version de 22:40, sans B-TO ni hausse des salaires, donnait au central : chiffre d'affaires 19 770, résultat opérationnel 1 063, résultat net 270.

**Indicateurs attendus (sens de variation, pas des valeurs garanties).** Indice R&D : 29 à 32 en fin de P2, contre 11,83 (hypothèse : l'indice suit la racine du cumul dépensé). RSE : hausse attendue de trois composantes sur cinq, les ressources humaines (fin des saisonniers, salaires), le recyclage (087) et l'accessibilité (088), et un quatrième couple sous emballage recyclé. Notation FIN007 : le ratio de stock de produits finis passe sous 50 %, ce qui doit faire baisser le coefficient de 0,95 à 0,85 [§5.2.2.3 p.50-51].

## 5. Alertes

- **La P3 restera un trimestre déficitaire, même préparée.** Aperçu calculé, sur hypothèses : avec B-TO sorti de son trimestre de lancement (130 KU vendus), le résultat opérationnel de P3 est d'environ −1,0 M€ si le reconditionnement y est payé (1 440 K€), et d'environ −0,35 M€ sans reconditionnement, mais avec 21 % de saisonniers. Sans B du tout, il serait de −1,75 M€. Le lancement de B-TO en P2 améliore donc la P3 d'environ 0,7 M€.
- **Demande de B-TO.** C'est une hypothèse : les trois firmes présentes ont vendu 76 à 86 KU chacune en P1, qui était leur trimestre de lancement et la basse saison de B. Les 40 KU retenus pour nous sont prudents. Ce qui n'est pas vendu en P2 sert la P3.
- **Vente du stock de B-MR.** Le prix net de 19,05 € suppose que le marché de B double au 2e trimestre, comme aux essais.
- **Fibre N.** La note de P3 dit que son cours « s'envole littéralement » [MirageNews P3 p.1]. Notre contrat couvre jusqu'en P4. Arbitrage : pas de contrat en P2, contrat de l'année 2 visé en P4 (section 11). Risque accepté : si la crise s'aggrave, le tarif de fin de P3 peut dépasser celui d'aujourd'hui.
- **Heures supplémentaires à 13 %** : la part au-delà de 10 % est payée 30 % de plus [§4.4.2 p.42].
- **Indice R&D.** À 1 000 K€ par période, le seuil de 50 serait franchi vers la fin de P5 (hypothèse), donc C autorisé pour P6.
- **Qualité de A-MR.** À 30, l'écart avec A-TO reste de 70 points. Question 18 à poser à l'animateur.
- **Embauche et salaires.** Les 40 ouvriers et le point de salaire restent acquis les trimestres suivants.

## 6. Contre les conseils du professeur

| Conseil | Ce que fait D2 |
|---|---|
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 18 lignes, 660 KU, plus de saisonniers à 150 % |
| A3 : fonds de roulement | Suivi : le stock passe de 14,6 à environ 8,6 M€, le financement court de 9,5 à 4,3 M€ |
| A5 : cohérence des canaux, « max 2 canaux », ne pas changer de stratégie | **Écart assumé par l'équipe [N19]** : un quatrième couple produit-canal, B-TO. L'entreprise reste sur ses deux canaux, et B-TO passe par les 35 vendeurs du traditionnel. Raison : B est contre-saisonnier et la P3 est le creux de A |
| A7 : études qui améliorent la production, contrats d'avance | Écart voulu : études B et G, qui renseignent le marché. Le contrat de fibre N court toujours ; aucun contrat supplémentaire malgré la hausse annoncée |
| A8 : masse salariale | Elle monte : 40 permanents à la place de saisonniers plus chers, et +1 % de pouvoir d'achat |
| A9 : le cash ; court terme pour le besoin en fonds de roulement, long terme pour l'investissement | Suivi : pas de découvert, escompte pour le besoin courant. La R&D de P2 est payée par les 2 500 K€ d'emprunt long reçus |
| A10, A4 : améliorer les machines | Reporté à P3 : prix de P2 inconnu |
| A0 : RSE | Suivi : budgets 087 et 088 relevés, fin des saisonniers, emballage recyclé sur quatre couples |
| N6 : pas de tour sacrifié | Respecté : résultat positif au scénario central |
| N9 : spécialisation sur A, pas de B-TO | **Modifié par l'équipe le 16/12 à 23:05 [N19]** : B-TO est lancé. B-MR reste sans production |
| N10 : le manuel prévaut | Qualité de A-MR ramenée par paliers [N14] ; B-TO à la qualité de B-MR ; un seul prix catalogue par produit |

## 7. Engagements pris par ces décisions

- Un nouveau couple produit-canal, B-TO. Un lancement interrompu laisse du stock sur ce canal.
- Le prix catalogue de B passe de 22,40 à 21,00 €.
- 40 ouvriers permanents de plus, et +1 % de pouvoir d'achat pour tout le personnel, acquis.
- 1 000 K€ de R&D, immobilisés et amortis sur 16 trimestres (62,5 K€ par trimestre).
- 4 300 K€ d'effets escomptés, qui ne seront pas encaissés en P3.
- Dividende de 100 K€, prélevé sur les réserves.
- Le chemin de qualité de A-MR : 30 en P2, 40 en P3, par pas de 10.

## 8. Ce qui est prévu pour la P3 (D3, jeudi 12:30)

- Produire B-TO pour sa haute saison, et décider si B-MR est produit aussi.
- Reconditionnement des 18 M1 si son prix est connu et reste proche de 80 K€ par machine : avec B, la capacité de P3 en dépend davantage.
- 025 = 40. 096 = 1 000, à revoir selon l'indice lu.
- Fibre N : lire le tarif de fin de P2 et décider d'un contrat pour l'année 2.
- Emprunt long terme à 19 % pour P4, si le besoin se confirme.
- Budgets 087 et 088 recalés sur l'onglet RSE de P2.

## 9. Ce qui a changé entre la version de 22:40 et celle de 23:10

| N° | Libellé | 22:40 | **23:10** | Pourquoi |
|---|---|---:|---:|---|
| 013 | A TO Production (KU) | 450 | **440** | Faire de la place à B-TO sans dépasser 13 % d'heures supplémentaires |
| 024 | A MR Production (KU) | 180 | **170** | Idem |
| 031 | B TO Cat. Price | 0.00 | **21.00** | Lancement de B-TO [N19] |
| 032 | B TO Promotion | 0.00 | **0.45** | Idem |
| 033 | B TO Production (KU) | 0 | **50** | Idem |
| 034 | B TO Produced Quality (%) | 0 | **50** | Idem |
| 035 | B TO Recy. Packaging | NO | **YES** | Idem |
| 041 | B MR Cat. Price | 22.40 | **21.00** | Un seul prix catalogue pour B |
| 042 | B MR Rebate MR (%) | 13.00 | **7.30** | Garder le même prix net de B-MR |
| 095 | Variat. Purch. Power (%) | 0.00 | **1.00** | Salaires [N19] |
| 103 | Invoic.Fact.To BanK (KE) | 3900 | **4300** | Trésorerie de fin entre 500 et 1 000 K€ |
| 121 | Sales Forecast (KE) | 19800 | **20600** | Nouveau scénario central |
| 122 | Result Forecast (KE) | 270 | **350** | Idem |
| 123 | Cash In Forecast (KE) | 23840 | **24240** | Idem |
| 124 | Cash Out Forecast (KE) | 23500 | **23900** | Idem |

Deux mesures proposées n'ont pas été retenues par l'équipe à 23:05 : le reconditionnement dès P2 et un contrat supplémentaire de fibre N. La première reste possible si le prix est connu (section 10) ; la seconde a été arbitrée (section 11).

## 10. Variante : si l'animateur donne le prix du reconditionnement avant le dépôt

Le prix de P2 n'est dans aucun document. Phrase à dire à l'animateur et pages à montrer : `AI_CONTEXT/06_QUESTIONS_FOR_ANIMATOR.md`, question 36.

**Règle de décision.** À prix égal, reconditionner en P2 plutôt qu'en P3 améliore le résultat opérationnel cumulé des deux trimestres d'environ 0,5 M€ (calcul) : la capacité passe de 585 à 841 KU dès P2, ce qui supprime les 13 % d'heures supplémentaires de ce jeu. La P2 porte alors la charge et la P3 redevient positive.

| Prix annoncé par machine | Recondition original M1 | 103 | 122 | 123 | 124 | Résultat opérationnel de P2 | Résultat net de P2 | Trésorerie de fin de P2 | Résultat opérationnel de P3 (aperçu) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pas de réponse, ou plus de 120 K€ | **NO** (jeu de la section 2) | 4300 | 350 | 24240 | 23900 | 1 204 | 349 | 698 | −1 023 si le reconditionnement est payé en P3 à 80 K€ |
| 80 K€ (1 440 K€ au total) | **YES** | **5200** | **−500** | **25140** | **24740** | 218 | −504 | 804 | +494 |
| 100 K€ (1 800 K€) | **YES** | **5600** | **−890** | **25540** | **25120** | −142 | −885 | 823 | +494 |
| 120 K€ (2 160 K€) | **YES** | **5900** | **−1260** | **25840** | **25500** | −502 | −1 260 | 747 | +494 |

- Dans la variante YES, seules ces cinq lignes changent : la ligne « Recondition original M1 », 103 et les prévisions 122, 123 et 124. Les 77 autres lignes restent celles de la section 2, production comprise.
- La P2 passe en perte : c'est le prix d'une P3 positive. Sur les deux trimestres, le résultat opérationnel cumulé est d'environ +0,7 M€ avec le reconditionnement en P2 à 80 K€, contre +0,2 M€ s'il est payé en P3 au même prix.
- Le dividende de 100 K€ (105) reste possible : il est prélevé sur les réserves. L'équipe peut préférer 0 un trimestre de perte.
- Le reconditionnement ne se fait qu'une fois dans le jeu, sur les 18 machines [U15]. Au-delà de 120 K€ par machine, la perte de P2 dépasse 1,2 M€ : garder NO et redécider en P3.
- Conseils du professeur : A10 (améliorer les machines) et A1, A6 (coûts fixes mieux répartis). Financement : escompte, sous 50 % du chiffre d'affaires du scénario bas (8 752 K€).

## 11. Arbitrage sur la fibre N : pas de contrat en P2

L'équipe a demandé à l'IA de trancher (16/12 à 23:15). Décision : **080 = 0 et 081 = 0 en P2. Le contrat de l'année 2 est visé en P4**, au tarif de fin de P3.

| Élément | Ce qu'il dit |
|---|---|
| Saisonnalité du tarif [§1.6.2 p.15-16] | Sur les sept années de l'historique, le tarif de fin de premier trimestre est le plus haut de l'année sept fois sur sept, et celui de fin de troisième trimestre le plus bas sept fois sur sept, de 11 à 31 % en dessous. Le tarif d'aujourd'hui (1,714 € pour un ordre simple) est celui de fin de premier trimestre |
| Hausse de fin de P1 | +40 % sur la fin de P0. L'historique donne +28 à +39 % à la même date : c'est presque entièrement la hausse saisonnière habituelle |
| Coût immédiat d'un contrat en P2 | Environ −0,2 M€ de résultat en P2 et −0,3 M€ en P3 pour 1 000 KU par période (calcul), plus le stockage et le financement jusqu'à l'usage en P5 : environ 0,15 à 0,20 € par unité de plus qu'un contrat signé en P4 |
| Seuil de rentabilité | Acheter maintenant ne gagne que si le tarif de fin de P3 dépasse environ 1,90 € pour un ordre simple, soit 11 % de plus qu'aujourd'hui, alors que la saison le fait baisser de 6 à 26 % entre la fin du deuxième et la fin du troisième trimestre |
| Couverture | Le contrat en cours et le stock couvrent jusqu'à la fin de P4 |

Ce qui ferait revenir sur cet arbitrage en P3 : un tarif de fin de P2 qui n'aurait presque pas monté, ou l'annonce de quantités limitées (la note de P3 évoque une « pénurie »). Risque accepté : si la crise du coton s'aggrave plus que la saison ne fait baisser les prix, le contrat de P4 coûtera plus cher que celui d'aujourd'hui. Conseil A7 (contrats d'achat d'avance) : suivi par le contrat de P1, puis par celui de P4.
