# Analyse des résultats : vraie période 3 (décision D3)

Univers 33, firme 5. Version du 17/12/2026 à 15:00.

**Sources.** `RESULTAT_P3_COMPLET.pdf` (11 pages, éditées le 17/12/2026 à 14:01), `RESULTAT_P3_OFFICIAL.XLS`, `DECISION/P3/DECISION_P3_OFFICIAL.XLS`. Chiffres transcrits dans `AI_CONTEXT/GAME_LOG/P3.md` ; règles dans `RULE_UPDATES.md`, lignes U79 à U86. Ce fichier est une analyse : les faits viennent des pages, les calculs sont montrés, les hypothèses sont signalées.

## 1. L'essentiel

1. **Chiffre d'affaires 24 435 K€ (+15 %), résultat opérationnel 3 540 K€, résultat net 1 969 K€.** C'est le meilleur trimestre depuis le début, au-dessus du scénario haut pour les ventes.
2. **Trois couples sur quatre ont vendu tout leur stock** : A-MR (160 KU), B-TO (242 KU), B-MR (328 KU). Il reste 20 KU de A-TO. Le stock de produits finis vaut 252 K€.
3. **Trésorerie 24 K€.** Pas de découvert, mais plus aucune marge.
4. **RSE 67,52** (63,48). **Indice R&D 47,58** : il manque 2,4 points pour produire C.
5. **Cours 32,46 €** (+4,92), 2e derrière la firme 4 (36,58). F1, F2 et F3 s'effondrent (20,66, 24,34, 22,01).
6. **La firme 4 vend déjà le produit C** : 64 KU à 56,00 € en traditionnel et 36 KU à 51,52 € net en grande surface. Elle a 920 ouvriers et 25,65 % du marché en valeur (nous 17,45 %).
7. **Les heures supplémentaires au-delà de 10 % coûtent très cher** : la main-d'œuvre directe a fait 167 K€ de plus que calculé.
8. **Plafonds pour P4** : 1 831 K€ à court terme, 10 601 K€ à long terme. Coefficient sur les taux : 0,75.

## 2. Prévu contre réalisé

| | Scénario bas | Central | Haut | **Réalisé** |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 410 | 455 | 490 | **506** |
| Ventes A-MR, KU | 120 | 150 | 160 | **160** |
| Ventes B-TO, KU | 150 | 215 | 242 | **242** |
| Ventes B-MR, KU | 300 | 328 | 328 | **328** |
| Chiffre d'affaires, K€ | 19 324 | 22 655 | 24 110 | **24 435** |
| Résultat opérationnel, K€ | 2 198 | 3 186 | 3 645 | **3 540** |
| Résultat net, K€ | 1 083 | 1 735 | 2 038 | **1 969** |
| Trésorerie de fin, K€ | 986 | 474 | 241 | **24** |
| Indice R&D | | 46 à 47 | | **47,58** |

- Les ventes sont au plafond de ce qui était disponible sur trois couples, et A-TO dépasse le scénario haut de 16 KU.
- La trésorerie est 217 K€ sous le scénario haut : 188 K€ de main-d'œuvre en plus (heures supplémentaires), 90 K€ de publicité MR en plus (150 saisis pour 60 préparés), et l'impôt (1 014 K€).

## 3. Contrôle du modèle

`STRATEGY_REVIEW/_build/mirage_model.py`, version de 15:00, avec les décisions saisies et les ventes réelles :

| Ligne, K€ | Modèle de 11:50 | Modèle de 15:00 | Réalisé |
|---|---:|---:|---:|
| Chiffre d'affaires | 24 435 | 24 435 | 24 435 |
| Matières consommées | 5 124 | 5 124 | 5 124 |
| Services techniques / administratifs / transports | 3 342 / 1 685 / 541 | 3 342 / 1 685 / 541 | 3 342 / 1 685 / 541 |
| Main-d'œuvre directe | 4 363 | 4 529 | 4 530 |
| Frais de personnel | 5 991 | 6 156 | 6 155 |
| Résultat opérationnel | 3 701 | 3 538 | 3 540 |
| Résultat net | 2 076 | 1 968 | 1 969 |
| Trésorerie de fin | 157 | 22 | 24 |

**Une seule erreur : le coût des heures supplémentaires.** Tout le reste tombe juste. Le modèle appliquait les majorations du manuel (+20 % jusqu'à 10 %, +30 % au-delà [§4.4.2 p.42]) relevées de 14 % [U58]. Avec 15,3 % d'heures supplémentaires, la paie observée est d'environ 0,28 fois les salaires trimestriels des ouvriers concernés, contre 0,19 calculé. Le modèle est recalé sur les deux périodes où il y a eu des heures supplémentaires (essai DE2 à 11,4 %, vraie P3 à 15,3 %) : une heure supplémentaire coûte environ 1,13 heure normale jusqu'à 10 %, et environ 3,2 heures normales au-delà. **C'est une loi empirique sur deux points.** Sa conséquence pratique est solide : ne pas dépasser 10 % d'heures supplémentaires.

Confirmé par ce résultat : la reprise de congés payés du troisième trimestre (charge de personnel = 0,8725 × la paie versée), l'impôt à 34 %, les intérêts de l'emprunt long de P1 à 23 % sans coefficient.

Écart du modèle sur le résultat opérationnel, avec les ventes réelles : −3 K€ en P1, −9 K€ en P2, −2 K€ en P3.

## 4. La concurrence

| Couple | F1 | F2 | F3 | F4 | **F5** | Imports |
|---|---|---|---|---|---|---|
| A-TO : prix, ventes KU | 21,00 ; 323 | 21,00 ; 456 | 20,50 ; 301 | 19,40 ; 668 | **20,60 ; 506** | 18,71 ; 543 |
| A-MR : prix net, ventes | 18,25 ; 150 | — | 18,00 ; 80 | 17,65 ; 180 | **17,30 ; 160** | 17,06 ; 172 |
| B-TO : prix, ventes | 21,00 ; 194 | 21,49 ; 210 | 22,00 ; 150 | 20,40 ; 319 | **21,00 ; 242** | 20,82 ; 247 |
| B-MR : prix net, ventes | 18,20 ; 293 | — | 19,10 ; 290 | 18,77 ; 450 | **18,84 ; 328** | 18,24 ; 605 |
| C-TO : prix, ventes | — | — | — | 56,00 ; 64 | — | 58,24 ; 38 |
| C-MR : prix net, ventes | — | — | — | 51,52 ; 36 | — | 51,18 ; 20 |
| Ruptures | A-TO 20 %, B-MR 77 % | aucune | A-TO 35 %, A-MR 62 %, B-TO 27 %, B-MR 50 % | B-MR 1 % | **B-MR 15 %** | partout |
| Part de marché en valeur | 13,44 % | 9,57 % | 11,81 % | 25,65 % | **17,45 %** | 22,09 % |
| Ouvriers | 520 | 540 | 552 | 920 | **620** | |
| Salaire ouvrier moyen, € | 1 219 | 1 219 | 1 219 | 1 254 | **1 196** | |
| Cours de l'action, € | 20,66 | 24,34 | 22,01 | 36,58 | **32,46** | |

- **Deux firmes avancent, trois reculent.** F4 et nous gagnons des parts et du cours ; F1 et F3 manquent de produit sur presque tous leurs couples ; F2 a quitté B-MR.
- **F4** : prix bas en A (19,40 €), aucun manque de produit sauf 1 % en B-MR, et le produit C. C'est le concurrent à suivre.
- **Nous sommes les moins chers des firmes en A-MR** (17,30 €), et nous y vendons tout.
- **Notre rupture affichée** n'apparaît que sur B-MR (15 %, soit environ 49 KU de demande non servie). Sur A-MR et B-TO, tout est vendu mais la rupture affichée est nulle : une partie de ces ventes vient sans doute de la demande que F1 et F3 n'ont pas servie (hypothèse).

## 5. Les marchés (étude G)

| Potentiel, KU | A-TO | A-MR | B-TO | B-MR | C-TO | C-MR |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 3 770 | 939 | 580 | 949 | 231 | 140 |
| P2 | 3 253 | 985 | 935 | 1 845 | 205 | 114 |
| P3 | 2 716 | 743 | 1 235 | 2 582 | 188 | 95 |
| Vendu par les cinq firmes, P3 | 2 254 | 570 | 1 113 | 1 361 | 64 | 36 |

- **Le pic de B a bien eu lieu** : +32 % en B-TO et +40 % en B-MR sur P2. C'est moins que les rapports tirés des imports de l'historique (+47 % et +80 %), mais le marché de B-MR reste servi à moitié : 2 582 KU de potentiel pour 1 361 vendus par les firmes et 605 par les imports.
- A recule de 17 % en traditionnel et de 25 % en grande surface. Nos ventes de A-TO ne reculent que de 14 % : nous gagnons 1 point de part (18,08 %).

## 6. Résultat par produit

| € par unité vendue | A-TO | B-TO | A-MR | B-MR |
|---|---:|---:|---:|---:|
| Prix | 20,60 | 21,00 | 17,30 | 18,84 |
| − Coût des produits vendus | 12,66 | 13,74 | 11,71 | 13,53 |
| − Commercialisation | 2,11 | 2,26 | 1,45 | 1,55 |
| **Marge** | **5,83** | **5,00** | **4,14** | **3,75** |
| Résultat opérationnel, K€ | 1 964 | 737 | 351 | 588 |

- Les quatre couples gagnent. B rapporte 1 325 K€ à lui seul (210 + 299 en P2).
- Coût de production de A-TO : 12,66 € (12,28 en P2). La main-d'œuvre passe de 4,41 à 4,60 € par unité malgré 165 KU de plus : c'est le prix des heures supplémentaires et des saisonniers.

## 7. RSE et R&D

| Indicateur | P2 | P3 | Ce qui a changé |
|---|---:|---:|---|
| Impact écologique (machines) | 51,88 | 52,19 | Rien de notable |
| Gestion éthique des ressources humaines | 58,79 | 60,75 | 60 embauches ; mais 11,3 % de saisonniers et 15,3 % d'heures supplémentaires |
| Éthique financière | 87,50 | 93,75 | Dette courte nulle, dividende, capitaux propres à 67 % du passif |
| Gestion des déchets et recyclage | 53,24 | 57,48 | 087 de 150 à 200 K€ |
| Aménagements et accessibilité | 72,54 | 82,14 | 088 de 100 à 125 K€ |
| **Indicateur RSE** | **63,48** | **67,52** | |
| **Indice R&D** | **29,46** | **47,58** | 096 : 1 800 K€, cumul 3 000 K€ |

- **La composante RH a monté malgré 11 % de saisonniers** : la crainte signalée dans le fichier D3 ne s'est pas vérifiée. Ce qui la fait bouger reste inconnu ; les embauches vont dans le bon sens.
- **R&D** : 47,58 pour 3 000 K€. Entre 1 200 et 3 000 K€, l'indice croît comme le cumul à la puissance 0,52. Pour passer 50 : environ 300 K€ de plus selon cette loi, environ 570 K€ selon la plus prudente (0,8365 × la racine du cumul). Avec 1 000 K€ en P4 : 52,9 à 55,3.
- Recyclage : +4,2 points pour 50 K€. Accessibilité : +9,6 points pour 25 K€.

## 8. Finance

- **Trésorerie** : 24 K€. Encaissements 23 024 K€, décaissements 23 485 K€ (prévisions saisies : 23 000 et 23 000).
- **La P4 encaissera 26 822 K€ de créances clients** (moins 293 K€ d'impayés) : c'est la plus grosse rentrée du jeu.
- **Notation** : capitaux propres 67,18 % ; stock de produits finis 7,69 % ; coefficient **0,75**.
- **Plafonds pour P4** : 1 831 K€ à court terme (60 % d'un stock de 3 052 K€), 10 601 K€ à long terme. Le stock bas réduit le plafond court terme.
- **Tarif des fibres pour P4** : N de 1,482 à 1,853 € (−6 %), S de 0,924 à 1,155 € (+7 %). L'arbitrage N20 (attendre la fin du troisième trimestre) a joué : le contrat de quatre périodes au-delà de 3 000 KU vaut 1,482 € contre 1,577 € un trimestre plus tôt.
- **Fibres en stock** : N 1 445 KU, S 1 962 KU. Le contrat de N livre encore 2 100 KU en P4, puis s'arrête.

## 9. Ce que ces résultats changent pour D4

1. **La capacité limite tout.** Stock de produits finis presque nul, 18 lignes : 852 KU en heures normales, 937 KU avec 10 % d'heures supplémentaires, pour une demande estimée vers 1 350 KU (hypothèse). Aucune machine n'a été commandée en P3 : rien de plus avant P5.
2. **Le chiffre d'affaires de P4 sera sous celui de P3** si l'on reste à 10 % d'heures supplémentaires (environ 19,5 M€). La P3 a vendu 250 KU de stock et profité de la reprise de congés payés (environ 0,9 M€ de résultat) : ces deux effets ne se répètent pas.
3. **R&D** : 600 à 1 000 K€ suffisent pour passer 50 en fin de P4.
4. **Fibres** : un contrat de N et un achat de S sont à passer en P4.
5. **Prix** : quand la demande dépasse la capacité, un prix un peu plus haut coûte peu de ventes.
6. **Trésorerie** : la P4 encaisse 26,5 M€ ; c'est le trimestre où l'on peut payer un investissement.

## 10. Contre les conseils du professeur

| Conseil | Ce que montre la vraie P3 |
|---|---|
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 985 KU sur 18 lignes. Limite atteinte : au-delà de 10 % d'heures supplémentaires, le coût remonte |
| A3 : fonds de roulement | Stock de produits finis à 252 K€ : plus rien à vendre d'avance |
| A8 : masse salariale | 7 054 K€ versés (5 294 en P2) : embauches, saisonniers, heures supplémentaires |
| A9 : le cash | Pas de découvert, mais 24 K€ en caisse |
| A0 : RSE | +4 points |
| N24, N27 : croissance | Atteinte sur tous les indicateurs suivis |
