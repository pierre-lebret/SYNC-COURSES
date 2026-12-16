# Decisions Firm 5 — DE2 (essai, période 2) — VERSION FINALE

- Univers 33, équipe 05, firme 5
- Tour : **DE2, deuxième décision d'essai**, à déposer le 16/12/2026 à 15:00. Elle joue la période 2 à partir de l'état laissé par DE1
- Version simplifiée à 14:40 à la demande de l'équipe : **stratégie de pénétration, continuité avec la période 1, toutes les études sauf F, aucun autre essai**
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

Calculs : `STRATEGY_REVIEW/_build/p2_test_calc.py`. Les ventes sont des scénarios, pas des prévisions du jeu.

## 1. Les 65 décisions

### PRODUCT A

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 011 | A TO Cat. Price (€/Unity) | 21.80 | **19.00** | Pénétration : 13 % sous notre prix de DE1, sous la moyenne attendue des autres (19,75) |
| 012 | Promotion (€/Unity) | 0.30 | **0.30** | |
| 013 | Production (KU) | 433 | **588** | Pleine capacité des 18 lignes |
| 014 | Produced Quality (%) | 100 | **100** | |
| 015 | Recycled Packaging (Y/N) | YES | **YES** | |
| 021 à 025 | A MR : prix, remise, promotion, production, qualité | 0 | **0** | |
| 026 | Recycled Packaging (Y/N) | NO | **NO** | |

### PRODUCT B

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 031 à 034 | B TO : prix, promotion, production, qualité | 0 | **0** | |
| 035 | Recycled Packaging (Y/N) | NO | **NO** | |
| 041 | B MR Cat. Price (€/Unity) | 22.40 | **22.40** | Prix catalogue inchangé |
| 042 | Rebate MR (%) | 7.00 | **19.60** | Prix net 18,01 € |
| 043 | Promotion (€/Unity) | 0.80 | **0.90** | |
| 044 | Production (KU) | 0 | **0** | 384 KU en stock |
| 045 | Produced Quality (%) | 50 | **50** | |
| 046 | Recycled Packaging (Y/N) | YES | **YES** | |

### MARKETING

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | 35 | **35** | |
| 072 | Commission (% Sales) | 0.50 | **0.50** | |
| 073 | Coded Studies (A..D) or N | N | **ABCD** | Toutes les études |
| 074 | Coded Studies (E..H) or N | FG | **EG** | **Ne pas remettre F** : elle est déjà en place |
| 075 | Nb. of Salesmen M.R. | 12 | **12** | |
| 076 | Quarterly bonus (€/Salesm.) | 600 | **600** | |
| 078 | Advertising TO (K€) | 400 | **400** | |
| 079 | Advertising MR (K€) | 0 | **0** | |

### SUPPLY & MAINTENANCE

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | 1100 | **0** | **Ne pas ressaisir 1100** : le contrat de DE1 livre encore trois périodes |
| 081 | Contract Duration 1 to 4 | 4 | **0** | |
| 082 | Raw Mat. S order (KU/per) | 0 | **0** | |
| 083 | Contract Duration 1 to 4 | 0 | **0** | |
| 086 | Maintenance (Y/N) | YES | **YES** | |

### PRODUCTION

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | 16 | **18** | Les 18 lignes d'origine, avec environ 42 saisonniers |
| 090 | Nb of active Mach. M2 (U) | 0 | **0** | |
| 091 | Old Machines M1 sold (U) | 0 | **0** | |
| 092 | Machines M1 to buy (U) | 0 | **0** | |
| 093 | Machines M2 to buy (U) | 0 | **0** | |
| — | Recondition original M1 | NO | **NO** | Pas d'essai ce tour : 1 440 K€ de charge en moins |
| 094 | Hiring/Dism. workers (U) | 0 | **0** | |
| 095 | Variat. Purch. Power (%) | 0.00 | **0.00** | |

### CSR

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 087 | Recycling Budget (K€) | 75 | **100** | Indicateur à 42 en DE1 : +25, selon notre règle |
| 088 | Adapted facilities (K€) | 75 | **75** | Indicateur à 64 : inchangé |
| 096 | Research and Develop. (K€) | 100 | **200** | Comme prévu dans le plan révisé de la période 1 |

### FINANCES & STK MKT

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 097 | Long Term Loan (K€) | 2000 | **0** | Les 2 000 K€ de DE1 arrivent ce trimestre |
| 098 | Nb of quarters 2 to 8 | 8 | **0** | |
| 101 | Social Effort (%) | 0.50 | **0.00** | **Saisir 0.00** : le champ s'ajoute aux 0,5 % déjà acquis |
| 102 | Short Term Loan (K€) | 2300 | **600** | |
| 103 | Invoic.Fact.To BanK (K€) | 5400 | **5500** | Sous 50 % du chiffre d'affaires dans tous les scénarios |
| 104 | Commercial Discount (%) | 0.00 | **0.00** | |
| 105 | Dividends (K€) | 0 | **0** | |
| 106 | Early repay./LT Loan(Y/N) | NO | **NO** | |
| 107 | Nb new shares issued (KU) | 0 | **0** | |
| 108 | Offered Price N.S. (€) | 0.00 | **0.00** | |

### FORECASTS

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 121 | Sales Forecast (WT) (K€) | 14083 | **19600** | 746 KU de A à 19,00 € et 315 KU de B à 17,34 € net (remise de quantité comprise) |
| 122 | Result Forecast (K€) | −340 | **−900** | Résultat net du scénario « pronostic » |
| 123 | Cash In Forecast (K€) | 17900 | **18960** | Encaissements connus d'avance : 9 856 + 763 + 39 + 200 + 2 000 + 5 500 + 600 |
| 124 | Cash Out Forecast (K€) | 17200 | **18800** | |

### PURCHASE OR SALE OF STOCKS

| N° | Libellé à l'écran | DE1 | **DE2** | Raison |
|---|---|---:|---:|---|
| 131 à 135 | Purch/Sale Shares F1 à F5 (Nb) | 0 | **0** | Interdit en périodes 1 et 2 |

## 2. Trois pièges de saisie

1. **080 = 0 et 081 = 0.** Ressaisir 1100 doublerait les livraisons de fibre.
2. **074 = EG, jamais F.**
3. **101 = 0.00.** Saisir 0.50 porterait l'effort social à 1 %.

## 3. Ce que ces décisions devraient donner

Tout dépend de ce que font les quatre autres firmes. Après DE1, je m'attends à ce qu'elles baissent leurs prix : la firme 4, la moins chère, a vendu deux à quatre fois plus que les autres.

| | Les autres baissent fort | Mon pronostic | Les autres baissent peu | Les autres rejouent DE1 |
|---|---:|---:|---:|---:|
| Prix moyen de A chez les autres | 18,75 € | 19,75 € | 20,50 € | 20,85 € |
| Ventes A-CT, KU | 618 | 746 | 853 | 906 |
| Ventes B-GS, KU | 167 | 315 | 384 | 384 |
| Chiffre d'affaires, K€ | 14 717 | 19 634 | 22 865 | 23 883 |
| **Résultat opérationnel, K€** | **−933** | **−166** | **+401** | **+602** |
| Résultat net, K€ | −1 666 | −899 | −332 | −131 |
| Stock A / B en fin de période, KU | 289 / 218 | 161 / 69 | 54 / 0 | 1 / 0 |
| Trésorerie de fin, K€ | 932 | 681 | 517 | 469 |

Pour mémoire, DE1 : chiffre d'affaires 12 842, résultat opérationnel −35, résultat net −618.

**Pourquoi le résultat reste modeste malgré des ventes en forte hausse :**

- **La marge par unité est mince à ces prix.** Avec les lignes d'origine, une unité de A coûte environ 14,30 € à produire. À 19,00 €, il reste moins de 4 € pour payer les frais commerciaux et administratifs.
- **Le stockage devient payant** ce trimestre : 130 à 280 K€.
- **La période 2 est une saison plus basse** pour A que la période 1.
- **Les frais financiers sont lourds** (environ 620 K€), d'où l'écart entre résultat opérationnel et résultat net.

La pénétration paie vraiment quand le coût unitaire baisse avec le volume, c'est-à-dire avec le reconditionnement (environ 12 € par unité). Ce tour ne le teste pas.

## 4. Ce qu'on lira dans les résultats

1. Les prix réellement joués par les quatre autres firmes, à comparer au pronostic.
2. Nos ventes à 19,00 € et 18,00 € net : la sensibilité au prix, mesurée sur nous-mêmes.
3. Le contenu des études A, B, C, D et E.
4. Le coût de stockage réel et le nouveau tarif de la fibre N.
5. L'indicateur de recyclage avec 100 K€, et l'indice R&D avec 200 K€.
