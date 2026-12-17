# Analyse du résultat réel de P4 — firme 5, univers 33

Rédigée le 17/12/2026 à 17:25. Sources : `RESULTAT_P4_OFFICIAL.XLS`, `RESULTAT_P4_COMPLET.pdf` (transcrits dans `AI_CONTEXT/GAME_LOG/P4.md` section 4), export `DECISION/P4/DECISION_P4_OFFICIAL.XLS`. Les calculs viennent de `STRATEGY_REVIEW/_build/mirage_model.py` (version de 17:10). Ce fichier est une analyse ; les faits bruts sont dans le journal.

## 1. Résultat contre prévision

| | Prévu (D4, central) | Réalisé | P3 |
|---|---:|---:|---:|
| Chiffre d'affaires, K€ | 19 539 | **19 539** | 24 435 |
| Résultat opérationnel, K€ | 1 389 | **1 244** | 3 540 |
| Résultat net, K€ | 610 | **514** | 1 969 |
| Trésorerie de fin, K€ | 6 057 | **6 124** | 24 |
| Indicateur RSE | — | **73,58** | 67,52 |
| Indice R&D | 51,6 à 53,8 | **53,27** | 47,58 |
| Cours de l'action, € | — | **34,48** | 32,46 |
| Part de marché en valeur | — | 13,69 % | 17,45 % |

- Les ventes sont exactement celles prévues : tout ce qui était disponible est parti (957 KU).
- Le chiffre d'affaires et le résultat sont sous ceux de P3, comme annoncé dans D4 : pas de stock à vendre, capacité de 937 KU.
- RSE : +9 % (objectif de l'équipe : +2 à +4 %). R&D : au-dessus de 50, **produit C autorisé pour P5** [screen CSR, P4].
- Cours : +6 %. La firme 4 passe de 36,58 à 54,11 € [screen Stock Market, P4].

## 2. D'où vient l'écart de 145 K€ sur le résultat opérationnel

Calcul : en remettant dans le modèle les taux imprimés (congés payés 1,1 %, présence 95,4 %) et la baisse de 0,654 % de la fibre consommée, il donne 1 213 K€ pour 1 244 réalisés.

| Cause | Effet |
|---|---|
| Taux de congés payés de 1,1 % au lieu de 4,5 % attendu [screen General Infos, P4] | La charge de personnel au compte de résultat vaut 1,0705 fois la paie versée (6 441 pour 6 017), contre 1,0375 prévu : environ −200 K€ |
| Présence de 95,4 % au lieu de 96 % | 10,7 % d'heures supplémentaires au lieu de 10,0 % : environ −70 K€ |
| Indice R&D au-dessus de 50 | 0,654 % de fibre consommée en moins : environ +35 K€ |
| Services techniques | 3 191 réalisés pour 3 244 calculés : +53 K€, non expliqué |

Vérification du modèle sur les quatre périodes réelles (ventes réelles, décisions saisies) : résultat opérationnel à −3, −9, −2 et −31 K€.

## 3. Ce que P4 apprend

### 3.1 Demande et ruptures (étude G)

| Couple | Vendu, KU | Rupture | Demande estimée, KU (calcul : vendu × (1 + rupture)) | Part de marché en volume |
|---|---:|---:|---:|---:|
| A-TO | 580 | 3,15 % | 598 | 16,28 % |
| A-MR | 172 | 0 % | 172 au plus | 21,26 % |
| B-TO | 154 | 0 % | 154 au plus | 16,10 % |
| B-MR | 51 | 317,57 % | 213 | 4,09 % |

Les marchés manquent d'offre [Study G(2), P4] :

| Marché | Potentiel, KU | Vendu, KU | Non servi, KU |
|---|---:|---:|---:|
| A-TO | 3 391 | 2 885 | 506 |
| A-MR | 790 | 618 | 172 |
| B-TO | 838 | 789 | 49 |
| B-MR | 1 733 | 815 | 918 |
| C-TO | 240 | 126 | 114 |
| C-MR | 135 | 74 | 61 |

Lecture : il y a de la place pour plus de volume, surtout en B-MR et en A-TO. C'est la capacité qui nous a limités, pas la demande.

### 3.2 Marges par produit [screen Profit/Product, P4]

| € par unité | A-TO | B-TO | A-MR | B-MR |
|---|---:|---:|---:|---:|
| Prix net | 21,00 | 21,50 | 17,64 | 19,93 |
| Coût de production | 14,09 | 15,08 | 12,26 | 14,35 |
| Marge sur marché | 4,68 | 3,99 | 2,75 | 2,85 |
| Résultat opérationnel | 1,97 | 1,28 | 0,04 | 0,14 |

- A-TO fait 1 143 K€ des 1 354 K€ de résultat par produit. Les deux couples MR sont à l'équilibre une fois les frais administratifs répartis.
- Le coût de production monte : 14,09 € pour A-TO contre 12,66 € en P3. La fibre N du nouveau contrat (1,482 €) relève la matière de A-TO à 6,13 € ; la main-d'œuvre directe est à 4,70 €.

### 3.3 Le produit C chez les autres [screens Competition, Study G, P4]

| | Prix | Ventes, KU | Rupture |
|---|---:|---:|---:|
| F4, C-TO | 54,00 € | 126 | 27,32 % |
| Imports, C-TO | 57,27 € | 48 | 142,25 % |
| F4, C-MR | 49,68 € net | 74 | 0 % |
| Imports, C-MR | 50,33 € net | 27 | 196,10 % |

Lecture : le marché de C est petit (375 KU de potentiel par trimestre) et sous-approvisionné ; la firme 4 en tient 72,7 %. Calcul du modèle (module C non vérifié) : coût de production de C vers 20,60 €, soit une marge d'environ 32 € par unité à 55 €, contre 4,68 € pour A-TO.

### 3.4 RSE [screen CSR, P4]

| Composante | P4 | Levier connu |
|---|---:|---|
| Ecological impact (machines) | 55,95 | Machines ; la note la plus basse |
| Waste management and recycling | 63,66 | Budget 087, emballage recyclé [U01, U03] ; 57,48 en P3 |
| Ethical human resources management | 68,84 | Salaires, emploi |
| Facilities and accessibility | 90,79 | Budget 088 [U02] ; 82,14 en P3 |
| Financial ethics | 96,88 | — |
| **Indicateur RSE** | **73,58** | |

Ce qui manque le plus : l'impact écologique des machines et le recyclage. Label Mir'EcoCert : non acquis, conditions inconnues [U34].

**Lecture des quatre périodes (calcul du 17/12 à 17:26, vérificateur indépendant ; aucune formule n'est donnée par le jeu [§4.8.5 p.44 ; U01 à U03]).** Chaque note semble faire, à chaque période, la moitié du chemin entre sa valeur précédente et une cible fixée par les décisions du trimestre (départ à 50 en P0). « Financial ethics » suit exactement 75 / 87,5 / 93,75 / 96,88, soit une cible de 100.

| Note | P1 | P2 | P3 | P4 | Cible implicite P1 / P2 / P3 / P4 (2 × valeur − valeur précédente) |
|---|---:|---:|---:|---:|---|
| Ecological impact (machines) | 51,25 | 51,88 | 52,19 | 55,95 | 52,5 / 52,5 / 52,5 / 59,7 |
| Ethical human resources management | 55,47 | 58,79 | 60,75 | 68,84 | 60,9 / 62,1 / 62,7 / 76,9 |
| Financial ethics | 75,00 | 87,50 | 93,75 | 96,88 | 100 / 100 / 100 / 100 |
| Waste management and recycling | 47,00 | 53,24 | 57,48 | 63,66 | 44,0 / 59,5 / 61,7 / 69,8 |
| Facilities and accessibility | 61,77 | 72,54 | 82,14 | 90,79 | 73,5 / 83,3 / 91,7 / 99,4 |

Décisions des mêmes périodes [exports des décisions P1 à P4 ; screen General Infos] : 087 = 100 / 150 / 200 / 250 ; 088 = 75 / 100 / 125 / 150 ; 095 = 0 / 1 / 0 / 2 ; embauches 0 / 40 / 60 / 0 ; saisonniers 7,2 % / 0,6 % / 11,3 % / 0 % ; reconditionnement en P2 ; 6 machines commandées en P4 ; indice R&D 11,83 / 29,46 / 47,58 / 53,27.

- **Note RH** : la cible saute de 62,7 à 76,9 quand les saisonniers passent à zéro (P4). Le point de pouvoir d'achat de P2 n'avait donné que +1,2 sur la cible. Conséquence : garder une marge d'ouvriers pour ne jamais avoir de saisonniers ; ne pas attendre plus de +6 % par trimestre.
- **Recyclage** : la cible monte avec le budget 087. Avec 350 K€ : +10 à +18 % en P5 selon la courbe.
- **Impact écologique** : cible à 52,5 de P1 à P3 quels que soient le nombre de lignes, les heures supplémentaires et le reconditionnement ; 59,7 en P4, trimestre de la commande des machines et du passage de l'indice R&D au-dessus de 50. Deux causes possibles, une observation.
- **Adaptations** : cible déjà à 99 avec 150 K€ ; inutile d'aller au-delà.

### 3.5 R&D

- Quatre points réels : 11,83 / 29,46 / 47,58 / 53,27 pour 200 / 1 200 / 3 000 / 3 800 K€ cumulés. L'indice suit environ 0,864 × racine du cumul (calcul).
- Au-dessus de 50, la fibre consommée par A et B baisse : 0,654 % pour 3,27 points en P4, soit 0,2 % par point (une observation [U97]).

### 3.6 Trésorerie

Les 6 124 K€ ne sont pas un excédent. Ils viennent de l'encaissement des ventes de P3 (26 529 K€) et sont dus en P5 : 8 137 K€ de fournisseurs de fibre, 3 908 K€ de TVA, 2 376 K€ de machines [screen Detail of Balance Sheet, Messages, P4]. 5 600 K€ ont été placés d'office en bons de caisse [U99].

### 3.7 Concurrents

- **Firme 4** : 27,9 % du marché en volume, 920 ouvriers, A-TO à 19,40 € (897 KU), seule firme sur C, augmentation de capital de 150 actions à 30,00.
- **F1, F2, F3** : cours de 15,67 à 18,08 €, 520 à 587 ouvriers, ruptures sur A-TO (F1, F2) et B (F3).
- **Imports** : 22,5 % du marché, en rupture sur cinq couples ; quota gelé à 20 % [U91].

## 4. Modèle

- Ajouts du 17/12 à 17:10 : produit C sur lignes M2 (10 unités de fibre, même main-d'œuvre et mêmes coûts directs par unité que A et B : hypothèse), baisse de fibre liée à l'indice R&D, effectif de vendeurs, état d'ouverture de P5, vérification sur P4.
- À recaler sur le résultat de P5 : coût de production de C, taux de congés payés du premier trimestre, règle des heures supplémentaires avec deux ateliers, amortissement des machines neuves, remboursement anticipé de TVA [U90].
- Il manque toujours une loi de demande : les ventes restent des scénarios.

## 5. Conséquences pour D5

Voir `DECISION/P5/DECISION_FINAL_OFFICIAL.md` : mise en service des 6 machines, lancement de C-TO, production portée à 1 315 KU, contrats de fibre N et S, 4 M1 et 1 M2 commandées pour P6, escompte de 3 000 K€.
