# Analyse des documents du trimestre 2 (vraie P2, décision D2)

Univers 33, firme 5. Rédigé le 16/12/2026 à 21:50, pour la décision D2 à déposer le jeudi 17/12 à 10:30.

**Documents analysés** (dans `BLACKBOARD_CONTENT/`, reçus le 16/12 à 21:02) :

| Document | Fichier | Citation |
|---|---|---|
| Note de conjoncture MirageNews, trimestre 2, 2 pages | `P2 EN - Mirage NC.pdf` | [MirageNews P2 p.1] |
| Télex du trimestre 2, TX20 à TX28, 4 pages | `P2 EN - Mirage Telex.pdf` | [Telex P2, TX24] |
| MirageService « Rappel / Reminder », télex TX19bis en anglais et en français, 2 pages | `P2 EN - Mirage Service - Logistic EN-FR - Copy.pdf` | [MirageService Logistic P2 p.1] |

Le texte complet des trois documents est dans `AI_CONTEXT/GAME_LOG/P2.md`. Les règles et paramètres qu'ils contiennent sont dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, lignes U37 à U48.

**Comment lire ce fichier.** C'est une analyse, pas une fiche de faits. Trois choses y sont tenues à part : **Fait** (ce que dit un document, le manuel ou un écran, avec sa référence), **Calcul** (avec ses données), **Hypothèse** (ce que je suppose). Ce n'est pas un jeu de décisions : le jeu de D2 sera dans `DECISION_FINAL_OFFICIAL.md`, dans ce dossier.

**Mise à jour du 16/12 à 22:45.** Ce fichier a été écrit à 21:50, avant que les pages de résultat de la vraie P1 soient dans le dossier ; plusieurs calculs y sont donc donnés en deux cas. Les pages sont arrivées depuis (`RESULTAT/P1/RESULTAT_P1_COMPLET.pdf`) et tranchent ces cas : chaque passage concerné porte une ligne **Tranché**. Le jeu de décisions qui en découle est dans `DECISION_FINAL_OFFICIAL.md`, dans ce dossier. L'analyse des pages elles-mêmes est dans `RESULTAT/P1/ANALYSE_P1_REEL.md`.

## 1. L'essentiel

| N° | Ce que disent les documents | Ce que cela change pour nous |
|---|---|---|
| 1 | Le quota d'importation est doublé, il doublera encore à la période suivante, et les prix des imports baissent [TX24]. Les droits de douane seront levés sous 6 mois [MirageNews P2 p.1] | C'est la nouvelle la plus lourde. Les imports vont prendre du volume sur tous les couples, d'abord en grande surface et sur la qualité moyenne. Écouler B-MR en P2 plutôt que plus tard |
| 2 | Le stockage est facturé à partir de cette période [MirageService Logistic P2] | 355 K€ si le stock de fin de P2 reste à 14 630 K€. Environ 190 à 215 K€ si le stock de B-MR est vendu (calcul, section 3.2) |
| 3 | Taux en baisse : 23 % à court terme, 21 % à long terme [MirageNews P2 p.2] | Le financement coûte environ 8 % de moins qu'en P1. L'escompte reste l'instrument le moins cher |
| 4 | Capacité d'emprunt « de 80 % » des stocks et « de 80 % » des capitaux propres [MirageNews P2 p.2] ; menace de restriction du crédit [TX25] | Le plafond utilisable en P2 est celui imprimé sur le résultat de P1 : à lire. Ne pas dépendre d'un crédit court terme que l'État peut restreindre |
| 5 | Forte hausse attendue du coton [TX22] ; baisse du prix de la fibre S [TX27] | Notre contrat de fibre N à 1,041 € jusqu'en P4 prend de la valeur. Aucun achat de S. Le stock de S perd de sa valeur de remplacement |
| 6 | Prix d'occasion d'une M1 : 10 k€ [TX23] | Aucune vente de machine : valeur comptable 121,5 K€ |
| 7 | La sous-traitance entre concurrents est envisagée [TX26] | Pas encore une règle. Rien à en attendre pour P2 ni pour P3 |
| 8 | Certification des usines nationales pour 2 ans [TX20] ; création d'un parti écologiste [TX21] | Aucune décision associée. Le contexte pousse dans le sens de notre ligne RSE |
| 9 | Aucun avis sur le prix des machines ni sur le reconditionnement | **Le prix du reconditionnement en P2 n'est pas connu.** À lire avant de saisir YES |

## 2. Document par document

### 2.1 La note de conjoncture MirageNews

**Informations générales [MirageNews P2 p.1-2]**

| Passage | Fait | Lecture pour le jeu |
|---|---|---|
| Conférence de Riyheran | Prix cible du pétrole fixé à 250 Kreutzer le baril, accord « general and long-lasting » | Hypothèse : pas de choc sur l'énergie. La fibre S est faite de dérivés du pétrole [§3.2.1 p.27], ce qui va avec la baisse annoncée par TX27 |
| Tensions au Moyen-Orient | Guerre civile, risque de conflit international | Les hauts plateaux du Moyen-Orient sont une zone de culture du coton citée par TX22 : même sens que la hausse de la fibre naturelle |
| Accord de Ouagaounde | Il porte sur les produits manufacturés du tiers-monde, « more particularly textile products ». Droits de douane discriminatoires levés « within 6 months », clause de la nation la plus favorisée, normes techniques sur les imports assouplies, mécanisme de garantie des prix à l'étude | Au trimestre 1 la note prévoyait un blocage de cette conférence [`P1.md` section 1]. L'accord est signé : la protection du marché national recule sur deux trimestres. À lire avec TX24 |
| Situation intérieure | Économie « unstable », faillites dans les secteurs traditionnels | Contexte. Aucune règle |
| Inflation | « The inflation rate remains high », avec « a reduction in the pace of the increase of inflation » | L'inflation continue, moins vite. Aux essais : +3,0 % puis +2,0 % [U25, U32]. L'indice de la vraie P1 n'est pas connu |
| Débat politique | L'opposition dénonce les supermarchés et l'ouverture des frontières ; élections locales à venir | Contexte. Au trimestre 1, le Premier ministre voulait « facilitate the implantation of supermarkets » [Telex P1, TX10]. Aucune mesure annoncée |
| Taux d'intérêt | Le président de l'Assemblée parle d'un niveau « outrageous » | Contexte. La baisse est donnée dans la partie technique |

**Informations techniques de la période 2 [MirageNews P2 p.2]**

| Sujet | Fait | Avant |
|---|---|---|
| Taux à court terme | 23 % par an | 25 % en P1 [U08] |
| Taux à long terme | 21 % par an | 23 % en P1 [U08] |
| Prix d'occasion d'une M1 | « too unstable to be communicated » ; le télex TX23 donne 10 k€ | 5 k€ en P1 [U07] |
| Capacité d'emprunt à court terme | « by 80% of the value of inventories at the last published balance sheet » | « by 60% » au trimestre 1 [U06] |
| Capacité d'emprunt à long terme | « by 80% of the shareholders' equity recorded in the last published balance sheet » | « by 40% » au trimestre 1 [U06] |

La note ne dit rien de l'impôt, du plafond d'escompte ni du contrôle des prix évoqué au trimestre 1 [U10].

### 2.2 Le télex

| Télex | Fait | Portée |
|---|---|---|
| **TX20** Certification | Les usines textiles nationales sont certifiées par l'agence nationale. « The certification is granted for a period of 2 years. » Le ministre y voit un renfort de « the quality image of our national productions » | Aucune décision, aucun coût, aucun effet chiffré. Deux ans, c'est la durée du jeu. Elle concerne toute l'industrie nationale : elle ne nous distingue pas des quatre autres firmes. Hypothèse : elle joue, si elle joue, contre les imports |
| **TX21** Parti écologiste | Création d'Ecolovie. « environmental concerns have become increasingly popular in most western societies » | Aucune règle. Le trimestre 1 signalait déjà des mouvements écologistes. Le thème monte : cela conforte l'emballage recyclé et les budgets RSE, sans rien prouver sur la demande |
| **TX22** Matières premières | Rapport de l'Observatoire pour « the two coming years ». Pertes de 40 % sur le coton : « a sharp rise in cotton-based raw material prices ». Fibre S : demande en forte hausse des pays en développement, tendance qui « will only become stronger » | Prévision, sans prix. Le télex ne nomme pas la fibre N ; N est la matière naturelle [§3.2.1 p.27]. Deux ans couvrent tout le jeu |
| **TX23** Machines d'occasion | « The going price is 10k€. » Beaucoup de M1 d'occasion exportées vers des pays à bas coût ; le syndicat s'inquiète de la concurrence à venir | Prix de vente d'une M1 d'origine (ligne 091). Le télex d'essai du trimestre 2 disait 50 k€ [U27] : les documents du vrai jeu ne sont pas ceux de l'essai |
| **TX24** Quota d'importation | « the government has just doubled the quota on imports of textile products ». Il « would double once more over the next period, and so forth » jusqu'à l'ouverture d'« at least one third of the developed markets ». Prix moyens des imports « on a decreasing slope », tendance qui doit s'accélérer | Règle de marché, sans chiffre. Section 3.4 |
| **TX25** Crédit | Les banques doivent surveiller les crédits. Le gouvernement envisage « strict measures of credit regulation » si cela ne suffit pas | Avertissement, pas une règle. Il contredit en apparence la hausse des plafonds de la note. Section 3.1 |
| **TX26** Sous-traitance | « Rival firms might be authorized to work together through subcontracting » | Intention. Le manuel l'interdit sauf crise décrétée [§1.5.2 p.15]. Conférence « Subcontract » jeudi à 17:30 |
| **TX27** Fibre S | Les prix de S connaissent « for the first time a downtrend », qui « should last a while ». Les professionnels portent un stock spéculatif | À l'essai, le tarif de S est passé de 1,090 à 1,079 € [U21, U30] |
| **TX28** « Academic storm » | Un article sur « the APF controversy » | Aucun élément du jeu n'est nommé. Je n'en tire rien |

**TX22 et TX27 ne se contredisent pas.** TX22 rapporte une prévision à deux ans (la demande de S va croître), TX27 le mouvement qui vient d'être observé (première baisse, pour « a while »). Lecture : S baisse à court terme, et pourrait remonter plus tard. Pour N, les deux vont dans le même sens que l'essai, où le tarif avait pris 40 % puis 15 %.

### 2.3 Le rappel MirageService sur le stockage

**Fait.** C'est le télex TX19bis du trimestre 1, renvoyé mot pour mot avec sa version française [MirageService Logistic P2 p.1-2]. Rien de nouveau dans la règle [U13, U40] :

- Service « Inventory management » à partir de la période 2.
- Base : valeur de fin de période des stocks de matières (N, S) et de produits finis (A, B, C).
- 70 K€ fixes, non indexés, plus 1 % de la tranche de 0 à 6 000 K€, 2 % de la tranche de 6 000 à 12 000 K€, 4 % au-delà de 12 000 K€.
- Exemple : stock de 9 600 K€, coût 70 + 60 + 72 = 202 K€. Chaque taux s'applique à sa tranche (72 = 2 % de 3 600). L'essai DE2 l'a confirmé sur un vrai résultat : 201 K€ pour 9 532 K€ [U28].
- Comptabilisé en services extérieurs techniques, ligne « Storage costs » : il pèse sur le résultat opérationnel.

**Lecture.** Qu'un rappel soit envoyé au moment où la règle entre en vigueur dit que le coût tombe dès ce trimestre, sur le stock de fin de P2. C'est le document qui a l'effet le plus certain sur notre résultat de P2.

## 3. Ce que cela change pour D2, fonction par fonction

Données de départ, fin de la vraie P1 [`RESULTAT/P1/RESULTAT_P1_OFFICIAL.XLS`] : stock total 14 630 K€ (A-TO 3 316, A-MR 110, B-MR 3 821, fibre N 3 630, fibre S 3 753), capitaux propres 25 669 K€, dette à long terme 4 550 K€, trésorerie 1 202 K€, crédit court terme de 3 500 K€ et 6 000 K€ d'effets escomptés.

### 3.1 Financement

**Coût d'un trimestre de financement (calcul : taux annuel / 4, formules observées en U22).**

| Instrument | P1 | P2 | Formule |
|---|---:|---:|---|
| Escompte des effets (103) | 5,625 % | **5,175 %** | 0,9 × taux court terme / 4 |
| Emprunt à long terme (097) | 5,75 % | **5,25 %** | taux long terme / 4 |
| Crédit à court terme (102) | 6,25 % | **5,75 %** | taux court terme / 4 |
| Découvert | 12,5 % | **11,5 %** | 2 × taux court terme / 4 |

Ces taux sont à multiplier par le coefficient de la notation FIN007 (0,95 à l'essai DE1 avec de bonnes prévisions). Le coefficient de la vraie P1 se lit sur l'écran « Messages ».

**Plafonds d'emprunt utilisables en P2 : deux cas (calcul).** Le plafond d'une période est celui que l'écran « Messages » imprime au résultat précédent [§5.2.2.1.1 p.48]. À l'essai, le résultat de P1 imprimait 60 % des stocks et 50 % des capitaux propres [U18], et les 80 % n'apparaissaient qu'au résultat de P2 [U29]. Je ne sais pas quel pourcentage porte le résultat de la vraie P1.

| | Si le résultat de P1 imprime 60 % et 50 % (comme à l'essai) | Si les 80 % de la note s'appliquent déjà |
|---|---:|---:|
| Court terme : % × stock de 14 630 K€ | 8 778 K€ | 11 704 K€ |
| Long terme : % × capitaux propres de 25 669 K€, moins la dette de 4 550 et les 2 500 à recevoir | 5 785 K€ | 13 485 K€ |

**Tranché [U49] : c'est le premier cas.** Les pages de la vraie P1 impriment 8 778 K€ à court terme et 5 784 K€ à long terme, avec un coefficient de 0,95. Les 80 % de la note n'apparaîtront qu'au résultat de P2.

**Ce que la P2 doit déjà payer ou ne touchera pas (faits et calculs).**

- Remboursement du crédit court terme de P1 : 3 500 K€, plus 219 K€ d'intérêts (3 500 × 25 % / 4).
- 6 000 K€ d'effets escomptés en P1 : ils ne seront pas encaissés en P2.
- Emprunt à long terme de 2 500 K€ demandé en P1 : reçu en P2.
- Fibre N livrée en P1, 2 186 K€ hors taxe (2 100 KU × 1,041 €), et nouvelle livraison de 2 100 KU en P2.

**La menace de TX25.** Le gouvernement envisage de restreindre le crédit si les banques ne se disciplinent pas. Rien n'est décidé. Mais notre fin de P1 repose sur 9 500 K€ de financement à court terme. Si le plafond court terme baissait en P3 ou en P4, c'est là que nous serions exposés. Deux réponses possibles, qui vont dans le sens du conseil A9 (« BFR = Crédit court terme. Investissement = Crédit long terme ») :

- faire baisser le besoin lui-même, en réduisant le stock (section 3.2) : c'est aussi ce qui fait baisser le stockage ;
- financer par le long terme tout ce qui est investissement (le reconditionnement, la R&D), pour ne pas le porter en court terme. Le long terme coûte 5,25 % le trimestre, moins que le crédit court terme.

Ce que cela coûte : un emprunt à long terme se rembourse par avance avec une pénalité de 1 % du capital par période restante [§5.2.2.1.3 p.49]. Il n'a aucun effet sur le résultat opérationnel ni, à ma connaissance, sur l'indicateur RSE ; je ne sais pas ce qui fait bouger la composante « Éthique financière » [U19].

### 3.2 Stocks et coût de stockage

**Coût du service selon la valeur du stock de fin de P2 (calcul avec la règle de U13).**

| Stock de fin de P2, K€ | Coût du trimestre, K€ | Détail |
|---:|---:|---|
| 14 630 (inchangé) | 355 | 70 + 60 + 120 + 4 % × 2 630 |
| 12 000 | 250 | 70 + 60 + 120 |
| 10 000 | 210 | 70 + 60 + 2 % × 4 000 |
| 9 000 | 190 | 70 + 60 + 2 % × 3 000 |
| 6 000 | 130 | 70 + 60 |

Chaque tranche de 1 000 K€ de stock coûte donc 40 K€ par trimestre au-dessus de 12 000 K€, 20 K€ entre 6 000 et 12 000, 10 K€ en dessous. S'y ajoute son financement : 52 à 58 K€ par trimestre pour 1 000 K€ portés (section 3.1).

**Ce que pèse chaque poste (calcul, au niveau de stock actuel).**

| Poste | Valeur, K€ | Coût de stockage par trimestre s'il reste | Peut-il baisser en P2 ? |
|---|---:|---:|---|
| B-MR, 273 KU | 3 821 | 129 K€ (2 630 à 4 %, 1 191 à 2 %) | Oui, en le vendant : le deuxième trimestre est la haute saison de B |
| Fibre S, 5 308 KU | 3 753 | 75 à 150 K€ selon la tranche | Seulement en la consommant : 4 unités par A-MR à qualité 20, 3,5 par B à qualité 50 |
| Fibre N, 4 134 KU | 3 630 | 73 à 145 K€ | Non : 2 100 KU arrivent encore à chaque période jusqu'en P4 |
| A-TO, 246 KU | 3 316 | 66 à 133 K€ | Il est déjà bas : 0,37 trimestre de ventes |

**Illustration (hypothèse de ventes, pas une décision).** Production de 485 KU de A-TO et 100 KU de A-MR à qualité 20, ventes de 575 KU de A-TO et 100 KU de A-MR :

| | Si les 273 KU de B-MR sont vendus | S'il en reste 73 KU |
|---|---:|---:|
| A-TO : 156 KU | 2 150 | 2 150 |
| A-MR : 8 KU | 110 | 110 |
| B-MR | 0 | 1 020 |
| Fibre N : 4 134 + 2 100 − 2 525 = 3 709 KU à 0,933 € | 3 460 | 3 460 |
| Fibre S : 5 308 − 400 = 4 908 KU à 0,707 € | 3 470 | 3 470 |
| **Stock de fin de P2, K€** | **9 190** | **10 210** |
| **Coût de stockage, K€** | **194** | **214** |

Le levier principal est le stock de B-MR : le vendre fait sortir le total de la tranche à 4 %. Le stock de fibre, lui, ne descend pas : 6,9 M€ de matières resteraient en fin de P2 dans cette illustration.

**Le stock de fibre S est le vrai sujet de fond.** Fait : 5 308 KU, 3 753 K€, 400 KU consommés en P1. Calcul : à ce rythme il dure 13 trimestres et coûte 75 à 150 K€ de stockage par trimestre, soit 0,5 à 1 M€ sur les sept trimestres restants s'il ne baisse pas. Aucune fiche de `AI_CONTEXT/` ne décrit de revente de matière première. Les seuls usages sont donc de la produire dans A-MR à basse qualité ou dans B. Ils se heurtent chacun à un choix de l'équipe : la règle des 10 points [N10] pour le premier, l'arrêt de la production de B [N8, N9] pour le second. La question est posée en section 5.

### 3.3 Achats de fibre

**Fibre N.**

- Fait : contrat de 2 100 KU par période jusqu'en P4 à 1,041 € [`P1.md` section 3]. Stock de 4 134 KU. Disponible de P2 à P4 : 4 134 + 3 × 2 100 = 10 434 KU (calcul).
- Fait : forte hausse attendue du coton sur deux ans [TX22]. À l'essai, le tarif d'un contrat de quatre périodes était passé de 1,102 € à 1,543 € puis 1,774 € [U21, U30].
- Calcul du besoin de P2 à P4, à 5 unités de N par A-TO et 1 unité par A-MR à qualité 20 (4,5 à qualité 90) :

| Production par trimestre | Besoin sur 3 trimestres, KU | Reste en fin de P4, KU |
|---|---:|---:|
| 500 KU de A-TO, 100 KU de A-MR à qualité 20 | 7 800 | 2 634 |
| 500 KU de A-TO, 100 KU de A-MR à qualité 90 | 8 850 | 1 584 |
| 650 KU de A-TO (lignes reconditionnées), 100 KU de A-MR à qualité 20 | 10 050 | 384 |
| 650 KU de A-TO, 100 KU de A-MR à qualité 90 | 11 100 | manque de 666 |

- Lecture : le contrat couvre l'année tant que la production de A-TO ne monte pas nettement et que A-MR ne revient pas à 90. Un manque est comblé d'office par un achat au prix fort : 50 % de plus que le tarif catalogue le plus élevé du trimestre [§3.2.3.4 p.29].
- Pas d'ordre de N à passer en P2 dans les deux premiers cas. La décision qui compte est celle de P5, quand le contrat s'arrête : chaque KU de N encore en stock fin P4 évitera un achat au tarif de l'année 2. C'est ce qui donne sa valeur à une économie de N aujourd'hui.
- **Tranché [U54]** : le tarif applicable aux ordres de P2 va de 1,371 à 1,714 € pour N (1,041 € à notre contrat), et de 0,872 à 1,090 € pour S. C'est la liste de l'essai : la fibre N a pris 40 %.

**Fibre S.** Aucun achat : 5 308 KU en stock, un prix qui baisse [TX27], aucun contrat en cours.

### 3.4 Ventes et prix face aux imports

**Faits disponibles.** Ils viennent de P0 et des essais, pas de la vraie P1.

| Imports | P0 [écran Competition] | Essai, période 1 | Essai, période 2 |
|---|---|---|---|
| A-TO : prix, ventes | 17,81 € ; 245 KU | 18,55 € ; 497 KU | 18,72 € ; 575 KU |
| A-MR : prix net, ventes | 16,19 € ; 61 KU | 16,92 € ; 148 KU | 17,07 € ; 202 KU |
| B-TO : prix, ventes | 19,89 € ; 74 KU | 20,65 € ; 72 KU | 20,84 € ; 163 KU |
| B-MR : prix net, ventes | 17,35 € ; 137 KU | 18,08 € ; 153 KU | 18,25 € ; 379 KU |

Sources : `AI_CONTEXT/DATA/history_market_competition.md` pour P0, `AI_CONTEXT/GAME_LOG/DE1.md` 2.7 et `DE2.md` pour les essais. À l'essai DE1, l'étude G donnait pour les imports une ligne « Ruptures de stocks » de 85 % sur A-TO, 379 % sur A-MR, 365 % sur B-TO et 189 % sur B-MR [`DE1.md` 2.10].

**Hypothèse de lecture.** Ces ruptures disent que les imports vendaient tout leur quota et qu'une demande bien plus grande restait sans réponse. Une partie de cette demande s'est sans doute reportée sur les firmes nationales : le manuel dit qu'en cas de rupture une part de la demande apparente n'est pas le premier choix des acheteurs [§2.9.2 p.24-25]. Doubler le quota retire ce report. Les firmes nationales perdent alors du volume **à prix égal**, sans qu'aucun concurrent n'ait bougé.

**Ordre de grandeur (calcul sur les chiffres de l'essai, donc à vérifier sur la vraie étude G).** Demande d'imports non servie à l'essai DE1 : 497 KU × 85 % = 421 KU sur A-TO, 153 KU × 189 % = 289 KU sur B-MR. Avec un quota doublé, les imports pourraient vendre jusqu'à 497 KU de plus sur A-TO et 153 KU de plus sur B-MR. Le marché de A-TO servi par les cinq firmes était de 3 209 KU : l'enjeu est de l'ordre de 10 à 15 % du volume national sur A-TO.

**Ce que cela veut dire pour chaque couple.**

| Couple | Notre position en P1 | Lecture |
|---|---|---|
| **A-TO** | 20,60 €, qualité 100, 666 KU vendus | Notre prix est 10 % au-dessus des imports de l'essai. Deux vents contraires en P2 : la saison (A baisse de 10 à 17 % au deuxième trimestre à prix égal, lu à l'essai) et le quota. Hypothèse de volume à prix inchangé : 550 à 600 KU avant l'effet du quota, moins après. La défense d'un produit premium est la qualité, la publicité, l'emballage recyclé, pas le prix |
| **A-MR** | 17,51 € net, qualité 20, 92 KU vendus | C'est le couple le plus exposé : les imports y vendaient à 17,07 € à l'essai, et le produit importé est justement de qualité moyenne, fait avec de la fibre S [TX22]. À qualité 20, notre A-MR se bat sur le même terrain qu'eux, avec un prix plus haut |
| **B-MR** | 18,77 € net, 161 KU vendus, 273 KU en stock | Le deuxième trimestre est la haute saison de B : à l'essai, le marché des cinq firmes est passé de 490 à 989 KU, et les firmes vendaient 190 à 230 KU autour de 19,95 € net. Le quota doublera encore en P3. **P2 est le meilleur trimestre pour vendre ce stock**, et sans doute sans baisser le prix |

**Tranché [U56].** Dans la vraie P1, les imports ont vendu les mêmes quantités aux mêmes prix qu'à l'essai et sont en rupture sur tous les couples : 81 % sur A-TO, 166 % sur A-MR, 153 % sur B-TO, 142 % sur B-MR. L'ordre de grandeur ci-dessus tient : environ 400 KU de demande d'imports non servie sur A-TO et 217 KU sur B-MR. Nos prix : A-TO 20,60 € pour 19,40 à 21,30 € chez les autres ; B-MR 18,77 € net pour 18,90 à 20,18 € ; A-MR 17,51 € net pour 16,88 à 19,17 €.

### 3.5 Production et capacité

- **Reconditionnement.** Fait : aucun des trois documents ne donne son prix pour P2. L'avis du trimestre 1 disait : « The price offered for the current quarter is €80,000 », « This price may change in subsequent quarters » [U15]. Il est payé et passé en charge d'un coup dans le trimestre. À 80 K€ par machine, ce sont 1 440 K€ sur le résultat opérationnel de P2, pour 270 KU de capacité de plus par trimestre. **Ne pas saisir YES sans avoir lu le prix de P2** (écran de saisie, ou un avis MirageService que nous n'aurions pas téléchargé).
- **Machines neuves.** Prix de P2 non donné. 550 K€ la M1 en P1 [U14].
- **Vente de M1 d'origine.** 10 k€ pièce [TX23] pour une valeur comptable de 121,5 K€ [§3.4.4 p.34] : à ne pas faire.
- **Congés payés de P3.** 21 % des ouvriers sont absents en P3 [§4.7 p.43]. La capacité de P3 se prépare en P2, par du stock de A-TO ou par le reconditionnement. TX26 ne change rien à cela : la sous-traitance n'est qu'envisagée, et ses règles seront données jeudi à 17:30, après le dépôt de D5.
- **Les imports pèsent sur ce choix.** Le reconditionnement ajoute de la capacité, et l'avis du trimestre 1 rappelle qu'il faut aussi « sales outlets » [U15]. Si le quota retire du volume, 270 KU de plus par trimestre sont moins sûrs de se vendre qu'il y a un jour. Le calcul de retour fait le matin du 16/12 (gain de 3,5 M€ sur le jeu au scénario central, 0,3 M€ au scénario bas) reposait sur des hypothèses de demande d'avant les essais : il est à refaire.

### 3.6 RSE

- TX20 et TX21 n'ouvrent aucune décision. Ils confirment que le thème de l'environnement monte dans le scénario du jeu.
- L'export des décisions de la vraie P1 contient une ligne **« Apply for EcoCert Label (Y/N) »**, à -N- [U34], et l'onglet RSE des essais affichait « Label Mir'EcoCert (impact à P+1) : N » [U19]. Aucun document ne dit ce que coûte ce label, ce qu'il exige, ni ce qu'il rapporte. Avec 40 % de la note sur le résultat RSE [N3], c'est une question à poser avant D2. TX20 parle d'une certification de toute l'industrie par l'agence nationale : rien ne dit que c'est ce label.
- Les budgets 087 et 088 se recalent sur les indicateurs de l'onglet RSE de la vraie P1, que je n'ai pas.

## 4. Contre les conseils du professeur

| Conseil | Ce que les documents du trimestre 2 y ajoutent |
|---|---|
| A1, A6 : produire au plus bas coût, faire tourner les machines | Le volume reste la clé du coût unitaire, mais le quota d'imports rend le volume moins sûr. Ne pas produire pour stocker : le stock paie maintenant 2 à 4 % par trimestre |
| A2 : coût de revient | Le stockage entre dans le coût dès P2. Conférence « Forecast the product cost » jeudi à 13:45 |
| A3 : fonds de roulement | C'est le sujet du trimestre : 14,6 M€ de stock, 9,5 M€ de financement court, un coût de stockage qui démarre, un crédit qui peut être restreint |
| A4, A10 : intérêt de nouvelles machines, améliorer les machines | Machines neuves : prix inconnu, 550 K€ en P1. Reconditionnement : prix de P2 inconnu, à lire. Le conseil A10 ne dit pas lequel des deux il vise |
| A5 : cohérence des canaux, « max 2 canaux » | Les imports attaquent d'abord la grande surface. Cela repose la question du rôle de A-MR. Changer de portefeuille d'un trimestre à l'autre irait contre ce conseil |
| A7 : contrats d'achat d'avance | Suivi en P1 avec le contrat de N, que TX22 valorise. Rien à signer en P2 d'après les calculs de la section 3.3 |
| A8 : masse salariale, coût de production | Rien de nouveau dans les documents |
| A9 : le cash ; court terme pour le besoin en fonds de roulement, long terme pour l'investissement | Taux en baisse, plafonds en hausse, menace de restriction : section 3.1 |
| A0 : RSE | TX20 et TX21 vont dans ce sens. Label EcoCert à éclaircir |

## 5. Orientations proposées pour D2, et ce qu'elles coûtent

**Ce que l'équipe a tranché le 16/12 vers 22:20** [`PROFESSOR_ADVICE.md` N13 à N17] : qualité de A-MR à 30 en P2 puis +10 par période ; R&D à 1 000 K€ par période ; reconditionnement non saisi en P2 et visé en P3 ; embauche de 40 ouvriers permanents. Les orientations 1 à 5 ci-dessous sont reprises dans le jeu D2 ; l'orientation 6 devient « en P3 » ; la question 1 est réglée par les paliers de 10 points, qui continuent d'user la fibre S (question 2).

Ce sont des orientations à discuter, pas le jeu de décisions. Elles sont classées d'abord sur le résultat opérationnel (60 % de la note), puis sur la RSE (40 %) [N3].

| N° | Orientation | Effet sur le résultat opérationnel | Effet sur la RSE | Conseils et choix suivis |
|---|---|---|---|---|
| 1 | **Vendre tout le stock de B-MR en P2**, en gardant un prix proche de celui de P1 tant que les prix des concurrents ne sont pas connus | Positif : marge sur 273 KU, et environ 130 K€ de stockage évités par trimestre (calcul, section 3.2) | Neutre. L'emballage recyclé reste activé sur trois couples tant que B-MR vend | N8 (écouler B-MR), A3, N6 |
| 2 | **Viser un stock de fin de P2 sous 12 000 K€** : pas de production au-delà des ventes attendues plus le stock de sécurité pour P3 | Positif : sort de la tranche à 4 % | Neutre | A3, A6 |
| 3 | **Aucun achat de fibre S, aucun nouvel ordre de N en P2**, sauf si le tarif lu à l'écran est encore proche de 1,04 € | Neutre en P2 | Neutre | A7 |
| 4 | **Ne pas baisser le prix de A-TO en réponse aux imports** avant d'avoir lu les concurrents et l'étude D | Protège la marge. Risque : perte de volume si les autres baissent | Neutre | N5 (premium), N7 (pas de guerre des prix), A5 |
| 5 | **Financer par l'escompte d'abord, puis le court terme sous le plafond lu à l'écran ; long terme pour le reconditionnement s'il est décidé** | Aucun (frais financiers hors résultat opérationnel) | Non connu | A9 |
| 6 | **Reconditionnement : décision suspendue au prix de P2 et à un nouveau calcul de demande** | −1 440 K€ en P2 à 80 K€ par machine, à regagner ensuite par le volume | Non connu : la composante « Impact écologique (machines) » n'est pas documentée [U19] | A10, A4. Écart possible avec le plan du 16/12 (« reconditionnement visé en P2 »), justifié par un prix inconnu et un risque de volume nouveau |

**Deux questions que je ne peux pas trancher à la place de l'équipe.**

1. **Qualité de A-MR en P2 (ligne 025).** Faits : 20 saisi en P1, 90 dans le fichier préparé, règle du manuel sur les 10 points et sa zone d'ombre entre TO et MR, logiciel qui accepte. Calculs : à qualité 20, A-MR consomme 3,5 unités de N de moins et 3,5 unités de S de plus par produit qu'à qualité 90 ; pour 100 KU par trimestre cela fait 350 KU de N épargnés et 350 KU de S déstockés. Le N épargné vaudra le tarif de l'année 2, le S déstocké cesse de payer le stockage. En face : le manuel prévaut [N10], le positionnement premium [N5], et un produit de qualité 20 se bat contre les imports sur leur terrain. Je ne recommande pas ce que le manuel interdit : si l'équipe retient la lecture stricte, 025 revient à 90 en P2 et les 8 KU restants partent chez un soldeur [§3.2.2.3 p.28].
2. **Que faire du stock de fibre S**, si A-MR revient à 90 et que B n'est plus produit : il resterait sans usage et coûterait 75 à 150 K€ par trimestre.

## 6. À vérifier avant de saisir D2

| N° | Quoi | Où | Ce que cela décide |
|---|---|---|---|
| 1 | Récupérer les pages de résultat de la vraie P1 en PDF | **Fait** : `RESULTAT/P1/RESULTAT_P1_COMPLET.pdf` | Lignes 2 à 6 lues [U49 à U57] |
| 2 | « Possib.Emprunt CT (T+1) », « Possib.Emprunt LT (T+2) », coefficient bonus-malus | Écran « Messages » | Lignes 097, 102, 103 |
| 3 | Prix et ventes des quatre firmes et des imports ; ruptures ; marché potentiel | Écrans « Concurrence », études G(1) et G(2) | Prix et volumes de A-TO, A-MR, B-MR |
| 4 | Résultat de l'étude D | Écran des études | Quel levier bouger : prix, promotion, qualité, publicité |
| 5 | Indicateur RSE, ses cinq composantes, indice R&D, ligne du label | Onglet « RSE » | Lignes 087, 088, 096 |
| 6 | Tarif des matières applicable à la période prochaine | Écran « Mat. Premières » | Lignes 080 à 083 |
| 7 | Prix du reconditionnement et des machines neuves en P2 | **Pas affiché à l'écran de P2** [U59]. À demander à l'animateur jeudi matin | Reconditionnement reporté à P3 [N16] |
| 8 | La ligne « Apply for EcoCert Label (Y/N) » est-elle à l'écran ? Ses conditions ? | **Non, elle n'est pas à l'écran de P2** [U59]. Conditions : à demander à l'animateur | Rien à saisir en D2 |
| 9 | Existe-t-il un MirageInfo du trimestre 2 ? | Blackboard | Règles RSE ou R&D nouvelles |
| 10 | 025 = 20 : choix ou erreur de saisie ? | **Répondu** : c'était un choix, corrigé par paliers de 10 points [N14] | 025 = 30 en D2 |

## 7. Ce que les documents ne disent pas

- Le prix du reconditionnement et des machines neuves en P2.
- Le taux d'impôt, le plafond d'escompte, un éventuel contrôle des prix.
- La taille du quota d'importation, et les prix des imports en P2.
- Le tarif des fibres : TX22 et TX27 donnent des tendances, pas des prix.
- Les règles de la sous-traitance et des OPA (conférences de jeudi 17:30 et de vendredi 9:00).
- Les conditions du label EcoCert et l'effet de la certification de TX20.
