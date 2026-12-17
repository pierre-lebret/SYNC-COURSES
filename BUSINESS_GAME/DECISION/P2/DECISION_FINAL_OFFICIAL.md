# Decisions Firm 5 — P2 (vrai jeu, D2) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D2, deuxième vraie décision**, à déposer le jeudi 17/12/2026 à 10:30
- Préparé le 16/12/2026 à 22:40, après lecture des résultats complets de la vraie P1 (`RESULTAT/P1/RESULTAT_P1_COMPLET.pdf`) et des documents du trimestre 2
- **Révisé le 16/12/2026 à 23:10**, après lecture des documents de la période 3 reçus en avance (`AI_CONTEXT/GAME_LOG/P3.md`) : **lancement de B-TO et salaires +1 %**, pour préparer la P3. Dix lignes changent par rapport à la version de 22:40 : 013, 024, 031, 032, 033, 034, 035, 041, 042, 095, plus 103 et les prévisions 121 à 124 (section 9)
- Complété le 16/12/2026 à 23:20, sans changer aucune des 82 valeurs : **variante prête si l'animateur donne le prix du reconditionnement** (section 10) et **arbitrage sur la fibre N** (section 11)
- **Révisé le 17/12/2026 à 10:05 : reconditionnement des M1 à YES** (80 K€ par machine en P2, confirmé par l'animateur [U68]), **production portée à 820 KU** pour utiliser la capacité dès ce trimestre, escompte à 5 700 K€. Sept lignes changent par rapport à la version de 23:20 : 013, 033, « Recondition original M1 », 103, 122, 123, 124 (sections 10 et 12)
- **Révisé le 17/12/2026 à 10:10, choix de l'équipe [N25] : publicité TO portée de 400 à 450 K€** (078), pour tester son effet sur les ventes du traditionnel. Les prévisions 122 et 124 suivent (section 12)
- **Saisi par l'équipe le 17/12/2026. Fichier aligné sur l'export `DECISION/P2/DECISION_P2_OFFICIAL.XLS` (édité à 11:18), qui prévaut.** 78 lignes saisies comme préparé. Quatre diffèrent : 121 = 20500 (préparé 20600), 122 = 75 (préparé 110), 123 = 25000 (préparé 25640), 124 = 25000 (préparé 25250)
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** L'écran de saisie de P2 en montre 65 ; les 17 autres portent la mention « hors écran » et il n'y a rien à saisir pour elles. La colonne P1 est relue dans l'export `DECISION/P1/DECISION_P1_OFFICIAL.XLS`. Les lignes qui changent par rapport à P1 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/p2_real_calc.py`, reconstruit le 17/12 parce que l'original n'était plus dans le dossier. Il retombe à 3 K€ près sur la vraie P1 et retrouve à 1 K€ près les chiffres de la version de 23:20. Aperçu de P3 : `STRATEGY_REVIEW/_build/p3_preview_1712.py`. Les ventes sont des scénarios, pas des prévisions du jeu. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

## 1. Le plan en une page

Objectifs donnés par l'équipe [N13] : faire monter ensemble le résultat net, le chiffre d'affaires, l'indicateur RSE et l'indice R&D, finir entre 500 et 1 000 K€ de trésorerie, verser un petit dividende.

| Produit-canal | Rôle en P2 | Production | Prix | Qualité |
|---|---|---:|---|---:|
| A-TO | Cœur. Prix tenu, saison basse. Stock d'avance pour P3 | **520 KU** | 20,60 € | 100 |
| A-MR | Montée en volume après le lancement | 170 KU | 17,51 € net, 17,30 € au-delà de 100 KU | **30** |
| **B-TO** | **Lancement**, et stock pour P3, haute saison de B | **130 KU** | **21,00 €** | **50** |
| B-MR | Vente du stock de 273 KU en haute saison | 0 | 19,05 € net au-delà de 200 KU | 50 |
| C-TO, C-MR | Non autorisés | 0 | — | — |

Ce qui change par rapport à P1 :

| Sujet | P1 | P2 | Pourquoi |
|---|---|---|---|
| **B en traditionnel** | Absent | **Lancé : 130 KU à 21,00 €** | B est contre-saisonnier : il vend quand A est au creux. Le lancer en P2 fait passer le trimestre de lancement avant la P3 [N19] |
| **Reconditionnement des M1** | NO | **YES : 1 440 K€** | 80 K€ par machine, confirmés par l'animateur [U68]. La capacité passe de 585 à 841 KU dès P2 : plus d'heures supplémentaires, et le stock de P3 se fabrique avant les congés |
| Prix catalogue de B | 22,40 € | 21,00 € | Un seul prix catalogue par produit. La remise de B-MR passe de 15,2 % à 7,3 % : son prix net reste à 19,05 € |
| **Salaires** | Inflation seule | **+1 % de pouvoir d'achat** | Salaire ouvrier le plus bas des cinq firmes ; mouvements sociaux annoncés pour P3 [N19] |
| Qualité de A-MR | 20 | 30 | Remontée de 10 points par période, sans braderie [N14] |
| Ouvriers | 540, avec 7,2 % de saisonniers | 580, presque sans saisonniers | Moins cher que des saisonniers à 150 %, et composante RSE des ressources humaines [N17] |
| R&D | 200 K€ | 1 000 K€ | Viser l'autorisation de produire C [N15] |
| Budgets RSE | 100 et 75 K€ | 150 et 100 K€ | Les deux composantes pilotées par un budget |
| Promotion de B-MR | 0,90 € | 0,60 € | La promotion pèse peu en MR (étude D) |
| Publicité MR | 0 | 60 K€ | 2e critère d'achat en MR (étude D) |
| Publicité TO | 400 K€ | 450 K€ | Test voulu par l'équipe [N25] : 193 KU de A-TO et 90 KU de B-TO sont en stock au-delà des ventes du scénario central |
| Études | D, F, G | B, G | F ne s'achète qu'une fois ; D est connue |
| Financement | 3 500 de court terme, 6 000 d'escompte | 5 700 d'escompte | Les 2 500 K€ d'emprunt long reçus couvrent la R&D (1 000) et le reconditionnement (1 440) ; l'escompte couvre le besoin courant |
| Dividende | 0 | 100 K€ | Objectif de l'équipe [N13] |

## 2. Les 82 lignes


### PRODUCT A (11 lignes)

| N° | Libellé de l'export | Écran P2 | P1 saisi | **P2 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 011 | A TO Cat. Price (E/Unity) | oui | 20.60 | **20.60** | Prix tenu depuis P0 [N5, N7]. En P1 : F4 à 19,40, F3 à 20,80, F1 et F2 à 21,30 ; nous sommes 2e en volume avec 17,6 % du marché. Le prix est le premier critère en TO (étude D) |
| 012 | Promotion (E/Unity) | oui | 0.30 | **0.30** | Inchangée. La promotion est le critère le moins important en TO (0,29 dans l'étude D) |
| 013 | Production (KU) | oui | 485 | **520** ● | Stock de 246 KU + 520 KU = 766 KU pour 573 KU de ventes au scénario central (666 KU en P1 × 0,86 de saison). Reste environ 193 KU pour P3 : les lignes reconditionnées produisent en P2, quand tous les ouvriers sont là, ce qui manquerait en P3, où 21 % sont en congé [§4.7 p.43] |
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
| 033 | Production (KU) | oui | 0 | **130** ● | Trimestre de lancement : demande divisée par deux [§2.5 p.23]. Environ 40 KU attendus (hypothèse) ; les 90 KU restants servent la P3, haute saison de B [§1.3.2.1 p.13]. Fabriqués sans heures supplémentaires sur les lignes reconditionnées |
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
| 078 | Advertising TO (K€) | oui | 400 | **450** ● | **Choix de l'équipe du 17/12 [N25] : +50 K€, à titre de test.** La publicité est le 4e critère en TO (0,43 dans l'étude D) ; elle sert aussi B-TO. Charge du trimestre : −33 K€ de résultat net si les ventes ne bougent pas ; remboursée à partir d'environ 7 KU de A-TO vendus en plus, soit +1,3 % (calcul). Son effet n'est chiffré par aucun document |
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
| 089 | Nb of active Mach. M1 (U) | oui | 18 | **18** | Les 18 lignes, reconditionnées : capacité 841 KU à 94,8 % de présence (18 × 49 295 × 0,948), pour 820 KU demandés. Aucune heure supplémentaire tant que la présence dépasse 92,4 % |
| 090 | Nb of active Mach. M2 (U) | oui | 0 | **0** | Aucune machine M2 |
| 091 | Old Machines M1 sold (U) | oui | 0 | **0** | Aucune vente : 10 k€ pièce [Telex P2, TX23] pour 121,5 K€ de valeur comptable |
| 092 | Machines M1 to buy (U) | oui | 0 | **0** | Aucun achat de M1 : prix de P2 non publié [U47] |
| 093 | Machines M2 to buy (U) | oui | 0 | **0** | Aucun achat de M2 : le produit C n'est pas autorisé |
| — | Recondition original M1 | oui | NO | **YES** ● | **Prix confirmé par l'animateur le 17/12 : 80 K€ par machine [U68], soit 1 440 K€ pour les 18 machines**, sous le seuil de 120 K€ fixé par l'équipe [N21]. +15 000 unités par machine et par trimestre, utilisables dès ce trimestre ; une seule fois dans le jeu ; charge et décaissement immédiats, sans TVA [MirageService Reconditioning P1 §2 à §6]. Calcul : section 10 |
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
| 097 | Long Term Loan (KE) | oui | 2500 | **0** ● | Aucun emprunt long terme : demandé en P2, il n'arriverait qu'en P3 [§5.2.2.1.1 p.48], où l'aperçu calculé finit au-dessus de 2 500 K€ de trésorerie. Il ne change pas le résultat du reconditionnement et coûterait environ 75 K€ d'intérêts par trimestre pour 1 500 K€. Le taux baisse à 19 % en P3 [MirageNews P3 p.2]. Plafond disponible : 5 784 K€ [U49] |
| 098 | Nb of quarters 2 to 8 | oui | 8 | **0** ● | Aucun emprunt long terme |
| 101 | Social Effort (%) | oui | 0.50 | **0.00** ● | **Saisir 0.00 : les décisions s'additionnent** [§4.3.2 p.41]. Les 0,5 % de P1 restent acquis ; ressaisir 0.50 porterait l'effort à 1 % |
| 102 | Short Term Loan (KE) | oui | 3500 | **0** ● | Aucun crédit court terme : l'escompte coûte moins cher (5,175 % contre 5,46 % le trimestre). Plafond : 8 778 K€ [U49] |
| 103 | Invoic.Fact.To BanK (KE) | oui | 6000 | **5700** ● | Pour finir entre 500 et 1 000 K€ de trésorerie [N13] avec le reconditionnement : 830 K€ au scénario central. Sous 50 % du chiffre d'affaires du scénario bas (8 752 K€) [§5.2.2.2.1 p.49]. Coût : 295 K€, soit 5,175 % le trimestre |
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
| 121 | Sales Forecast (WT) (KE) | oui | 21000 | **20500** ● | **Saisi : 20500** (préparé : 20600, chiffre d'affaires du scénario central). Réalisé : 21 268 |
| 122 | Result Forecast (KE) | oui | 400 | **75** ● | **Saisi : 75** (préparé : 110, résultat net du scénario central). Réalisé : 293 |
| 123 | Cash In Forecast (KE) | oui | 19700 | **25000** ● | **Saisi : 25000** (préparé : 25640). Réalisé : 25 643, écart de 2,51 % [screen Messages, P2] |
| 124 | Cash Out Forecast (KE) | oui | 18800 | **25000** ● | **Saisi : 25000** (préparé : 25250). Réalisé : 25 360, écart de 1,42 % [screen Messages, P2] |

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

Contrôle du nombre de lignes : 11 + 11 + 11 + 8 + 5 + 8 + 4 + 12 + 4 + 8 = **82**, dont 65 à l'écran et 17 hors écran. 33 lignes changent par rapport à P1.

## 3. Contrôles avant de valider

1. **Production totale = 820** : 013 = 520, 024 = 170, 033 = 130, 044 = 0.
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
12. **103 = 5700, 102 = 0, 097 = 0, 098 = 0.**
13. **105 = 100.**
14. **Recondition original M1 = YES.** Une seule fois dans le jeu : ne plus le ressaisir aux périodes suivantes.
15. **043 = 0.60** sur la ligne B-MR, **032 = 0.45** sur la ligne B-TO.
16. **121 à 124 saisies** : 20500, 75, 25000, 25000 (valeurs de l'export ; préparé : 20600, 110, 25640, 25250).
16 bis. **078 = 450** (publicité TO) et **079 = 60** (publicité MR) : ne pas les inverser.
17. Une deuxième personne relit les 65 valeurs à l'écran. Après le dépôt, exporter les décisions et déposer le fichier dans `DECISION/P2/DECISION_P2_OFFICIAL.XLS`.

## 4. Ce que ces décisions devraient donner

| | Scénario bas | Central | Haut | P1 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 520 | 573 | 613 | 666 |
| Ventes A-MR, KU | 120 | 160 | 178 | 92 |
| Ventes B-TO, KU | 25 | 40 | 90 | 0 |
| Ventes B-MR, KU | 220 | 273 | 273 | 161 |
| **Chiffre d'affaires, K€** | 17 504 | **20 612** | 22 807 | 18 362 |
| **Résultat opérationnel, K€** | 25 | **912** | 1 609 | 1 052 |
| **Résultat net, K€** | −723 | **108** | 568 | 287 |
| **Trésorerie de fin, K€** | 995 | **797** | 457 | 1 202 |
| Stock fin A-TO / A-MR / B-TO / B-MR, KU | 246 / 58 / 105 / 53 | 193 / 18 / 90 / 0 | 153 / 0 / 40 / 0 | 246 / 8 / 0 / 273 |
| Valeur du stock, K€ | 11 688 | 9 608 | 8 214 | 14 630 |
| Coût de stockage, K€ | 244 | 202 | 174 | 0 |
| Fibre N / fibre S en fin de période, KU | 2 924 / 4 258 | 2 924 / 4 258 | 2 924 / 4 258 | 4 134 / 5 308 |

- **Central** : A-TO à 0,86 de ses ventes de P1 (saison lue aux essais et sur l'historique), A-MR sorti de son trimestre de lancement, 40 KU de B-TO en trimestre de lancement, tout le stock de B-MR vendu.
- **Bas** : A-TO à 0,78 (saison forte et effet du doublement du quota d'imports), A-MR à 120 KU, B-TO à 25 KU, 53 KU de B-MR invendus.
- **Haut** : A-TO à 0,92, A-MR limité par le stock disponible, B-TO à 90 KU.
- Le reconditionnement (1 440 K€) est compté en entier dans les charges de P2, hors coût de production.
- Heures supplémentaires : aucune dans les trois cas (capacité 841 KU). Saisonniers : 0,6 %.
- Impôt compté à 34 %, le taux appliqué en P1 [U51]. À 42 %, le résultat net central serait de 95 K€.
- Les 50 K€ de publicité TO en plus [N25] sont comptés en charge, sans aucune vente supplémentaire : c'est l'hypothèse prudente.
- La version de 23:20, sans reconditionnement et avec 660 KU produits, donnait au central : chiffre d'affaires 20 612, résultat opérationnel 1 204, résultat net 349, trésorerie 698.

**Indicateurs attendus (sens de variation, pas des valeurs garanties).** Indice R&D : 29 à 32 en fin de P2, contre 11,83 (hypothèse : l'indice suit la racine du cumul dépensé). RSE : hausse attendue de trois composantes sur cinq, les ressources humaines (fin des saisonniers, salaires), le recyclage (087) et l'accessibilité (088), et un quatrième couple sous emballage recyclé ; l'effet du reconditionnement sur la composante « Impact écologique (machines) » n'est pas documenté [U19]. Notation FIN007 : le ratio de stock de produits finis passe sous 50 %, ce qui doit faire baisser le coefficient de 0,95 à 0,85 [§5.2.2.3 p.50-51].

## 5. Alertes

- **Résultat net de P2 : 108 K€ au scénario central, sous les 287 K€ de P1.** Il reste positif, mais l'objectif de petite croissance [N24] n'est pas atteint ce trimestre : c'est le coût du reconditionnement. Il atteint 324 K€ si B-TO vend 90 KU. Au scénario bas il est de −723 K€ (−173 K€ dans la version sans reconditionnement ni publicité supplémentaire).
- **Publicité TO à 450 K€ : un test [N25].** Si les ventes ne bougent pas, il coûte 33 K€ de résultat net. Au scénario haut, la trésorerie finit à 457 K€, un peu sous la cible de 500 K€, sans découvert. À lire au résultat de P2 : ventes de A-TO et de B-TO contre les scénarios.
- **La P3.** Aperçu calculé, sur hypothèses (A à 0,68 de ses ventes du premier trimestre, 130 KU de B-TO, 12 lignes sans saisonniers) : résultat opérationnel d'environ 495 K€, résultat net d'environ 42 K€, trésorerie au-dessus de 2 500 K€. Sans reconditionnement, le même aperçu donne −311 K€ de résultat opérationnel. Au scénario bas, la P3 est en perte dans tous les cas.
- **Stock de fin de P2 : 9,6 M€ au central**, dont 193 KU de A-TO et 90 KU de B-TO faits d'avance pour P3. S'ils ne se vendent pas en P3, ils paient 2 % de stockage par trimestre et leur financement.
- **Demande de B-TO.** C'est une hypothèse : les trois firmes présentes ont vendu 76 à 86 KU chacune en P1, qui était leur trimestre de lancement et la basse saison de B. À l'essai DE2, deux firmes lancées en période 2 ont vendu 50 000 unités chacune, tout leur stock, à 21,70 et 22,40 €. Les 40 KU retenus pour nous sont prudents ; 130 KU sont produits.
- **Vente du stock de B-MR.** Le prix net de 19,05 € suppose que le marché de B double au 2e trimestre, comme aux essais. Entre 100 et 200 KU vendus, le prix net serait de 19,26 € (un seul point de remise automatique).
- **A-MR.** 160 KU est le volume le moins sûr : à 125 KU, le résultat net central tombe à -7 K€ et 53 KU restent en stock.
- **Fibre N.** La note de P3 dit que son cours « s'envole littéralement » [MirageNews P3 p.1]. Il reste 2 924 KU en fin de P2 et le contrat livre 2 100 KU en P3 et en P4 : couvert jusqu'en P4. Arbitrage : pas de contrat en P2, contrat de l'année 2 visé en P4 (section 11).
- **Indice R&D.** À 1 000 K€ par période, le seuil de 50 serait franchi vers la fin de P5 (hypothèse), donc C autorisé pour P6.
- **Qualité de A-MR.** À 30, l'écart avec A-TO reste de 70 points. Question 18 à poser à l'animateur.
- **Embauche et salaires.** Les 40 ouvriers et le point de salaire restent acquis les trimestres suivants. Avec les lignes reconditionnées, 16 lignes suffisaient pour 660 KU : les 40 embauches [N17] servent ici à produire 820 KU et à tenir 12 lignes sans saisonniers en P3.

## 6. Contre les conseils du professeur

| Conseil | Ce que fait D2 |
|---|---|
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 18 lignes reconditionnées, 820 KU, sans heures supplémentaires ni saisonniers à 150 % |
| A3 : fonds de roulement | Suivi en partie : le stock passe de 14,6 à environ 9,6 M€, soit 1 M€ de plus que sans le stock d'avance pour P3 ; le financement court passe de 9,5 à 5,7 M€ |
| A5 : cohérence des canaux, « max 2 canaux », ne pas changer de stratégie | **Écart assumé par l'équipe [N19]** : un quatrième couple produit-canal, B-TO. L'entreprise reste sur ses deux canaux, et B-TO passe par les 35 vendeurs du traditionnel. Raison : B est contre-saisonnier et la P3 est le creux de A |
| A7 : études qui améliorent la production, contrats d'avance | Écart voulu : études B et G, qui renseignent le marché. Le contrat de fibre N court toujours ; aucun contrat supplémentaire malgré la hausse annoncée |
| A8 : masse salariale | Elle monte : 40 permanents à la place de saisonniers plus chers, et +1 % de pouvoir d'achat |
| A9 : le cash ; court terme pour le besoin en fonds de roulement, long terme pour l'investissement | Suivi : pas de découvert, escompte pour le besoin courant. La R&D (1 000) et le reconditionnement (1 440) sont couverts par les 2 500 K€ d'emprunt long reçus en P2 |
| A10, A4 : améliorer les machines | Suivi : reconditionnement des 18 M1 en P2, à 80 K€ par machine [U68] |
| A0 : RSE | Suivi : budgets 087 et 088 relevés, fin des saisonniers, emballage recyclé sur quatre couples |
| N6 : pas de tour sacrifié | Respecté : résultat positif au scénario central |
| N9 : spécialisation sur A, pas de B-TO | **Modifié par l'équipe le 16/12 à 23:05 [N19]** : B-TO est lancé. B-MR reste sans production |
| N10 : le manuel prévaut | Qualité de A-MR ramenée par paliers [N14] ; B-TO à la qualité de B-MR ; un seul prix catalogue par produit |

## 7. Engagements pris par ces décisions

- Un nouveau couple produit-canal, B-TO. Un lancement interrompu laisse du stock sur ce canal.
- Le prix catalogue de B passe de 22,40 à 21,00 €.
- 40 ouvriers permanents de plus, et +1 % de pouvoir d'achat pour tout le personnel, acquis.
- 1 000 K€ de R&D, immobilisés et amortis sur 16 trimestres (62,5 K€ par trimestre).
- 5 700 K€ d'effets escomptés, qui ne seront pas encaissés en P3.
- Le reconditionnement est fait : il ne peut pas être refait [U15].
- 193 KU de A-TO et 90 KU de B-TO en stock en fin de P2 au scénario central, à vendre en P3.
- Dividende de 100 K€, prélevé sur les réserves.
- Le chemin de qualité de A-MR : 30 en P2, 40 en P3, par pas de 10.

## 8. Ce qui est prévu pour la P3 (D3, jeudi 12:30)

- Produire B-TO pour sa haute saison, et décider si B-MR est produit aussi.
- Reconditionnement : fait en P2. En P3, 12 lignes tournent sans saisonniers (560 ouvriers, 21 % de congés), soit environ 560 KU (calcul) ; le stock d'avance de P2 couvre le reste.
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

Deux mesures proposées n'ont pas été retenues par l'équipe à 23:05 : le reconditionnement dès P2 et un contrat supplémentaire de fibre N. La première est retenue le 17/12, une fois le prix confirmé (sections 10 et 12) ; la seconde a été arbitrée (section 11).

## 10. Reconditionnement : la décision et son calcul (17/12 à 10:00)

L'animateur a confirmé le prix le 17/12 : **80 K€ par machine en P2** [U68], soit 1 440 K€ pour les 18 machines. C'est sous le seuil de 120 K€ fixé par l'équipe [N21] : **YES en P2**.

Scénario central, en K€. La P3 est un aperçu sur hypothèses (`STRATEGY_REVIEW/_build/p3_preview_1712.py`).

| Option | Résultat opérationnel P2 | Résultat net P2 | Résultat opérationnel P3 | Résultat net P3 | Résultat net cumulé |
|---|---:|---:|---:|---:|---:|
| NO, jamais | 1 205 | 350 | −311 | −743 | −393 |
| NO en P2, YES en P3 | 1 205 | 350 | −763 | −1 194 | −844 |
| YES en P2, production de 23:20 (660 KU), 103 = 5200 | 219 | −503 | 745 | 207 | −296 |
| **YES en P2, production de 820 KU, 103 = 5700, publicité TO 450 (jeu de la section 2)** | **912** | **108** | **495** | **42** | **150** |
| Même jeu avec la publicité TO à 400 (version de 10:05) | 962 | 141 | 495 | 42 | 183 |

- **Ce que le reconditionnement rapporte.** En P2, 454 K€ : les 13 % d'heures supplémentaires disparaissent. En P3, environ 1 050 K€ : plus besoin de saisonniers pendant les congés. Il est remboursé en deux trimestres au scénario central (calcul).
- **Pourquoi produire 820 KU.** Avec YES et 660 KU produits, 181 KU de capacité restent inutilisés et la P2 est en perte. Produire en P2 le stock de P3 répartit les coûts fixes sur plus d'unités et évite les saisonniers de P3 : c'est la seule option sans trimestre négatif au scénario central.
- **Pas d'emprunt nouveau.** Le reconditionnement est une charge du trimestre quel que soit son financement [MirageService Reconditioning P1 §6]. Un emprunt long demandé en P2 n'arrive qu'en P3 [§5.2.2.1.1 p.48]. Les 2 500 K€ demandés en P1 arrivent en P2 et couvrent la R&D et le reconditionnement. Le crédit court terme coûte 5,46 % le trimestre contre 5,175 % pour l'escompte.
- **Scénario bas.** Résultat net de P2 : −673 K€, contre −173 K€ sans reconditionnement. Sur P2 et P3 cumulés, toutes les options sont en perte de plus de 1 600 K€.
- Conseils du professeur : A10 (améliorer les machines), A1 et A6 (coûts fixes mieux répartis), A9 (investissement financé à long terme).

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

## 12. Ce qui a changé entre la version de 23:20 et celle du 17/12 à 10:10

| N° | Libellé | 23:20 | **17/12 à 10:10** | Pourquoi |
|---|---|---:|---:|---|
| 013 | A TO Production (KU) | 440 | **520** | Utiliser la capacité reconditionnée ; stock d'avance pour P3 |
| 033 | B TO Production (KU) | 50 | **130** | Idem ; P3 est la haute saison de B |
| 078 | Advertising TO (K€) | 400 | **450** | Test voulu par l'équipe [N25] |
| — | Recondition original M1 | NO | **YES** | Prix de 80 K€ par machine confirmé par l'animateur [U68] |
| 103 | Invoic.Fact.To BanK (KE) | 4300 | **5700** | Payer les 1 440 K€ et la production supplémentaire, trésorerie de fin entre 500 et 1 000 K€ |
| 122 | Result Forecast (KE) | 350 | **110** | Nouveau scénario central |
| 123 | Cash In Forecast (KE) | 24240 | **25640** | Idem |
| 124 | Cash Out Forecast (KE) | 23900 | **25250** | Idem |

Les 74 autres lignes sont celles de la version de 23:20. La version de 10:05 avait 078 = 400, 122 = 140 et 124 = 25220.
