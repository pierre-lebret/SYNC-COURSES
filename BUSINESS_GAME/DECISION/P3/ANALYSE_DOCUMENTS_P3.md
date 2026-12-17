# Analyse des documents de la période 3, reçus en avance

Univers 33, firme 5. Rédigé le 16/12/2026 à 23:10, avant le dépôt de D2 (jeudi 10:30). D3 est à déposer jeudi à 12:30.

**Documents analysés** (dans `BLACKBOARD_CONTENT/`, en français, enregistrés le 16/12 à 21:28 et remis en avance à l'équipe) :

| Document | Fichier | Citation |
|---|---|---|
| Note de conjoncture MirageNews, période 3, 2 pages | `P3 FR - Mirage NC.pdf` | [MirageNews P3 p.1] |
| Télex de la période 3, TX31 à TX36, 2 pages | `P3 FR - Mirage Telex.pdf` | [Telex P3, TX31] |

Texte complet : `AI_CONTEXT/GAME_LOG/P3.md`. Règles et paramètres : `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, lignes U60 à U67.

Ce fichier est une analyse : **Fait** (ce que dit un document ou le manuel), **Calcul** (avec ses données), **Hypothèse**. Les calculs viennent de `STRATEGY_REVIEW/_build/p2_real_calc.py`. Il répond à une question de l'équipe : que peut-on mettre en place dès P2 pour préparer la P3 ?

## 1. L'essentiel

| N° | Ce que disent les documents | Ce que cela change pour nous |
|---|---|---|
| 1 | Le cours de la fibre N « s'envole littéralement », avec « le spectre d'une prochaine pénurie » [MirageNews P3 p.1] | Notre contrat à 1,041 € couvre jusqu'en P4. L'année 2 se fera à un prix bien plus haut : chaque euro de plus sur N ajoute 5 € au coût d'un A-TO |
| 2 | « Vive augmentation des importations » ; « l'arrêt de la croissance restreint certains marchés » [MirageNews P3 p.2] | La demande de P3 sera sous pression, au trimestre où A est déjà au creux de sa saison |
| 3 | Un syndicat évoque « des mouvements sociaux de grande ampleur dans les secteurs industriels en difficulté » [MirageNews P3 p.2] | Risque de grève en P3, quand 21 % des ouvriers sont déjà en congé. Notre salaire ouvrier est le plus bas des cinq firmes |
| 4 | Taux de P3 : 21 % à court terme, 19 % à long terme [MirageNews P3 p.2] | Emprunter à long terme coûte moins cher en P3 qu'en P2 : ne pas le demander maintenant |
| 5 | Capacités d'emprunt « à hauteur de 60 % » des stocks et « de 60 % » des capitaux propres [MirageNews P3 p.2] | D'après ce qui a été observé, ce plafond s'appliquera aux emprunts de P4, celui de P3 restant à 80 % |
| 6 | Achats et ventes d'actions des concurrents autorisés, 15 % du capital d'une firme par période ; dividendes d'une période plafonnés à 10 % des capitaux propres [Telex P3, TX31] | Les lignes 131 à 134 s'ouvrent en P3. Le plafond de dividende (environ 2 500 K€) ne nous gêne pas |
| 7 | M1 d'occasion à 20 K€ [Telex P3, TX35] | Toujours très loin des 121,5 K€ de valeur comptable : aucune vente |
| 8 | Projet de loi pour accélérer le remboursement de la TVA [Telex P3, TX33] ; rapport sur l'implantation de deux enseignes de grande distribution [Telex P3, TX32] | Pas encore des règles. À suivre |
| 9 | Aucun avis sur le prix du reconditionnement ni des machines | Le prix reste inconnu pour P2 comme pour P3 |

## 2. Document par document

### 2.1 La note de conjoncture

| Passage | Fait | Lecture pour le jeu |
|---|---|---|
| Matières premières | « le cours de la matière N s'envole littéralement », « spectre d'une prochaine pénurie » | Suite de TX22 du trimestre 2. À l'essai, le tarif de N avait pris 15 % de plus à la fin de P2 [U30] ; la note laisse attendre davantage. Rien n'est dit de la fibre S, dont le prix baissait [Telex P2, TX27] |
| Kalkhènistan, Karani | Coups d'État, risque de guerre | Contexte. Les « hauts plateaux du Moyen-Orient » étaient cités par TX22 comme zone de culture du coton : même sens que la hausse de N |
| Situation intérieure | Inflation en décélération ; industries traditionnelles en difficulté ; « arrêt de la croissance » ; « vive augmentation des importations » | Le quota doublé en P2 doit doubler encore en P3 [Telex P2, TX24]. Demande des firmes nationales en baisse, à prix égal |
| Patronat | Trois chocs : concentration, concurrence étrangère, « coût encore très élevé des crédits » | Contexte |
| Syndicats | « éventualité de mouvements sociaux de grande ampleur » | Une grève générale est hors de notre contrôle ; une grève propre à la firme vient de salaires insuffisants ou d'une politique sociale jugée mauvaise [§4.6 p.42] |
| Taux | 21 % à court terme, 19 % à long terme | Deux points de moins qu'en P2 |
| Capacités d'emprunt | 60 % des stocks, 60 % des capitaux propres | 80 % et 80 % dans la note du trimestre 2. Le pourcentage d'une note a jusqu'ici été imprimé au résultat de la même période, pour la suivante [U61] |

### 2.2 Le télex

| Télex | Fait | Portée |
|---|---|---|
| **TX31** Bourse | Ordres d'achat et de vente d'actions des firmes concurrentes autorisés ; 15 % du capital de la firme visée par période. Augmentation de capital : 20 % du capital initial au plus. Dividendes : 10 % de « Capitaux propres + réserves » du début de période au plus. Pas plus de la moitié du flottant vendue en une fois | Les lignes 131 à 134 deviennent utilisables en P3. L'autocontrôle n'est pas autorisé : la ligne 135 reste sans usage. L'erratum du trimestre 1 interdisait l'augmentation de capital jusqu'en P3 inclus [U12] ; le télex ne dit pas qu'elle est ouverte |
| **TX32** Grande distribution | Un rapport aurait relevé des pratiques « peu conformes à la légalité » dans l'implantation de deux enseignes | Aucune mesure. Si le développement des grandes surfaces était freiné, ce serait un argument de plus pour le canal traditionnel. Environ 39 % de notre chiffre d'affaires de P2 passe par la grande surface (calcul : 7 969 sur 20 612 K€) |
| **TX33** TVA | Projet de loi pour supprimer peu à peu le décalage du remboursement | Pas encore une règle. Aujourd'hui la TVA sur les matières est remboursée deux périodes après la livraison [U57] |
| **TX34** Kreutzer | Convertibilité-or suspendue ; surtaxe de 10 % sur les importations en Océania ; hausse attendue des taux océaniens | Aucun effet direct énoncé. À rapprocher de la baisse de nos taux : elle peut ne pas durer |
| **TX35** M1 d'occasion | 20 K€ | 5 k€ en P1, 10 k€ en P2 |
| **TX36** | Fin de la « controverse APF » | Aucun élément du jeu |

## 3. Ce qui peut se préparer dès P2

Aperçu de la P3, calculé sur hypothèses : ventes de A à 0,68 de celles du premier trimestre (creux lu sur l'historique), 21 % de congés payés [§4.7 p.43], 20 départs en retraite, inflation de 2 % en P2.

| P3 selon ce qui est fait | Chiffre d'affaires, K€ | Résultat opérationnel, K€ | Saisonniers |
|---|---:|---:|---:|
| A seul, reconditionnement payé en P3 | 11 866 | −1 757 | 0 % |
| **B-TO lancé en P2, reconditionnement payé en P3** | 14 596 | **−1 023** | 0 % |
| B-TO lancé en P2, pas de reconditionnement | 14 596 | −346 | 21 % |

### 3.1 Les mesures retenues par l'équipe pour D2 [N19]

| Mesure | Lignes de D2 | Effet sur P2 (calcul, central) | Effet sur P3 (calcul sur hypothèses) | Conseils du professeur |
|---|---|---|---|---|
| **Lancer B-TO en P2** | 031 = 21.00 ; 032 = 0.45 ; 033 = 50 ; 034 = 50 ; 035 = YES ; 041 = 21.00 ; 042 = 7.30 | Chiffre d'affaires +0,8 M€, résultat opérationnel +0,2 M€ | Résultat opérationnel +0,7 M€ : B est en haute saison quand A est au creux [§1.3.2.1 p.13], et B-TO a passé son trimestre de lancement, où la demande est divisée par deux [§2.5 p.23] | Écart à A5 (quatrième couple, changement de stratégie), assumé. Va dans le sens de A1 et A6 : les lignes tournent au trimestre creux |
| **Salaires +1 %** | 095 = 1.00 | Résultat opérationnel −50 K€ | Réduit le risque de grève propre à la firme ; effet attendu sur la composante RSE des ressources humaines | A8 (masse salariale) : elle monte d'environ 1 % |

Ensemble, ces deux mesures portent le scénario central de D2 à 20 612 K€ de chiffre d'affaires, 1 204 K€ de résultat opérationnel et 349 K€ de résultat net, contre 19 770, 1 063 et 270 dans la version de 22:40.

Pourquoi B-TO se décide en P2 et pas en P3. Lancé en P3, B-TO y serait dans son trimestre de lancement et ne vendrait qu'environ la moitié de sa demande normale. Lancé en P2 avec 50 KU, il y « paie » ce trimestre réduit et arrive en P3 à pleine demande. Calcul : environ 0,4 M€ de résultat opérationnel de plus en P3 que s'il était lancé seulement en P3.

Ce que le lancement impose : un seul prix catalogue pour B sur les deux canaux [§2.2.1 p.20], donc 041 passe de 22,40 à 21,00 € et la remise de B-MR de 13 % à 7,3 % pour garder le même prix net ; une qualité de B-TO à 10 points au plus de celle du stock de B-MR [§3.2.2.2 p.27-28], donc 50 ; et environ 13 % d'heures supplémentaires en P2.

### 3.2 Les deux autres mesures : où elles en sont (mise à jour de 23:20)

**Reconditionnement dès P2 : possible si le prix est connu.** Recalculé avec le jeu révisé (B-TO lancé), au scénario central :

| | Résultat opérationnel de P2, K€ | Résultat opérationnel de P3 (aperçu), K€ | Cumul des deux trimestres, K€ |
|---|---:|---:|---:|
| Reconditionnement en P3, à 80 K€ par machine | 1 204 | −1 023 | 181 |
| **Reconditionnement en P2, à 80 K€** | 218 | 494 | **712** |
| Reconditionnement en P2, à 100 K€ | −142 | 494 | 352 |
| Reconditionnement en P2, à 120 K€ | −502 | 494 | −8 |

À prix égal, le faire en P2 plutôt qu'en P3 rapporte environ 0,5 M€ sur les deux trimestres : la capacité passe de 585 à 841 KU dès P2 et supprime les 13 % d'heures supplémentaires. La P2 porte la charge, la P3 redevient positive. Le choix de l'équipe reste NO en P2 tant que le prix n'est pas connu [N16] ; la question à poser à l'animateur et les pages à montrer sont dans `AI_CONTEXT/06_QUESTIONS_FOR_ANIMATOR.md` (question 36), et la variante YES est prête dans `DECISION/P2/DECISION_FINAL_OFFICIAL.md` (section 10). Jusqu'à 120 K€ par machine : YES en P2. Au-delà : NO, et nouvelle décision en P3.

**Contrat de fibre N : arbitré, pas de contrat en P2** [N20]. L'équipe a demandé à l'IA de trancher.

| Élément | Fait ou calcul |
|---|---|
| Saisonnalité du tarif [§1.6.2 p.15-16] | Sur les sept années de l'historique, le tarif de fin de premier trimestre est le plus haut de l'année sept fois sur sept, et celui de fin de troisième trimestre le plus bas sept fois sur sept, de 11 à 31 % en dessous (calcul). Le tarif d'aujourd'hui est celui de fin de premier trimestre |
| Hausse de fin de P1 | +40 % sur la fin de P0, pour +28 à +39 % à la même date dans l'historique : presque entièrement la hausse saisonnière habituelle |
| Coût immédiat | Pour 1 000 KU × 4 à 1,543 € : environ −0,2 M€ de résultat en P2 et −0,3 M€ en P3, parce que la fibre plus chère relève le coût moyen du stock, puis stockage et financement jusqu'à l'usage en P5 |
| Seuil de rentabilité | Un contrat de P2 livre en P2, P3, P4 et P5, alors que le besoin commence en P5 : il coûte 0,15 à 0,20 € par unité de plus à porter qu'un contrat signé en P4. Il ne gagne que si le tarif de fin de P3 dépasse environ 1,90 € pour un ordre simple, contre 1,714 € aujourd'hui (calcul) |
| Ce que la saison fait d'habitude | Entre la fin du deuxième et la fin du troisième trimestre, le tarif baisse de 6 à 26 % |

Décision : **080 = 0 et 081 = 0 en P2 ; contrat de l'année 2 visé en P4**, au tarif de fin de P3. Elle protège les résultats de P2 et de P3, la trésorerie et la liberté de choisir la quantité quand le mix de l'année 2 sera connu. Risque accepté : si la crise du coton s'aggrave plus que la saison ne fait baisser les prix, le contrat de P4 coûtera plus cher. Ce qui ferait revenir dessus en P3 : un tarif de fin de P2 presque inchangé, ou l'annonce de quantités limitées. Conseil A7 : suivi par le contrat de P1, puis par celui de P4.

### 3.3 Ce que D2 faisait déjà pour la P3

- **Vendre le stock de B-MR en P2** plutôt que de le porter : le quota d'imports double encore en P3.
- **Embaucher 40 permanents** : en P3, 560 ouvriers dont 21 % en congé servent 12 lignes sans saisonniers.
- **Garder environ 110 KU de A-TO en stock** en fin de P2, pour le trimestre des congés.
- **Aucun emprunt long terme en P2** : il coûtera 19 % en P3 au lieu de 21 %, et la P3 encaisse les ventes de P2.

### 3.4 Ce qui ne vaut pas la peine

- **Garder une partie du stock de B-MR pour la P3** : cela ne fait que déplacer du résultat de P2 vers P3, avec du stockage en plus et des imports plus nombreux en face.
- **Produire plus de A en P2 pour le stocker** : les heures supplémentaires au-delà de 10 % coûtent à peu près autant que les saisonniers de P3, et le stock paie 2 à 4 % par trimestre.

## 4. Ce que ces documents changent pour D3

1. **Produit B.** Produire B-TO pour sa haute saison : 120 KU dans l'aperçu, à ajuster sur les ventes de P2. Décider si B-MR est produit aussi : son stock sera vendu, et les 12 vendeurs de grande surface n'auront plus que A-MR.
2. **Capacité.** Avec B, la P3 demande environ 620 KU. Douze lignes d'origine en font 391 (calcul : 12 × 34,3 × 95 %), douze lignes reconditionnées 562. Sans reconditionnement il faut des saisonniers (21 % de l'effectif pour 18 lignes) ou beaucoup d'heures supplémentaires. Le prix du reconditionnement est donc la première question à poser jeudi matin.
3. **Fibre N.** Couverte jusqu'en P4 : stock d'environ 3 600 KU fin P2, 2 100 KU livrés en P3 et en P4, pour un besoin d'environ 2 500 KU en P3 et 3 400 KU en P4 (calcul). Pour l'année 2, quatre leviers : un contrat signé en P3 ou P4, la part de fibre S dans les produits (B et A-MR en consomment, et son prix baisse), la R&D (jusqu'à 15 % de matière en moins au-dessus de 50 [U04]), et les prix de vente. Lire le tarif de fin de P2.
4. **Financement.** Taux de P3 : escompte à 4,7 % le trimestre, court terme à 5,25 %, long terme à 4,75 %, avant coefficient (calcul). Plafonds probables en P3 : 80 % du stock de fin de P2 et 80 % des capitaux propres moins la dette (hypothèse [U61]). Un emprunt long demandé en P3 arrive en P4, qui encaissera les faibles ventes de P3.
5. **Climat social.** Regarder le taux de grève et les salaires des concurrents au résultat de P2.
6. **Bourse.** Les achats d'actions s'ouvrent en P3. Ils consomment de la trésorerie : pas une priorité tant que la R&D et le reconditionnement sont à financer.
7. **Dividende.** Plafond d'une période : 10 % de 25 382 K€, soit environ 2 500 K€. Il ne limite pas un dividende de 100 K€. À décider selon le résultat de P2 : la P3 sera en perte.

## 5. À vérifier jeudi matin

| N° | Quoi | Où |
|---|---|---|
| 1 | Prix du reconditionnement et des machines pour P2 et P3. **À demander avant le dépôt de D2** : phrase et pages dans `AI_CONTEXT/06_QUESTIONS_FOR_ANIMATOR.md`, question 36 | Animateur |
| 2 | Tarif de la fibre N applicable à P3 | Résultat de P2, écran « Raw Materials » |
| 3 | Ventes de B-TO et de A-MR, ruptures, prix des imports | Résultat de P2, « Competition » et étude G |
| 4 | Qualité des produits des concurrents | Résultat de P2, étude B |
| 5 | Plafonds d'emprunt de P3, coefficient | Résultat de P2, « Messages » |
| 6 | Indice R&D, onglet RSE, taux de grève | Résultat de P2 |
| 7 | L'augmentation de capital est-elle ouverte en P3 ? | Animateur |
