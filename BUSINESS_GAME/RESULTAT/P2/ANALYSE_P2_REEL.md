# Analyse des résultats : vraie période 2 (décision D2)

Univers 33, firme 5. Version du 17/12/2026 à 11:55.

**Sources.**

- `RESULTAT_P2_COMPLET.pdf`, dans ce dossier : les 11 pages de résultat (« Results - U33 F5 Period 2 », éditées le 17/12/2026 à 11:17).
- `RESULTAT_P2_OFFICIAL.XLS` : l'export de nos chiffres, périodes -3 à 2.
- `DECISION/P2/DECISION_P2_OFFICIAL.XLS` : les décisions saisies.

Les chiffres sont transcrits dans `AI_CONTEXT/GAME_LOG/P2.md`, section 4. Les règles qu'ils révèlent sont dans `RULE_UPDATES.md`, lignes U69 à U78. Ce fichier est une analyse : les faits viennent des pages, les calculs sont montrés, les hypothèses sont signalées.

## 1. L'essentiel

1. **Chiffre d'affaires 21 268 K€ (+16 %), résultat opérationnel 1 194 K€, résultat net 293 K€**, avec les 1 440 K€ de reconditionnement passés en charge. Les trois montent par rapport à P1 (18 362, 1 052, 287).
2. **Trésorerie 685 K€** : 485 K€ en caisse et 200 K€ placés.
3. **RSE 63,48** (57,32 en P1). **Indice R&D 29,46** (11,83).
4. **Cours de l'action 27,54 €** (26,95), 2e derrière la firme 3 (28,06). Nous sommes la seule firme à avoir versé un dividende (0,13 €).
5. **Part de marché en valeur 16,11 %**, 2e des firmes derrière la firme 4 (18,73 %). Les imports passent à 20,11 %.
6. **A-MR a tout vendu** (178 KU). B-TO a vendu 73 KU dans son trimestre de lancement. B-MR a vendu 236 KU et il en reste 38.
7. **Coût de production de A-TO : 12,28 €** (14,07 en P1), grâce aux 820 KU produits sans heures supplémentaires.
8. **Plafonds pour P3** : 7 398 K€ à court terme, 13 990 K€ à long terme. Coefficient sur les taux : 0,85.
9. **La firme 4 a 880 ouvriers** (560 en P1) et des ruptures sur trois couples.

## 2. Prévu contre réalisé

Scénario central du fichier D2 (version de 10:10, publicité TO à 450).

| | Scénario bas | Central | Haut | **Réalisé** |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 520 | 573 | 613 | **590** |
| Ventes A-MR, KU | 120 | 160 | 178 | **178** |
| Ventes B-TO, KU | 25 | 40 | 90 | **73** |
| Ventes B-MR, KU | 220 | 273 | 273 | **236** |
| Chiffre d'affaires, K€ | 17 504 | 20 612 | 22 807 | **21 268** |
| Résultat opérationnel, K€ | 25 | 912 | 1 609 | **1 194** |
| Résultat net, K€ | −723 | 108 | 568 | **293** |
| Trésorerie de fin, K€ | 995 | 797 | 457 | **685** |
| Indice R&D | | 29 à 32 | | **29,46** |

Le réalisé se place entre le central et le haut. L'écart vient des ventes : B-TO (+33 KU), A-MR (+18 KU), A-TO (+17 KU), et B-MR en dessous (−37 KU).

## 3. Contrôle du modèle

`STRATEGY_REVIEW/_build/mirage_model.py`, avec les décisions saisies et les ventes réelles :

| Ligne, K€ | Modèle | Réalisé | Écart |
|---|---:|---:|---:|
| Chiffre d'affaires | 21 268 | 21 268 | 0 |
| Matières consommées | 3 831 | 3 830 | 1 |
| Services extérieurs techniques | 4 376 | 4 376 | 0 |
| Services extérieurs administratifs | 1 438 | 1 438 | 0 |
| Transports | 497 | 497 | 0 |
| Main-d'œuvre directe | 3 618 | 3 612 | 6 |
| Frais de personnel | 5 527 | 5 519 | 8 |
| Résultat opérationnel | 1 185 | 1 194 | −9 |
| Résultat net | 289 | 293 | −4 |
| Décaissements | 25 364 | 25 360 | 4 |
| Valeur du stock | 9 249 | 9 248 | 1 |

Ce que la P2 a corrigé dans le modèle :

- Les frais d'embauche (40 × 400 € de P-3 × l'indice, soit 20 K€) sont dans les services administratifs, pas dans les salaires.
- Le reconditionnement (1 440 K€) est dans les services techniques et **hors du coût de production** : rien n'en reste dans le stock.
- La présence a été de 96,2 % (94,8 % en P1).
- Les intérêts : 80 (emprunt initial) + 219 (crédit court terme de P1) + 295 (escompte) = 594 pour 595.
- L'impôt : 151 K€ pour 444 K€ avant impôt, soit 34 %.

## 4. La concurrence

### 4.1 A en traditionnel

| Firme | Prix | Promotion | Ventes, KU | Part | Qualité | Emballage recyclé |
|---|---:|---:|---:|---:|---:|---|
| F4 | 19,40 | 0,40 | 791 | 22,9 % | 100 | oui |
| Imports | 18,72 | | 575 (30 % de rupture) | 16,6 % | | |
| **F5 (nous)** | **20,60** | **0,30** | **590** | **17,1 %** | **100** | **oui** |
| F2 | 21,00 | 0,30 | 503 | 14,5 % | 95 | non |
| F3 | 21,00 | 0,30 | 501 | 14,5 % | 100 | non |
| F1 | 21,00 | 0,40 | 499 | 14,4 % | 100 | non |

- F1, F2 et F3 se sont alignées à 21,00 € (21,30, 21,30 et 20,80 en P1). À 1,9 % de moins qu'elles, avec l'emballage recyclé et 450 K€ de publicité, nous vendons 18 % de plus.
- Saison : nos ventes font 0,886 de celles de P1 ; le marché des cinq firmes 0,877 (2 884 contre 3 289 KU).
- Les imports ont vendu 575 KU (497 en P1) et ne sont plus en rupture que de 30 % (81 % en P1) : le doublement du quota a presque servi leur demande.

### 4.2 A en grande surface

| Firme | Prix net | Promotion | Ventes, KU | Part | Qualité |
|---|---:|---:|---:|---:|---:|
| Imports | 17,07 | | 202 (89 % de rupture) | 28,2 % | |
| **F5 (nous)** | **17,30** | **0,50** | **178** (tout le stock) | **24,8 %** | **30** |
| F4 | 16,88 | 0,45 | 139 (67 % de rupture) | 19,3 % | 40 |
| F1 | 18,25 | 0,55 | 129 | 17,9 % | 75 |
| F3 | 17,82 | 0,30 | 70 (110 % de rupture) | 9,8 % | 45 |

- Nous sommes la première firme du couple. F3 et F4 ont manqué de produit : une partie de leur demande nous est sans doute revenue (hypothèse).
- Marché potentiel 985 KU pour 516 vendus par les firmes : toujours le couple le moins servi.

### 4.3 B en traditionnel

| Firme | Prix | Promotion | Ventes, KU | Qualité |
|---|---:|---:|---:|---:|
| Imports | 20,84 | | 163 (25 % de rupture) | |
| F2 | 20,99 | 0,50 | 154 | 45 |
| F3 | 21,70 | 0,40 | 136 (19 % de rupture) | 95 |
| F4 | 20,40 | 0,40 | 134 (64 % de rupture) | 60 |
| F1 | 21,00 | 0,45 | 85 (lancement) | 75 |
| **F5 (nous)** | **21,00** | **0,45** | **73** (lancement) | **50** |

- Une firme installée a vendu 134 à 154 KU (et F4 aurait vendu environ 220 KU sans rupture). Les deux firmes en lancement, F1 et nous, ont vendu 85 et 73 KU : l'effet de lancement divise bien la demande par deux environ.
- Notre qualité (50) est l'avant-dernière.

### 4.4 B en grande surface

| Firme | Prix net | Promotion | Ventes, KU |
|---|---:|---:|---:|
| Imports | 18,25 | | 379 (67 % de rupture) |
| F1 | 18,00 | 0,60 | 335 |
| F2 | 18,68 | 0,80 | 291 |
| F3 | 18,48 | 0,40 | 286 |
| F4 | 18,36 | 0,80 | 253 (37 % de rupture) |
| **F5 (nous)** | **19,05** | **0,60** | **236** |

- Nous sommes les plus chers et les derniers en volume. Entre F1 (18,00 €) et nous (19,05 €), 5,8 % de prix en plus vont avec 30 % de volume en moins : environ 5 % de volume par point de prix (calcul).
- Le marché des cinq firmes a doublé : 1 401 KU contre 720 en P1. Potentiel 1 845 KU.

### 4.5 Vue d'ensemble

| | F1 | F2 | F3 | F4 | **F5** | Imports |
|---|---:|---:|---:|---:|---:|---:|
| Part du marché en valeur | 15,61 % | 14,38 % | 15,05 % | 18,73 % | **16,11 %** | 20,11 % |
| Part du canal TO | 13,99 % | 15,74 % | 15,35 % | 20,62 % | **15,62 %** | 18,68 % |
| Part du canal MR | 18,40 % | 12,04 % | 14,54 % | 15,47 % | **16,97 %** | 22,59 % |
| Cours de l'action, € | 25,91 | 27,07 | 28,06 | 26,27 | **27,54** | |
| Variation du cours | −0,54 | 0,00 | +0,93 | −0,12 | **+0,59** | |
| Ouvriers | 540 | 540 | 542 | 880 | **580** | |
| Salaire ouvrier moyen, € | 1 183 | 1 183 | 1 183 | 1 206 | **1 172** | |

- **F4** a embauché 320 ouvriers et manque de produit sur trois couples : elle prépare du volume, à bas prix. Son cours baisse.
- **F3** a la meilleure cote, sans dividende, avec des qualités hautes (B-TO à 95).
- Le produit C n'est vendu que par les imports : 38 KU à 58,28 € et 22 KU à 51,22 € net, avec 430 % de rupture. Potentiel : 205 et 114 KU.

## 5. Résultat par produit

| € par unité vendue | A-TO | B-TO | A-MR | B-MR |
|---|---:|---:|---:|---:|
| Prix | 20,60 | 21,00 | 17,30 | 19,05 |
| − Coût des produits vendus | 12,67 | 13,35 | 11,58 | 13,98 |
| − Commercialisation | 2,37 | 2,52 | 1,44 | 1,54 |
| **Marge** | **5,56** | **5,12** | **4,28** | **3,52** |
| − Frais administratifs répartis | 1,76 | 1,76 | 1,76 | 1,76 |
| − Emballage recyclé | 0,41 | 0,42 | 0,41 | 0,42 |
| − R&D | 0,07 | 0,07 | 0,07 | 0,07 |
| **Résultat opérationnel par unité** | **3,32** | **2,87** | **2,04** | **1,27** |
| Résultat opérationnel, K€ | 1 956 | 210 | 363 | 299 |

- Les quatre couples sont positifs, même après répartition des frais administratifs. Le total (2 829 K€) est avant le reconditionnement (1 440 K€) et le stockage (195 K€) : 2 829 − 1 440 − 195 = 1 194.
- Coût de production : A-TO 12,28 € (matières 4,66, main-d'œuvre 4,41, autres coûts directs 2,52, amortissement 0,45, entretien 0,24), B-TO 13,35 €, A-MR 11,49 €. La main-d'œuvre par unité passe de 6,27 à 4,41 € : c'est l'effet du volume et du reconditionnement.
- B-MR vend encore un stock ancien, à 13,98 € l'unité.

## 6. Étude G : les marchés

| KU | A-TO | A-MR | B-TO | B-MR | C-TO | C-MR |
|---|---:|---:|---:|---:|---:|---:|
| Potentiel P1 | 3 770 | 939 | 580 | 949 | 231 | 140 |
| Potentiel P2 | 3 253 | 985 | 935 | 1 845 | 205 | 114 |
| Vendu par les cinq firmes, P2 | 2 884 | 516 | 583 | 1 401 | 0 | 0 |
| Vendu par les imports, P2 | 575 | 202 | 163 | 379 | 38 | 22 |

- Du premier au deuxième trimestre : A recule de 14 %, B-TO progresse de 61 % et B-MR de 94 %. C'est le rapport que donnaient les imports de l'historique (1,47 en B-TO et 1,80 en B-MR).
- Les imports du vrai jeu ont vendu en P2 exactement les quantités de l'essai DE2, aux mêmes prix.

## 7. RSE et R&D

| Indicateur | P1 | P2 | Ce qui a changé |
|---|---:|---:|---|
| Impact écologique (machines) | 51,25 | 51,88 | Reconditionnement des 18 M1 : presque rien |
| Gestion éthique des ressources humaines | 55,47 | 58,79 | 0,6 % de saisonniers au lieu de 7,2 % ; +1 % de pouvoir d'achat ; 40 embauches |
| Éthique financière | 75,00 | 87,50 | Plus de crédit court terme ; dividende de 100 K€ ; capitaux propres à 64,8 % du passif |
| Gestion des déchets et recyclage | 47,00 | 53,24 | 087 de 100 à 150 K€ |
| Aménagements et accessibilité | 61,77 | 72,54 | 088 de 75 à 100 K€ |
| **Indicateur RSE** | **57,32** | **63,48** | |
| **Indice R&D** | **11,83** | **29,46** | 096 : 1 000 K€, cumul 1 200 K€ |

- **R&D** : 29,46 pour 1 200 K€ cumulés, soit 0,8504 × la racine du cumul. Les trois observations précédentes donnaient 0,837, 0,837 et 0,877. Hypothèse confortée : il faut 3 460 à 3 570 K€ cumulés pour passer 50.
- **Recyclage** : +6,2 points pour 50 K€ de plus. **Accessibilité** : +10,8 points pour 25 K€ de plus. Les deux budgets agissent.
- **Machines** : le reconditionnement ne bouge presque pas la composante. Ce qui la fait monter n'est pas connu.
- L'indicateur global (63,48) reste sous la moyenne des cinq composantes (64,79).

## 8. Finance

- **Trésorerie** : encaissements 25 643 K€, décaissements 25 360 K€. Les prévisions saisies (25 000 et 25 000) donnent des écarts de 2,51 % et 1,42 %.
- **Notation** : capitaux propres 64,79 % du passif ; stock de produits finis 25,29 % ; coefficient **0,85** (0,95 en P1), comme calculé.
- **Plafonds pour P3** : 7 398 K€ à court terme (80 % du stock de 9 248 K€) et 13 990 K€ à long terme (80 % des capitaux propres de 25 862 K€, moins la dette de 6 700 K€). Les 80 % de la note du trimestre 2 s'appliquent bien avec un trimestre de décalage [U61].
- **Dette à long terme** : 6 700 K€ (4 550 − 350 + 2 500).
- **Capacité d'autofinancement** : 903 K€.
- **Tarif des fibres pour P3** : N de 1,577 à 1,971 € (+15 %), S de 0,863 à 1,079 € (−1 %).

## 9. Contre les conseils du professeur

| Conseil | Ce que montre la vraie P2 |
|---|---|
| A1, A6 : produire au plus bas coût, utiliser les coûts fixes | Suivi : 820 KU sur 18 lignes reconditionnées, coût de A-TO en baisse de 1,79 € |
| A10, A4 : améliorer les machines | Suivi : reconditionnement fait, payé 1 440 K€, et le résultat net reste positif |
| A3 : fonds de roulement | Suivi : stock de 14,6 à 9,2 M€, plus de crédit court terme |
| A9 : le cash | Suivi : pas de découvert, 200 K€ placés |
| A5 : « max 2 canaux » | Écart assumé : quatre couples, tous positifs |
| A0 : RSE | Suivi : +6,2 points |
| N24 : résultat net et chiffre d'affaires en petite croissance | Atteint : 293 contre 287, 21 268 contre 18 362 |

## 10. Ce que ces résultats changent pour D3

Le jeu est dans `DECISION/P3/DECISION_FINAL_OFFICIAL.md`.

| Constat | Décision de D3 |
|---|---|
| Le marché de B double au deuxième trimestre, et son pic est au troisième (imports de l'historique) | B-TO à 175 KU, B-MR produit à nouveau (280 KU) |
| A-MR a tout vendu, deux concurrents en rupture | 170 KU, qualité 40 |
| L'indice R&D suit la racine du cumul | 096 = 1 800 K€, pour passer 50 en fin de P4 |
| Recyclage et accessibilité montent avec leur budget | 087 = 200, 088 = 125 |
| La P3 encaisse les ventes de P2 | Escompte ramené à 2 500 K€ |
| Les 18 lignes reconditionnées produisent sans heures supplémentaires jusqu'à 850 KU | 18 lignes en P3, avec 60 embauches |

## 11. Ce qui reste inconnu

- Le résultat et les indicateurs RSE et R&D des autres firmes.
- Le coût de production du produit C, et la date à laquelle un concurrent y arrivera.
- Ce qui fait bouger « Impact écologique (machines) ».
- L'ampleur du pic de saison de B au troisième trimestre dans le vrai jeu.
- Le tarif de la fibre N de fin de P3.
