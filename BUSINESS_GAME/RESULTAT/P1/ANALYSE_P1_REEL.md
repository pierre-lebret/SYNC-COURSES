# Analyse des résultats : vraie période 1 (décision D1)

Univers 33, firme 5. Version du 16/12/2026 à 22:45, complétée avec les pages de résultat.

**Sources.**

- `RESULTAT_P1_COMPLET.pdf`, dans ce dossier : les 4 pages de résultat (« Results - U33 F5 Period 1 », éditées le 16/12/2026 à 21:51). Comptes détaillés, concurrents, bourse, matières, études D et G, onglet RSE.
- `RESULTAT_P1_OFFICIAL.XLS` : l'export de nos chiffres, périodes -3 à 1.
- `DECISION/P1/DECISION_P1_OFFICIAL.XLS` : les décisions saisies.

Tous ces chiffres sont transcrits dans `AI_CONTEXT/GAME_LOG/P1.md`, sections 3 et 4. Les règles qu'ils révèlent sont dans `RULE_UPDATES.md`, lignes U34 à U36 et U49 à U57.

Ce fichier est une analyse : les faits viennent des pages, les calculs sont montrés, les hypothèses sont signalées. Les essais DE1 et DE2, auxquels il compare, sont dans `JOUR_1_TEST/`.

## 1. L'essentiel

1. **Résultat opérationnel 1 052 K€, résultat net 287 K€, trésorerie 1 202 K€.** C'est le meilleur trimestre des cinq derniers. L'essai DE1 avait donné −35 K€.
2. **Chiffre d'affaires 18 362 K€.** Nous sommes 2e de l'univers en valeur (17,0 % du marché, imports compris), derrière la firme 4 (22,2 %).
3. **A-TO porte tout le résultat** : +1 180 K€. A-MR (−60 K€) et B-MR (−68 K€) sont négatifs après répartition des frais administratifs, mais ils en paient une partie (section 6).
4. **Les concurrents se sont étendus.** Les firmes 3 et 4 vendent sur quatre couples, les firmes 1 et 2 sur trois. Trois firmes vendent B en traditionnel entre 20,40 et 21,70 €.
5. **Les imports sont en rupture partout** (81 % sur A-TO, 166 % sur A-MR, 142 % sur B-MR). Ils vendaient tout leur quota : le doublement annoncé pour P2 va peser.
6. **Étude D** : le prix domine sur les deux canaux. La qualité est le 2e critère en traditionnel et l'avant-dernier en grande surface, où la publicité est 2e.
7. **RSE 57,32. Indice R&D 11,83** pour 200 K€. La composante des ressources humaines est tombée à 55,47 avec 7,2 % de saisonniers.
8. **Plafonds pour P2** : 8 778 K€ à court terme, 5 784 K€ à long terme. Coefficient sur les taux : 0,95. Impôt appliqué : 34 %.
9. **Cours de l'action 26,95 €**, 3e sur cinq.

## 2. Prévu contre réalisé

Scénarios : calcul du 16/12 à 17:18, fait avec une qualité de A-MR à 90.

| | Scénario bas | Central | Haut | **Réalisé** | Écart au central |
|---|---:|---:|---:|---:|---:|
| Ventes A-TO, KU | 616 | 690 | 720 | **666,3** | −3,4 % |
| Ventes A-MR, KU | 50 | 90 | 100 | **91,8** | +2,0 % |
| Ventes B-MR, KU | 116 | 230 | 268 | **161,4** | −29,8 % |
| Chiffre d'affaires, K€ | 15 743 | 20 056 | 21 533 | **18 362** | −1 694 |
| Résultat opérationnel, K€ | 451 | 1 331 | 1 635 | **1 052** | −279 |
| Résultat net, K€ | −166 | 414 | 591 | **287** | −127 |
| Trésorerie de fin, K€ | 1 528 | 946 | 722 | **1 202** | +256 |
| Stock fin A-TO / A-MR / B-MR, KU | 296 / 50 / 319 | 222 / 10 / 205 | 192 / 0 / 167 | **246 / 8 / 273** | |
| Fibre N / fibre S en fin de période, KU | | 3 784 / 5 658 | | **4 134 / 5 308** | |

L'écart de 279 K€ sur le résultat opérationnel vient des volumes (environ −320 K€, surtout les 69 KU de B-MR non vendus), en partie compensés par la qualité 20 de A-MR (environ +55 K€). Calcul fait avec le modèle de la section 3.

## 3. Contrôle du modèle

Le modèle `STRATEGY_REVIEW/_build/p2_real_calc.py`, relancé avec les décisions saisies et les ventes réelles :

| Ligne, K€ | Modèle | Réalisé | Écart |
|---|---:|---:|---:|
| Chiffre d'affaires | 18 362 | 18 362 | 0 |
| Matières consommées | 2 500 | 2 500 | 0 |
| Services extérieurs techniques | 2 704 | 2 704 | 0 |
| Services extérieurs administratifs | 1 189 | 1 189 | 0 |
| Transports | 464 | 464 | 0 |
| Main-d'œuvre directe | 3 668 | 3 668 | 0 |
| Frais de personnel | 5 532 | 5 529 | 3 |
| Résultat opérationnel | 1 049 | 1 052 | −3 |
| Frais financiers | 508 | 508 | 0 |
| Résultat net | 285 | 287 | −2 |
| Encaissements / décaissements | 19 704 / 18 502 | 19 704 / 18 501 | 0 / 1 |
| Valeur du stock | 14 630 | 14 630 | 0 |

Le même modèle retombe à 2 K€ près sur l'essai DE2, qui est une période 2. Les pages ont permis trois corrections : la redevance d'emballage se calcule sur le prix catalogue des unités vendues [U52], l'impôt de P1 est de 34 % [U51], et la TVA sur les matières est remboursée deux périodes après la livraison [U57]. **Les coûts se calculent juste ; l'incertitude est dans les ventes.**

## 4. Ce que la saisie a changé par rapport au fichier préparé

| N° | Préparé à 17:15 | Saisi | Conséquence observée |
|---|---:|---:|---|
| 025 | 90 | **20** | A-MR a consommé 100 KU de N et 400 KU de S. Coût de production : 13,39 € l'unité contre 14,07 € pour A-TO |
| 121 | 20100 | **21000** | Aucun usage observé de cette prévision |
| 122 | 410 | **400** | Idem |

089 = 18 a été accepté [U35]. L'équipe a précisé le 16/12 que 025 = 20 était son choix, et qu'elle veut le corriger sans perte : la qualité remonte de 10 points par période à partir de P2 [`PROFESSOR_ADVICE.md` N14]. Rester à 20 n'envoyait rien chez le soldeur ; c'est un saut de plus de 10 points qui le ferait [§3.2.2.3 p.28].

## 5. La concurrence

### 5.1 A en traditionnel

| Firme | Prix | Promotion | Ventes, KU | Part de marché |
|---|---:|---:|---:|---:|
| F4 | 19,40 | 0,40 | 881 | 23,3 % |
| **F5 (nous)** | **20,60** | **0,30** | **666** | **17,6 %** |
| F3 | 20,80 | 0,30 | 605 | 16,0 % |
| F1 | 21,30 | 0,40 | 569 | 15,0 % |
| F2 | 21,30 | 0,30 | 568 | 15,0 % |
| Imports | 18,55 | | 497 | 13,1 % |

- Nous sommes 2e en volume. La firme 3, 1 % plus chère que nous avec la même promotion, vend 9 % de moins.
- Sensibilité au prix (calcul sur les cinq firmes) : entre F2 et F4, 9 % de prix en moins donnent 55 % de volume en plus, soit environ 4,7 % de volume par point de prix. Même ordre de grandeur qu'aux essais.
- Deux firmes ont monté leur prix à 21,30 € (+3,4 %), la firme 3 de 1 %, la firme 4 l'a baissé de 5,8 %. Pas de guerre des prix générale.
- Les imports ont vendu 497 KU avec 81 % de rupture : environ 400 KU de demande ne leur ont pas été servis (calcul : 497 × 0,8059).

### 5.2 A en grande surface

| Firme | Prix net | Promotion | Ventes, KU | Part de marché |
|---|---:|---:|---:|---:|
| Imports | 16,92 | | 148 | 31,9 % |
| F4 | 16,88 | 0,45 | 131 | 28,2 % |
| **F5 (nous)** | **17,51** | **0,50** | **92** | **19,7 %** |
| F3 | 17,82 | 0,30 | 55 (37 % de rupture) | 11,8 % |
| F1 | 19,17 | 0,55 | 40 | 8,5 % |

- Canal très sensible au prix : entre F1 et F4, 12 % de prix en moins donnent 3,3 fois plus de volume, soit environ 10 % de volume par point de prix (calcul).
- C'est le trimestre de lancement pour les quatre firmes : la demande devrait monter en P2 [§2.5 p.23].
- Marché potentiel 939 KU pour 318 vendus par les firmes : c'est le marché le moins servi.

### 5.3 B en grande surface

| Firme | Prix net | Promotion | Ventes, KU | Part de marché |
|---|---:|---:|---:|---:|
| F4 | 18,97 | 0,80 | 181 | 20,8 % |
| **F5 (nous)** | **18,77** | **0,90** | **161** | **18,5 %** |
| Imports | 18,08 | | 153 | 17,5 % |
| F3 | 18,90 | 0,40 | 149 | 17,1 % |
| F2 | 19,27 | 0,80 | 143 | 16,4 % |
| F1 | 20,18 | 0,60 | 85 | 9,7 % |

- Nous avons le prix le plus bas des cinq firmes et la promotion la plus forte, et nous ne sommes que 2e. La firme 3 vend presque autant avec une promotion de 0,40 €.
- Les prix sont plus bas qu'à l'essai DE1 (18,77 à 20,18 € contre 19,18 à 20,83 €) : ce marché est plus disputé dans le vrai jeu.

### 5.4 B en traditionnel (nous n'y sommes pas)

| Firme | Prix | Promotion | Ventes, KU |
|---|---:|---:|---:|
| F4 | 20,40 | 0,40 | 86 |
| F3 | 21,70 | 0,45 | 84 |
| F2 | 20,50 | 0,50 | 76 |
| Imports | 20,65 | | 72 (153 % de rupture) |

B s'y vend 1,5 à 3 € plus cher qu'en grande surface, sans remise. Marché potentiel 580 KU pour 245 vendus par les firmes.

### 5.5 Vue d'ensemble

| | F1 | F2 | F3 | F4 | **F5** | Imports |
|---|---:|---:|---:|---:|---:|---:|
| Couples produit-canal servis | 3 | 3 | 4 | 4 | **3** | 6 |
| Part du marché en valeur, TO + MR | 13,1 % | 14,7 % | 16,5 % | 22,2 % | **17,0 %** | 16,6 % |
| Part du canal TO | 14,2 % | 16,0 % | 16,9 % | 22,1 % | **16,1 %** | 14,6 % |
| Part du canal MR | 9,6 % | 10,6 % | 15,2 % | 22,5 % | **19,8 %** | 22,4 % |
| Cours de l'action, € | 26,45 | 27,07 | 27,13 | 26,39 | **26,95** | |
| Ouvriers | 540 | 540 | 540 | 560 | **540** | |
| Salaire ouvrier moyen, € | 1 138 | 1 138 | 1 138 | 1 149 | **1 127** | |

- La firme 4 est la plus grosse et la moins bien cotée ; elle a versé 0,13 € de dividende par action. Le cours ne suit donc pas le volume. Nous ne connaissons le résultat d'aucune autre firme.
- Notre salaire ouvrier moyen est le plus bas, 1 % sous trois firmes et 2 % sous la firme 4.
- Le produit C n'est vendu que par les imports : 31 KU à 57,75 € en traditionnel, 19 KU à 50,75 € en grande surface, avec 650 % de rupture. Marché potentiel : 231 et 140 KU.

## 6. Résultat par produit

| € par unité vendue | A-TO | A-MR | B-MR |
|---|---:|---:|---:|
| Prix | 20,60 | 17,51 | 18,77 |
| − Coût des produits vendus | 13,49 | 13,39 | 13,98 |
| − Commercialisation | 2,25 | 1,69 | 2,09 |
| **Marge** | **4,86** | **2,43** | **2,70** |
| − Frais administratifs répartis | 2,66 | 2,66 | 2,66 |
| − Emballage recyclé | 0,41 | 0,41 | 0,45 |
| **Résultat opérationnel par unité** | **1,77** | **−0,65** | **−0,42** |
| Résultat opérationnel, K€ | 1 180 | −60 | −68 |

Lecture. Les frais administratifs (2 447 K€) sont répartis à 2,66 € par unité vendue, quel que soit le produit : ce sont des frais fixes. Avant cette répartition, A-MR rapporte 2,02 € par unité et B-MR 2,25 € (marge moins emballage), soit environ 185 K€ et 363 K€ (calcul). Sans ces deux couples, ces frais retomberaient en entier sur A-TO. Ils ne sont donc pas « non rentables » : ils sont moins rentables que A-TO, et B-MR se vend ici au coût d'un stock ancien (13,98 €).

Coût de production de A-TO, 14,07 € : matières 4,39 ; main-d'œuvre directe 6,27 ; autres coûts directs 2,45, qui contiennent les budgets 087 et 088 [U52] ; amortissement 0,63 ; entretien 0,33. À l'essai DE1, avec 16 lignes et 433 KU, il était de 15,82 €.

## 7. Études D et G

**Étude D, poids relatif des leviers dans l'achat** (valeurs lues sur les barres, [U55]) :

| Rang | Traditionnel | Poids | Grande surface | Poids |
|---|---|---:|---|---:|
| 1 | Prix | 1,00 | Prix | 1,00 |
| 2 | Qualité | 0,71 | Publicité | 0,50 |
| 3 | Force de vente | 0,57 | Force de vente | 0,38 |
| 4 | Publicité | 0,43 | Qualité | 0,25 |
| 5 | Promotion | 0,29 | Promotion | 0,25 |

Ce que cela dit de nos choix :

- **Qualité 100 sur A-TO** : justifiée, c'est le 2e critère du canal.
- **Qualité basse sur A-MR** : elle coûte peu en demande, la qualité est avant-dernière en grande surface.
- **Publicité en grande surface** : 2e critère, et notre budget y est à 0.
- **Promotion** : dernier critère sur les deux canaux. Nos 0,90 € sur B-MR sont la promotion la plus chère du marché.
- L'étude classe les leviers ; elle ne donne aucune élasticité.

**Étude G, marchés en KU** :

| | A-TO | A-MR | B-TO | B-MR | C-TO | C-MR |
|---|---:|---:|---:|---:|---:|---:|
| Potentiel | 3 770 | 939 | 580 | 949 | 231 | 140 |
| Vendu par les cinq firmes | 3 289 | 318 | 245 | 720 | 0 | 0 |
| Vendu par les imports | 497 | 148 | 72 | 153 | 31 | 19 |
| Demande d'imports non servie (calcul : ventes × taux de rupture) | 401 | 247 | 110 | 217 | 201 | 122 |

Les pages ne disent pas si le « potentiel » décrit la période jouée ou la suivante. Les imports ont vendu exactement les mêmes quantités aux mêmes prix qu'à l'essai DE1 : leur offre ne dépend pas de ce que font les firmes, elle est fixée par le quota.

## 8. RSE et R&D

| Indicateur | Vraie P1 | Essai DE1 | Ce qui diffère entre les deux |
|---|---:|---:|---|
| Impact écologique (machines) | 51,25 | 51,25 | Rien de visible : 18 lignes contre 16 |
| Gestion éthique des ressources humaines | 55,47 | 62,68 | 7,2 % de saisonniers contre aucun |
| Éthique financière | 75,00 | 75,00 | — |
| Gestion des déchets et recyclage | 47,00 | 42,39 | 087 à 100 K€ contre 75 |
| Aménagements et accessibilité | 61,77 | 63,54 | 088 à 75 K€ dans les deux cas |
| **Indicateur RSE** | **57,32** | 57,87 | |
| **Indice R&D** | **11,83** | 8,37 | 096 à 200 K€ contre 100 |

- **Ressources humaines : −7,2 points.** La seule différence de politique sociale entre les deux tours est le recours aux saisonniers. Hypothèse : c'est lui qui fait baisser la composante, d'environ un point par point de saisonniers. Une seule comparaison.
- **Recyclage : +4,6 points pour 25 K€ de plus.** Le budget agit, avec un rendement qui baisse (calcul sur trois points, dont un d'essai mal connu).
- **Accessibilité : −1,8 point à budget égal.** Soit il y a du bruit, soit autre chose entre dans cette composante.
- **R&D.** 8,37 pour 100 K€, 11,83 pour 200 K€ : le rapport est de 1,41, soit la racine de 2. Hypothèse : l'indice vaut environ 0,837 × la racine du cumul dépensé en K€. À l'essai DE2, 100 + 100 K€ ont donné 12,41, un peu plus. Si cette loi tient, il faut 3,3 à 3,9 M€ cumulés pour dépasser 50. À 200 K€ par trimestre l'indice serait vers 33 en P8.
- L'indicateur global (57,32) n'est pas la moyenne des cinq composantes (58,10) : les poids ne sont pas égaux, ou l'emballage recyclé entre dans le calcul.
- Le label Mir'EcoCert et l'autorisation de produire C sont à N.

## 9. Finance

- **Trésorerie 1 202 K€** : 402 K€ en caisse et 800 K€ placés automatiquement, qui reviennent en P2 avec intérêts.
- **Plafonds utilisables en P2** : 8 778 K€ à court terme (60 % du stock de 14 630 K€) et 5 784 K€ à long terme. Les 80 % de la note du trimestre 2 n'y sont pas encore [U49].
- **Notation** : capitaux propres 61,2 % du passif ; stock de produits finis 51,2 % du chiffre d'affaires ; erreurs de prévision +0,02 % et −1,61 %. Coefficient 0,95. Le ratio de stock est juste au-dessus de 50 : s'il passe dessous en P2, le coefficient doit tomber à 0,85 (calcul avec la grille de §5.2.2.3 p.50-51).
- **Impôt** : 148 K€ pour 435 K€ de résultat avant impôt, soit 34 % [U51].
- **Financement court en cours** : 3 500 K€ à rembourser en P2 avec 219 K€ d'intérêts, et 6 000 K€ d'effets escomptés.
- **Capacité d'autofinancement** : 834 K€.

## 10. Contre les conseils du professeur

| Conseil | Ce que montre la vraie P1 |
|---|---|
| A1, A6 : produire au plus bas coût, utiliser les coûts fixes | Suivi : 18 lignes, 585 KU, coût unitaire de A en baisse de 1,75 € par rapport à l'essai. Mais avec 7,2 % de saisonniers payés 150 % |
| A2 : coût de revient | Connu maintenant par produit (section 6) |
| A7 : études qui améliorent la production, contrats d'avance | Suivi : étude F, contrat de fibre N. Les études D et G, voulues par l'équipe, ont été les plus utiles pour décider D2 |
| A9 : le cash d'abord | Suivi : pas de découvert, 800 K€ placés |
| A5 : cohérence des canaux, « max 2 canaux » | Trois couples ont vendu. Les quatre concurrents en servent trois ou quatre |
| A0 : RSE | Indicateur à 57,32, un peu sous l'essai DE1 à cause de la composante des ressources humaines |
| N6 : pas de tour sacrifié | Respecté |

## 11. Ce que ces résultats changent pour D2

Le jeu de décisions est dans `DECISION/P2/DECISION_FINAL_OFFICIAL.md`. Ce qui vient directement de cette analyse :

| Constat | Décision de D2 |
|---|---|
| Les saisonniers coûtent 150 % et font baisser la composante des ressources humaines | 094 = +40 permanents |
| La promotion est le dernier critère ; B-MR est en haute saison au 2e trimestre | 043 = 0,60 ; 042 = 13 % |
| La publicité est le 2e critère en grande surface | 079 = 60 K€ |
| La qualité pèse peu en grande surface | 025 remonte par paliers de 10, sans urgence |
| Le recyclage est la composante RSE la plus basse | 087 = 150 K€ |
| A-MR sort de son trimestre de lancement sur un marché peu servi | 024 = 180 KU |
| 200 K€ de R&D par trimestre ne mènent pas à 50 | 096 = 1 000 K€ |
| Le plafond court terme est de 8 778 K€ et l'escompte est moins cher | 103 = 3 900 ; 102 = 0 |

## 12. Ce qui reste inconnu

- Le résultat des autres firmes et leur indicateur RSE : les pages ne montrent que les nôtres.
- La qualité des produits des concurrents : l'étude B est commandée en P2.
- Ce qui fait bouger « Impact écologique (machines) » et « Éthique financière ».
- La période que décrit le « potentiel » de l'étude G.
- Le taux d'impôt des périodes suivantes.
