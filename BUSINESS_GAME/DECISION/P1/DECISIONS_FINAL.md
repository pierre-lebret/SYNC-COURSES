# Decisions Firm 5 — P1 — VERSION FINALE

- Univers 33, équipe 05, firme 5
- Arrêtée le 16/12/2026, révisée le même jour (ligne 080 : 1100 au lieu de 1250 ; lignes 087 et 088 : 75 au lieu de 100 ; ligne 041 : 22.40 au lieu de 23.70), d'après la stratégie validée pour P1 (`STRATEGY_REVIEW/MIRAGE_STRATEGY_U33_T05.md`, section 9)
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

Les 65 champs sont dans l'ordre de l'écran de saisie. La colonne **P1** est la valeur à taper. K€ = milliers d'euros, KU = milliers d'unités, pourcentages en points (7 = 7 %).

## PRODUCT A

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 011 | A TO Cat. Price (€/Unity) | 20.60 | **21.80** | Suit l'inflation (+5,8 %). Jamais baissé |
| 012 | Promotion (€/Unity) | 0.30 | **0.30** | Inchangé |
| 013 | Production (KU) | 420 | **433** | 560 de ventes + 300 de stock final − 427 de stock initial |
| 014 | Produced Quality (%) | 100 | **100** | 100 % fibre naturelle |
| 015 | Recycled Packaging (Y/N) | N | **YES** | RSE. 2 % du prix net |
| 021 | A MR Cat. Price (€/Unity) | 0.00 | **0.00** | A-MR exclu |
| 022 | Rebate MR (%) | 0.00 | **0.00** | |
| 023 | Promotion (€/Unity) | 0.00 | **0.00** | |
| 024 | Production (KU) | 0 | **0** | |
| 025 | Produced Quality (%) | 0 | **0** | |
| 026 | Recycled Packaging (Y/N) | N | **NO** | |

## PRODUCT B

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 031 | B TO Cat. Price (€/Unity) | 0.00 | **0.00** | B-TO exclu |
| 032 | Promotion (€/Unity) | 0.00 | **0.00** | |
| 033 | Production (KU) | 0 | **0** | |
| 034 | Produced Quality (%) | 0 | **0** | |
| 035 | Recycled Packaging (Y/N) | N | **NO** | |
| 041 | B MR Cat. Price (€/Unity) | 22.40 | **22.40** | Prix maintenu : gros stock, canal sensible au prix. Rentable au-delà de +12 % de volume |
| 042 | Rebate MR (%) | 7.00 | **7.00** | Inchangé |
| 043 | Promotion (€/Unity) | 0.80 | **0.80** | Inchangé |
| 044 | Production (KU) | 120 | **0** | 434,7 KU en stock, soit 4,6 trimestres de ventes |
| 045 | Produced Quality (%) | 50 | **50** | Inchangé, même sans production |
| 046 | Recycled Packaging (Y/N) | N | **YES** | RSE : deux produits-canaux sur deux |

## MARKETING

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | 35 | **35** | Inchangé |
| 072 | Commission (% Sales) | 0.50 | **0.50** | Inchangé |
| 073 | Coded Studies (A..D) or N | ABC | **N** | Études A à D non prises (conseil du professeur) |
| 074 | Coded Studies (E..H) or N | N | **FG** | F : une seule fois, 596 K€. G : étude de marché, chaque période |
| 075 | Nb. of Salesmen M.R. | 12 | **12** | Inchangé |
| 076 | Quarterly bonus (€/Salesm.) | 600 | **600** | Inchangé |
| 078 | Advertising TO (K€) | 400 | **400** | Inchangé en P1 |
| 079 | Advertising MR (K€) | 0 | **0** | |

## SUPPLY & MAINTENANCE

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | 0 | **1100** | Quantité par période. Contrat à 1,102 €. Pris pour le prix, pas pour le besoin de P1 |
| 081 | Contract Duration 1 to 4 | 0 | **4** | Livraisons de P1 à P4 |
| 082 | Raw Mat. S order (KU/per) | 0 | **0** | 2 000 KU déjà dus en P1 |
| 083 | Contract Duration 1 to 4 | 0 | **0** | |
| 086 | Maintenance (Y/N) | YES | **YES** | |

## PRODUCTION

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | 17 | **16** | Une ligne par équipe complète de 20 ouvriers présents |
| 090 | Nb of active Mach. M2 (U) | 0 | **0** | |
| 091 | Old Machines M1 sold (U) | 0 | **0** | Occasion à 5 K€ |
| 092 | Machines M1 to buy (U) | 0 | **0** | M1 neuve à 550 K€ |
| 093 | Machines M2 to buy (U) | 0 | **0** | |
| — | Recondition original M1 | N | **NO** | Prévu en P2 |
| 094 | Hiring/Dism. workers (U) | 0 | **0** | Ni embauche ni licenciement |
| 095 | Variat. Purch. Power (%) | 2.00 | **0.00** | Les salaires suivent déjà l'inflation |

## CSR

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 087 | Recycling Budget (K€) | 0 | **75** | Indicateur « Waste Management and Recycling ». +25 si l'indicateur est dans la moitié basse |
| 088 | Adapted facilities (K€) | 0 | **75** | Indicateur « Adaptations and Accessibility ». +25 si l'indicateur est dans la moitié basse |
| 096 | Research and Develop. (K€) | 0 | **100** | Indice R&D. Amorti sur 4 ans |

## FINANCES & STK MKT

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 097 | Long Term Loan (K€) | 0 | **2000** | Reçu en P2 : reconditionnement et R&D |
| 098 | Nb of quarters 2 to 8 | 0 | **8** | |
| 101 | Social Effort (%) | 0.00 | **0.50** | RSE. Irréversible |
| 102 | Short Term Loan (K€) | 0 | **2300** | Plafond 8 921 K€ |
| 103 | Invoic.Fact.To BanK (K€) | 0 | **5400** | 45 % des ventes du scénario bas |
| 104 | Commercial Discount (%) | 7.50 | **0.00** | Fin de l'escompte client |
| 105 | Dividends (K€) | 200 | **0** | |
| 106 | Early repay./LT Loan(Y/N) | N | **NO** | |
| 107 | Nb new shares issued (KU) | 0 | **0** | Interdit de P1 à P3 |
| 108 | Offered Price N.S. (€) | 0.00 | **0.00** | |

## FORECASTS

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 121 | Sales Forecast (WT) (K€) | 0 | **14083** | 560 KU de A à 21,80 € et 90 KU de B à 20,83 € net |
| 122 | Result Forecast (K€) | 0 | **-340** | Résultat net, étude F incluse |
| 123 | Cash In Forecast (K€) | 0 | **17904** | 10 204 d'encaissements + 5 400 + 2 300 |
| 124 | Cash Out Forecast (K€) | 0 | **17220** | 16 916 de décaissements + 304 de frais d'escompte |

## PURCHASE OR SALE OF STOCKS

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 131 | Purch/Sale Shares F1 (Nb) | 0 | **0** | Interdit en P1 et P2 |
| 132 | Purch/Sale Shares F2 (Nb) | 0 | **0** | |
| 133 | Purch/Sale Shares F3 (Nb) | 0 | **0** | |
| 134 | Purch/Sale Shares F4 (Nb) | 0 | **0** | |
| 135 | Purch/Sale Shares F5 (Nb) | 0 | **0** | Notre propre action |

## Contrôles avant de valider

1. **074 = FG**, une seule fois. L'étude F ne se reprend jamais.
2. **080 = 1100** est une quantité par période : 4 400 KU au total sur quatre trimestres. Révisé de 1250 à 1100 le 16/12.
3. **089 = 16** lignes pour 433 KU à produire : capacité de 510 KU à 93 % de présence.
4. **102 + 103** : 2 300 + 5 400. Sans ces deux lignes le trimestre finit à découvert de plus de 6 M€.
5. **104 = 0.00** : l'escompte client de 7,5 % est supprimé.
6. **Recondition original M1 = NO** en P1.
7. Une deuxième personne relit les 65 valeurs à l'écran avant validation.

## Ce que ces décisions donnent (calcul du modèle)

| Ventes P1 | A-TO, KU | B-MR, KU | Chiffre d'affaires, K€ | Résultat opérationnel, K€ | Résultat net, K€ | Trésorerie fin P1, K€ |
|---|---:|---:|---:|---:|---:|---:|
| Bas | 500 | 60 | 12 150 | −309 | −892 | 795 |
| Central | 560 | 90 | 14 083 | 244 | −339 | 684 |
| Haut | 620 | 120 | 15 989 | 772 | 189 | 548 |

Stocks en fin de P1, scénario central : 300 KU de A, 345 KU de B, 3 494 KU de N. Les ventes sont des hypothèses de l'équipe, pas des prévisions du jeu.

## Engagements pris par ces décisions

- Contrat N : 4 849 K€ sur quatre trimestres (1 100 KU par période à 1,102 €).
- Étude F : 596 K€, une fois.
- Emprunt long terme : 2 000 K€ sur 8 périodes, reçu en P2.
- Effort social : 0,5 % de la masse salariale, ne peut plus être réduit.

Tout le reste se modifie en P2.

## Points encore ouverts

- Prix de B : le tableau ci-dessus ne compte aucun volume supplémentaire. Au résultat de P1, lire notre part du marché B-MR : à 17,4 % ou plus (15,5 % en P0), B suit l'inflation à partir de 22,40 € ; en dessous, B rattrape par l'inflation plus un à deux points par trimestre.

- Fibre N : le stock de P0 (4 559 KU) couvre P1 et P2. Le contrat ne laisse aucun coussin : prévoir un complément en P4, environ 200 KU en central et 1 900 KU si les ventes sont au niveau haut.

- Les budgets 087 et 088 (75 K€) et 096 (100 K€) sont des valeurs de travail. Dès que l'onglet CSR des résultats est lu : +25 K€ sur un budget dont l'indicateur est dans la moitié basse de son échelle, sinon inchangé.
- Les prévisions 121 à 124 sont calculées pour P1. Si l'animateur indique qu'elles portent sur P2, les refaire.
- Si ce tour est un test (DE1 ou DE2), la variante à deux niveaux d'effort RSE est dans `DECISIONS.md`, notes de la période.
