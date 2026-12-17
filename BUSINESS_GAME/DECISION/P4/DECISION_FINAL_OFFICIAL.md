# Decisions Firm 5 — P4 (vrai jeu, D4) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D4, quatrième vraie décision**, à déposer le jeudi 17/12/2026 à 16:00
- Préparé le 17/12/2026 à 15:35, après lecture des résultats de la vraie P3 (`RESULTAT/P3/`) et des documents du trimestre 4 (`AI_CONTEXT/GAME_LOG/P4.md`)
- **Choix de l'équipe du 17/12 entre 15:20 et 15:26 [N33]** : pas d'étude H en P4 ; A à 21,00 € et B à 21,50 € ; R&D à 800 K€ ; 4 machines M1 et 2 machines M2 commandées ; contrat de fibre N de 3 100 KU sur quatre périodes ; 10 % d'heures supplémentaires au plus ; salaires +2 % ; budgets RSE à 250 et 150 K€
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** L'écran de saisie en montrait 65 en P3 ; les 17 autres portent la mention « hors écran ». La colonne P3 est relue dans l'export `DECISION/P3/DECISION_P3_OFFICIAL.XLS`. Les lignes qui changent par rapport à P3 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/mirage_model.py` (version du 17/12 à 15:00). Avec les ventes réelles, ce modèle retombe à 3, 9 et 2 K€ près sur le résultat opérationnel des vraies P1, P2 et P3. Les ventes de P4 sont des scénarios, pas des prévisions du jeu. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

## 0. Fiche de saisie : les 65 valeurs à taper, dans l'ordre de l'écran

Une valeur par ligne de l'écran. ● = valeur différente de celle de P3. Les raisons sont en section 2.

**PRODUCT A**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 011 | A TO Cat. Price (E/Unity) | **21.00** ● | 20.60 |
| 012 | Promotion  (E/Unity) | **0.30** | 0.30 |
| 013 | Production      (KU) | **560** ● | 350 |
| 014 | Produced Quality (%) | **100** | 100 |
| 015 | Recy. Packaging(Y/N) | **YES** | YES |
| 021 | A MR Cat. Price (E/Unity) | **21.00** ● | 20.60 |
| 022 | Rebate MR        (%) | **15.00** | 15.00 |
| 023 | Promotion  (E/Unity) | **0.50** | 0.50 |
| 024 | Production      (KU) | **172** ● | 160 |
| 025 | Produced Quality (%) | **30** | 30 |
| 026 | Recy. Packaging(Y/N) | **YES** | YES |

**PRODUCT B**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 031 | B TO Cat. Price (E/Unity) | **21.50** ● | 21.00 |
| 032 | Promotion  (E/UnitY) | **0.45** | 0.45 |
| 033 | Production      (KU) | **154** ● | 185 |
| 034 | Produced Quality (%) | **60** | 60 |
| 035 | Recy. Packaging(Y/N) | **YES** | YES |
| 041 | B MR Cat. Price (E/Unity) | **21.50** ● | 21.00 |
| 042 | Rebate MR        (%) | **7.30** | 7.30 |
| 043 | Promotion  (E/Unity) | **0.60** | 0.60 |
| 044 | Production      (KU) | **51** ● | 290 |
| 045 | Produced Quality (%) | **40** | 40 |
| 046 | Recy. Packaging(Y/N) | **YES** | YES |

**MARKETING**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 071 | Nb. of Salesmen T.O. | **35** | 35 |
| 072 | Commission (%   Sales) | **0.50** | 0.50 |
| 073 | Coded Studies (A..D) or N | **N** | N |
| 074 | Coded Studies (E..H) or N | **G** | G |
| 075 | Nb. of Salesmen M.R. | **12** | 12 |
| 076 | Quaterly bonus(E/Salesm.) | **600** | 600 |
| 078 | Advertising TO (K€) | **450** | 450 |
| 079 | Advertising MR (K€) | **150** | 150 |

**SUPPLY & MAINTENANCE**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 080 | Raw Mat. N order (KU/per) | **3100** ● | 0 |
| 081 | Contract Duration  1 to 4 | **4** ● | 0 |
| 082 | Raw Mat. S order (KU/per) | **0** | 0 |
| 083 | Contract Duration  1 to 4 | **0** | 0 |
| 086 | Maintenance         (Y/N) | **YES** | YES |

**PRODUCTION**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 089 | Nb of active Mach. M1 (U) | **18** | 18 |
| 090 | Nb of active Mach. M2 (U) | **0** | 0 |
| 091 | Old Machines M1 sold  (U) | **0** | 0 |
| 092 | Machines M1 to buy    (U) | **4** ● | 0 |
| 093 | Machines M2 to buy    (U) | **2** ● | 0 |
| — | Recondition original M1 | **NO** | NO |
| 094 | Hiring/Dism. workers  (U) | **0** ● | 60 |
| 095 | Variat. Purch. Power  (%) | **2.00** ● | 0.00 |

**CSR**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 087 | Recycling Budget     (KE) | **250** ● | 200 |
| 088 | Adapted facilities   (KE) | **150** ● | 125 |
| 096 | Research and Develop.(KE) | **800** ● | 1800 |

**FINANCES & STK MKT**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 097 | Long Term Loan       (KE) | **0** | 0 |
| 098 | Nb of quarters     2 to 8 | **0** | 0 |
| 101 | Social Effort         (%) | **0.00** | 0.00 |
| 102 | Short Term Loan      (KE) | **0** | 0 |
| 103 | Invoic.Fact.To BanK  (KE) | **0** ● | 2500 |
| 104 | Commercial Discount   (%) | **0.00** | 0.00 |
| 105 | Dividends            (KE) | **200** ● | 100 |
| 106 | Early repay./LT Loan(Y/N) | **NO** | NO |
| 107 | Nb new shares issued (KU) | **0** | 0 |
| 108 | Offered Price N.S.    (E) | **0.00** | 0.00 |

**FORECASTS**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 121 | Sales Forecast (WT)  (KE) | **19540** ● | 23000 |
| 122 | Result Forecast      (KE) | **610** ● | 1700 |
| 123 | Cash In Forecast     (KE) | **27000** ● | 23000 |
| 124 | Cash Out Forecast    (KE) | **20960** ● | 23000 |

**PURCHASE OR SALE OF STOCKS**

| N° | Libellé | À taper | P3 |
|---|---|---:|---:|
| 131 | Purch/Sale Shares F1 (Nb) | **0** | 0 |
| 132 | Purch/Sale Shares F2 (Nb) | **0** | 0 |
| 133 | Purch/Sale Shares F3 (Nb) | **0** | 0 |
| 134 | Purch/Sale Shares F4 (Nb) | **0** | 0 |
| 135 | Purch/Sale Shares F5 (Nb) | **0** | 0 |

Les 17 autres lignes de l'export ne sont pas à l'écran : les 11 lignes du produit C (051 à 055, 061 à 066), « Apply for EcoCert Label », 109, 110, 136, 137 et 138. Rien à saisir pour elles ; leurs valeurs (0 ou NO) sont en section 2. **Si l'écran de P4 montre d'autres lignes que celles de P3, le signaler avant de valider.**

## 1. Le plan en une page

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

### PRODUCT A (11 lignes)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 011 | A TO Cat. Price (E/Unity) | oui | 20.60 | **21.00** ● | **Choix de l'équipe [N33] : 21,00 €**, première hausse depuis P0 (+1,9 %). En P3 : F4 à 19,40 (668 KU), nous à 20,60 (506 KU), F3 à 20,50, F1 et F2 à 21,00, imports à 18,71 [screen Competition, P3]. L'indice des prix a pris 6,1 % depuis P0, et notre capacité est sous la demande |
| 012 | Promotion  (E/Unity) | oui | 0.30 | **0.30** | Inchangée. La promotion est le dernier critère en TO (étude D) |
| 013 | Production      (KU) | oui | 350 | **560** ● | Stock de 20 KU + 560 = 580 KU, pour 580 KU de demande estimée : 506 KU en P3 × 1,25 de saison (le quatrième trimestre vaut 1,21 à 1,29 fois le troisième sur trois ans d'historique [§1.2.2.1 p.12]) = 635 KU, moins 9 % pour la hausse de prix (hypothèse : 5 % de volume par point de prix) |
| 014 | Produced Quality (%) | oui | 100 | **100** | 100 % de fibre N |
| 015 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |
| 021 | A MR Cat. Price (E/Unity) | oui | 20.60 | **21.00** ● | Égal au prix catalogue de A-TO [§2.2.1 p.20] |
| 022 | Rebate MR        (%) | oui | 15.00 | **15.00** | Inchangée. Net 17,64 € au-delà de 100 KU vendus (17,30 € en P3). En P3 : imports à 17,06, F4 à 17,65, F3 à 18,00, F1 à 18,25 ; nous étions les moins chers des firmes et tout le stock est parti |
| 023 | Promotion  (E/Unity) | oui | 0.50 | **0.50** | Inchangée |
| 024 | Production      (KU) | oui | 160 | **172** ● | Tout le stock vendu en P2 et en P3. 160 KU × 1,25 de saison = 200 KU, moins 14 % pour la hausse de 2 % (hypothèse : 7 % de volume par point de prix en grande surface) |
| 025 | Produced Quality (%) | oui | 30 | **30** | Inchangée, choix de l'équipe [N30]. 1,5 unité de N et 3,5 de S par produit |
| 026 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT B (11 lignes)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 031 | B TO Cat. Price (E/Unity) | oui | 21.00 | **21.50** ● | **Choix de l'équipe [N33] : 21,50 €** (+2,4 %). En P3 : F4 à 20,40, imports à 20,82, F1 à 21,00, F2 à 21,49, F3 à 22,00. Égal à 041 [§2.2.1 p.20] |
| 032 | Promotion  (E/UnitY) | oui | 0.45 | **0.45** | Inchangée |
| 033 | Production      (KU) | oui | 185 | **154** ● | 242 KU vendus en P3 (tout le stock, une partie venant des ruptures de F1 et F3) × 0,72 de saison (imports de B-TO de l'historique : le quatrième trimestre vaut 0,72 fois le troisième) = 175 KU, moins 12 % pour la hausse de prix |
| 034 | Produced Quality (%) | oui | 60 | **60** | Inchangée [N29]. 4,2 unités de N et 2,8 de S par produit |
| 035 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |
| 041 | B MR Cat. Price (E/Unity) | oui | 21.00 | **21.50** ● | Égal à 031 : un seul prix catalogue par produit [§2.2.1 p.20] |
| 042 | Rebate MR        (%) | oui | 7.30 | **7.30** | Inchangée. Net 19,93 € sous 100 KU vendus (aucun point de remise automatique [U36]) ; 18,84 € en P3. En P3 : F1 à 18,20, imports à 18,24, F4 à 18,77, F3 à 19,10. Il n'y a que 51 KU à vendre |
| 043 | Promotion  (E/Unity) | oui | 0.60 | **0.60** | Inchangée |
| 044 | Production      (KU) | oui | 290 | **51** ● | Ce que la capacité laisse après les trois couples à meilleure marge (marges de P3 : A-TO 5,83 €, B-TO 5,00 €, A-MR 4,14 €, B-MR 3,75 € par unité). 328 KU vendus en P3 : le couple reste présent, avec peu de volume |
| 045 | Produced Quality (%) | oui | 40 | **40** | Inchangée [N29]. 2,8 unités de N et 4,2 de S par produit |
| 046 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT C (11 lignes, absentes de l'écran de saisie)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 051 | C TO Cat. Price (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 052 | Promotion  (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 053 | Production      (KU) | hors écran | 0 | **0** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 054 | Produced Quality (%) | hors écran | 0 | **0** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 055 | Recy. Packaging(Y/N) | hors écran | NO | **NO** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 061 | C MR Cat. Price (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 062 | Rebate MR        (%) | hors écran | 0.00 | **0.00** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 063 | Promotion  (E/Unity) | hors écran | 0.00 | **0.00** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 064 | Production      (KU) | hors écran | 0 | **0** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 065 | Produced Quality (%) | hors écran | 0 | **0** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |
| 066 | Recy. Packaging(Y/N) | hors écran | NO | **NO** | Produit C non autorisé en P4 : indice R&D à 47,58, il faut plus de 50 [U05 ; screen CSR, P3] |

### MARKETING (8 lignes)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | oui | 35 | **35** | Inchangé |
| 072 | Commission (%   Sales) | oui | 0.50 | **0.50** | Inchangée |
| 073 | Coded Studies (A..D) or N | oui | N | **N** | Aucune étude A à D. Saisir N, ne pas laisser vide [§7.2.8 p.75-76] |
| 074 | Coded Studies (E..H) or N | oui | G | **G** | Étude de marché à chaque période [N4]. **Ne pas saisir H** : choix de l'équipe [N33], pas d'étude H en P4. Ne jamais ressaisir F [§7.2.6 p.75] |
| 075 | Nb. of Salesmen M.R. | oui | 12 | **12** | Inchangé |
| 076 | Quaterly bonus(E/Salesm.) | oui | 600 | **600** | Inchangée : la prime se décide à chaque période [§2.1.2.3 p.19] |
| 078 | Advertising TO (K€) | oui | 450 | **450** | Niveau de P2 et P3 [N25] |
| 079 | Advertising MR (K€) | oui | 150 | **150** | Niveau saisi par l'équipe en P3 [N31]. La publicité est le 2e critère en MR (étude D) |

### SUPPLY & MAINTENANCE (5 lignes)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | oui | 0 | **3100** ● | **Contrat de fibre N, choix de l'équipe après vérification [N33] : 3 100 KU par période.** Tarif : 1,482 € l'unité pour quatre périodes au-delà de 3 000 KU [screen Raw Materials, P3]. Besoin de P4 : 3 848 KU pour 3 545 KU disponibles (stock 1 445 + dernière livraison de 2 100 de l'ancien contrat). 3 100 KU restent sous notre consommation (3 579 KU en P3). **À ne pas ressaisir en P5 : les livraisons s'ajouteraient** [§3.2.3.2 p.28] |
| 081 | Contract Duration  1 to 4 | oui | 0 | **4** ● | Quatre périodes : livraisons en P4, P5, P6 et P7, au prix fixé à la signature [§3.2.3.2 p.28]. Première livraison payée en P5 : 5 513 K€ taxes comprises |
| 082 | Raw Mat. S order (KU/per) | oui | 0 | **0** | Aucun achat de S en P4 : 1 962 KU en stock pour 1 247 KU de besoin. À commander en D5 |
| 083 | Contract Duration  1 to 4 | oui | 0 | **0** | Aucun contrat de S |
| 086 | Maintenance         (Y/N) | oui | YES | **YES** | Sans entretien, 5 % de capacité perdus par trimestre [§3.4.3.2 p.34] |

### PRODUCTION (8 lignes)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | oui | 18 | **18** | Les 18 lignes : 852 KU à 96 % de présence, pour 937 KU demandés, soit 10,0 % d'heures supplémentaires. **Choix de l'équipe [N33] : ne pas dépasser 10 %** ; au-delà, l'heure supplémentaire coûte environ trois heures normales (observé en P3) |
| 090 | Nb of active Mach. M2 (U) | oui | 0 | **0** | Aucune machine M2 en service en P4 |
| 091 | Old Machines M1 sold  (U) | oui | 0 | **0** | Aucune vente : 32 k€ pièce [MirageNews P4 p.2], et nous manquons de capacité |
| 092 | Machines M1 to buy    (U) | oui | 0 | **4** ● | **Choix de l'équipe [N33] : 4 machines M1 neuves.** 380 K€ pièce pour une commande de P4 [MirageService Machine Purchases P3 §1], soit 1 520 K€ hors taxe, livrées et payées en P5. 65 000 unités par trimestre chacune [§3.4.2.2 p.33] : capacité de P5 portée à environ 1 100 KU |
| 093 | Machines M2 to buy    (U) | oui | 0 | **2** ● | **Choix de l'équipe [N33] : 2 machines M2**, pour le produit C. 230 K€ pièce, soit 460 K€ hors taxe, livrées et payées en P5. 60 000 unités par trimestre chacune. Commandées avant de lire l'autorisation de produire C |
| — | Recondition original M1 | oui | NO | **NO** | Fait en P2, une seule fois [U15] |
| 094 | Hiring/Dism. workers  (U) | oui | 60 | **0** ● | Aucune embauche en P4 : 620 ouvriers, 392 disponibles pour 360 postes, soit 32 sans poste ce trimestre. Les embauches pour les 6 lignes neuves se décideront en D5 (environ 105) |
| 095 | Variat. Purch. Power  (%) | oui | 0.00 | **2.00** ● | **Choix de l'équipe [N33] : +2 %.** Notre salaire ouvrier moyen est le plus bas des cinq firmes (1 196 € contre 1 219 € pour F1, F2, F3 et 1 254 € pour F4 [Studies, P3]) ; les syndicats réclament du pouvoir d'achat [MirageNews P4 p.2]. Coût : environ 118 K€ de résultat opérationnel par trimestre, acquis |

### CSR (4 lignes, dont 1 absente de l'écran)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 087 | Recycling Budget     (KE) | oui | 200 | **250** ● | **Choix de l'équipe [N33] : 250.** 200 K€ en P3 ont porté « Waste management and recycling » de 53,24 à 57,48 |
| 088 | Adapted facilities   (KE) | oui | 125 | **150** ● | **Choix de l'équipe [N33] : 150.** 125 K€ en P3 ont porté « Facilities and accessibility » de 72,54 à 82,14 |
| 096 | Research and Develop.(KE) | oui | 1800 | **800** ● | **Choix de l'équipe [N33] : 800 K€.** Cumul 3 800 K€ : indice estimé 51,6 à 53,8 (hypothèse, trois observations réelles), pour un seuil de 50. Amorti sur 16 trimestres [U04] |
| — | Apply for EcoCert Label (Y/N) | hors écran | NO | **NO** | Ligne de l'export, absente de l'écran de saisie. Conditions et effet inconnus [U34] |

### FINANCES & STK MKT (12 lignes, dont 2 absentes de l'écran)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 097 | Long Term Loan       (KE) | oui | 0 | **0** | Aucun emprunt long terme : la trésorerie de fin de P4 couvre les paiements de P5 (machines et fibre). Plafond : 10 601 K€ [screen Messages, P3] ; taux 17 % × 0,75 |
| 098 | Nb of quarters     2 to 8 | oui | 0 | **0** | Aucun emprunt long terme |
| 101 | Social Effort         (%) | oui | 0.00 | **0.00** | **Saisir 0.00 : les décisions s'additionnent** [§4.3.2 p.41] |
| 102 | Short Term Loan      (KE) | oui | 0 | **0** | Aucun crédit court terme |
| 103 | Invoic.Fact.To BanK  (KE) | oui | 2500 | **0** ● | **Aucun escompte** : la P4 encaisse 26 822 K€ de créances clients [screen Detail of Balance Sheet, P3]. Économie : 4,05 % le trimestre |
| 104 | Commercial Discount   (%) | oui | 0.00 | **0.00** | Pas d'escompte accordé aux clients |
| 105 | Dividends            (KE) | oui | 100 | **200** ● | **Proposition de l'IA, approuvée avec le plan : 200 K€**, soit 0,27 € par action (0,13 € en P3). Objectif de cours [N27] ; en P3, les deux firmes qui versent un dividende sont celles dont le cours monte. Plafond : environ 2 576 K€ [Telex P3, TX31]. Aucun effet sur le résultat |
| 106 | Early repay./LT Loan(Y/N) | oui | NO | **NO** | Aucun remboursement anticipé |
| 107 | Nb new shares issued (KU) | oui | 0 | **0** | Aucune augmentation de capital |
| 108 | Offered Price N.S.    (E) | oui | 0.00 | **0.00** | Aucune augmentation de capital |
| 109 | No Firm  to buy | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie. Aucune offre d'achat |
| 110 | Offered Price         (E) | hors écran | 0.00 | **0.00** | Ligne de l'export, absente de l'écran de saisie. Aucune offre d'achat |

### FORECASTS (4 lignes)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 121 | Sales Forecast (WT)  (KE) | oui | 23000 | **19540** ● | Chiffre d'affaires du scénario central (19 539 K€) |
| 122 | Result Forecast      (KE) | oui | 1700 | **610** ● | Résultat net du scénario central (610 K€) |
| 123 | Cash In Forecast     (KE) | oui | 23000 | **27000** ● | Encaissements, connus d'avance : 26 822 − 293 + 437 + 30 = 26 995. Cette prévision et la suivante font le coefficient sur nos taux [U22] |
| 124 | Cash Out Forecast    (KE) | oui | 23000 | **20960** ● | Décaissements du scénario central, 20 963 (20 696 au bas) |

### PURCHASE OR SALE OF STOCKS (8 lignes, dont 3 absentes de l'écran)

| N° | Libellé de l'export | Écran P4 | P3 saisi | **P4 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 131 | Purch/Sale Shares F1 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 132 | Purch/Sale Shares F2 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 133 | Purch/Sale Shares F3 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 134 | Purch/Sale Shares F4 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 135 | Purch/Sale Shares F5 (Nb) | oui | 0 | **0** | Notre propre action : l'autocontrôle n'est pas autorisé [Telex P3, TX31] |
| 136 | Purch/Sale Shares F6 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie. L'univers compte 5 firmes |
| 137 | Purch/Sale Shares F7 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie. L'univers compte 5 firmes |
| 138 | Purch/Sale Shares F8 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie. L'univers compte 5 firmes |

Contrôle du nombre de lignes : 11 + 11 + 11 + 8 + 5 + 8 + 4 + 12 + 4 + 8 = **82**, dont 65 à l'écran et 17 hors écran. 23 lignes changent par rapport à P3.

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
16. **121 à 124 saisies** : 19540, 610, 27000, 20960.
17. **131 à 135 = 0.**
18. Une deuxième personne relit les valeurs à l'écran. Après le dépôt, exporter les décisions dans `DECISION/P4/DECISION_P4_OFFICIAL.XLS`.

## 4. Ce que ces décisions devraient donner

| | Demande −20 % | Demande −10 % | Central | P3 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 464 | 522 | 580 | 506 |
| Ventes A-MR, KU | 138 | 155 | 172 | 160 |
| Ventes B-TO, KU | 123 | 139 | 154 | 242 |
| Ventes B-MR, KU | 51 | 51 | 51 | 328 |
| **Chiffre d'affaires, K€** | 15 837 | 17 689 | **19 539** | 24 435 |
| **Résultat opérationnel, K€** | 369 | 882 | **1 389** | 3 540 |
| **Résultat net, K€** | −96 | 275 | **610** | 1 969 |
| **Trésorerie de fin, K€** | 6 555 | 6 324 | **6 057** | 24 |
| Stock fin A-TO / A-MR / B-TO / B-MR, KU | 116 / 34 / 31 / 0 | 58 / 17 / 15 / 0 | 0 / 0 / 0 / 0 | 20 / 0 / 0 / 0 |
| Valeur du stock, K€ | 6 451 | 5 202 | 3 954 | 3 052 |
| Fibre N / fibre S en fin de période, KU | 2 797 / 714 | 2 797 / 714 | 2 797 / 714 | 1 445 / 1 962 |
| Indice R&D estimé | 51,6 à 53,8 | 51,6 à 53,8 | 51,6 à 53,8 | 47,58 |

Il n'y a pas de scénario haut : au scénario central, tout ce qui est produit est vendu.

**Hypothèses de ventes.** Saison : A au quatrième trimestre = 1,25 fois le troisième (trois ans d'historique [§1.2.2.1 p.12]) ; B-TO = 0,72 fois et B-MR = 0,89 fois le troisième (imports de l'historique [`AI_CONTEXT/DATA/history_market_competition.md`]). Effet des prix : 5 % de volume par point de prix en traditionnel, 7 % en grande surface (ordres de grandeur tirés des écarts entre firmes en P1 à P3, pas des élasticités données par le jeu). Quota d'imports gelé à 20 % [Telex P4, TX49].

**Pourquoi le résultat est sous celui de P3.** Calcul : P3 a vendu 250 KU de stock et 1 235 KU en tout, contre 957 KU disponibles en P4 ; la reprise de congés payés allégeait la charge de personnel de P3 d'environ 0,9 M€ ; la fibre N du nouveau contrat relève le coût moyen du stock de 0,98 à 1,233 € l'unité ; s'y ajoutent les 2 % de salaires et 75 K€ de budgets RSE.

- Heures supplémentaires : 10,0 % à 96 % de présence (9,7 % à 96,3 % comme en P3 ; 11,2 % à 95 %). Chômage technique : 32 ouvriers, 5 % de l'effectif.
- Impôt compté à 34 %, comme en P1, P2 et P3.
- Coût de production calculé : A-TO 14,0 €, A-MR 12,16 €, B-TO 14,99 €, B-MR 14,26 € (12,66, 11,71, 13,85 et 13,47 € en P3).

## 5. Alertes

- **Chiffre d'affaires et résultat net seront sous ceux de P3** : environ 19 539 K€ et 610 K€ au central, contre 24 435 et 1 969. L'objectif de croissance n'est pas tenu ce trimestre ; la capacité commandée et le produit C doivent le rétablir en P5.
- **Étude H non prise** (choix de l'équipe [N33]). Le calcul lui donnait un résultat opérationnel de 2 248 K€ en P4 au lieu de 1 389, avec 132 ouvriers sans poste. Elle peut se rediscuter en D5 : les machines neuves donneront alors un poste aux 100 ouvriers libérés. Son prix de P5 et le maintien de l'offre ne sont pas connus [U94].
- **Le contrat de fibre N coûte environ 403 K€ de résultat opérationnel en P4** (coût moyen du stock). Sans lui, le résultat net central serait de 876 K€. En échange, le prix est fixé à 1,482 € jusqu'en P7.
- **Machines M2 commandées avant l'autorisation.** L'indice estimé (51,6 à 53,8) repose sur trois observations ; une partie de la dépense peut être perdue [U04]. Si l'indice finit sous 50, les deux M2 attendent un trimestre.
- **Trésorerie de fin : environ 6 057 K€**, au-dessus des 500 K€ visés. C'est voulu : la P5 paiera 2 376 K€ de machines et 8 136 K€ de fibre (5 513 du nouveau contrat, 2 623 de l'ancien), et le plafond d'escompte de P5 est en renégociation [MirageNews P4 p.2]. L'excédent est placé d'office en bons de caisse [§5.3.1 p.53].
- **32 ouvriers sans poste** en P4 (5 %), payés à 50 % [§4.4.1.2 p.41-42]. Ils auront un poste en P5 sur les lignes neuves.
- **P5** : environ 105 embauches pour servir 6 lignes de plus ; commande de fibre S (il en restera 714 KU) ; prix et qualité de C à fixer ; la firme 4 le vend 56,00 € en traditionnel et 51,52 € net en grande surface.
- **B-MR à 51 KU** : la demande estimée est de 229 KU. Le couple est presque à l'arrêt un trimestre ; à 20 % d'heures supplémentaires, il aurait 136 KU, pour 154 K€ de résultat opérationnel en moins.
- **Demande.** Si elle est 10 % sous l'estimation, le chiffre d'affaires est de 17 689 K€ et le résultat net de 275 K€ ; l'invendu de A-TO (58 KU) se vendra en P5, pic de saison de A.
- **Firme 4** : 920 ouvriers, A-TO à 19,40 €, produit C depuis P3, 25,65 % du marché.
- **Écarts de qualité** : 70 points entre A-TO et A-MR, 20 points entre B-TO et B-MR. Le manuel en autorise 10 [§3.2.2.2 p.27-28] ; le logiciel l'accepte et les concurrents le font [U74, U86]. Choix de l'équipe [N14, N29].

## 6. Contre les conseils du professeur

| Conseil | Ce que fait D4 |
|---|---|
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 18 lignes à 110 %, pas d'heures supplémentaires au-delà de 10 % |
| A2 : coût de revient | Suivi : coûts par produit de P3 lus, recalculés pour P4 |
| A3 : fonds de roulement | Le stock de fibre remonte (3 954 K€ en fin de P4) : c'est la première livraison du contrat |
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

## 9. Alignement sur l'export (17/12/2026, 17:20)

Export lu : `DECISION/P4/DECISION_P4_OFFICIAL.XLS` (enregistré à 16:45). **L'export prévaut.** Écarts entre ce fichier et ce qui a été saisi, sur les 82 lignes :

| Ligne | Préparé | Saisi |
|---|---:|---:|
| 121 Sales forecast | 19540 | **19500** |
| 122 Net result forecast | 610 | **600** |
| 124 Cash out forecast | 20960 | **21000** |

Les 79 autres lignes ont été saisies comme préparées. 097 et 098 sont restées à 0 : pas d'emprunt long.

## 10. Résultat obtenu en P4

| | Prévu (central) | Réalisé |
|---|---:|---:|
| Chiffre d'affaires, K€ | 19 539 | **19 539** |
| Résultat opérationnel, K€ | 1 389 | **1 244** |
| Résultat net, K€ | 610 | **514** |
| Trésorerie de fin, K€ | 6 057 | **6 124** |
| Indice R&D | 51,6 à 53,8 | **53,27** |
| Indicateur RSE | — | **73,58** (67,52 en P3) |
| Cours de l'action, € | — | **34,48** (32,46 en P3) |

Tout a été vendu : 580 KU de A-TO, 172 de A-MR, 154 de B-TO, 51 de B-MR. Produit C autorisé pour P5. L'écart de 145 K€ sur le résultat opérationnel vient du taux de congés payés (1,1 % imprimé contre 4,5 % attendu) et de la présence (95,4 % contre 96 %, soit 10,7 % d'heures supplémentaires). Détail : `RESULTAT/P4/ANALYSE_P4_REEL.md`.
