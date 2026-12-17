# Decisions Firm 5 — P5 (vrai jeu, D5) — DÉCISION OFFICIELLE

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

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** La colonne P4 est relue dans l'export `DECISION/P4/DECISION_P4_OFFICIAL.XLS`. Les lignes qui changent par rapport à P4 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/mirage_model.py` (version du 17/12 à 17:10). Avec les ventes réelles, ce modèle retombe à 3, 9, 2 et 31 K€ près sur le résultat opérationnel des vraies P1, P2, P3 et P4. **Le produit C y est ajouté sans vérification sur un tour réel** : même main-d'œuvre et mêmes coûts directs par unité que A et B (hypothèse). Les ventes de P5 sont des scénarios. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

## 0. Fiche de saisie : les valeurs à taper, dans l'ordre de l'écran

Une valeur par ligne de l'écran. ● = valeur différente de celle de P4. Les raisons sont en section 2.

**PRODUCT A**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 011 | A TO Cat. Price (E/Unity) | **21.00** | 21.00 |
| 012 | Promotion  (E/Unity) | **0.30** | 0.30 |
| 013 | Production      (KU) | **770** ● | 560 |
| 014 | Produced Quality (%) | **100** | 100 |
| 015 | Recy. Packaging(Y/N) | **YES** | YES |
| 021 | A MR Cat. Price (E/Unity) | **21.00** | 21.00 |
| 022 | Rebate MR        (%) | **15.00** | 15.00 |
| 023 | Promotion  (E/Unity) | **0.50** | 0.50 |
| 024 | Production      (KU) | **195** ● | 172 |
| 025 | Produced Quality (%) | **30** | 30 |
| 026 | Recy. Packaging(Y/N) | **YES** | YES |

**PRODUCT B**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 031 | B TO Cat. Price (E/Unity) | **21.50** | 21.50 |
| 032 | Promotion  (E/UnitY) | **0.45** | 0.45 |
| 033 | Production      (KU) | **115** ● | 154 |
| 034 | Produced Quality (%) | **60** | 60 |
| 035 | Recy. Packaging(Y/N) | **YES** | YES |
| 041 | B MR Cat. Price (E/Unity) | **21.50** | 21.50 |
| 042 | Rebate MR        (%) | **7.30** | 7.30 |
| 043 | Promotion  (E/Unity) | **0.60** | 0.60 |
| 044 | Production      (KU) | **115** ● | 51 |
| 045 | Produced Quality (%) | **40** | 40 |
| 046 | Recy. Packaging(Y/N) | **YES** | YES |

**PRODUCT C**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 051 | C TO Cat. Price (E/Unity) | **55.00** ● | 0.00 |
| 052 | Promotion  (E/Unity) | **1.00** ● | 0.00 |
| 053 | Production      (KU) | **80** ● | 0 |
| 054 | Produced Quality (%) | **100** ● | 0 |
| 055 | Recy. Packaging(Y/N) | **YES** ● | NO |
| 061 | C MR Cat. Price (E/Unity) | **55.00** ● | 0.00 |
| 062 | Rebate MR        (%) | **9.00** ● | 0.00 |
| 063 | Promotion  (E/Unity) | **1.00** ● | 0.00 |
| 064 | Production      (KU) | **40** ● | 0 |
| 065 | Produced Quality (%) | **100** ● | 0 |
| 066 | Recy. Packaging(Y/N) | **YES** ● | NO |

**MARKETING**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 071 | Nb. of Salesmen T.O. | **40** ● | 35 |
| 072 | Commission (%   Sales) | **0.50** | 0.50 |
| 073 | Coded Studies (A..D) or N | **N** | N |
| 074 | Coded Studies (E..H) or N | **G** | G |
| 075 | Nb. of Salesmen M.R. | **12** | 12 |
| 076 | Quaterly bonus(E/Salesm.) | **600** | 600 |
| 078 | Advertising TO (K€) | **650** ● | 450 |
| 079 | Advertising MR (K€) | **200** ● | 150 |

**SUPPLY & MAINTENANCE**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 080 | Raw Mat. N order (KU/per) | **3100** | 3100 |
| 081 | Contract Duration  1 to 4 | **4** | 4 |
| 082 | Raw Mat. S order (KU/per) | **2100** ● | 0 |
| 083 | Contract Duration  1 to 4 | **4** ● | 0 |
| 086 | Maintenance         (Y/N) | **YES** | YES |

**PRODUCTION**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 089 | Nb of active Mach. M1 (U) | **22** ● | 18 |
| 090 | Nb of active Mach. M2 (U) | **2** ● | 0 |
| 091 | Old Machines M1 sold  (U) | **0** | 0 |
| 092 | Machines M1 to buy    (U) | **4** | 4 |
| 093 | Machines M2 to buy    (U) | **1** ● | 2 |
| — | Recondition original M1 | **NO** | NO |
| 094 | Hiring/Dism. workers  (U) | **110** ● | 0 |
| 095 | Variat. Purch. Power  (%) | **2.00** | 2.00 |

**CSR**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 087 | Recycling Budget     (KE) | **350** ● | 250 |
| 088 | Adapted facilities   (KE) | **150** | 150 |
| 096 | Research and Develop.(KE) | **800** | 800 |

**FINANCES & STK MKT**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 097 | Long Term Loan       (KE) | **4000** ● | 0 |
| 098 | Nb of quarters     2 to 8 | **8** ● | 0 |
| 101 | Social Effort         (%) | **0.00** | 0.00 |
| 102 | Short Term Loan      (KE) | **0** | 0 |
| 103 | Invoic.Fact.To BanK  (KE) | **3000** ● | 0 |
| 104 | Commercial Discount   (%) | **0.00** | 0.00 |
| 105 | Dividends            (KE) | **200** | 200 |
| 106 | Early repay./LT Loan(Y/N) | **NO** | NO |
| 107 | Nb new shares issued (KU) | **0** | 0 |
| 108 | Offered Price N.S.    (E) | **0.00** | 0.00 |

**FORECASTS**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 121 | Sales Forecast (WT)  (KE) | **30330** ● | 19500 |
| 122 | Result Forecast      (KE) | **3540** ● | 600 |
| 123 | Cash In Forecast     (KE) | **32440** ● | 27000 |
| 124 | Cash Out Forecast    (KE) | **32270** ● | 21000 |

**PURCHASE OR SALE OF STOCKS**

| N° | Libellé | À taper | P4 |
|---|---|---:|---:|
| 131 | Purch/Sale Shares F1 (Nb) | **0** | 0 |
| 132 | Purch/Sale Shares F2 (Nb) | **0** | 0 |
| 133 | Purch/Sale Shares F3 (Nb) | **0** | 0 |
| 134 | Purch/Sale Shares F4 (Nb) | **0** | 0 |
| 135 | Purch/Sale Shares F5 (Nb) | **0** | 0 |

76 lignes : les 65 de l'écran de P4 et les 11 lignes du produit C, qui doivent apparaître maintenant que C est autorisé. Les 6 autres lignes de l'export (« Apply for EcoCert Label », 109, 110, 136, 137, 138) n'étaient pas à l'écran ; leurs valeurs (0 ou NO) sont en section 2. **Si les lignes du produit C ne sont pas à l'écran, ou si une ligne inconnue apparaît, le signaler à l'animateur avant de valider.**

## 1. Le plan en une page

**L'idée du trimestre.** P5 est le pic de saison de A et le premier trimestre du produit C. On met en service les 6 machines livrées, on lance C-TO, on pousse la vente (publicité, vendeurs) et on commande la capacité de P6 à P8.

| Produit-canal | Production | Demande centrale (hypothèse) | Prix | Qualité |
|---|---:|---:|---|---:|
| A-TO | **770 KU** (560 en P4) | 750 KU | 21,00 € | 100 |
| A-MR | **195 KU** (172) | 195 KU | 17,64 € net | 30 |
| B-TO | **115 KU** (154) | 115 KU | 21,50 € | 60 |
| B-MR | **115 KU** (51) | 115 KU | 19,72 € net | 40 |
| **C-TO** | **80 KU** (nouveau) | 60 à 120 KU, central 90 | **55,00 €** | 100 |
| **C-MR** | **40 KU** (nouveau) | 25 à 40 KU, central 40 | **50,05 € net** | 100 |

Production totale : **1315 KU** (1195 sur 22 lignes M1, 120 sur 2 lignes M2), contre 937 KU en P4.

**Où va la trésorerie de 6 124 K€. Il n'y a pas d'excédent.** P5 paie 8 137 K€ de fibre achetée en P4, 2 376 K€ de machines, 3 908 K€ de TVA et l'impôt du trimestre [screen Detail of Balance Sheet, Messages, P4]. Calcul : sans financement, la fin de P5 serait vers −2 200 K€. Avec 3 000 K€ d'escompte, elle est à **693 K€** au central (630 au haut, 1 460 au bas : plus on vend, plus l'impôt et les frais de vente sortent).

**Propositions de l'IA à confirmer par l'équipe** (une ligne chacune, valeur de repli entre parenthèses) :

| Sujet | Proposé | Repli |
|---|---|---|
| Prix et qualité de C-TO (051, 054) | 55,00 € ; 100 % N | 54,00 € comme F4 |
| Produit C sur deux canaux (053 = 80, 064 = 40) | Vendre plus dès le lancement [N36] | Tout en TO : 053 = 120, 061 = 0.00, 062 = 0.00, 063 = 0.00, 064 = 0, 065 = 0, 066 = NO |
| Machines pour P6 (092, 093) | 4 M1 + 1 M2, 1 650 K€ hors taxe payés en P6 | 0 et 0 |
| Vendeurs TO (071) | 40 | 35 |
| Publicité (078, 079) | 650 et 200 | 450 et 150 |
| Salaires (095) | +2,0 % [N35] | 1.00 |
| Rachat d'actions (135) | 0 : pas de trésorerie disponible | 22500 avec 103 = 4200 |
| R&D (096) | 800 K€ | 400 |
| Emprunt long pour P6 (097, 098) | 4 000 K€ sur 8 trimestres | 0 et 0 |
| Fibre N et S (080 à 083) | 3 100 × 4 et 2 100 × 4 | Minimum pour produire ce jeu : 080 = 300 avec 081 = 1, et 082 = 880 avec 083 = 1 |

## 2. Les 82 lignes

### PRODUCT A (11 lignes)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 011 | A TO Cat. Price (E/Unity) | oui | 21.00 | **21.00** | Inchangé depuis la hausse de P4. En P4 : F4 à 19,40 (897 KU), F1 à 20,40, F2 et nous à 21,00, F3 à 21,80, imports à 18,40 [screen Competition, P4]. Nous avons vendu tout le stock (580 KU) avec 3,15 % de rupture [Study G(1), P4] |
| 012 | Promotion  (E/Unity) | oui | 0.30 | **0.30** | Inchangée. La promotion est le dernier critère en TO (étude D) |
| 013 | Production      (KU) | oui | 560 | **770** ● | Demande de P4 : 580 KU vendus × 1,0315 de rupture = 598 KU [Study G(1), P4]. Saison : le premier trimestre vaut 1/0,84 = 1,19 fois le quatrième sur trois ans d'historique [§1.2.2.1 p.12], soit 712 KU ; publicité et vendeurs en plus, ruptures de F1 (16,7 %) et F2 (23,3 %) en P4 : central à 750 KU (hypothèse). Marge par unité la plus haute de A et B (4,68 € en P4 [screen Profit/Product, P4]) |
| 014 | Produced Quality (%) | oui | 100 | **100** | 100 % de fibre N, positionnement haut de gamme |
| 015 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |
| 021 | A MR Cat. Price (E/Unity) | oui | 21.00 | **21.00** | Égal au prix catalogue de A-TO [§2.2.1 p.20] |
| 022 | Rebate MR        (%) | oui | 15.00 | **15.00** | Inchangée : net 17,64 € au-delà de 100 KU. En P4 : imports 16,78, nous 17,64, F4 17,65, F1 18,25, F3 19,17 ; tout vendu (172 KU), aucune rupture |
| 023 | Promotion  (E/Unity) | oui | 0.50 | **0.50** | Inchangée |
| 024 | Production      (KU) | oui | 172 | **195** ● | 172 KU vendus en P4 (21,3 % du marché) × 1,19 de saison = 205 KU ; 195 KU retenus car la capacité va d'abord à A-TO (marge A-MR : 2,75 € en P4) |
| 025 | Produced Quality (%) | oui | 30 | **30** | Inchangée, choix de l'équipe [N30]. 1,5 unité de N et 3,5 de S par produit |
| 026 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT B (11 lignes)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 031 | B TO Cat. Price (E/Unity) | oui | 21.50 | **21.50** | Inchangé depuis P4. En P4 : F4 20,40, imports 20,48, F1 21,40, nous 21,50, F2 21,90, F3 23,00. Égal à 041 |
| 032 | Promotion  (E/UnitY) | oui | 0.45 | **0.45** | Inchangée |
| 033 | Production      (KU) | oui | 154 | **115** ● | 154 KU vendus en P4 sans rupture. B est à contre-saison et le premier trimestre est son creux : marché B-TO de 580 KU en P1 contre 838 en P4 [Study G(2)] ; 154 × 0,74 = 114 KU (hypothèse de saison) |
| 034 | Produced Quality (%) | oui | 60 | **60** | Inchangée [N29]. 4,2 unités de N et 2,8 de S par produit |
| 035 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |
| 041 | B MR Cat. Price (E/Unity) | oui | 21.50 | **21.50** | Égal à 031 : un seul prix catalogue par produit [§2.2.1 p.20] |
| 042 | Rebate MR        (%) | oui | 7.30 | **7.30** | Inchangée. Net 19,72 € au-delà de 100 KU vendus (un point de remise automatique par 100 KU [U36]) |
| 043 | Promotion  (E/Unity) | oui | 0.60 | **0.60** | Inchangée |
| 044 | Production      (KU) | oui | 51 | **115** ● | Demande de P4 : 51 KU vendus × 4,1757 (rupture de 317,57 % [Study G(1), P4]) = 213 KU. Creux de saison au premier trimestre : marché B-MR de 949 KU en P1 contre 1 733 en P4, soit 213 × 0,55 à 0,59 = 117 à 126 KU. 51 KU en P4 → 115 KU |
| 045 | Produced Quality (%) | oui | 40 | **40** | Inchangée [N29]. 2,8 unités de N et 4,2 de S par produit |
| 046 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT C (11 lignes, à l'écran si le produit C est autorisé)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 051 | C TO Cat. Price (E/Unity) | nouveau à l'écran | 0.00 | **55.00** ● | **Lancement de C-TO, priorité de l'équipe et du professeur [N34].** En P4 : F4 à 54,00 € (126 KU, 27 % de rupture), imports à 57,27 € (48 KU, 142 % de rupture) [screen Competition, Study G(1), P4]. 55,00 € : entre les deux, haut de gamme. **Proposition de l'IA, à confirmer** |
| 052 | Promotion  (E/Unity) | nouveau à l'écran | 0.00 | **1.00** ● | Niveau de F4 (1,00 € en TO) [screen Competition, P4]. Proposition de l'IA |
| 053 | Production      (KU) | nouveau à l'écran | 0 | **80** ● | **Deux tiers du produit C en TO [A11].** Les 2 machines M2 font 120 KU théoriques [§3.4.2.2 p.33] (114,6 KU à 95,5 % de présence, soit 4,7 % d'heures supplémentaires) : 80 KU en TO, 40 KU en MR. Marché C-TO de P4 : 240 KU de potentiel, 174 KU vendus [Study G(2), P4]. La demande d'un trimestre de lancement est réduite : 80 KU ont plus de chances de partir en entier que 120 |
| 054 | Produced Quality (%) | nouveau à l'écran | 0 | **100** ● | 100 % de fibre N : 10 unités de N par produit [§3.2.1 p.26]. Positionnement haut de gamme [N13]. Proposition de l'IA |
| 055 | Recy. Packaging(Y/N) | nouveau à l'écran | NO | **YES** ● | RSE [U03] : 2 % du prix catalogue, soit 1,10 € par unité vendue |
| 061 | C MR Cat. Price (E/Unity) | nouveau à l'écran | 0.00 | **55.00** ● | **Lancement de C-MR, sur la question de l'équipe à 17:20 [N36].** Égal à 051 : un seul prix catalogue par produit [§2.2.1 p.20] |
| 062 | Rebate MR        (%) | nouveau à l'écran | 0.00 | **9.00** ● | Net 50,05 € : entre F4 (49,68 € net) et les imports (50,33 € net) [screen Competition, P4]. Aucun point de remise automatique sous 100 KU [U36]. Proposition de l'IA |
| 063 | Promotion  (E/Unity) | nouveau à l'écran | 0.00 | **1.00** ● | Niveau de F4 en MR (1,00 €) [screen Competition, P4] |
| 064 | Production      (KU) | nouveau à l'écran | 0 | **40** ● | Un tiers du produit C. Marché C-MR de P4 : 135 KU de potentiel, 74 KU vendus par F4 sans rupture, imports en rupture de 196 %, soit 53 KU non servis [Study G(1), G(2), P4]. Marge calculée : environ 27 € par unité, contre 32 € en TO |
| 065 | Produced Quality (%) | nouveau à l'écran | 0 | **100** ● | Égale à 054 : le manuel autorise 10 points d'écart au plus entre les deux canaux d'un produit [§3.2.2.2 p.27-28] |
| 066 | Recy. Packaging(Y/N) | nouveau à l'écran | NO | **YES** ● | RSE [U03] |

### MARKETING (8 lignes)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | oui | 35 | **40** ● | **+5 vendeurs TO (35 → 40), proposition de l'IA sur la demande de l'équipe [N34]** : un produit de plus à placer en TO et 30 % de volume en plus. Embauche libre, 1 000 € × indice par vendeur [§2.1.3.1 p.19] ; coût : environ 45 K€ par trimestre. L'effet sur les ventes n'est pas chiffré par le manuel |
| 072 | Commission (%   Sales) | oui | 0.50 | **0.50** | Inchangée |
| 073 | Coded Studies (A..D) or N | oui | N | **N** | Aucune étude A à D. Saisir N, ne pas laisser vide [§7.2.8 p.75-76] |
| 074 | Coded Studies (E..H) or N | oui | G | **G** | Étude de marché à chaque période [N4]. Étude H : non prise en P4 [N33] ; voir l'alerte. Ne jamais ressaisir F |
| 075 | Nb. of Salesmen M.R. | oui | 12 | **12** | Inchangé |
| 076 | Quaterly bonus(E/Salesm.) | oui | 600 | **600** | Inchangée : la prime se décide à chaque période [§2.1.2.3 p.19] |
| 078 | Advertising TO (K€) | oui | 450 | **650** ● | **450 → 650** : lancement de C-TO et objectif de volume [N34]. Proposition de l'IA |
| 079 | Advertising MR (K€) | oui | 150 | **200** ● | **150 → 200** : la publicité est le 2e critère en MR (étude D). Proposition de l'IA |

### SUPPLY & MAINTENANCE (5 lignes)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | oui | 3100 | **3100** | **Second contrat de fibre N, qui s'ajoute à celui de P4 [§3.2.3.2 p.28].** Besoin de P5 : 6 148 KU (dont 1 200 pour C) pour 5 923 KU disponibles (stock 2 823 + livraison de 3 100). Tarif de P5 : 1,334 € au-delà de 3 000 KU sur quatre périodes [screen Raw Materials, P4], moins cher que notre contrat de P4 (1,482 €). Avec 26 lignes M1 et le produit C, la consommation passe à environ 7 000 KU par trimestre |
| 081 | Contract Duration  1 to 4 | oui | 4 | **4** | Quatre périodes : livraisons en P5, P6, P7 et P8. Première livraison payée en P6 : 4 962 K€ taxes comprises |
| 082 | Raw Mat. S order (KU/per) | oui | 0 | **2100** ● | **Contrat de fibre S.** Besoin de P5 : 1 488 KU pour 722 KU en stock. Hausse annoncée du prix de S après +20 % sur le pétrole [Telex P5, TX59]. 2 100 KU : tarif 1,030 € entre 2 000 et 2 500 KU sur quatre périodes [screen Raw Materials, P4] ; B monte en P6 et P7 (pic de saison) |
| 083 | Contract Duration  1 to 4 | oui | 0 | **4** ● | Quatre périodes : prix fixé jusqu'en P8 |
| 086 | Maintenance         (Y/N) | oui | YES | **YES** | Sans entretien, 5 % de capacité perdus par trimestre [§3.4.3.2 p.34] |

### PRODUCTION (8 lignes)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | oui | 18 | **22** ● | 18 lignes d'origine + 4 M1 neuves confirmées [screen Messages, P4] : 1 147 KU théoriques [export P4], 1096 KU à 95,5 % de présence, pour 1195 KU demandés, soit 9,1 % d'heures supplémentaires. Plafond de 10 % [N33] |
| 090 | Nb of active Mach. M2 (U) | oui | 0 | **2** ● | **Les 2 machines M2 confirmées** [screen Messages, P4] ; produit C autorisé [screen CSR, P4] |
| 091 | Old Machines M1 sold  (U) | oui | 0 | **0** | Aucune vente : 30 k€ pièce [MirageNews P5 p.1], et nous manquons de capacité |
| 092 | Machines M1 to buy    (U) | oui | 4 | **4** | **4 M1 de plus pour P6, proposition de l'IA sur la demande de l'équipe [N34].** 360 K€ pièce pour une commande de P5 [MirageService Machine Purchases P3], soit 1 440 K€ hors taxe, livrées et payées en P6. Capacité M1 de P6 : 1 407 KU théoriques. Marchés en manque d'offre en P4 : A-TO 3 391 KU de potentiel pour 2 885 vendus, B-MR 1 733 pour 815 [Study G(2), P4] |
| 093 | Machines M2 to buy    (U) | oui | 2 | **1** ● | **1 M2 de plus pour P6, proposition de l'IA.** 210 K€ hors taxe. Capacité C de P6 : 180 KU. Marché C de P4 : 375 KU de potentiel, 200 KU vendus |
| — | Recondition original M1 | oui | NO | **NO** | Fait en P2, une seule fois [U15] |
| 094 | Hiring/Dism. workers  (U) | oui | 0 | **110** ● | **110 embauches, consigne de l'équipe [N34] ; 5 de plus que le strict besoin, pour ne pas avoir de saisonniers si le taux de congés dépasse 3,5 %** (aucun saisonnier jusqu'à 4,2 %). 620 ouvriers − 20 départs en retraite du trimestre impair + 110 = 710. Postes : 200 en atelier M + 24 lignes × 20 = 680 [§3.3.1 p.29]. À 3,5 % de congés (taux de P1), 685,1 présents. Frais : 400 € × indice par embauche |
| 095 | Variat. Purch. Power  (%) | oui | 2.00 | **2.00** | **+2,0 %.** Salaire ouvrier moyen de P4 : 1 232 € chez nous, 1 243 € chez F1, F2, F3, 1 292 € chez F4 [Studies, P4] ; un écart de salaire avec les concurrents peut coûter en productivité ou en grèves [§4.2.1 p.40]. **Effet sur « Ethical human resources management » : faible.** Historique de la note : 55,47 / 58,79 / 60,75 / 68,84 avec 095 = 0, 1, 0, 2 ; la hausse de P4 vient surtout de l'absence de saisonniers (11,3 % en P3, 0 en P4) [screen CSR et General Infos, P1 à P4]. Attendu en P5 : environ +6 %, à 1.00 comme à 2.00 (calcul des vérificateurs, non documenté par le jeu). **Repli : 1.00**, qui économise environ 75 K€ par trimestre. Coût de 2.00 : environ 150 K€ par trimestre, acquis |

### CSR (4 lignes, dont 1 absente de l'écran)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 087 | Recycling Budget     (KE) | oui | 250 | **350** ● | **250 → 350, demande de l'équipe [N35] : +10 à 20 % sur « Waste management and recycling » (63,66).** Historique : 47,00 / 53,24 / 57,48 / 63,66 pour 100 / 150 / 200 / 250 K€ [screen CSR, P1 à P4]. Attendu avec 350 K€ : +10 à +18 % selon la courbe retenue (calcul, aucune formule donnée par le jeu [U01]). Pour plus de marge sur les +10 % : 400 |
| 088 | Adapted facilities   (KE) | oui | 150 | **150** | Inchangé à 150. « Facilities and accessibility » : 90,79 [screen CSR, P4] |
| 096 | Research and Develop.(KE) | oui | 800 | **800** | **800 K€.** Cumul 4600 K€ : indice estimé 58,6 (53,27 pour 3 800 K€). Au-dessus de 50, la consommation de fibre de A et B baisse : 0,65 % en P4 pour 3,27 points, soit 0,2 % par point (calcul sur les matières consommées de P4). **Le professeur indique que l'indice se déprécie [A12]** : si l'indice suit la valeur nette de l'actif (amorti sur 16 trimestres [U04]), il faut environ 250 K€ par trimestre pour ne pas reculer ; 800 K€ couvrent les deux lectures |
| — | Apply for EcoCert Label (Y/N) | hors écran | NO | **NO** | Ligne de l'export, absente de l'écran de saisie jusqu'en P4. Label non acquis [screen CSR, P4] ; conditions inconnues [U34]. **À demander à l'animateur** |

### FINANCES & STK MKT (12 lignes, dont 2 absentes de l'écran)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 097 | Long Term Loan       (KE) | oui | 0 | **4000** ● | **Emprunt long de 4 000 K€, proposition de l'IA, à confirmer (repli : 0).** Demandé en P5, il arrive en P6 [§5.2.2.1.1 p.48], quand il faudra payer environ 13 070 K€ de fibre et 1 980 K€ de machines. Il finance les machines : 1 980 K€ payés en P5 et 1 650 K€ commandés [A9]. Taux : 14 % × 0,75 = 10,5 % l'an, soit 2,6 % le trimestre contre 3,15 % pour l'escompte. Plafond : 11 452 K€ [screen Messages, P4] |
| 098 | Nb of quarters     2 to 8 | oui | 0 | **8** ● | 8 trimestres. Repli : 0 si 097 = 0 |
| 101 | Social Effort         (%) | oui | 0.00 | **0.00** | **Saisir 0.00 : les décisions s'additionnent** [§4.3.2 p.41] |
| 102 | Short Term Loan      (KE) | oui | 0 | **0** | Aucun crédit court terme |
| 103 | Invoic.Fact.To BanK  (KE) | oui | 0 | **3000** ● | **Escompte de 3 000 K€.** Sans lui, la fin de P5 serait à −2 245 K€ : P5 paie 8 137 K€ de fibre, 2 376 K€ de machines et l'impôt du trimestre. Coût : 0,9 × 14 % / 4 = 3,15 %, soit 94 K€. Plafond de l'année : 40 % des créances [MirageNews P5 p.1] |
| 104 | Commercial Discount   (%) | oui | 0.00 | **0.00** | Pas d'escompte accordé aux clients |
| 105 | Dividends            (KE) | oui | 200 | **200** | Inchangé à 200 K€, soit 0,27 € par action (750 000 actions). Objectif de cours [N27]. Pas de hausse : P5 a besoin d'escompte |
| 106 | Early repay./LT Loan(Y/N) | oui | NO | **NO** | Aucun remboursement anticipé |
| 107 | Nb new shares issued (KU) | oui | 0 | **0** | Aucune augmentation de capital |
| 108 | Offered Price N.S.    (E) | oui | 0.00 | **0.00** | Aucune augmentation de capital |
| 109 | No Firm  to buy | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie jusqu'en P4. Aucune offre d'achat |
| 110 | Offered Price         (E) | hors écran | 0.00 | **0.00** | Ligne de l'export, absente de l'écran de saisie jusqu'en P4. Aucune offre d'achat |

### FORECASTS (4 lignes)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 121 | Sales Forecast (WT)  (KE) | oui | 19500 | **30330** ● | Chiffre d'affaires du scénario central (30 332 K€) |
| 122 | Result Forecast      (KE) | oui | 600 | **3540** ● | Résultat net du scénario central (3 537 K€) |
| 123 | Cash In Forecast     (KE) | oui | 27000 | **32440** ● | Encaissements : 23 447 − 234 + 437 + 186 + 5 600 de bons de caisse + 3 000 d'escompte = 32 436 [screen Cash situation, P4] |
| 124 | Cash Out Forecast    (KE) | oui | 21000 | **32270** ● | Décaissements du scénario central, 32 267 |

### PURCHASE OR SALE OF STOCKS (8 lignes, dont 3 absentes de l'écran)

| N° | Libellé de l'export | Écran P5 | P4 saisi | **P5 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 131 | Purch/Sale Shares F1 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 132 | Purch/Sale Shares F2 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 133 | Purch/Sale Shares F3 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 134 | Purch/Sale Shares F4 (Nb) | oui | 0 | **0** | Aucun achat d'actions |
| 135 | Purch/Sale Shares F5 (Nb) | oui | 0 | **0** | **Rachat d'actions demandé par l'équipe « s'il reste de la trésorerie » [N35] : il n'en reste pas en P5** (fin de période vers −2 200 K€ sans escompte). Autocontrôle autorisé jusqu'à 10 % depuis P5 [Telex P5, TX56]. **Option si l'équipe le veut quand même : 135 = 22500** (3 % des 750 000 actions [§5.1.1.1.1 p.46], unité : nombre d'actions [`01_DECISIONS.md` §8]), **avec 103 = 4200** et 123 et 124 relevées de 1 200 et de 1 000. L'achat se fait au cours de fin de P5, inconnu [`01_DECISIONS.md` §10] : 776 K€ à 34,48 €, 990 K€ à 44 €, 1 215 K€ à 54 €. Aucun document n'établit l'effet sur le cours. Vérifier l'unité à l'écran et demander à l'animateur si la ligne accepte nos propres actions |
| 136 | Purch/Sale Shares F6 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie jusqu'en P4. L'univers compte 5 firmes |
| 137 | Purch/Sale Shares F7 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie jusqu'en P4. L'univers compte 5 firmes |
| 138 | Purch/Sale Shares F8 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie jusqu'en P4. L'univers compte 5 firmes |

Contrôle du nombre de lignes : 11 + 11 + 11 + 8 + 5 + 8 + 4 + 12 + 4 + 8 = **82**, dont 76 attendues à l'écran et 6 hors écran. 32 lignes changent par rapport à P4.

## 3. Contrôles avant de valider

1. **Production** : 013 = 770, 024 = 195, 033 = 115, 044 = 115 (total 1195) ; **053 = 80, 064 = 40** (total 120).
2. **021 = 011 = 21.00** et **041 = 031 = 21.50**. **061 = 051 = 55.00**, 062 = 9.00.
3. **025 = 30, 034 = 60, 045 = 40, 054 = 065 = 100.**
4. **089 = 22 et 090 = 2** : sans cela, les machines neuves ne tournent pas.
5. **094 = 110.**
6. **080 = 3100, 081 = 4, 082 = 2100, 083 = 4.**
7. **092 = 4 et 093 = 1** : ne pas inverser. 091 = 0. Recondition = NO.
8. **071 = 40, 075 = 12, 078 = 650, 079 = 200.**
9. **095 = 2.00, 087 = 350, 088 = 150, 096 = 800.**
10. **073 = N, 074 = G.**
11. **103 = 3000** (escompte). **097 = 4000, 098 = 8** (ou 0 et 0 si l'équipe refuse l'emprunt). 101 = 0.00, 102 = 0.
12. **105 = 200.**
13. **121 à 124** : 30330, 3540, 32440, 32270.
14. **131 à 135 = 0.**
15. Une deuxième personne relit à l'écran. Après le dépôt, exporter les décisions dans `DECISION/P5/DECISION_P5_OFFICIAL.XLS`.

## 4. Ce que ces décisions devraient donner

| | Bas (−10 %, C-TO 60) | Central | Haut (+10 %, C-TO 120) | P4 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 675 | 750 | 770 | 580 |
| Ventes A-MR, KU | 176 | 195 | 195 | 172 |
| Ventes B-TO, KU | 104 | 115 | 115 | 154 |
| Ventes B-MR, KU | 104 | 115 | 115 | 51 |
| **Ventes C-TO, KU** | 60 | 80 | 80 | 0 |
| **Ventes C-MR, KU** | 25 | 40 | 40 | 0 |
| **Chiffre d'affaires, K€** | 26 088 | **30 332** | 30 752 | 19 539 |
| **Résultat opérationnel, K€** | 3 962 | **5 676** | 5 799 | 1 244 |
| **Résultat net, K€** | 2 406 | **3 537** | 3 619 | 514 |
| **Trésorerie de fin, K€** | 1 460 | **693** | 630 | 6 124 |
| Stock fin A-TO / A-MR / B-TO / B-MR / C-TO / C-MR, KU | 95 / 20 / 12 / 12 / 20 / 15 | 20 / 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 / 0 | 0 |
| Fibre N / fibre S en fin de période, KU | 2 960 / 1 360 | 2 960 / 1 360 | 2 960 / 1 360 | 2 823 / 722 |
| Indice R&D estimé | 58,6 | 58,6 | 58,6 | 53,27 |

**Hypothèses.** Saison de A : premier trimestre = 1,19 fois le quatrième [§1.2.2.1 p.12]. Saison de B : creux au premier trimestre, coefficient 0,55 à 0,74 tiré des marchés réels de P1 et P4 [Study G(2)]. C-TO : la demande d'un trimestre de lancement est réduite (observé sur A-MR en P1) ; les ruptures de F4 et des imports en P4 laissaient 102 KU de demande non servie. Présence 95,5 % (95,4 % en P4). Congés payés 3,5 % comme en P1 (1,1 % imprimé en P4 : à 1,1 %, le résultat opérationnel central serait de 5 561 K€). Impôt 34 %. Amortissement des machines neuves : 5 % par trimestre (hypothèse).

- Heures supplémentaires : 9,1 % au central. Saisonniers : 0,0 ; chômage technique : 5,1 ouvriers.
- Coût de production calculé : A-TO 13,78 €, A-MR 12,38 €, B-TO 15,32 €, B-MR 14,76 €, C-TO 20,66 € (14,09, 12,26, 15,08 et 14,35 € en P4).
- Sans le produit C (2 lignes M2 à l'arrêt, 40 embauches de moins), le résultat opérationnel central serait de 1 767 K€ : le produit C apporte environ 3 909 K€ pour 120 KU vendus.
- **Deux canaux contre tout en TO** (120 KU en C-TO, pas de C-MR), résultat opérationnel : bas 3 962 contre 3 272 K€ ; central 5 676 contre 4 897 ; haut 5 799 contre 5 974. Deux canaux gagnent tant que C-TO ne se vend pas à 120 KU dès le lancement ; ils perdent environ 5 € par unité passée en MR si C-TO se vendait en entier.

## 5. Alertes

- **Étude H** (réorganisation de l'atelier M, 100 postes au lieu de 200, 10 à 25 % de fibre en moins, environ 11 000 K€ taxes comprises [U94]). Non prise en P4 par choix de l'équipe [N33], non reprise ici. Calcul : avec 8 à 9 M€ de fibre consommée par trimestre, elle vaudrait de l'ordre de 1,5 M€ de résultat opérationnel par trimestre de P6 à P8, et les 100 ouvriers libérés auraient un poste sur les lignes neuves (105 embauches évitées). Elle demanderait environ 10 M€ d'escompte et de crédit en P5. Son prix de P5 et le maintien de l'offre ne sont pas connus : **à demander à l'animateur si l'équipe veut la reconsidérer**.
- **Fibre.** Sans commande, il manque 224 KU de N et 766 KU de S pour produire ce jeu. Les deux contrats proposés engagent 4 135 + 2 163 = 6 298 K€ hors taxe par trimestre jusqu'en P8, en plus des 4 594 K€ du contrat de P4 jusqu'en P7. Paiement de P6 pour la fibre : environ 13 070 K€ taxes comprises.
- **P6 : besoin de financement probable.** P6 paiera la fibre (13 070 K€) et les machines (1 980 K€ taxes comprises) et encaissera les ventes de P5. L'escompte (40 % des créances) suffit ; l'emprunt long de 4 000 K€ proposé en 097 arrive en P6 et coûte moins cher [§5.2.2.1.1 p.48]. Estimation, non passée par le modèle : P6 manquerait d'environ 5 000 à 6 000 K€ sans financement.
- **C-TO : la demande du trimestre de lancement n'est pas connue.** Fourchette de 60 à 120 KU. L'invendu reste en stock et se vend en P6 ; il ne se perd pas.
- **Modèle du produit C non vérifié** : coût de production de C calculé à 20,66 €, dont 13,53 € de fibre N. À recaler sur le résultat de P5.
- **Congés payés.** Si le taux de P5 est de 1,1 % comme en P4 et non 3,5 %, une quinzaine d'ouvriers seront sans poste ; ils serviront les 5 lignes de P6.
- **TVA sur achats.** Le telex TX44 annonce un remboursement anticipé de 25 % en P5 [U90]. Le calcul ne compte que les 437 K€ habituels ; si l'anticipation porte sur la TVA des achats de P4 (1 356 K€), environ 340 K€ de plus entreront en P5.
- **RSE, demande de +10 à 20 % sur trois notes [N35].** Lecture des quatre périodes (calcul, non documenté par le jeu) : chaque note fait la moitié du chemin vers une cible fixée par les décisions du trimestre ; « Financial ethics » suit exactement 75 / 87,5 / 93,75 / 96,88. Attendu en P5 : **« Waste management and recycling » +10 à +18 %** avec 087 = 350 ; **« Ethical human resources management » environ +6 %** (72,9 à 73,7), la cible dépendant surtout de l'absence de saisonniers, d'où 094 = 110 ; **« Ecological impact (machines) » +3 à +13 %** : aucune ligne ne l'adresse, la cible est restée à 52,5 de P1 à P3 puis 59,7 en P4, trimestre de la commande des 6 machines et du passage de l'indice R&D au-dessus de 50. Les +10 % ne sont probables que pour le recyclage.
- **Plafonds de P5** : court terme 60 % des stocks, long terme 70 % des capitaux propres ; taux 14 % × 0,75 [MirageNews P5 p.1 ; screen Messages, P4].
- **Écarts de qualité** : 70 points entre A-TO et A-MR, 20 points entre B-TO et B-MR. Le manuel en autorise 10 [§3.2.2.2 p.27-28] ; le logiciel l'accepte [U74, U86]. Choix de l'équipe [N14, N29].
- **Firme 4** : cours 54,11 €, 27,9 % du marché, 920 ouvriers, 72 % du marché de C, augmentation de capital de 150 actions à 30,00 [screen Stock Market, P4]. F1, F2, F3 reculent (cours 15,67 à 18,08 €).

## 6. Contre les conseils du professeur

| Conseil | Ce que fait D5 |
|---|---|
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 24 lignes en service, 1315 KU contre 937 |
| A2 : coût de revient | Suivi : coûts par produit de P4 lus ; C estimé |
| A3 : fonds de roulement | Le stock de fibre monte (5 570 K€ de stocks en fin de P5) : prix fixés avant la hausse annoncée de S |
| A4, A10 : nouvelles machines | Suivi : 6 mises en service, 5 commandées |
| A5 : cohérence, deux canaux au plus | Suivi : C lancé sur les deux canaux déjà servis |
| A11 : priorité à C-TO | Suivi : deux tiers du produit C en TO, prix catalogue fixé sur le TO |
| A7 : contrats d'avance, études utiles | Contrats de fibre sur quatre périodes. Étude H non prise |
| A8 : masse salariale | Elle monte : 105 embauches, +2,0 % |
| A9 : le cash ; long terme pour l'investissement | Suivi : escompte pour le besoin de P5, emprunt long de 4 000 K€ pour 3 630 K€ de machines |
| A0 : RSE | Suivi : budget 087 relevé, salaires, embauches, aucun licenciement |
| N6 : pas de tour sacrifié | Respecté |
| N34 : priorité C-TO, trésorerie 500 à 1 000 K€ | Suivi : fin de P5 à 693 K€ au central |

## 7. Engagements pris par ces décisions

- Second contrat de fibre N : 3 100 KU en P5, P6, P7, P8 à 1,334 €. Contrat de fibre S : 2 100 KU en P5, P6, P7, P8 à 1,030 €.
- 4 machines M1 et 1 machine M2 : 1 650 K€ hors taxe à payer en P6 ; elles ne se revendent pas [§3.4.4 p.34].
- 110 ouvriers et 5 vendeurs embauchés ; +2,0 % de salaire, acquis.
- Produit C lancé à 55,00 € : revenir en arrière serait une politique de prix irrégulière [§2.2.6 p.21-22].
- 800 K€ de R&D, amortis sur 16 trimestres. Dividende de 200 K€.
- Emprunt long de 4 000 K€ reçu en P6 : environ 105 K€ d'intérêts par trimestre à partir de P7, remboursé sur 8 trimestres.

## 8. Ce qui est prévu pour la P6

- 089 = 26, 090 = 3 ; environ 100 embauches pour les 5 lignes neuves.
- **Ne pas ressaisir 080 à 083** : les trois contrats de fibre courent.
- Lire les ventes et les ruptures de C-TO et de C-MR ; ajuster le partage.
- B monte (deuxième trimestre) : B-MR et B-TO en hausse, A en baisse de 14 %.
- Financement de P6 : escompte ou emprunt.
- Étude H, label EcoCert, rachat d'actions [Telex P5, TX56] : à trancher.

## 9. Alignement sur l'export (17/12/2026, 22:45)

Export lu : `DECISION/P5/DECISION_P5_OFFICIAL.XLS` (enregistré à 22:06). **L'export prévaut.** Dix lignes ont été saisies autrement que dans ce fichier (version de 17:27) ; les 72 autres sont identiques.

| Ligne | Préparé | Saisi | Effet constaté |
|---|---:|---:|---|
| 034 B-TO Produced Quality | 60 | **70** | 4,9 unités de N et 2,1 de S par produit ; matière de B-TO à 8,53 € l'unité |
| 065 C-MR Produced Quality | 100 | **40** | Matière de C-MR à 10,98 € contre 13,39 € pour C-TO ; écart de 60 points entre les deux canaux, accepté par le logiciel [U113] |
| 078 Advertising TO | 650 | **400** | |
| 079 Advertising MR | 200 | **400** | Total 800 K€ au lieu de 850 |
| 094 Hiring | 110 | **105** | 705 ouvriers ; aucun saisonnier (congés payés à 3,5 %) |
| 096 Research and Development | 800 | **500** | Indice R&D 55,26 |
| 121 Sales Forecast | 30330 | **30000** | Réalisé : 26 471 |
| 122 Result Forecast | 3540 | **3500** | Réalisé : 2 316 |
| 123 Cash In Forecast | 32440 | **32000** | Réalisé : 32 874 (écart de 2,66 %) |
| 124 Cash Out Forecast | 32270 | **32000** | Réalisé : 31 110 (écart de −2,86 %) |

Les raisons de ces changements n'ont pas été données [N37].

## 10. Résultat obtenu en P5

| | Prévu dans ce fichier (central) | Réalisé |
|---|---:|---:|
| Chiffre d'affaires, K€ | 30 332 | **26 471** |
| Résultat opérationnel, K€ | 5 676 | **3 832** |
| Résultat net, K€ | 3 537 | **2 316** |
| Trésorerie de fin, K€ | 693 | **2 288** |
| Ventes A-TO / A-MR / B-TO / B-MR, KU | 750 / 195 / 115 / 115 | **718 / 195 / 100 / 115** |
| Ventes C-TO / C-MR, KU | 80 / 40 | **40 / 26** |
| Indice R&D | 57 à 59 (avec 800 K€) | **55,26** (avec 500 K€) |
| Indicateur RSE | — | **78,09** (73,58 en P4) |
| Cours de l'action, € | — | **43,27** (34,48 en P4) |

**L'écart vient du produit C** : 67 KU vendus sur 120 produits, là où le scénario central en comptait 120. La fourchette basse du fichier (60 KU en TO, 25 en MR) était la bonne. Remis dans le modèle avec les ventes réelles et les décisions saisies, le résultat opérationnel se recalcule à 3 827 K€ pour 3 832 réalisés. Détail : `RESULTAT/P5/ANALYSE_P5_REEL.md`.
