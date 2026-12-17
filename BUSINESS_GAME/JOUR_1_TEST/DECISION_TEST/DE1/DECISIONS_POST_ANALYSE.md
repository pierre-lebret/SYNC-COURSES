# Decisions Firm 5 — P1 — APRÈS ANALYSE DE L'ESSAI DE1

- Univers 33, équipe 05, firme 5
- Rédigé le 16/12/2026 après le résultat de l'essai DE1 (`JOUR_1_TEST/RESULTAT_TEST/DE1/ANALYSE_DE1.md`). Révisé le même jour : A à 20.60, remise de B à 15.20, prêt court terme à 3000
- Question posée : avec ce que nous savons maintenant, quelles décisions aurions-nous prises en période 1 ?
- Le jeu repart de la période 0 avant D1 : ce fichier est donc aussi la base de la vraie décision D1 (17:30), à revoir avec le résultat de DE2
- Calculs : `STRATEGY_REVIEW/_build/p1_calc.py`, qui reproduit le résultat de DE1 à 1 K€ près

## 1. Ce que je change, et pourquoi

| N° | Champ | Joué en DE1 | Après analyse | Raison |
|---|---|---:|---:|---|
| 011 | A TO Cat. Price | 21.80 | **20.60** | Le prix de P0, sans hausse. Nous étions les plus chers ; 1 % de prix en moins a rapporté environ 5 % de volume |
| 013 | Production A (KU) | 433 | **585** | 16 lignes payées n'ont produit que 433 KU pour 522 possibles. Il faut de quoi servir la demande |
| 089 | Active Mach. M1 | 16 | **18** | Les 18 lignes d'origine, avec 39 saisonniers : 4,40 € de main-d'œuvre par unité en plus, pour environ 11 € de marge |
| 042 | Rebate MR (%) | 7.00 | **15.20** | Prix net de B à 19,00 € au lieu de 20,83 €. Les firmes qui vendent sont entre 19,18 et 20,16 € |
| 043 | Promotion B (€/Unity) | 0.80 | **0.90** | Même raison. Les deux firmes qui vendent sont à 0,90 et 1,00 € |
| 080 | Raw Mat. N order (KU/per) | 1100 | **2100** | Le tarif a pris 40 % juste après. Contrat à 1,041 € au lieu de 1,543 € aujourd'hui |
| 087 | Recycling Budget (K€) | 75 | **100** | Indicateur à 42 sur 100 : moitié basse |
| 096 | Research and Develop. (K€) | 100 | **200** | 8,4 points pour 100 K€ : à ce rythme le seuil de 50 n'est jamais atteint à temps |
| 073 | Coded Studies (A..D) | N | **D** | Poids du prix, de la promotion, de la qualité et de la publicité dans l'achat : c'est exactement ce qui nous a manqué. Environ 24 K€ |
| 097 | Long Term Loan (K€) | 2000 | **2500** | Reconditionnement en P2 (1 440) et R&D (1 000 sur cinq trimestres) |
| 102 | Short Term Loan (K€) | 2300 | **3000** | Plus de production, plus de promotion et un contrat de fibre plus gros à financer |
| 103 | Invoic. Fact. to Bank (K€) | 5400 | **6000** | Reste sous 50 % du chiffre d'affaires même si les ventes sont celles de DE1 |
| 121 à 124 | Forecasts | 14083, −340, 17904, 17220 | **16900, 70, 19200, 18300** | Recalculées. À saisir arrondies, comme en DE1 |

Ce que je ne change pas : la qualité (A à 100, B à 50), l'emballage recyclé sur les deux produits, la promotion de A (0,30), la publicité (400), les vendeurs (35 et 12), les études F et G, l'effort social (0,5 %), le budget 088 (75, indicateur à 64), pas de production de B, pas de dividende, pas d'escompte client, **reconditionnement à NO en P1**.

## 2. Les 65 décisions

### PRODUCT A

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 011 | A TO Cat. Price (€/Unity) | 21.80 | **20.60** |
| 012 | Promotion (€/Unity) | 0.30 | **0.30** |
| 013 | Production (KU) | 433 | **585** |
| 014 | Produced Quality (%) | 100 | **100** |
| 015 | Recycled Packaging (Y/N) | YES | **YES** |
| 021 à 025 | A MR : prix, remise, promotion, production, qualité | 0 | **0** |
| 026 | Recycled Packaging (Y/N) | NO | **NO** |

### PRODUCT B

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 031 à 034 | B TO : prix, promotion, production, qualité | 0 | **0** |
| 035 | Recycled Packaging (Y/N) | NO | **NO** |
| 041 | B MR Cat. Price (€/Unity) | 22.40 | **22.40** |
| 042 | Rebate MR (%) | 7.00 | **15.20** |
| 043 | Promotion (€/Unity) | 0.80 | **0.90** |
| 044 | Production (KU) | 0 | **0** |
| 045 | Produced Quality (%) | 50 | **50** |
| 046 | Recycled Packaging (Y/N) | YES | **YES** |

### MARKETING

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 071 | Nb. of Salesmen T.O. | 35 | **35** |
| 072 | Commission (% Sales) | 0.50 | **0.50** |
| 073 | Coded Studies (A..D) or N | N | **D** |
| 074 | Coded Studies (E..H) or N | FG | **FG** |
| 075 | Nb. of Salesmen M.R. | 12 | **12** |
| 076 | Quarterly bonus (€/Salesm.) | 600 | **600** |
| 078 | Advertising TO (K€) | 400 | **400** |
| 079 | Advertising MR (K€) | 0 | **0** |

### SUPPLY & MAINTENANCE

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 080 | Raw Mat. N order (KU/per) | 1100 | **2100** |
| 081 | Contract Duration 1 to 4 | 4 | **4** |
| 082 | Raw Mat. S order (KU/per) | 0 | **0** |
| 083 | Contract Duration 1 to 4 | 0 | **0** |
| 086 | Maintenance (Y/N) | YES | **YES** |

### PRODUCTION

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 089 | Nb of active Mach. M1 (U) | 16 | **18** |
| 090 | Nb of active Mach. M2 (U) | 0 | **0** |
| 091 | Old Machines M1 sold (U) | 0 | **0** |
| 092 | Machines M1 to buy (U) | 0 | **0** |
| 093 | Machines M2 to buy (U) | 0 | **0** |
| — | Recondition original M1 | NO | **NO** |
| 094 | Hiring/Dism. workers (U) | 0 | **0** |
| 095 | Variat. Purch. Power (%) | 0.00 | **0.00** |

### CSR

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 087 | Recycling Budget (K€) | 75 | **100** |
| 088 | Adapted facilities (K€) | 75 | **75** |
| 096 | Research and Develop. (K€) | 100 | **200** |

### FINANCES & STK MKT

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 097 | Long Term Loan (K€) | 2000 | **2500** |
| 098 | Nb of quarters 2 to 8 | 8 | **8** |
| 101 | Social Effort (%) | 0.50 | **0.50** |
| 102 | Short Term Loan (K€) | 2300 | **3000** |
| 103 | Invoic.Fact.To BanK (K€) | 5400 | **6000** |
| 104 | Commercial Discount (%) | 0.00 | **0.00** |
| 105 | Dividends (K€) | 0 | **0** |
| 106 | Early repay./LT Loan(Y/N) | NO | **NO** |
| 107 | Nb new shares issued (KU) | 0 | **0** |
| 108 | Offered Price N.S. (€) | 0.00 | **0.00** |

### FORECASTS

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 121 | Sales Forecast (WT) (K€) | 14083 | **16900** |
| 122 | Result Forecast (K€) | −340 | **70** |
| 123 | Cash In Forecast (K€) | 17904 | **19200** |
| 124 | Cash Out Forecast (K€) | 17220 | **18300** |

### PURCHASE OR SALE OF STOCKS

| N° | Libellé à l'écran | Joué en DE1 | **Après analyse** |
|---|---|---:|---:|
| 131 à 135 | Purch/Sale Shares F1 à F5 (Nb) | 0 | **0** |

## 3. Ce que ces décisions auraient donné

Calcul avec les concurrents de DE1 inchangés. La sensibilité au prix est tirée d'un seul trimestre : je donne donc quatre cas, du plus favorable au plus défavorable.

| Cas | Ventes A, KU | Ventes B, KU | Chiffre d'affaires, K€ | Résultat opérationnel, K€ | Résultat net, K€ | Trésorerie de fin, K€ | Stock A / B, KU |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Réalisé en DE1** | 541 | 50 | 12 842 | −35 | −618 | 759 | 319 / 384 |
| Sensibilité observée en DE1 | 702 | 268 | 19 439 | 1 254 | 370 | 499 | 310 / 166 |
| Intermédiaire | 658 | 177 | 16 872 | 741 | 72 | 891 | 354 / 258 |
| Sensibilité moitié moindre | 616 | 116 | 14 876 | 290 | −326 | 1 076 | 396 / 319 |
| Aucun effet des prix sur nos volumes | 541 | 50 | 12 100 | −366 | −983 | 1 254 | 471 / 384 |

Lecture :

- Dans trois cas sur quatre, le résultat opérationnel est meilleur que les −35 K€ réalisés. Avec la sensibilité observée, l'écart est de +1,3 M€ sur un seul trimestre.
- Le quatrième cas est le risque : si la baisse de prix ne rapportait aucun volume, elle coûterait environ 0,4 M€. Les ventes des firmes 1, 2 et 4 en DE1 rendent ce cas peu vraisemblable.
- La trésorerie reste positive dans tous les cas, sans découvert.
- Pour B, la sensibilité « observée » est celle que donne la firme 4 (19,18 € net, 219 KU). Au-delà de 200 KU vendus, je compte une remise de quantité automatique de 2 points, qui amène le prix net vers 18,55 € [§2.2.2 p.21] : elle n'a pas encore été observée.
- Le coût de production de A descend de 15,82 € à 14,07 € par unité, parce que la main-d'œuvre est répartie sur plus d'unités.

## 4. Les trois décisions qui pèsent le plus

**Le prix de A à 20,60 €.** C'est le prix de P0, soit 5,5 % sous ce que nous avons joué. Je proposais d'abord 20,40 € : à 20,60 € le résultat est presque le même avec la sensibilité observée, et meilleur si elle est plus faible. En DE1, les firmes 1 et 2 étaient à 21,00 et 21,20 €, la firme 4 à 19,40 €. Le prix « premium » n'a été récompensé par rien : au même prix que la firme 3, nous n'avons vendu que 5 % de plus, probablement grâce à l'emballage recyclé. Cela s'écarte de la ligne « Sandro premium » : tant que rien ne distingue notre A de celui des autres, le marché ne paie pas la différence.

**B à 19,00 € net, par une remise de 15,2 %.** Je garde le prix catalogue à 22,40 € et j'agis sur la remise : le prix affiché ne baisse pas, et la remise se retire quand le stock est écoulé. La firme 3 a fait la même chose avec 10 %. Si l'écran refuse 15,2 %, l'équivalent est un prix catalogue de 20,45 € avec 7 %. À ce prix le stock de B descend vers 165 KU dès la fin de P1 dans le cas favorable : il faudra relancer la production de B en P2 ou P3, donc reconditionner en P2. Par rapport à une remise de 13 % (19,49 € net), le gain est d'environ 0,2 M€ avec la sensibilité observée et nul si elle est moitié moindre.

**Le contrat de fibre à 2 100 KU.** L'engagement passe de 4 849 à 8 744 K€ sur quatre trimestres. Il repose sur une hypothèse : que le tarif publié en fin de période 1 soit le même dans le vrai jeu que dans l'essai (+40 %). Si c'est le cas, chaque unité achetée maintenant coûte 1,04 € au lieu de 1,54 €. Si ce n'est pas le cas, nous aurons de la fibre en avance, utilisable en année 2.

## 5. Pourquoi le reconditionnement reste en période 2

Je l'ai testé en P1, toutes les autres décisions égales. Ses 1 440 K€ passent en charges d'un coup : le résultat opérationnel de P1 perd environ 1,2 M€ : il tombe près de zéro avec la sensibilité observée et vers −0,9 M€ avec une sensibilité moitié moindre. La trésorerie de fin de période deviendrait négative sans emprunt supplémentaire. Les 18 lignes d'origine avec des saisonniers suffisent en P1. Le reconditionnement devient nécessaire dès P2 pour suivre les volumes, et indispensable en P3 (21 % de congés).

## 6. Ce qui reste fragile

- **Les concurrents ne rejoueront pas pareil.** Tout le monde a vu que les prix bas gagnent du volume. Si les quatre autres baissent aussi, notre gain relatif sera plus faible : c'est le cas « sensibilité moitié moindre », voire le dernier.
- **Un seul trimestre d'observation.** Je ne connais ni la publicité, ni les vendeurs, ni l'emballage des autres firmes.
- **La capacité.** 585 KU supposent 95,2 % de présence, comme en DE1. En dessous, le jeu ajoute des heures supplémentaires.
- **A reste un pari sur la sensibilité au prix.** Si elle n'est que la moitié de celle observée, garder A à 21,80 € aurait donné un meilleur résultat opérationnel en P1 (environ 480 contre 290 K€).
- **La règle des deux canaux est conservée.** L'étude G montre pourtant deux marchés presque vides, A en grande distribution et B en traditionnel, où la firme 4 est seule avec les imports. C'est une décision d'équipe, pas un calcul.

## 7. À vérifier avec DE2 avant de figer D1

1. Le prix du reconditionnement annoncé pour la période 2, et son effet réel si on le teste.
2. Un prix de A plus bas et une remise de B plus forte, pour mesurer la sensibilité sur nous-mêmes.
3. Des budgets 087 et 096 différents, pour lire la pente des indicateurs RSE et R&D.
4. Le tarif de la fibre N publié en fin de période 2.
5. Si la remise de 15,2 % est acceptée par l'écran, et si la remise de quantité automatique s'applique.
