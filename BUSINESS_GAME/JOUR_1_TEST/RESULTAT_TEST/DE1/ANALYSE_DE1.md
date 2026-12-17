# Analyse des résultats — période 1 (décision d'essai DE1)

Univers 33, firme 5. Résultats du 16/12/2026 à 13:09, source `U33 F5 - MIRAGE.pdf` (11 pages). Chiffres bruts transcrits dans `AI_CONTEXT/GAME_LOG/DE1.md`. Ce fichier-ci est l'analyse : il contient des calculs et des interprétations, signalés comme tels.

**Nature du tour.** C'est le résultat de la décision d'essai DE1 (dépôt à 12:00). DE2 est à déposer à 15:00 et la première vraie décision, D1, à 17:30. Le jeu repart de la période 0 avant D1 (confirmé par l'équipe le 16/12) : rien de ce tour n'est acquis, sauf ce qu'il nous a appris. Les décisions que j'en tire pour la période 1 sont dans `JOUR_1_TEST/DECISION_TEST/DE1/DECISIONS_POST_ANALYSE.md`.

Vocabulaire des écrans : CT = circuit traditionnel (TO), GS = grandes surfaces (MR).

## 1. L'essentiel

1. **Le modèle de coûts est juste.** Encaissements prévus 17 904, réalisés 17 904. Décaissements prévus 17 220, réalisés 17 145. Personnel, services et transports tombent à 2 K€ près.
2. **La demande, elle, est très en dessous sur B.** A-TO : 541 KU vendus pour 560 prévus (−3 %). B-MR : 50 KU pour 90 prévus (−44 %).
3. **Le marché est beaucoup plus sensible au prix que supposé.** Sur A-TO, 1 % de prix en moins a rapporté environ 5 % de volume en plus. Sur B-MR, la firme 4, 8 % moins chère, a vendu 4,5 fois plus que nous.
4. **Notre part de marché A-TO passe de 18,1 % à 14,6 %.** Nous sommes, avec la firme 3, les plus chers du marché.
5. **Résultat opérationnel : −35 K€** (prévu +244). Résultat net : −618 K€ (prévu −340). Cours de l'action : 25,48 €, le plus bas des cinq.
6. **Trois bonnes nouvelles** : le contrat de fibre N a été signé juste avant une hausse de 40 % ; la qualité de nos prévisions nous vaut un coefficient de 0,95 sur les prochains taux ; l'emballage recyclé semble rapporter 4 à 5 % de volume.
7. **RSE : 57,87 sur 100.** Recyclage à 42 (budget 75 K€), accessibilité à 64 (budget 75 K€). Indice R&D à 8,4 pour 100 K€ dépensés.

## 2. Prévu contre réalisé

| | Prévu (central) | Réalisé | Écart |
|---|---:|---:|---:|
| Ventes A-TO, KU | 560 | 541,1 | −3,4 % |
| Ventes B-MR, KU | 90 | 50,2 | −44 % |
| Chiffre d'affaires HT, K€ | 14 083 | 12 842 | −1 241 |
| Résultat opérationnel, K€ | 244 | −35 | −279 |
| Résultat net, K€ | −340 | −618 | −278 |
| Encaissements, K€ | 17 904 | 17 904 | 0 |
| Décaissements, K€ | 17 220 | 17 145 | −75 |
| Trésorerie fin de période, K€ | 684 | 759 (559 en caisse + 200 placés) | +75 |
| Stock A-TO, KU | 300 | 318,9 | +19 |
| Stock B-MR, KU | 345 | 384,5 | +39 |
| Stock fibre N, KU | 3 494 | 3 494 | 0 |

**D'où vient l'écart de résultat.** Presque entièrement du volume : environ −120 K€ pour les 19 KU de A non vendus et −220 K€ pour les 40 KU de B non vendus (calcul : unités manquantes × marge après coût comptable et frais variables de vente). Les coûts, eux, sont conformes.

**Contrôle du modèle** (modèle relancé avec les ventes réelles) :

| Poste, K€ | Modèle | Réalisé |
|---|---:|---:|
| Personnel payé | 4 976 | 4 975 |
| Services extérieurs techniques | 2 216 | 2 218 |
| Services extérieurs administratifs | 964 | 964 |
| Transports | 404 | 404 |
| Impôts et taxes | 66 | 66 |
| Charges financières | 474 | 474 |
| Résultat opérationnel | −97 | −35 |

L'écart de 62 K€ sur le résultat opérationnel vient de la valorisation du stock : le jeu range 150 K€ de plus que le modèle dans les « autres coûts directs » de production (1 079 contre 929). C'est exactement le montant des budgets 087 et 088. Ils semblent donc comptés dans le coût de production, et une partie reste dans la valeur du stock. À confirmer au prochain résultat.

## 3. Ce que la concurrence nous apprend

### 3.1 A en circuit traditionnel

| Firme | Prix | Promotion | Ventes, U | Part de marché |
|---|---:|---:|---:|---:|
| F4 | 19,40 | 0,50 | 943 647 | 25,5 % |
| F1 | 21,00 | 0,40 | 622 677 | 16,8 % |
| F2 | 21,20 | 0,30 | 586 205 | 15,8 % |
| **F5 (nous)** | **21,80** | **0,30** | **541 120** | **14,6 %** |
| F3 | 21,80 | 0,30 | 515 418 | 13,9 % |
| Imports | 18,55 | | 497 130 | 13,4 % |

- **Sensibilité au prix (calcul).** F2 est 2,8 % moins chère que F3 avec la même promotion et vend 13,7 % de plus. F4 est 11 % moins chère et vend 83 % de plus. Cela donne une élasticité d'environ −4,6 à −5,2. Réserve : nous ne connaissons ni la publicité, ni les vendeurs, ni l'emballage des autres firmes.
- **Effet probable de l'emballage recyclé.** Au même prix et à la même promotion que F3, nous vendons 5,0 % de plus. Le manuel annonçait au moins 10 %, « pas pleinement réalisé » le premier trimestre [§2.6 p.23]. Si c'est bien l'emballage, il rapporte environ 26 KU pour 236 K€ de redevance.
- **Le marché a grossi.** 3 706 KU vendus, imports compris, contre 3 050 KU au même trimestre de l'an dernier.
- **La hausse de 5,8 % nous a coûté des parts.** Deux firmes sur quatre ont augmenté moins que nous, une a baissé son prix.

### 3.2 B en grandes surfaces

| Firme | Prix net | Promotion | Ventes, U | Part de marché |
|---|---:|---:|---:|---:|
| F4 | 19,18 | 0,90 | 218 920 | 34,0 % |
| Imports | 18,08 | | 152 939 | 23,8 % |
| F3 | 20,16 | 1,00 | 124 507 | 19,4 % |
| **F5 (nous)** | **20,83** | **0,80** | **50 192** | **7,8 %** |
| F1 | 20,83 | 0,80 | 48 269 | 7,5 % |
| F2 | 20,83 | 0,80 | 48 269 | 7,5 % |

- **Le canal est hypersensible au prix.** F3, 3,2 % moins chère avec 0,20 € de promotion en plus, vend 2,6 fois plus que F1. F4, 7,9 % moins chère, vend 4,5 fois plus.
- **Maintenir le prix à 22,40 était nécessaire, mais pas suffisant.** Personne n'a monté son prix. À 23,70 nous aurions vendu encore moins que les 48 KU de F1 et F2.
- **Au rythme actuel, notre stock de B dure 7,7 trimestres** (384 KU pour 50 KU vendus). Il vaut 5 376 K€ et paiera le stockage dès la période 2.
- **B perd 202 K€** ce trimestre : l'équipe de vente GS coûte 3,59 € par unité vendue quand on n'en vend que 50 KU.
- **Effet probable de l'emballage** : +4,0 % par rapport à F1 et F2, au même prix et à la même promotion.

### 3.3 La firme 4

Elle vend sur quatre couples produit-canal, à des prix 8 à 11 % sous les nôtres : 1 413 KU au total contre 591 pour nous, 27,4 % du marché en valeur contre 12,8 %. Elle a été en rupture sur A-GS (43 %) et B-CT (74 %). Son cours est le plus haut (27,03 €) et elle a versé un dividende. Nous ne connaissons pas son résultat.

### 3.4 Marchés non servis (étude G)

| Marché, KU | A-CT | A-GS | B-CT | B-GS | C-CT | C-GS |
|---|---:|---:|---:|---:|---:|---:|
| Potentiel | 3 685 | 1 154 | 587 | 795 | 231 | 140 |
| Satisfait par les cinq firmes | 3 209 | 170 | 80 | 490 | 0 | 0 |

Les imports sont en rupture partout (de 85 % à 655 % de leurs ventes). L'écran ne dit pas si le « potentiel » est celui de la période écoulée ou de la suivante : le manuel parle de la période suivante [§7.2.7 p.75]. Dans les deux cas, A-GS et B-CT sont de gros marchés presque vides, et le prix des imports de C a presque doublé (57,75 € en CT contre 31,22 €).

## 4. Coûts et production

- **Coût de production de A : 15,82 € par unité**, contre 12,83 € pour le stock de P0. La main-d'œuvre directe pèse 7,77 € par unité parce que 16 lignes payées n'ont produit que 433 KU.
- **Capacité inutilisée.** Avec 95,2 % de présence (93 % supposés), les 16 lignes pouvaient produire 522 KU. Il restait donc environ 89 KU de capacité déjà payée. À 522 KU, la main-d'œuvre serait tombée à 6,45 € par unité (calcul).
- **Inflation : 3,0 %** sur la période (indice 122,80), contre 4,5 % supposés.
- **Salaires.** Notre rémunération moyenne ouvrière est la plus basse (1 127 € contre 1 138 à 1 149 €) : l'écart est de 1 à 2 %, sous le seuil de 3 % que nous nous sommes fixé.
- **Aucune grève, aucune heure supplémentaire**, chômage technique 0,2 %.

## 5. Matières premières

- **Le tarif de la fibre N a pris 40 %** : 1,714 € pour un ordre d'une période sous 1 000 KU, contre 1,224 €. Le contrat de 1 100 KU × 4 à 1,102 € coûterait 1,543 € aujourd'hui : il nous fait économiser environ 1,9 M€ sur ses quatre livraisons (calcul).
- **Revers de la médaille.** Les 150 KU par période retirés du contrat (1 250 → 1 100) devront peut-être être rachetés plus cher en période 4. À surveiller sur le tarif de fin de période 3.
- **Aucun ordre à passer en période 2** : le stock (3 494 KU) et le contrat couvrent le besoin.
- **Fibre S** : 5 707 KU en stock, 4 036 K€, toujours inutilisée.

## 6. Finance

- **Trésorerie** : 559 K€ en caisse et 200 K€ placés automatiquement en bons de caisse. Aucun découvert.
- **Capacité d'emprunt affichée** : 10 196 K€ à court terme, soit 60 % des stocks (16 994 K€), et non 50 %. 5 832 K€ de plus à long terme, ce qui correspond à 50 % des capitaux propres moins la dette existante et les 2 000 K€ à recevoir (calcul).
- **Notation** : capitaux propres 65,9 % du passif, stock de produits finis 83,7 % du chiffre d'affaires, erreurs de prévision 0,02 % et −0,32 %. Coefficient 0,95 sur les prochains emprunts, au lieu de 1,05.
- **Les prévisions 123 et 124 portent bien sur la période de la décision** : les ratios affichés correspondent à 17 900 et 17 200 saisis, comparés au réalisé de P1.
- **Frais financiers : 474 K€**, exactement ceux calculés (escompte 304, découvert hérité 88, long terme 82). Les intérêts du prêt court terme (144 K€) tomberont en période 2.
- **Stockage en période 2** : si la valeur du stock restait à 16 994 K€, le service coûterait environ 450 K€ (calcul).

## 7. RSE et R&D

| Indicateur | Valeur | Levier connu |
|---|---:|---|
| Impact écologique (machines) | 51,25 | Non documenté |
| Gestion éthique des ressources humaines | 62,68 | Effort social 0,5 %, aucun licenciement, chômage technique 0,2 % |
| Éthique financière | 75,00 | Non documenté |
| Gestion des déchets et recyclage | 42,39 | Décision 087 à 75 K€ |
| Aménagements et accessibilité | 63,54 | Décision 088 à 75 K€ |
| **Indicateur RSE** | **57,87** | |
| Indicateur R&D | 8,37 | Décision 096 à 100 K€ |

- Trois composantes n'étaient pas annoncées : impact écologique des machines, gestion éthique des ressources humaines, éthique financière.
- À budget égal, le recyclage (42) répond moins que l'accessibilité (64). Notre règle donne : 087 à 100 K€, 088 maintenu à 75 K€.
- **R&D** : 8,37 points pour 100 K€. Si la relation était linéaire, il faudrait environ 600 K€ cumulés pour atteindre 50. À 100 K€ par trimestre, le seuil ne serait pas franchi avant la période 6. Il faut soit accélérer, soit arrêter.
- Deux lignes nouvelles : « Autorisé à produire C à la prochaine période : N » et « Label Mir'EcoCert (impact à P+1) : N ». Les conditions de ce label ne sont décrites nulle part.
- L'écran ne montre que nos valeurs : nous ne connaissons pas notre rang RSE.

## 8. Ce que cela change pour la suite

Ce sont des pistes à trancher en équipe, pas des décisions.

1. **Prix de A.** La politique « le prix suit l'inflation » nous a placés en haut du marché sans avantage de qualité visible. Avec une élasticité proche de −5 et 89 KU de capacité libre, un prix plus bas aurait rapporté davantage. À retester.
2. **Prix de B.** À 20,83 € net le stock ne s'écoule pas. Les firmes qui vendent sont entre 19,18 et 20,16 € net avec 0,90 à 1,00 € de promotion.
3. **Volume et capacité.** La firme 4 applique à la lettre le conseil du professeur sur les coûts fixes. Si nous baissons les prix, la capacité devient la limite : 522 KU par trimestre avec 16 lignes, environ 750 KU avec les mêmes lignes reconditionnées (calcul).
4. **Deux couples produit-canal.** A-GS et B-CT sont presque vides et la firme 4 y est seule avec les imports. Notre règle des deux canaux nous en écarte : c'est un choix à reconfirmer en connaissance de cause.
5. **RSE** : 087 à 100 K€. Chercher ce qui pilote les trois composantes non documentées.
6. **R&D** : décider entre accélérer et arrêter. La hausse de 40 % de la fibre N augmente la valeur d'une économie de matière.
7. **Hypothèses du modèle à corriger** : présence 95,2 %, inflation 3,0 %, plafond court terme à 60 % des stocks, budgets 087 et 088 dans le coût de production, volumes de B.

## 9. Utiliser DE2 comme second essai

Si le jeu repart bien de zéro avant D1, DE2 ne coûte rien et peut servir à mesurer ce qui nous manque :

- un prix de A nettement plus bas, pour vérifier l'élasticité sur nous-mêmes ;
- un prix net de B autour de 19 €, pour voir à quelle vitesse le stock part ;
- le reconditionnement à YES, pour lire la capacité réelle et le nombre d'ouvriers par ligne ;
- des budgets 087, 088 et 096 nettement différents de ceux de DE1, pour lire la pente des indicateurs.

## 10. Questions ouvertes

- Le « potentiel » de l'étude G concerne-t-il la période écoulée ou la suivante ?
- Qu'est-ce que le label Mir'EcoCert et comment l'obtenir ?
- Qu'est-ce qui fait bouger « Impact écologique (machines) » et « Éthique financière » ?
- Les autres firmes voient-elles leur propre indicateur RSE seulement, comme nous ?
