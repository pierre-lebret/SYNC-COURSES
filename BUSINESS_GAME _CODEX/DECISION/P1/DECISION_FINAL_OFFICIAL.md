# Decisions Firm 5 — P1 (vrai jeu, D1) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D1, première vraie décision**, à déposer le 16/12/2026 à 17:30. Le jeu repart de la période 0
- Documents du trimestre : les cinq fichiers « P1 EN » redéposés à 16:36 sont identiques, octet pour octet, à ceux du matin. Les règles du trimestre 1 sont donc les mêmes que pour l'essai
- Révisé à 17:05 : **aucune production de B-TO**. L'entreprise se spécialise sur A (traditionnel et grande surface) et écoule seulement son stock de B
- Révisé à 17:15 : **qualité de A-MR à 90 %**, pour respecter le manuel (écart de 10 points au plus avec A-TO)
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

Calculs : `STRATEGY_REVIEW/_build/p1_real_calc.py`, qui reproduit le résultat de l'essai DE1 à 1 K€ près. Les ventes sont des scénarios, pas des prévisions du jeu.

## 1. Le plan en une page

| Produit-canal | Rôle | Production | Prix |
|---|---|---:|---|
| A-TO (traditionnel) | Cœur | 485 KU | 20,60 €, le prix de P0 |
| A-MR (grande surface) | Lancement, qualité 90 % (règle des 10 points du manuel) | 100 KU | 17,51 € net (catalogue 20,60 €, remise 15 %) |
| B-TO (traditionnel) | Non lancé : spécialisation sur A | 0 | — |
| B-MR (grande surface) | Aucune production. Écoulement du stock de 435 KU | 0 | 19,00 € net (catalogue 22,40 €, remise 15,2 %) |

**Deux précisions sur le plan de l'équipe :**

- **Le stock de B est un stock de grande surface.** Il ne peut pas être vendu en traditionnel : les stocks sont tenus par canal, et un stock ne peut pas être refusé à son canal [§2.2.3 p.21]. « Ne rien faire avec B-MR » se traduit donc par : aucune production, mais un prix qui écoule les 435 KU. Les laisser coûterait du stockage dès P2.
- **Pas de B-TO.** Il n'existe aucun stock de B en traditionnel : en vendre obligerait à en produire. L'équipe choisit de ne pas le faire et de se spécialiser sur A.

Les 18 lignes produisent donc 485 KU de A-TO et 100 KU de A-MR. Avec les 427 KU de A-TO en stock, il y a de quoi vendre environ 700 KU et garder 220 KU pour la P2.

## 2. Les 65 décisions

### PRODUCT A

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 011 | A TO Cat. Price (€/Unity) | 20.60 | **20.60** | Prix de P0. Au niveau de la moyenne des concurrents dans les deux essais (20,63 à 20,85) |
| 012 | Promotion (€/Unity) | 0.30 | **0.30** | Inchangée |
| 013 | Production (KU) | 420 | **485** | 690 de ventes + 222 de stock final − 427 de stock initial |
| 014 | Produced Quality (%) | 100 | **100** | 100 % fibre naturelle |
| 015 | Recycled Packaging (Y/N) | N | **YES** | RSE, et environ +5 % de ventes observé en DE1 |
| 021 | A MR Cat. Price (€/Unity) | 0.00 | **20.60** | Doit être égal au prix catalogue de A-TO [§2.2.1 p.20] |
| 022 | Rebate MR (%) | 0.00 | **15.00** | Prix net 17,51 €. Les concurrents étaient entre 16,80 et 18,90 € en DE2 |
| 023 | Promotion (€/Unity) | 0.00 | **0.50** | Niveau des concurrents (0,45 à 0,55) |
| 024 | Production (KU) | 0 | **100** | Lancement : la demande est réduite le premier trimestre [§2.5 p.23] |
| 025 | Produced Quality (%) | 0 | **90** | Le manuel interdit plus de 10 points d'écart avec A-TO, qui est à 100 [§3.2.2.2 p.27-28] |
| 026 | Recycled Packaging (Y/N) | N | **YES** | RSE : le poids dépend du nombre de produits-canaux couverts |

### PRODUCT B

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 031 | B TO Cat. Price (€/Unity) | 0.00 | **0.00** | B-TO non lancé |
| 032 | Promotion (€/Unity) | 0.00 | **0.00** | |
| 033 | Production (KU) | 0 | **0** | Aucune production de B |
| 034 | Produced Quality (%) | 0 | **0** | |
| 035 | Recycled Packaging (Y/N) | N | **NO** | |
| 041 | B MR Cat. Price (€/Unity) | 22.40 | **22.40** | Inchangé |
| 042 | Rebate MR (%) | 7.00 | **15.20** | Prix net 19,00 €, environ 5 % sous les concurrents (19,95 € en DE2) |
| 043 | Promotion (€/Unity) | 0.80 | **0.90** | |
| 044 | Production (KU) | 120 | **0** | 435 KU en stock |
| 045 | Produced Quality (%) | 50 | **50** | Inchangée |
| 046 | Recycled Packaging (Y/N) | N | **YES** | RSE |

### MARKETING

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | 35 | **35** | |
| 072 | Commission (% Sales) | 0.50 | **0.50** | |
| 073 | Coded Studies (A..D) or N | ABC | **D** | Ce qui pèse dans l'achat : prix, promotion, qualité, publicité |
| 074 | Coded Studies (E..H) or N | N | **FG** | F : 596 K€ une fois, environ 235 K€ d'économie par trimestre. G : étude de marché |
| 075 | Nb. of Salesmen M.R. | 12 | **12** | Ils vendent maintenant A-MR et B-MR |
| 076 | Quarterly bonus (€/Salesm.) | 600 | **600** | |
| 078 | Advertising TO (K€) | 400 | **400** | |
| 079 | Advertising MR (K€) | 0 | **0** | |

### SUPPLY & MAINTENANCE

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | 0 | **2100** | Quantité par période. 1,041 € contre 1,54 à 1,97 € aux tarifs suivants de l'essai |
| 081 | Contract Duration 1 to 4 | 0 | **4** | Livraisons de P1 à P4 |
| 082 | Raw Mat. S order (KU/per) | 0 | **0** | 5 708 KU disponibles après la livraison de P1 |
| 083 | Contract Duration 1 to 4 | 0 | **0** | |
| 086 | Maintenance (Y/N) | YES | **YES** | |

### PRODUCTION

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | 17 | **18** | 585 KU au total. **Si l'écran refuse 18 : saisir 16**, le jeu ajoutera environ 12 % d'heures supplémentaires |
| 090 | Nb of active Mach. M2 (U) | 0 | **0** | |
| 091 | Old Machines M1 sold (U) | 0 | **0** | |
| 092 | Machines M1 to buy (U) | 0 | **0** | |
| 093 | Machines M2 to buy (U) | 0 | **0** | |
| — | Recondition original M1 | N | **NO** | Prévu en P2 |
| 094 | Hiring/Dism. workers (U) | 0 | **0** | |
| 095 | Variat. Purch. Power (%) | 2.00 | **0.00** | Les salaires suivent déjà l'inflation |

### CSR

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 087 | Recycling Budget (K€) | 0 | **100** | Indicateur le plus faible dans les deux essais (42 puis 35) |
| 088 | Adapted facilities (K€) | 0 | **75** | Indicateur à 64 avec 75 K€ en DE1 |
| 096 | Research and Develop. (K€) | 0 | **200** | Choix de l'équipe |

### FINANCES & STK MKT

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 097 | Long Term Loan (K€) | 0 | **2500** | Reçu en P2 : reconditionnement (1 440) et R&D |
| 098 | Nb of quarters 2 to 8 | 0 | **8** | |
| 101 | Social Effort (%) | 0.00 | **0.50** | RSE. Irréversible |
| 102 | Short Term Loan (K€) | 0 | **3500** | Plafond 8 921 K€ |
| 103 | Invoic.Fact.To BanK (K€) | 0 | **6000** | Sous 50 % du chiffre d'affaires dans tous les scénarios |
| 104 | Commercial Discount (%) | 7.50 | **0.00** | Fin de l'escompte client |
| 105 | Dividends (K€) | 200 | **0** | |
| 106 | Early repay./LT Loan(Y/N) | N | **NO** | |
| 107 | Nb new shares issued (KU) | 0 | **0** | Interdit de P1 à P3 |
| 108 | Offered Price N.S. (€) | 0.00 | **0.00** | |

### FORECASTS

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 121 | Sales Forecast (WT) (K€) | 0 | **20100** | Scénario central |
| 122 | Result Forecast (K€) | 0 | **410** | Résultat net du scénario central |
| 123 | Cash In Forecast (K€) | 0 | **19700** | Connu d'avance : 10 204 + 6 000 + 3 500 |
| 124 | Cash Out Forecast (K€) | 0 | **18800** | Scénario central |

### PURCHASE OR SALE OF STOCKS

| N° | Libellé à l'écran | P0 | **P1** | Raison |
|---|---|---:|---:|---|
| 131 | Purch/Sale Shares F1 (Nb) | 0 | **0** | Interdit en P1 et P2 |
| 132 | Purch/Sale Shares F2 (Nb) | 0 | **0** | |
| 133 | Purch/Sale Shares F3 (Nb) | 0 | **0** | |
| 134 | Purch/Sale Shares F4 (Nb) | 0 | **0** | |
| 135 | Purch/Sale Shares F5 (Nb) | 0 | **0** | Notre propre action |

## 3. Contrôles avant de valider

1. **Total de production = 585** : 013 = 485, 024 = 100, 033 = 0, 044 = 0.
2. **021 = 011 = 20.60** : un seul prix catalogue pour A. **Toute la ligne B-TO (031 à 035) à zéro.**
3. **074 = FG**, une seule fois. **073 = D**.
4. **080 = 2100** est une quantité par période, pendant 4 périodes.
5. **102 = 3500 et 103 = 6000** : sans eux le trimestre finit à plus de 7 M€ de découvert. C'est l'erreur de DE2.
6. **121 à 124 saisies** : elles font le coefficient sur nos futurs taux d'emprunt.
7. **Recondition original M1 = NO.**
8. Une deuxième personne relit les 65 valeurs à l'écran.

## 4. Alertes

- **Qualité de A-MR.** Elle est fixée à 90 %, dans la limite de 10 points d'écart avec A-TO imposée par le manuel [§3.2.2.2 p.27-28]. Une qualité de 20 % avait été envisagée pour utiliser la fibre S : elle est écartée, le manuel prévaut. Conséquence : A-MR consomme 4,5 unités de fibre N par produit. Le contrat de 2 100 KU couvre la P1 ; le besoin de l'année sera à recalculer en P2.
- **A en grande surface.** Les détaillants traditionnels menacent de représailles si le même produit est vendu sur les deux canaux [§1.3.1 p.13]. Rien de tel n'a été visible chez la firme 4 dans les essais.
- **Ligne 089.** Si 18 est refusé, saisir 16 sans changer la production : résultat environ 55 K€ plus bas.
- **B-TO écarté.** Dans mes calculs, 50 KU de B-TO auraient ajouté environ 0,3 M€ de résultat en central. C'est le prix de la spécialisation sur A, choisie pour rester simple et cohérent.
- **Stock de A-TO.** Il tombe vers 220 KU en fin de P1. La P2 demandera plus de capacité : c'est là qu'intervient le reconditionnement.

## 5. Ce que ces décisions devraient donner

| | Scénario bas | Central | Haut |
|---|---:|---:|---:|
| Ventes A-TO, KU | 616 | 690 | 720 |
| Ventes A-MR, KU | 50 | 90 | 100 |
| Ventes B-MR, KU | 116 | 230 | 268 |
| Chiffre d'affaires, K€ | 15 743 | 20 056 | 21 533 |
| **Résultat opérationnel, K€** | **451** | **1 331** | **1 635** |
| Résultat net, K€ | −166 | 414 | 591 |
| Trésorerie de fin, K€ | 1 528 | 946 | 722 |
| Stock fin A-TO / A-MR / B-MR, KU | 296 / 50 / 319 | 222 / 10 / 205 | 192 / 0 / 167 |

Pour mémoire, l'essai DE1 : chiffre d'affaires 12 842, résultat opérationnel −35, résultat net −618.

- **Central** : les concurrents jouent comme dans les deux essais, et notre sensibilité au prix est celle observée.
- **Bas** : sensibilité moitié moindre, et lancement de A-MR à moitié réussi.
- Fibre en fin de P1 : 3 784 KU de N et 5 658 KU de S.

## 6. Engagements pris par ces décisions

- Contrat de fibre N : 8 744 K€ sur quatre trimestres.
- Étude F : 596 K€, une fois.
- Emprunt long terme : 2 500 K€ sur 8 périodes, reçu en P2.
- Effort social : 0,5 % de la masse salariale, non réductible.
- Un nouveau couple produit-canal, A-MR : un lancement interrompu laisse du stock sur ce canal.

## 7. Ce qui est prévu pour la P2

- Reconditionnement des 18 lignes, si son prix reste proche de 80 K€ par machine.
- Taille de A-MR ajustée sur les ventes réelles de la P1.
- Budgets 087 et 088 recalés sur les indicateurs RSE.
