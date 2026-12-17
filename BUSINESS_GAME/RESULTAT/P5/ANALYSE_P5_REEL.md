# Analyse du résultat réel de P5 — firme 5, univers 33

Rédigée le 17/12/2026 à 22:45. Sources : `RESULTAT_P5_OFFICIAL.XLS`, `RESULTAT_P5_COMPLET.pdf` (transcrits dans `AI_CONTEXT/GAME_LOG/P5.md` section 4), export `DECISION/P5/DECISION_P5_OFFICIAL.XLS`. Calculs : `STRATEGY_REVIEW/_build/mirage_model.py` (version du 17/12 à 22:50). Ce fichier est une analyse ; les faits bruts sont dans le journal.

## 1. Résultat contre prévision

| | Prévu (D5, central) | Réalisé | P4 | P3 |
|---|---:|---:|---:|---:|
| Chiffre d'affaires, K€ | 30 332 | **26 471** | 19 539 | 24 435 |
| Résultat opérationnel, K€ | 5 676 | **3 832** | 1 244 | 3 540 |
| Résultat net, K€ | 3 537 | **2 316** | 514 | 1 969 |
| Trésorerie de fin, K€ | 693 | **2 288** | 6 124 | 24 |
| Indicateur RSE | — | **78,09** | 73,58 | 67,52 |
| Indice R&D | — | **55,26** | 53,27 | 47,58 |
| Cours de l'action, € | — | **43,27** | 34,48 | 32,46 |
| Part de marché en valeur | — | 16,78 % | 13,69 % | 17,45 % |

- **Meilleur trimestre depuis le début** sur les cinq objectifs de l'équipe : chiffre d'affaires, résultat opérationnel, résultat net, RSE (+6,1 %), R&D, cours (+25 %).
- **Mais 1,8 M€ sous mon scénario central.** L'erreur est sur le produit C : j'avais compté 120 KU vendus, il s'en est vendu 67. La fourchette basse du fichier D5 était la bonne.
- Avec les ventes réelles et les décisions saisies, le modèle recalcule 3 827 K€ de résultat opérationnel (3 832 réalisés), 2 317 K€ de résultat net (2 316) et 2 281 K€ de trésorerie (2 288). **Le module du produit C est validé** : coût de production de C-TO calculé à 20,52 €, réalisé à 20,48 €.

## 2. D'où vient l'écart de 1 844 K€ sur le résultat opérationnel

| Cause | Effet, K€ (calcul) |
|---|---:|
| Produit C : 67 KU vendus au lieu de 120 (marge sur marché de 31,70 € en TO, 28,79 € en MR) | environ −1 600 |
| A-TO : 718 KU vendus au lieu de 750 ; B-TO : 100 au lieu de 115 | environ −250 |
| Décisions saisies autrement que dans le fichier (publicité 800 au lieu de 850, R&D 500, qualités) | environ 0 |

Le reste tient aux arrondis.

## 3. Ce que P5 apprend

### 3.1 Demande : nos ventes et les marchés (étude G)

| Couple | Produit | Vendu | Stock de fin | Rupture | Part de marché | Marché : potentiel / vendu, KU |
|---|---:|---:|---:|---:|---:|---|
| A-TO | 770 | 718 | 52 | 0 % | 16,42 % | 4 009 / 3 568 |
| A-MR | 195 | 195 | 0 | 2,25 % | 18,08 % | 1 133 / 825 |
| B-TO | 115 | 100 | 15 | 0 % | 18,08 % | 479 / 456 |
| B-MR | 115 | 115 | 0 | 43,14 % | 11,36 % | 1 115 / 753 |
| C-TO | 80 | 40 | 40 | 0 % | 15,67 % | 301 / 198 |
| C-MR | 40 | 26 | 14 | 0 % | 17,48 % | 177 / 116 |

- Pour la première fois, la production a dépassé la demande sur A-TO, B-TO et C : 121 KU en stock (2 015 K€).
- **B-MR est encore en rupture** (demande estimée : 115 × 1,43 = 165 KU). A-MR est à la limite.
- La saison s'est passée comme prévu pour A-TO (marché ×1,18 de P4 à P5). Le marché A-MR a pris 43 % ; les marchés de B ont reculé de 36 à 43 % (creux du premier trimestre).
- Le marché de C grandit : 478 KU de potentiel contre 375 en P4.

### 3.2 Le produit C : un lancement à moitié

| | C-TO prix | C-TO ventes, KU | C-MR prix net | C-MR ventes, KU |
|---|---:|---:|---:|---:|
| F4 | 52,00 | 115 | 46,80 | 67 |
| **F2 (nouveau)** | 52,00 | 43 | 49,40 | 23 |
| **Nous (nouveau)** | 55,00 | 40 | 50,05 | 26 |
| Imports | 56,43 | 60 (rupture 31,67 %) | 49,59 | 35 (rupture 75,99 %) |

- **La firme 2 a lancé C au même trimestre que nous**, 3 € moins cher en TO, pour des ventes presque égales aux nôtres. Lecture : au trimestre de lancement, le prix a peu joué ; les deux nouveaux entrants ont eu chacun environ 15 % du marché.
- F4 a baissé son prix (54,00 → 52,00 en TO, 49,68 → 46,80 net en MR) et garde 44 % du marché.
- **C reste très rentable** : résultat opérationnel de 28,70 € par unité en TO et 25,79 € en MR, soit 1 843 K€ pour 67 KU, près de la moitié du résultat par produit (3 989 K€).
- C-MR à qualité 40 (choix de l'équipe) coûte 18,07 € contre 20,48 € pour C-TO à qualité 100, et s'est vendu.
- **Nous avons maintenant 3 machines M2 (180 KU par trimestre) pour une demande de l'ordre de 90 à 100 KU.** La troisième M2, que j'avais proposée, n'est pas nécessaire à ce stade.

### 3.3 Marges par produit [screen Profit/Product, P5]

| € par unité | A-TO | B-TO | C-TO | A-MR | B-MR | C-MR |
|---|---:|---:|---:|---:|---:|---:|
| Prix net | 21,00 | 21,50 | 55,00 | 17,64 | 19,72 | 50,05 |
| Coût de production | 13,79 | 15,62 | 20,48 | 12,38 | 14,78 | 18,07 |
| Marge sur marché | 5,09 | 3,61 | 31,70 | 2,57 | 2,15 | 28,79 |
| Résultat opérationnel | 2,77 | 1,28 | 28,70 | 0,25 | −0,18 | 25,79 |
| Résultat opérationnel, K€ | 1 990 | 127 | 1 160 | 49 | −21 | 683 |

- La main-d'œuvre directe tombe à 3,93 € par unité (4,70 € en P4) : 1 315 KU produits au lieu de 937, conseil A1 du professeur.
- Calcul : avant main-d'œuvre et frais fixes, une unité de plus vendue rapporte environ 11,0 € en A-TO, 9,5 € en B-TO, 9,1 € en A-MR, 8,7 € en B-MR, 36,7 € en C-TO et 34,6 € en C-MR. **Le volume vendu reste le premier levier**, même sur les couples MR dont le résultat réparti est nul.

### 3.4 RSE [screen CSR, P5]

| Composante | P4 | P5 | Variation | Cible implicite P5 (2 × valeur − valeur précédente) |
|---|---:|---:|---:|---:|
| Ecological impact (machines) | 55,95 | 59,64 | +6,6 % | 63,3 (59,7 en P4) |
| Ethical human resources management | 68,84 | 74,33 | +8,0 % | 79,8 (76,9) |
| Financial ethics | 96,88 | 98,44 | +1,6 % | 100 |
| Waste management and recycling | 63,66 | 76,24 | **+19,8 %** | 88,8 (69,8) |
| Facilities and accessibility | 90,79 | 87,26 | **−3,9 %** | 83,7 (99,4) |
| **Indicateur RSE** | 73,58 | **78,09** | +6,1 % | |

- La lecture « moitié du chemin vers une cible » tient encore : « Financial ethics » vaut exactement 96,875 + 1,5625.
- **Demande de l'équipe [N35] : +10 à 20 % sur trois notes.** Atteint pour le recyclage (+19,8 % avec 087 = 350), pas pour la RH (+8,0 %) ni l'impact écologique (+6,6 %), comme les vérificateurs l'avaient estimé.
- **« Facilities and accessibility » baisse** à budget inchangé (150 K€) alors que l'effectif passait de 620 à 705. Cause non documentée ; hypothèse : le budget compte par salarié.
- Poids des cinq notes dans l'indicateur (calcul : cinq périodes, cinq inconnues, donc un ajustement exact et non une preuve) : écologie 20 %, RH 27 %, éthique financière 18 %, recyclage 21 %, adaptations 15 % ; la somme fait 1,00.
- Les cinq conditions du label Mir'EcoCert sont remplies en fin de P5 [U127].

### 3.5 R&D

- 55,26 avec 500 K€. **L'indice suit la valeur nette de l'actif R&D** (brut moins amortissement sur 16 trimestres), comme le disait le professeur [A12, U109] : la loi sur le brut donnait 56,7, la loi sur le net 55,1.
- Pour tenir l'indice, il faut environ 290 K€ par trimestre ; 500 K€ le portent vers 56,8 en P6, 800 K€ vers 58,9 (calcul).
- **La baisse de fibre vaut pour tous les produits, C compris** : 1,052 % en P5, soit 0,2 % par point au-dessus de 50 [U110].

### 3.6 Coûts, personnel, trésorerie

- Congés payés 3,5 % (comme en P1), présence 95,2 %, heures supplémentaires 9,2 %, aucun saisonnier, aucun chômage technique : les 105 embauches étaient au plus juste (0,3 poste de marge).
- Impôt à 34 %.
- Trésorerie de fin 2 288 K€, dont 1 800 placés d'office. Elle est au-dessus des 1 022 K€ prévus parce que le produit C vendu en moins a réduit l'impôt et les frais de vente, et que 438 K€ de TVA ont été remboursés d'avance [U112].
- Prévisions de trésorerie : écarts de +2,66 % et −2,86 % ; le coefficient sur nos taux reste à 0,75.

### 3.7 Concurrents

- **Firme 4** : 26,2 % du marché, 1 080 ouvriers, cours 68,15 €, capital porté à 18 000 K€. Elle baisse ses prix sur C.
- **Firme 2** : sort d'A-MR et de B-MR, entre sur C. Cours 14,09 €.
- **F1, F2, F3** : cours de 14,09 à 17,80 €, sous le nominal de 20 € ; elles ne peuvent plus augmenter leur capital [§5.2.3.1 p.51].
- **Imports** : 20,3 % du marché, en rupture sur les six couples (jusqu'à 92,56 % en B-MR). Le quota vient d'être rétabli [U125].

## 4. Modèle

- Vérifié sur les cinq périodes réelles : résultat opérationnel à −3, −9, −2, −31 et −5 K€.
- Corrections du 17/12 à 22:50 : indice R&D sur l'actif net ; baisse de fibre sur tous les produits ; qualité propre à C-MR ; remboursement anticipé de TVA ; état d'ouverture de P6.
- Deux écarts qui se compensent en P5, laissés tels quels : services techniques calculés 102 K€ trop haut (les « autres coûts directs » réels valent 2,21 € par unité hors budgets, contre 2,29 € calculés) ; main-d'œuvre directe calculée 50 K€ trop bas.
- Toujours pas de loi de demande : les ventes restent des scénarios. L'erreur de P5 sur C le rappelle.

## 5. Conséquences pour D6

Voir `DECISION/P6/ANALYSE_DOCUMENTS_P6.md`.
