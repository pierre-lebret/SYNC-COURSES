# Analyse des documents du trimestre 4 (vraie P4, décision D4)

Univers 33, firme 5. Rédigé le 17/12/2026 à 15:00, pour la décision D4 à déposer le jeudi 17/12 à 16:00.

**Documents analysés** (dans `BLACKBOARD_CONTENT/`, reçus le 17/12 à 14:00) :

| Document | Fichier | Citation |
|---|---|---|
| Note de conjoncture MirageNews, trimestre 4, 2 pages | `P4 EN - Mirage NC.pdf` | [MirageNews P4 p.2] |
| Télex du trimestre 4, TX41 à TX49, 3 pages | `P4 EN - Mirage Telex.pdf` | [Telex P4, TX44] |
| MirageService « Workshops M reorganization (study H) », 1 page | `P4 EN - Mirage Service.pdf` | [MirageService Study H P4] |

Texte : `AI_CONTEXT/GAME_LOG/P4.md`. Règles et paramètres : `RULE_UPDATES.md`, lignes U87 à U95. Ce fichier est une analyse : **Fait**, **Calcul** (`STRATEGY_REVIEW/_build/mirage_model.py`), **Hypothèse**. Ce n'est pas un jeu de décisions.

## 1. L'essentiel

| N° | Ce que disent les documents | Ce que cela change pour nous |
|---|---|---|
| 1 | **Étude H** : nouveaux ateliers M, 100 ouvriers au lieu de 200, 10 à 25 % de matière en moins sur A, B et C ; environ 11 000 K€ taxes comprises, payés et mis en place dans le trimestre ; une seule fois [MirageService Study H P4] | La plus grosse décision du trimestre. Calcul en section 3 |
| 2 | Taux : 17 % à long terme, 18 % à court terme [MirageNews P4 p.2] | Avec notre coefficient de 0,75 : 12,75 % et 13,5 % par an. L'escompte reste à 4,05 % le trimestre |
| 3 | L'accord bancaire « at the rate of 50 % » est renégocié pour l'année qui commence en P5, sans optimisme [MirageNews P4 p.2] | Le plafond d'escompte (50 % du chiffre d'affaires) peut baisser dès P5 : ne pas bâtir P5 sur l'escompte |
| 4 | Capacités d'emprunt : 70 % des stocks, 60 % des capitaux propres [MirageNews P4 p.2] | S'appliquera sans doute aux emprunts de P5. En P4 : 1 831 et 10 601 K€ [screen Messages, P3] |
| 5 | Catastrophe nucléaire, nuage vers une province « specialized in cultivating cotton » [Telex P4, TX42] | Nouvelle hausse probable de la fibre N. Notre contrat s'arrête en P4 : c'est le moment d'en signer un |
| 6 | Guerre, terminal pétrolier détruit [MirageNews P4 p.1] | La fibre S est synthétique : son tarif a déjà pris 7 % |
| 7 | Quota d'imports gelé à 20 % ; clause de la nation la plus favorisée à la Centrasie, imports à terme au-delà de 40 % du marché [Telex P4, TX48, TX49] | Répit en P4, menace ensuite, d'abord en grande surface |
| 8 | TVA sur achats récupérée plus tôt : 25 % en P5, 50 % en P6, 75 % en P7, 100 % en P8 [Telex P4, TX44] | Un peu de trésorerie en plus à partir de P5 |
| 9 | Absentéisme en hausse ; les syndicats demandent du pouvoir d'achat [MirageNews P4 p.2] | Notre salaire ouvrier est le plus bas des cinq firmes (1 196 €) |
| 10 | Baisse de l'impôt sur les bénéfices « considérée » [MirageNews P4 p.2] ; OPA bientôt autorisées [Telex P4, TX46] | Pas encore des règles. Conférence OPA vendredi à 9:00 |
| 11 | Occasion : 32 k€ la M1 [MirageNews P4 p.2] | Aucune vente : nous manquons de machines |

## 2. Document par document

### 2.1 La note de conjoncture

| Passage | Fait | Lecture pour le jeu |
|---|---|---|
| Guerre au Levant | Terminal de Dofah détruit, la moitié des exports d'un grand producteur perdue ; l'accord sur le pétrole menacé | Hypothèse : hausse du pétrole, donc de la fibre S. Tarif de S de fin de P3 : +7 % [screen Raw Materials, P3] |
| Grande distribution | Critiques sur les remises accordées aux supermarchés, « contrary to current regulation » selon un syndicat de commerçants | Contexte. Le manuel dit que les détaillants surveillent nos remises MR [§2.2.1 p.20] |
| Productivité | « Increasing absenteeism is weighing very significantly on costs » | Notre présence : 94,8 %, 96,2 %, 96,3 %. Chaque point perdu coûte environ 9 KU de capacité |
| Syndicats | Demande d'une hausse du pouvoir d'achat ; inquiétude sur les licenciements dans le textile | Une grève peut venir d'un écart de salaires avec les concurrents ou d'un chômage technique excessif [§4.6 p.42 ; §4.4.1.2 p.41-42] |
| Inflation | De 24 % à 16 % par an, baisse qui s'accélère | Indice des prix : +3,0 %, +2,0 %, +1,0 % en P1, P2, P3 |
| Impôt | Nouvelle baisse envisagée | 34 % appliqués en P1, P2, P3 |
| Taux, occasion, capacités, accord bancaire | Voir section 1 | |

### 2.2 Le télex

| Télex | Fait | Portée |
|---|---|---|
| TX41 | Scission chez les écologistes | Aucune règle |
| **TX42** | Catastrophe nucléaire ; nuage vers une région de coton | Aucun prix. Va dans le sens des télex TX22 et de la note de P3 |
| **TX44** | Récupération anticipée de la TVA sur achats, 25 % en P5 jusqu'à 100 % en P8 | Aujourd'hui la TVA sur les matières revient deux périodes après la livraison [U57]. Ce que le télex change en P4 même n'est pas dit |
| TX45 | Vache folle et vêtements en laine | Aucun élément du jeu |
| **TX46** | Projet de loi autorisant les OPA | Pas encore une règle |
| TX47 | Le syndicat patronal demande la révision des quotas | Contexte |
| **TX48** | Clause de la nation la plus favorisée à la Centrasie ; coûts d'approvisionnement des supermarchés en baisse ; imports à terme au-delà de 40 % du marché | Menace sur la grande surface à moyen terme |
| **TX49** | Quota d'imports gelé à 20 % au lieu de doubler | Les imports font 23 % du volume en P3 [Study G, P3] : ils ne devraient pas progresser en P4 |

### 2.3 L'avis MirageService : l'étude H

**Faits.** Elle se commande par « study H » sur la feuille de décisions (ligne 074). Les ateliers M passent de 200 à 100 ouvriers. La matière utilisée par produit baisse de 10 à 25 %, dans la même proportion pour A, B et C ; la répartition du gain entre ces deux bornes est dite « normal ». Coût : 7 000 K€ de P-3 indexés, « about 11,000 K€ including taxes » en P4, payés dans le trimestre ; amortis à 5 % par trimestre ; TVA rendue le trimestre suivant. L'ancien matériel est repris pour zéro. Une seule fois.

**Ce que l'avis ne dit pas.** Si l'offre reste ouverte après P4 et à quel prix ; ce que devient la valeur comptable de l'ancien matériel des ateliers M ; si le gain s'ajoute à celui de la R&D au-dessus de 50 (jusqu'à 15 % [U04]).

## 3. L'étude H : premier calcul

Calculs du modèle sur la P4, prix relevés, 10 % d'heures supplémentaires, gain de matière au milieu de la fourchette (17,5 %) :

| | Sans étude H | Avec étude H en P4 |
|---|---:|---:|
| Résultat opérationnel de P4, K€ | 2 141 | 3 238 |
| Résultat net de P4, K€ | 1 107 | 1 831 |
| Trésorerie avant escompte, K€ | +5 921 | −5 135 |
| Ouvriers en chômage technique | 32 | 132 |

- **D'où vient le gain** (calcul) : environ 0,9 M€ de matière par trimestre, la moitié du salaire de 100 ouvriers tant qu'ils n'ont pas de machine (0,27 M€), moins 0,46 M€ d'amortissement. Avec un gain de 10 %, le résultat opérationnel serait d'environ 2 800 K€ ; avec 25 %, d'environ 3 650 K€.
- **Le gain grandira** : la fibre N achetée à partir de P4 coûte 1,5 à 1,9 € l'unité, contre 0,98 € pour le stock actuel.
- **Ce que cela demande** : 11 000 K€ en P4, que la trésorerie de P4 couvre avec environ 5 500 K€ d'escompte (plafond : 50 % du chiffre d'affaires, soit environ 9 800 K€). Un emprunt long demandé en P4 n'arrive qu'en P5.
- **Le risque social** : 100 ouvriers de plus sans poste en P4, soit 132 en chômage technique (21 % de l'effectif), payés à 50 %. Le manuel prévient : « Significant temporary unemployment is likely to lead to social unrest and possibly to an intervention from the Work Inspection » [§4.4.1.2 p.41-42]. Des machines commandées en P4 leur donnent un poste en P5 : 5 lignes pour 100 ouvriers.
- **Attendre P5** supprime ce risque mais renonce au gain de P4, et l'avis ne garantit pas que l'offre sera encore là.
- Conseils du professeur : A7 (« prendre uniquement les études qui améliorent la production ») et A10 vont dans ce sens ; A9 demande de financer l'investissement à long terme, ce qui n'est possible ici qu'après coup.

## 4. Ce que cela change pour D4, fonction par fonction

- **Financement.** Escompte à 4,05 % le trimestre ; crédit court terme à 3,375 % (18 % × 0,75 / 4) mais plafonné à 1 831 K€ ; emprunt long à 12,75 % par an, plafond 10 601 K€, reçu en P5. La P4 encaisse 26,5 M€ : c'est le trimestre le plus riche. La P5 encaissera les ventes de P4, plus faibles, avec un escompte peut-être réduit : un emprunt long demandé en P4 la sécurise.
- **Achats.** Tarif de N pour un contrat de quatre périodes : 1,575 € de 2 000 à 2 500 KU, 1,529 € de 2 500 à 3 000, 1,482 € au-delà de 3 000. Tarif de S : 0,981 € de 2 000 à 2 500 KU sur quatre périodes. Stocks : 1 445 KU de N (+2 100 livrés en P4) et 1 962 KU de S. Les deux télex poussent à couvrir l'année 2 maintenant.
- **Ventes.** Quota gelé : pas de pression nouvelle des imports en P4. Nos trois couples en rupture et nos concurrents à court de produit laissent de la place pour un prix un peu plus haut.
- **Social.** Hausse du pouvoir d'achat demandée par les syndicats ; notre salaire est le plus bas. Le chômage technique s'ajoute à ce risque.
- **Machines.** M1 à 380 K€ et M2 à 230 K€ pour une commande de P4 [MirageService Machine Purchases P3 §1], livrées en P5.

## 5. Ce que les documents ne disent pas

- Le tarif des fibres de fin de P4, et l'ampleur de la hausse du coton.
- Le nouveau plafond d'escompte à partir de P5.
- Le taux d'impôt de l'année 2.
- Si l'étude H reste proposée après P4.
- Les règles des OPA (conférence de vendredi 9:00) et de la sous-traitance (conférence de jeudi 17:30).
