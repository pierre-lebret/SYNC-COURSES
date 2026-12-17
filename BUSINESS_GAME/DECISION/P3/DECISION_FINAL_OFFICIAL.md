# Decisions Firm 5 — P3 (vrai jeu, D3) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D3, troisième vraie décision**, à déposer le jeudi 17/12/2026 à 12:30
- Préparé le 17/12/2026 à 11:50, après lecture des résultats de la vraie P2 (`RESULTAT/P2/`), des documents de la période 3 et de l'avis MirageService sur le prix des machines (`P3 EN - Mirage Service Machine Purchases.pdf`)
- **Choix de l'équipe du 17/12 à 11:42 [N26]** : R&D à 1 800 K€ ; aucune machine M2 en P3 ; 18 lignes, +60 embauches, B-MR produit à nouveau
- **Révisé le 17/12/2026 à 12:12, choix de l'équipe [N28]** : production de 350 KU de A-TO, 160 de A-MR, 185 de B-TO et 290 de B-MR (total inchangé : 985 KU)
- **Révisé le 17/12/2026 à 12:27, choix de l'équipe [N29]** : qualité de B-TO à 60 (034) et de B-MR à 40 (045)
- **Saisi par l'équipe le 17/12/2026, avant 12:30. Fichier aligné sur l'export `DECISION/P3/DECISION_P3_OFFICIAL.XLS` (édité à 13:57), qui prévaut.** Cinq lignes saisies diffèrent du fichier de 12:30 : 079 = 150 (préparé 60), 121 = 23000 (22660), 122 = 1700 (1740), 123 = 23000 (23020), 124 = 23000 (23040). À la saisie, l'équipe a gardé la qualité de A-MR à 30 (025) [N30]. La ligne 092 est à 0
- **Vérifié le 17/12/2026 à 12:00** : modèle relancé sur la vraie P1 et la vraie P2 ; colonne P2 relue dans l'export ; calcul des saisonniers contrôlé sur l'exemple du manuel pour P-1 (560 ouvriers, 21 % de congés, 13 lignes, 17,6 saisonniers)
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** L'écran de saisie en montre 65 ; les 17 autres portent la mention « hors écran » et il n'y a rien à saisir pour elles. La colonne P2 est relue dans l'export `DECISION/P2/DECISION_P2_OFFICIAL.XLS`. Les lignes qui changent par rapport à P2 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/mirage_model.py` (version du 17/12 à 11:50). Avec les ventes réelles, ce modèle retombe à 3 K€ près sur le résultat opérationnel de la vraie P1 et à 9 K€ près sur celui de la vraie P2. Les ventes de P3 sont des scénarios, pas des prévisions du jeu. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

## 0. Fiche de saisie : les 65 valeurs à taper, dans l'ordre de l'écran

Une valeur par ligne de l'écran. ● = valeur différente de celle de P2. Les raisons sont en section 2.

**PRODUCT A**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 011 | A TO Cat. Price (E/Unity) | **20.60** | 20.60 |
| 012 | Promotion  (E/Unity) | **0.30** | 0.30 |
| 013 | Production      (KU) | **350** ● | 520 |
| 014 | Produced Quality (%) | **100** | 100 |
| 015 | Recy. Packaging(Y/N) | **YES** | YES |
| 021 | A MR Cat. Price (E/Unity) | **20.60** | 20.60 |
| 022 | Rebate MR        (%) | **15.00** | 15.00 |
| 023 | Promotion  (E/Unity) | **0.50** | 0.50 |
| 024 | Production      (KU) | **160** ● | 170 |
| 025 | Produced Quality (%) | **30** | 30 |
| 026 | Recy. Packaging(Y/N) | **YES** | YES |

**PRODUCT B**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 031 | B TO Cat. Price (E/Unity) | **21.00** | 21.00 |
| 032 | Promotion  (E/UnitY) | **0.45** | 0.45 |
| 033 | Production      (KU) | **185** ● | 130 |
| 034 | Produced Quality (%) | **60** ● | 50 |
| 035 | Recy. Packaging(Y/N) | **YES** | YES |
| 041 | B MR Cat. Price (E/Unity) | **21.00** | 21.00 |
| 042 | Rebate MR        (%) | **7.30** | 7.30 |
| 043 | Promotion  (E/Unity) | **0.60** | 0.60 |
| 044 | Production      (KU) | **290** ● | 0 |
| 045 | Produced Quality (%) | **40** ● | 50 |
| 046 | Recy. Packaging(Y/N) | **YES** | YES |

**MARKETING**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 071 | Nb. of Salesmen T.O. | **35** | 35 |
| 072 | Commission (%   Sales) | **0.50** | 0.50 |
| 073 | Coded Studies (A..D) or N | **N** ● | B |
| 074 | Coded Studies (E..H) or N | **G** | G |
| 075 | Nb. of Salesmen M.R. | **12** | 12 |
| 076 | Quaterly bonus(E/Salesm.) | **600** | 600 |
| 078 | Advertising TO (K€) | **450** | 450 |
| 079 | Advertising MR (K€) | **150** ● | 60 |

**SUPPLY & MAINTENANCE**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 080 | Raw Mat. N order (KU/per) | **0** | 0 |
| 081 | Contract Duration  1 to 4 | **0** | 0 |
| 082 | Raw Mat. S order (KU/per) | **0** | 0 |
| 083 | Contract Duration  1 to 4 | **0** | 0 |
| 086 | Maintenance         (Y/N) | **YES** | YES |

**PRODUCTION**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 089 | Nb of active Mach. M1 (U) | **18** | 18 |
| 090 | Nb of active Mach. M2 (U) | **0** | 0 |
| 091 | Old Machines M1 sold  (U) | **0** | 0 |
| 092 | Machines M1 to buy    (U) | **0** | 0 |
| 093 | Machines M2 to buy    (U) | **0** | 0 |
| — | Recondition original M1 | **NO** ● | YES |
| 094 | Hiring/Dism. workers  (U) | **60** ● | 40 |
| 095 | Variat. Purch. Power  (%) | **0.00** ● | 1.00 |

**CSR**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 087 | Recycling Budget     (KE) | **200** ● | 150 |
| 088 | Adapted facilities   (KE) | **125** ● | 100 |
| 096 | Research and Develop.(KE) | **1800** ● | 1000 |

**FINANCES & STK MKT**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 097 | Long Term Loan       (KE) | **0** | 0 |
| 098 | Nb of quarters     2 to 8 | **0** | 0 |
| 101 | Social Effort         (%) | **0.00** | 0.00 |
| 102 | Short Term Loan      (KE) | **0** | 0 |
| 103 | Invoic.Fact.To BanK  (KE) | **2500** ● | 5700 |
| 104 | Commercial Discount   (%) | **0.00** | 0.00 |
| 105 | Dividends            (KE) | **100** | 100 |
| 106 | Early repay./LT Loan(Y/N) | **NO** | NO |
| 107 | Nb new shares issued (KU) | **0** | 0 |
| 108 | Offered Price N.S.    (E) | **0.00** | 0.00 |

**FORECASTS**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 121 | Sales Forecast (WT)  (KE) | **23000** ● | 20500 |
| 122 | Result Forecast      (KE) | **1700** ● | 75 |
| 123 | Cash In Forecast     (KE) | **23000** ● | 25000 |
| 124 | Cash Out Forecast    (KE) | **23000** ● | 25000 |

**PURCHASE OR SALE OF STOCKS**

| N° | Libellé | À taper | P2 |
|---|---|---:|---:|
| 131 | Purch/Sale Shares F1 (Nb) | **0** | 0 |
| 132 | Purch/Sale Shares F2 (Nb) | **0** | 0 |
| 133 | Purch/Sale Shares F3 (Nb) | **0** | 0 |
| 134 | Purch/Sale Shares F4 (Nb) | **0** | 0 |
| 135 | Purch/Sale Shares F5 (Nb) | **0** | 0 |

Les 17 autres lignes de l'export ne sont pas à l'écran : les 11 lignes du produit C (051 à 055, 061 à 066), « Apply for EcoCert Label », 109, 110, 136, 137 et 138. Rien à saisir pour elles ; leurs valeurs (0 ou NO) sont en section 2.

## 1. Le plan en une page

Objectifs de l'équipe [N13, N24, message du 17/12 à 11:30] : chiffre d'affaires et résultat net en croissance, indice R&D au plus vite pour produire C, RSE, cours de l'action, trésorerie de fin vers 500 K€.

**L'idée du trimestre.** P3 est le creux de A, mais le pic de saison de B. Les 18 lignes reconditionnées tournent malgré les 21 % de congés, avec 60 embauches, des saisonniers et des heures supplémentaires, pour servir B sur les deux canaux.

| Produit-canal | Stock de début | Production | Disponible | Ventes au central | Prix | Qualité |
|---|---:|---:|---:|---:|---|---:|
| A-TO | 176 KU | **350 KU** | 526 KU | 455 KU | 20,60 € | 100 |
| A-MR | 0 | **160 KU** | 160 KU | 150 KU | 17,30 € net | 30 |
| B-TO | 57 KU | **185 KU** | 242 KU | 215 KU | 21,00 € | **60** |
| B-MR | 38 KU | **290 KU** | 328 KU | 328 KU | 18,84 € net | **40** |
| C-TO, C-MR | — | 0 | — | — | Non autorisés | — |

Production totale : **985 KU**.

Ce qui change par rapport à P2 :

| Sujet | P2 | P3 | Pourquoi |
|---|---|---|---|
| **B-MR** | Vente du stock, aucune production | **290 KU produits** | Pic de saison de B ; choix de l'équipe [N26] |
| B-TO | 130 KU produits (lancement) | 185 KU | Sorti de son trimestre de lancement, en haute saison |
| A-TO | 520 KU | 350 KU | Creux de saison de A ; 176 KU en stock |
| A-MR | 170 KU | 160 KU | Creux de saison de A |
| **R&D** | 1 000 K€ | **1 800 K€** | Avancer l'autorisation de produire C à P5 [N26] |
| **Ouvriers** | 580 | **640, puis 620 après les départs en retraite** | Tenir 18 lignes pendant les congés ; servir les M2 ensuite [N26] |
| Qualité de A-MR | 30 | 30 | Maintenue par l'équipe à la saisie [N30], au lieu du palier à 40 |
| **Qualité de B** | 50 et 50 | **60 en TO, 40 en MR** | Choix de l'équipe [N29] : plus de qualité là où elle compte, moins de fibre N au total |
| Budgets RSE | 150 et 100 K€ | 200 et 125 K€ | Les deux composantes ont monté avec le budget en P2 |
| Études | B, G | G | B est lue |
| Reconditionnement | YES | NO | Fait en P2, une seule fois |
| Financement | 5 700 d'escompte | 2 500 d'escompte | La P3 encaisse les ventes de P2 ; trésorerie visée : 500 K€ |

## 2. Les 82 lignes

### PRODUCT A (11 lignes)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 011 | A TO Cat. Price (E/Unity) | oui | 20.60 | **20.60** | Prix tenu depuis P0 [N5, N7]. En P2 : F4 à 19,40 (791 KU), nous à 20,60 (590 KU, 2e), F1, F2 et F3 à 21,00 (environ 500 KU chacune), imports à 18,72 [screen Competition, P2] |
| 012 | Promotion  (E/Unity) | oui | 0.30 | **0.30** | Inchangée. La promotion est le dernier critère en TO (étude D) |
| 013 | Production      (KU) | oui | 520 | **350** ● | **Quantité choisie par l'équipe le 17/12 à 12:10 [N28].** Stock de 176 KU + 350 = 526 KU pour 455 KU de ventes au scénario central : 590 KU en P2 × 0,77 de saison (le troisième trimestre vaut 0,76 à 0,80 du deuxième sur trois ans d'historique [§1.2.2.1 p.12]). Reste environ 71 KU pour P4 |
| 014 | Produced Quality (%) | oui | 100 | **100** | 100 % de fibre N. Les quatre concurrents sont à 95 ou 100 (étude B de P2) |
| 015 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE. Seules F4 et nous l'utilisons sur A-TO (étude B de P2) |
| 021 | A MR Cat. Price (E/Unity) | oui | 20.60 | **20.60** | Égal au prix catalogue de A-TO [§2.2.1 p.20] |
| 022 | Rebate MR        (%) | oui | 15.00 | **15.00** | Inchangée. Net 17,30 € au-delà de 100 KU vendus [U36]. En P2 : F4 à 16,88, imports à 17,07, F3 à 17,82, F1 à 18,25 |
| 023 | Promotion  (E/Unity) | oui | 0.50 | **0.50** | Inchangée |
| 024 | Production      (KU) | oui | 170 | **160** ● | Tout le stock a été vendu en P2 (178 KU), avec F3 et F4 en rupture. **160 KU, quantité choisie par l'équipe [N28]**, pour 150 attendus : 178 × 0,79 de saison = 141 KU, arrondis au-dessus parce que F3 et F4 manquaient de produit en P2. C'est le couple qui consomme le moins de fibre N |
| 025 | Produced Quality (%) | oui | 30 | **30** | **Choix de l'équipe à la saisie [N30] : la qualité reste à 30**, au lieu du palier à 40 prévu [N14]. Raison donnée : la qualité change peu les ventes en grande surface (4e critère sur 5, étude D) et P3 est le creux de saison de A. 1,5 unité de N et 3,5 de S par produit : 80 KU de fibre N de moins qu'à 40. Concurrents en A-MR : F4 à 40, F3 à 45, F1 à 75 (étude B de P2) |
| 026 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT B (11 lignes)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 031 | B TO Cat. Price (E/Unity) | oui | 21.00 | **21.00** | Inchangé. En P2 : F4 à 20,40, imports à 20,84, F2 à 20,99, F1 à 21,00, F3 à 21,70. Égal à 041 [§2.2.1 p.20] |
| 032 | Promotion  (E/UnitY) | oui | 0.45 | **0.45** | Inchangée (concurrents de 0,40 à 0,50) |
| 033 | Production      (KU) | oui | 130 | **185** ● | Pic de saison de B. 73 KU vendus en P2, trimestre de lancement où la demande est divisée par deux [§2.5 p.23] : 73 × 2 × 1,47 = 215 KU attendus (hypothèse : dans l'historique, les imports de B-TO du troisième trimestre valent 1,47 fois ceux du deuxième). Stock 57 KU + 185, quantité choisie par l'équipe [N28] |
| 034 | Produced Quality (%) | oui | 50 | **60** ● | **Choix de l'équipe du 17/12 à 12:27 [N29] : 60.** +10 points exactement par rapport à P2 : pas de braderie [§3.2.2.3 p.28]. 4,2 unités de N et 2,8 de S par produit. Concurrents : F2 à 45, F4 à 60, F1 à 75, F3 à 95 (étude B de P2). La qualité est le 2e critère en TO (étude D) |
| 035 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |
| 041 | B MR Cat. Price (E/Unity) | oui | 21.00 | **21.00** | Égal à 031 : un seul prix catalogue par produit [§2.2.1 p.20] |
| 042 | Rebate MR        (%) | oui | 7.30 | **7.30** | Inchangée. Net 18,84 € avec trois points de remise automatique au-delà de 300 KU vendus (19,05 € en P2 avec deux points). En P2 nous étions les plus chers : F1 à 18,00, imports à 18,25, F4 à 18,36, F3 à 18,48, F2 à 18,68 |
| 043 | Promotion  (E/Unity) | oui | 0.60 | **0.60** | Inchangée. Concurrents de 0,40 à 0,80 |
| 044 | Production      (KU) | oui | 0 | **290** ● | **Choix de l'équipe du 17/12 [N26] : B-MR est produit à nouveau** (modifie N8). Pic de saison de B : 236 KU vendus en P2 × 1,80 = 420 KU de demande (hypothèse : imports de B-MR de l'historique). Stock 38 KU + 290 = 328 KU (quantité choisie par l'équipe [N28]), tout vendu au scénario central |
| 045 | Produced Quality (%) | oui | 50 | **40** ● | **Choix de l'équipe du 17/12 à 12:27 [N29] : 40.** −10 points exactement par rapport à P2 : pas de braderie [§3.2.2.3 p.28]. 2,8 unités de N et 4,2 de S par produit. Les quatre concurrents sont à 50 en B-MR (étude B de P2). L'écart avec B-TO passe à 20 points : voir l'alerte |
| 046 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT C (11 lignes, absentes de l'écran de saisie)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 051 | C TO Cat. Price (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 052 | Promotion  (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 053 | Production      (KU) | hors écran | 0 | **0** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 054 | Produced Quality (%) | hors écran | 0 | **0** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 055 | Recy. Packaging(Y/N) | hors écran | NO | **NO** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 061 | C MR Cat. Price (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 062 | Rebate MR        (%) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 063 | Promotion  (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 064 | Production      (KU) | hors écran | 0 | **0** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 065 | Produced Quality (%) | hors écran | 0 | **0** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |
| 066 | Recy. Packaging(Y/N) | hors écran | NO | **NO** | Produit C non autorisé : indice R&D à 29,46, il faut plus de 50 [U05 ; screen CSR, P2] |

### MARKETING (8 lignes)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | oui | 35 | **35** | Inchangé. Ils vendent A-TO et B-TO |
| 072 | Commission (%   Sales) | oui | 0.50 | **0.50** | Inchangée |
| 073 | Coded Studies (A..D) or N | oui | B | **N** ● | Aucune étude A à D : B est lue (qualité des concurrents), D est connue. Saisir N, ne pas laisser vide [§7.2.8 p.75-76] |
| 074 | Coded Studies (E..H) or N | oui | G | **G** | Étude de marché à chaque période [N4]. Ne jamais ressaisir F [§7.2.6 p.75] |
| 075 | Nb. of Salesmen M.R. | oui | 12 | **12** | Inchangé. Ils vendent A-MR et B-MR |
| 076 | Quaterly bonus(E/Salesm.) | oui | 600 | **600** | Inchangée : la prime se décide à chaque période [§2.1.2.3 p.19] |
| 078 | Advertising TO (K€) | oui | 450 | **450** | Niveau de P2 maintenu [N25]. En P2, A-TO a vendu 590 KU pour 573 prévus et B-TO 73 pour 40 ; l'effet propre de la publicité ne peut pas être isolé |
| 079 | Advertising MR (K€) | oui | 60 | **150** ● | **Saisi par l'équipe : 150** (préparé : 60). La publicité est le 2e critère en MR (étude D) |

### SUPPLY & MAINTENANCE (5 lignes)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | oui | 0 | **0** | **Ne rien saisir** : le contrat de P1 livre 2 100 KU en P3 et en P4 [§3.2.3.2 p.28]. Pas de contrat supplémentaire [N20] : voir l'alerte sur le tarif |
| 081 | Contract Duration  1 to 4 | oui | 0 | **0** | Aucun nouveau contrat de N |
| 082 | Raw Mat. S order (KU/per) | oui | 0 | **0** | Aucun achat de S : 4 258 KU en stock |
| 083 | Contract Duration  1 to 4 | oui | 0 | **0** | Aucun contrat de S |
| 086 | Maintenance         (Y/N) | oui | YES | **YES** | Sans entretien, chaque machine perd 5 % de capacité par trimestre [§3.4.3.2 p.34] |

### PRODUCTION (8 lignes)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | oui | 18 | **18** | **Choix de l'équipe [N26].** Les 18 lignes reconditionnées : 847 KU à 95,5 % de présence, pour 985 KU demandés, soit environ 16,2 % d'heures supplémentaires (plafond 30 % [§4.4.2 p.42]) |
| 090 | Nb of active Mach. M2 (U) | oui | 0 | **0** | Aucune machine M2 |
| 091 | Old Machines M1 sold  (U) | oui | 0 | **0** | Aucune vente : 20 K€ pièce [Telex P3, TX35] |
| 092 | Machines M1 to buy    (U) | oui | 0 | **0** | Aucun achat de M1 : 440 K€ en P3, 380 K€ en P4 [MirageService Machine Purchases P3 §1]. À étudier en D4 |
| 093 | Machines M2 to buy    (U) | oui | 0 | **0** | **Choix de l'équipe [N26] : aucune M2 en P3.** 265 K€ en P3, 230 K€ en P4 [MirageService Machine Purchases P3 §1] : commande en P4, produit C au plus tôt en P5 |
| — | Recondition original M1 | oui | YES | **NO** ● | Déjà fait en P2 : il ne se fait qu'une fois, et une nouvelle demande est sans effet [U15]. Saisir NO |
| 094 | Hiring/Dism. workers  (U) | oui | 40 | **60** ● | **Choix de l'équipe [N26] : +60.** 640 ouvriers, 620 après les 20 départs en retraite du trimestre [§3.3.2.2.2 p.31]. Avec 21 % de congés [§4.7 p.43], 290 sont disponibles pour 360 postes : environ 70 saisonniers (11 %) au lieu de 118. Ils serviront les machines M2 ensuite. Frais d'embauche : environ 30 K€ |
| 095 | Variat. Purch. Power  (%) | oui | 1.00 | **0.00** ● | Aucune hausse ce trimestre. Notre salaire ouvrier moyen reste le plus bas (1 172 € contre 1 183 € et 1 206 €) : voir l'alerte |

### CSR (4 lignes, dont 1 absente de l'écran)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 087 | Recycling Budget     (KE) | oui | 150 | **200** ● | 150 K€ en P2 ont porté « Waste management and recycling » de 47,00 à 53,24 ; c'est encore la deuxième composante la plus basse. +50 K€ : proposition de l'IA, pour l'objectif RSE |
| 088 | Adapted facilities   (KE) | oui | 100 | **125** ● | 100 K€ en P2 ont porté « Facilities and accessibility » de 61,77 à 72,54. +25 K€ : proposition de l'IA |
| 096 | Research and Develop.(KE) | oui | 1000 | **1800** ● | **Choix de l'équipe [N26] : 1 800 K€.** Cumul 3 000 K€ : indice estimé 46 à 47 fin P3 (hypothèse : 0,84 à 0,85 × la racine du cumul, quatre observations). Avec 1 000 K€ en P4, environ 53 : C autorisé pour P5. Amorti sur 16 trimestres [U04] |
| — | Apply for EcoCert Label (Y/N) | hors écran | NO | **NO** | Ligne de l'export, absente de l'écran de saisie. Conditions et effet inconnus [U34] |

### FINANCES & STK MKT (12 lignes, dont 2 absentes de l'écran)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 097 | Long Term Loan       (KE) | oui | 0 | **0** | Aucun emprunt long terme : la P4 encaissera les ventes de P3. À demander en D4 pour payer les machines M2 en P5 (plafond 13 990 K€ [screen Messages, P2] ; taux de P3 : 19 % × 0,85) |
| 098 | Nb of quarters     2 to 8 | oui | 0 | **0** | Aucun emprunt long terme |
| 101 | Social Effort         (%) | oui | 0.00 | **0.00** | **Saisir 0.00 : les décisions s'additionnent** [§4.3.2 p.41]. Les 0,5 % de P1 restent acquis |
| 102 | Short Term Loan      (KE) | oui | 0 | **0** | Aucun crédit court terme : financement par l'escompte, comme en P2. Plafond : 7 398 K€ [screen Messages, P2] |
| 103 | Invoic.Fact.To BanK  (KE) | oui | 5700 | **2500** ● | Pour finir vers 500 K€ de trésorerie, demande de l'équipe du 17/12 : 474 K€ au scénario central. Coût : 118 K€ (4,725 % le trimestre). Sous 50 % du chiffre d'affaires du scénario bas (9 662 K€) [§5.2.2.2.1 p.49] |
| 104 | Commercial Discount   (%) | oui | 0.00 | **0.00** | Pas d'escompte accordé aux clients |
| 105 | Dividends            (KE) | oui | 100 | **100** | Maintenu [N13] : 0,13 € par action. En P2 notre cours est passé de 26,95 à 27,54 € (2e, derrière F3 à 28,06 €). Plafond : environ 2 500 K€ [Telex P3, TX31] |
| 106 | Early repay./LT Loan(Y/N) | oui | NO | **NO** | Aucun remboursement anticipé |
| 107 | Nb new shares issued (KU) | oui | 0 | **0** | Augmentation de capital interdite de P1 à P3 [U12] |
| 108 | Offered Price N.S.    (E) | oui | 0.00 | **0.00** | Augmentation de capital interdite de P1 à P3 [U12] |
| 109 | No Firm  to buy | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie. Aucune offre d'achat |
| 110 | Offered Price         (E) | hors écran | 0.00 | **0.00** | Ligne de l'export, absente de l'écran de saisie. Aucune offre d'achat |

### FORECASTS (4 lignes)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 121 | Sales Forecast (WT)  (KE) | oui | 20500 | **23000** ● | **Saisi : 23000** (préparé : 22660). Réalisé : 24 435 |
| 122 | Result Forecast      (KE) | oui | 75 | **1700** ● | **Saisi : 1700** (préparé : 1740). Réalisé : 1 969 |
| 123 | Cash In Forecast     (KE) | oui | 25000 | **23000** ● | **Saisi : 23000** (préparé : 23020). Réalisé : 23 024, écart de 0,10 % [screen Messages, P3] |
| 124 | Cash Out Forecast    (KE) | oui | 25000 | **23000** ● | **Saisi : 23000** (préparé : 23040). Réalisé : 23 485, écart de 2,06 % [screen Messages, P3] |

### PURCHASE OR SALE OF STOCKS (8 lignes, dont 3 absentes de l'écran)

| N° | Libellé de l'export | Écran P3 | P2 saisi | **P3 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 131 | Purch/Sale Shares F1 (Nb) | oui | 0 | **0** | Achats d'actions ouverts en P3 [Telex P3, TX31]. Aucun : la trésorerie va à la R&D |
| 132 | Purch/Sale Shares F2 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 133 | Purch/Sale Shares F3 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 134 | Purch/Sale Shares F4 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 135 | Purch/Sale Shares F5 (Nb) | oui | 0 | **0** | Notre propre action : l'autocontrôle n'est pas autorisé [Telex P3, TX31] |
| 136 | Purch/Sale Shares F6 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie. L'univers compte 5 firmes |
| 137 | Purch/Sale Shares F7 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie. L'univers compte 5 firmes |
| 138 | Purch/Sale Shares F8 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie. L'univers compte 5 firmes |

Contrôle du nombre de lignes : 11 + 11 + 11 + 8 + 5 + 8 + 4 + 12 + 4 + 8 = **82**, dont 65 à l'écran et 17 hors écran. 18 lignes changent par rapport à P2.

## 3. Contrôles avant de valider

1. **Production totale = 985** : 013 = 350, 024 = 160, 033 = 185, 044 = 290.
2. **044 = 290** : B-MR est produit à nouveau. C'était 0 en P1 et en P2.
3. **021 = 011 = 20.60** et **041 = 031 = 21.00** : un seul prix catalogue par produit.
4. **025 = 30** : inchangée, choix de l'équipe à la saisie [N30].
5. **034 = 60 et 045 = 40** : +10 et −10 points exactement par rapport à P2, sans braderie. Ne pas les inverser.
6. **096 = 1800**, en K€. **087 = 200, 088 = 125.**
7. **094 = 60**, en positif. **095 = 0.00.**
8. **089 = 18. 092 = 0, 093 = 0** : aucune machine commandée.
9. **Recondition original M1 = NO** : déjà fait en P2.
10. **073 = N, 074 = G.** F ne doit jamais réapparaître.
11. **080, 081, 082, 083 = 0** : le contrat de fibre N court tout seul.
12. **101 = 0.00** : une nouvelle saisie s'ajouterait aux 0,5 % acquis.
13. **103 = 2500, 102 = 0, 097 = 0, 098 = 0.**
14. **105 = 100.**
15. **078 = 450 et 079 = 150** (valeur saisie ; préparé : 60).
16. **121 à 124 saisies** : 23000, 1700, 23000, 23000 (valeurs de l'export).
17. **131 à 135 = 0** : aucun achat d'actions.
18. Une deuxième personne relit les 65 valeurs à l'écran. Après le dépôt, exporter les décisions dans `DECISION/P3/DECISION_P3_OFFICIAL.XLS`.

## 4. Ce que ces décisions devraient donner

| | Scénario bas | Central | Haut | P2 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 410 | 455 | 490 | 590 |
| Ventes A-MR, KU | 120 | 150 | 160 | 178 |
| Ventes B-TO, KU | 150 | 215 | 242 | 73 |
| Ventes B-MR, KU | 300 | 328 | 328 | 236 |
| **Chiffre d'affaires, K€** | 19 324 | **22 655** | 24 110 | 21 268 |
| **Résultat opérationnel, K€** | 2 198 | **3 186** | 3 645 | 1 194 |
| **Résultat net, K€** | 1 083 | **1 735** | 2 038 | 293 |
| **Trésorerie de fin, K€** | 986 | **474** | 241 | 685 |
| Stock fin A-TO / A-MR / B-TO / B-MR, KU | 116 / 40 / 92 / 28 | 71 / 10 / 27 / 0 | 36 / 0 / 0 / 0 | 176 / 0 / 57 / 38 |
| Valeur du stock, K€ | 6 339 | 4 169 | 3 249 | 9 248 |
| Coût de stockage, K€ | 137 | 112 | 102 | 195 |
| Fibre N / fibre S en fin de période, KU | 1 445 / 1 962 | 1 445 / 1 962 | 1 445 / 1 962 | 2 924 / 4 258 |
| Indice R&D estimé | 46 à 47 | 46 à 47 | 46 à 47 | 29,46 |

**Hypothèses de ventes.**

- **A-TO** : 590 KU en P2 × 0,77 au central (0,69 au bas, 0,83 au haut). Sur trois ans d'historique, le troisième trimestre vaut 0,76 à 0,80 du deuxième [§1.2.2.1 p.12]. Les imports augmentent encore [MirageNews P3 p.2].
- **A-MR** : 178 KU en P2 (tout le stock) × 0,79 = 141 KU ; 150 KU au central (120 au bas, 190 au haut, limité par le stock à 160). La qualité reste à 30.
- **B-TO** : 73 KU en P2, trimestre de lancement, × 2 × 1,47 = 215 KU au central (150 au bas, 260 au haut, limité par le stock à 242).
- **B-MR** : 236 KU en P2 × 1,80 = 420 KU de demande au central (300 au bas) ; les ventes sont limitées par les 328 KU disponibles.
- Le pic de B vient des imports de l'historique : 85 KU au deuxième trimestre et 153 KU au troisième en B-MR, 69 et 102 KU en B-TO [`AI_CONTEXT/DATA/history_market_competition.md`]. Dans le vrai jeu, le marché de B a bien doublé du premier au deuxième trimestre (potentiel de B-MR : 949 puis 1 845 KU). Le troisième trimestre n'a pas encore été observé.

**Ce qui fait le niveau du résultat.** Trois choses, calculées : il n'y a plus la charge de reconditionnement (1 440 K€ en P2) ; la reprise de la provision de congés payés allège la charge de personnel de 12,75 % au troisième trimestre (vérifié sur P-1 : 1 004 K€ repris pour 4 782 K€ de masse salariale) ; les volumes vendus restent au niveau de P2 grâce à B.

- Heures supplémentaires : 16,2 % à 95,5 % de présence (15,4 % si la présence est de 96,2 % comme en P2, 17,1 % à 94,8 %). Saisonniers : environ 70, soit 11 % de l'effectif.
- Impôt compté à 34 %, comme en P1 et en P2 : 894 K€ au central, payés dans le trimestre.
- Coût de production calculé : A-TO 12,52 €, A-MR 11,58 €, B 13,72 € (12,28, 11,49 et 13,35 € en P2).

## 5. Alertes

- **Le pic de saison de B est une hypothèse.** Si B se vend comme en P2 (146 KU de B-TO hors lancement, 236 KU de B-MR), le calcul donne 19 530 K€ de chiffre d'affaires, 2 400 K€ de résultat opérationnel et 1 217 K€ de résultat net, avec 96 KU de B-TO et 92 KU de B-MR en stock pour P4.
- **Saisonniers : environ 11 % de l'effectif.** En P1, 7,2 % de saisonniers allaient avec une composante « Ethical human resources management » de 55,47 ; elle est remontée à 58,79 en P2 avec 0,6 %. Elle peut donc baisser ce trimestre. Sans les 60 embauches, il y aurait 118 saisonniers.
- **Salaires.** Notre salaire ouvrier moyen est le plus bas des cinq firmes (1 172 € contre 1 183 € pour F1, F2, F3 et 1 206 € pour F4), et la note de P3 évoque des « mouvements sociaux de grande ampleur » [MirageNews P3 p.2]. Un point de pouvoir d'achat (095 = 1.00) coûterait environ 60 K€ par trimestre. Non retenu ici : c'est un choix de l'équipe.
- **Fibre N.** Le tarif a encore pris 15 % : 1,971 € pour un ordre simple, 1,675 € pour un contrat de quatre périodes de 2 000 à 2 500 KU [screen Raw Materials, P2]. C'est contraire à la saison habituelle, où le tarif de fin de premier trimestre est le plus haut de l'année [§1.6.2 p.15-16]. Il restera 1 445 KU fin P3, plus 2 100 KU livrés en P4 : **un contrat est à signer en D4**, au tarif de fin de P3. Le signer dès P3 (1 500 KU × 4 à 1,725 €) coûterait environ 579 K€ de résultat opérationnel en P3, par le coût moyen du stock (calcul). Arbitrage N20 maintenu ; risque : un tarif encore plus haut en fin de P3.
- **Produit C repoussé à P5.** Avec 1 800 K€ de R&D et aucune M2 commandée, C ne peut pas être produit en P4. En P2, les imports ont vendu 38 KU de C à 58,28 € et 22 KU à 51,22 € net, avec 430 % de rupture ; le marché potentiel est de 205 et 114 KU [Study G, P2]. Aucune firme nationale n'y est. Le coût de production de C n'est pas connu.
- **Indice R&D.** La loi en racine du cumul est une hypothèse sur quatre observations ; une partie de la dépense peut être perdue [U04]. Si l'indice de fin de P3 est sous 44, il faudra plus de 1 000 K€ en P4 pour passer 50.
- **F4 a 880 ouvriers** (540 à 542 pour F1, F2, F3) et était en rupture sur trois couples en P2 : elle prépare plus de volume, à 19,40 € en A-TO.
- **Qualité de B : 60 en TO et 40 en MR, soit 20 points d'écart.** Le manuel interdit de vendre sous la même marque deux produits de même nature dont la qualité diffère de plus de 10 points [§3.2.2.2 p.27-28]. Le logiciel ne le bloque pas, et F1, F3 et F4 ont des écarts plus grands (étude B de P2). C'est le choix de l'équipe [N29] ; la variante conforme au manuel était 60 et 50. En grande surface nous serons les seuls à 40, avec le prix net le plus haut.
- **Trésorerie au scénario haut : 241 K€**, sous les 500 K€ visés, sans découvert.

## 6. Contre les conseils du professeur

| Conseil | Ce que fait D3 |
|---|---|
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 18 lignes reconditionnées, 985 KU au trimestre des congés |
| A2 : coût de revient | Suivi : coûts par produit lus sur la P2 (12,28, 11,49 et 13,35 €) et recalculés pour P3 |
| A3 : fonds de roulement | Suivi : le stock passe de 9,2 à environ 4,2 M€, l'escompte de 5,7 à 2,5 M€ |
| A4, A10 : nouvelles machines, améliorer les machines | Reconditionnement fait en P2. Machines M2 : non commandées en P3, choix de l'équipe [N26] |
| A5 : cohérence des canaux, « max 2 canaux », ne pas changer de stratégie | Écart assumé : quatre couples produit-canal, et B-MR produit à nouveau après deux trimestres sans production [N26] |
| A7 : études qui améliorent la production, contrats d'avance | Étude G seule. Pas de contrat de fibre en P3 ; contrat à signer en D4 |
| A8 : masse salariale | Elle monte : 60 embauches, saisonniers et heures supplémentaires. Charge de personnel calculée : 6 017 K€ (5 519 en P2) |
| A9 : le cash ; court terme pour le besoin en fonds de roulement, long terme pour l'investissement | Suivi : pas de découvert. La R&D est payée par les encaissements des ventes de P2 ; emprunt long à demander en D4 pour les M2 |
| A0 : RSE | Suivi : budgets 087 et 088 relevés, emballage recyclé sur quatre couples. Écart : 11 % de saisonniers |
| N6 : pas de tour sacrifié | Respecté |
| N8 : B-MR non produit | **Modifié par l'équipe le 17/12 [N26]** |
| N13, N24 : résultat net, chiffre d'affaires, RSE et R&D en hausse | Suivi au scénario central ; au bas, le chiffre d'affaires est sous celui de P2 |
| N14 : qualité de A-MR par paliers | **Modifié par l'équipe à la saisie [N30]** : la qualité reste à 30 |
| N15 : R&D à 1 000 K€ par période | **Modifié par l'équipe le 17/12 [N26]** : 1 800 K€ en P3 |

## 7. Engagements pris par ces décisions

- 60 ouvriers permanents de plus : environ 330 K€ par trimestre, acquis.
- B-MR est de nouveau un couple produit : l'arrêter laisse du stock.
- 1 800 K€ de R&D, amortis sur 16 trimestres (112,5 K€ par trimestre).
- 2 500 K€ d'effets escomptés, qui ne seront pas encaissés en P4.
- Budgets RSE à 200 et 125 K€ : les baisser fait baisser les composantes (observé à l'essai DE2).
- Dividende de 100 K€.

## 8. Ce qui est prévu pour la P4 (D4, jeudi 16:00)

- **Lire l'indice R&D** : attendu 46 à 47. Régler 096 pour passer 50 en fin de P4.
- **Machines M2** : 230 K€ pièce en P4 [MirageService Machine Purchases P3 §1], livrées en P5. Les commander en P4 se fera avant de lire l'autorisation de produire C.
- **Contrat de fibre N** pour l'année 2, au tarif de fin de P3.
- **Emprunt long terme** pour P5 (machines, fibre) : plafond 13 990 K€.
- **Capacité** : la P4 retrouve tous ses ouvriers (4,5 % de congés). Machines M1 neuves à 380 K€ en P4 : à calculer.
- Qualité de A-MR (30) et de B (60 en TO, 40 en MR) : à décider selon les ventes de P3 ; prix de A face à F1, F2, F3 à 21,00 €.
- Ventes réelles de B en P3 : elles diront si le pic de saison existe.

## 9. Ce que la P2 a appris

| | Prévu au central | Réalisé |
|---|---:|---:|
| Ventes A-TO / A-MR / B-TO / B-MR, KU | 573 / 160 / 40 / 273 | 590 / 178 / 73 / 236 |
| Chiffre d'affaires, K€ | 20 612 | 21 268 |
| Résultat opérationnel, K€ | 912 | 1 194 |
| Résultat net, K€ | 108 | 293 |
| Trésorerie de fin, K€ | 797 | 685 |
| Indice R&D | 29 à 32 | 29,46 |
| Indicateur RSE | en hausse | 63,48 (57,32 en P1) |

- Les coûts étaient justes (coût de production de A-TO : 12,32 € prévus, 12,28 € réalisés) ; l'écart vient des ventes, surtout B-TO.
- B-MR à 19,05 € était le plus cher du marché : 236 KU vendus, 38 KU restés en stock.
- Quatre lignes saisies différaient du fichier préparé : 121 = 20500, 122 = 75, 123 = 25000, 124 = 25000. Les ratios de prévision sont de 2,51 % et 1,42 % et le coefficient sur les taux passe à 0,85 [screen Messages, P2].
- Plafonds utilisables en P3 : 7 398 K€ à court terme, 13 990 K€ à long terme [screen Messages, P2].

## 10. Résultat obtenu (ajout du 17/12 à 15:00)

| | Scénario bas | Central | Haut | **Réalisé** |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 410 | 455 | 490 | **506** |
| Ventes A-MR, KU | 120 | 150 | 160 | **160** (tout le stock) |
| Ventes B-TO, KU | 150 | 215 | 242 | **242** (tout le stock) |
| Ventes B-MR, KU | 300 | 328 | 328 | **328** (tout le stock) |
| Chiffre d'affaires, K€ | 19 324 | 22 655 | 24 110 | **24 435** |
| Résultat opérationnel, K€ | 2 198 | 3 186 | 3 645 | **3 540** |
| Résultat net, K€ | 1 083 | 1 735 | 2 038 | **1 969** |
| Trésorerie de fin, K€ | 986 | 474 | 241 | **24** |
| Indice R&D | 46 à 47 | 46 à 47 | 46 à 47 | **47,58** |

Les ventes ont dépassé le scénario haut. La trésorerie finit à 24 K€ : la main-d'œuvre a coûté 188 K€ de plus que calculé (heures supplémentaires au-delà de 10 %), la publicité MR 90 K€ de plus que préparé, et l'impôt suit le résultat. Analyse : `RESULTAT/P3/ANALYSE_P3_REEL.md`.
