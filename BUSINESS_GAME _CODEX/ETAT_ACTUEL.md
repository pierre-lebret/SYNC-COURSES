# État actuel — fichier de reprise

Dernière mise à jour : **16 décembre 2026, 19:45** (fin du jour 1). À mettre à jour après chaque jeu de décisions et après chaque résultat.

Ce fichier dit où en est le jeu, ce que l'équipe a décidé et ce qui reste ouvert. Il contient des choix de l'équipe et des calculs : ce n'est pas une fiche de faits comme celles de `AI_CONTEXT/`. Là où il contredit `STRATEGY_REVIEW/MIRAGE_STRATEGY_U33_T05.md`, c'est lui qui vaut (section 9).

## 1. Où en est le jeu

- Univers 33, équipe 05, **firme 5** [`AI_CONTEXT/GAME_LOG/RULE_UPDATES.md` U16].
- Mercredi 16/12 : deux tours d'essai joués, DE1 et DE2. **Le jeu est ensuite reparti de la période 0** : rien des essais n'est acquis, sauf ce qu'ils ont appris [U26].
- Les documents de la vraie P1 sont identiques, octet pour octet, à ceux de l'essai : mêmes règles, mêmes prix [U33].
- **D1 (vraie P1)** : jeu de décisions préparé dans `DECISION/P1/DECISION_FINAL_OFFICIAL.md` (et son PDF), version de 17:15, pour un dépôt à 17:30.
- **Résultats de la vraie P1 : pas encore dans le dossier** à 19:45.
- Suite du calendrier [`NOTE PERSONNEL BUSINESS GAME/02 - PLANNING.md`] : D2 à D5 le jeudi 17/12, D6 à D8 le vendredi 18/12, présentation de 10 minutes le vendredi à 14:30. Jeudi 9:00 : envoi obligatoire des formulaires diagnostic et objectifs s'ils sont modifiés. Conférences jeudi 10:30 (prévoir les ventes), 13:45 (coût de revient), 17:30 (sous-traitance), vendredi 9:00 (OPA).

**Ce que l'IA ne sait pas, à lui dire en début de session :**

1. Les 65 valeurs ont-elles été saisies telles quelles ? En particulier, l'écran a-t-il accepté 089 = 18, ou a-t-il fallu saisir 16 ?
2. Qu'a-t-il été dit au débriefing de 18:00 ? La question sur la règle de qualité entre A-TO et A-MR a-t-elle été posée (section 6) ?
3. Le document « Strategic Audit and Planning » de 4 pages a-t-il été remis, et dans quelle version ?

## 2. Positionnement et choix stratégiques en vigueur

Ligne directrice de l'équipe, inchangée : **premium à la manière de Sandro, RSE forte, sécurité financière, croissance régulière**. Notation notée par l'équipe : 60 % sur le résultat opérationnel, 40 % sur le résultat RSE [`AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md` N3, N5].

| Sujet | Choix en vigueur | Décidé | Référence |
|---|---|---|---|
| Portefeuille | **Spécialisation sur le produit A**, vendu sur les deux canaux. B n'est plus produit | Équipe, 16/12 vers 17:05 | N8, N9 |
| A-TO | Cœur de l'activité. Prix catalogue de P0, 20,60 €, au niveau de la moyenne des concurrents dans les essais (20,63 à 20,85 €). Qualité 100. Pas de guerre des prix | Équipe | N7 |
| A-MR | Lancé en P1 : même prix catalogue, remise 15 %, soit 17,51 € net. **Qualité 90** | Équipe, 17:15 | N10 |
| B-TO | **Non lancé.** Aucun stock de B n'existe en traditionnel | Équipe, 17:05 | N9 |
| B-MR | Aucune production. Les 435 KU en stock sont écoulés à 19,00 € net, environ 5 % sous les concurrents | Équipe | N8 |
| Règles du manuel | **Le manuel prévaut.** S'il interdit quelque chose, on ne le fait pas, même si le logiciel l'a laissé passer en essai | Équipe, 17:15 | N10 |
| Résultats | Pas de jeu de décisions « de test » qui sacrifie le résultat : viser un bon résultat à chaque tour | Équipe | N6 |
| RSE | Emballage recyclé sur tous les couples vendus. 087 = 100, 088 = 75. Effort social 0,5 % | Équipe | — |
| R&D | 096 = 200 K€, maintenu par l'équipe malgré l'avis contraire de l'IA (section 4) | Équipe | N8 |
| Production | 18 lignes M1, pas d'achat de machine, pas d'embauche. Reconditionnement visé en P2 | Équipe | N8, A10 |
| Achats | Contrat de fibre N de 4 périodes signé en P1, avant la hausse des tarifs | Équipe | A7, R1 |
| Études | D et G chaque fois qu'elles servent ; F une seule fois, en P1 | Équipe | A7, N4 |
| Financement | Court terme et escompte pour le besoin en fonds de roulement, long terme pour l'investissement. Pas de dividende en P1 | Équipe | A9 |

Par rapport aux conseils du professeur :

- **Suivis** : A1 et A6 (les 18 lignes tournent, les coûts fixes sont répartis sur 585 KU), A7 (l'étude F baisse le coût de production, contrat de fibre signé d'avance), A9 (court terme pour le besoin en fonds de roulement, long terme pour l'investissement), A10 (reconditionnement prévu en P2), A0 (RSE).
- **Écart à signaler** : A5, « max 2 canaux ». L'entreprise reste sur les deux canaux TO et MR, mais trois couples produit-canal vendent en P1 (A-TO, A-MR, et le stock de B-MR). La lecture stricte retenue le matin (R1 : deux couples au plus) n'est donc plus respectée pendant l'écoulement de B. À confirmer avec le professeur.
- **Exceptions voulues par l'équipe** à A7 : les études D et G, qui n'améliorent pas la production [N4].

## 3. D1 en bref

Le détail des 65 champs, avec la raison de chacun, est dans `DECISION/P1/DECISION_FINAL_OFFICIAL.md`. L'onglet P1 de `DECISION/DECISIONS_P1_P8.xlsx` porte les mêmes valeurs.

| Bloc | Valeurs |
|---|---|
| A-TO | 011 = 20.60 ; 012 = 0.30 ; 013 = 485 ; 014 = 100 ; 015 = YES |
| A-MR | 021 = 20.60 ; 022 = 15.00 ; 023 = 0.50 ; 024 = 100 ; 025 = 90 ; 026 = YES |
| B-TO | 031 à 034 = 0 ; 035 = NO |
| B-MR | 041 = 22.40 ; 042 = 15.20 ; 043 = 0.90 ; 044 = 0 ; 045 = 50 ; 046 = YES |
| Marketing | 071 = 35 ; 072 = 0.50 ; 073 = D ; 074 = FG ; 075 = 12 ; 076 = 600 ; 078 = 400 ; 079 = 0 |
| Achats | 080 = 2100 ; 081 = 4 ; 082 = 0 ; 083 = 0 ; 086 = YES |
| Production | 089 = 18 (16 si l'écran refuse) ; 090 à 093 = 0 ; Recondition original M1 = NO ; 094 = 0 ; 095 = 0.00 |
| RSE | 087 = 100 ; 088 = 75 ; 096 = 200 ; 101 = 0.50 |
| Finance | 097 = 2500 ; 098 = 8 ; 102 = 3500 ; 103 = 6000 ; 104 = 0.00 ; 105 = 0 ; 106 = NO ; 107 = 0 ; 108 = 0.00 |
| Prévisions | 121 = 20100 ; 122 = 410 ; 123 = 19700 ; 124 = 18800 |
| Actions | 131 à 135 = 0 |

Ce que ces décisions devraient donner (calcul de `STRATEGY_REVIEW/_build/p1_real_calc.py`, relancé à 17:18 ; les ventes sont des scénarios) :

| | Bas | Central | Haut |
|---|---:|---:|---:|
| Ventes A-TO / A-MR / B-MR, KU | 616 / 50 / 116 | 690 / 90 / 230 | 720 / 100 / 268 |
| Chiffre d'affaires, K€ | 15 743 | 20 056 | 21 533 |
| Résultat opérationnel, K€ | 451 | 1 331 | 1 635 |
| Résultat net, K€ | −166 | 414 | 591 |
| Trésorerie de fin, K€ | 1 528 | 946 | 722 |
| Stock fin A-TO / A-MR / B-MR, KU | 296 / 50 / 319 | 222 / 10 / 205 | 192 / 0 / 167 |

Fibre en fin de P1 (calcul) : 3 784 KU de N et 5 658 KU de S. Si 089 = 16 a été saisi : 12 % d'heures supplémentaires, résultat opérationnel central 1 279 K€ au lieu de 1 331. Avec 17 : 5 % d'heures supplémentaires et 1 319 K€ (le fichier officiel ne mentionne que le repli à 16).

Engagements pris par D1 : contrat de fibre N de 8 744 K€ sur quatre trimestres ; étude F, 596 K€, une seule fois ; emprunt long terme de 2 500 K€ sur 8 périodes, reçu en P2 ; court terme de 3 500 K€ à rembourser en P2 ; effort social de 0,5 %, irréversible ; lancement de A-MR.

## 4. Ce que les deux essais ont appris

Analyses complètes : `RESULTAT/P1/ANALYSE_DE1.md` et `RESULTAT/P2/ANALYSE_DE2.md`. Chiffres bruts : `AI_CONTEXT/GAME_LOG/DE1.md` et `DE2.md`.

- **Le modèle de coûts est fiable.** Relancé avec les ventes réelles de DE1, il donne −36 / −619 / 17 144 pour un réalisé de −35 / −618 / 17 145 (résultat opérationnel, résultat net, décaissements). L'incertitude est dans les ventes, pas dans les coûts.
- **Le marché est très sensible au prix.** Sur A-TO, 1 % de prix en moins a donné environ 5 % de volume en plus. Sur B-MR, 1 % d'écart de prix donne 11 à 14 % d'écart de volume.
- **Les concurrents n'ont pas lancé de guerre des prix.** Moyenne des quatre autres sur A-TO : 20,85 € en DE1, 20,63 € en DE2. B-MR net autour de 19,95 €. Le pronostic de l'IA (guerre des prix) était faux : raisonner en scénarios, pas sur un pronostic unique.
- **Ils se sont étendus.** En DE2, les quatre vendaient A en grande surface (16,80 à 18,90 € net) et trois vendaient B en traditionnel (21 à 22,40 €).
- **Casser les prix sans stock échoue.** DE2, joué par l'équipe avec des prix très bas et sans financement saisi : chiffre d'affaires 18 187 K€, résultat opérationnel −324 K€, découvert 4 338 K€. Stratégie écartée [N7].
- **Saisons.** A baisse de 10 à 17 % au deuxième trimestre à prix égal. Le marché de B double au deuxième trimestre.
- **Emballage recyclé** : environ +5 % de volume observé sur A-TO en DE1.
- **RSE** : indicateur global 57,87 en DE1, 55,51 en DE2. Le recyclage suit le budget 087 (42 avec 75 K€, 35 avec moins). L'accessibilité était à 64 avec 75 K€.
- **R&D** : indice 8,37 après 100 K€, 12,41 après 200 K€. Le seuil de 50 est loin à ce rythme ; c'est la raison de l'avis de l'IA, que l'équipe n'a pas suivi.
- **Tarif de la fibre N** : +40 % à la fin de P1 dans l'essai, puis +15 %. Le contrat de 4 périodes à 1,041 € a été signé avant.
- **Prévisions 123 et 124** : comparées au réalisé de la même période. Justes, elles donnent un coefficient de 0,95 sur les prochains taux [U22].

## 5. Ce qui est prévu pour la P2 (D2, jeudi)

Rien n'est décidé : ce sont les points à recalculer dès que les résultats de la vraie P1 arrivent.

1. **Reconditionnement des 18 M1** si son prix reste proche de 80 K€ par machine (1 440 K€, passés en charge d'un coup, +15 000 unités par trimestre et par machine) [U15]. Le prix de P2 n'est pas connu. L'emprunt long terme de D1 est fait pour cela.
2. **Taille de A-MR** selon les ventes réelles de P1. Le premier trimestre d'un lancement est probablement à moitié [§2.5 p.23].
3. **Fibre N.** Avec A-MR à 90 %, le besoin de l'année monte. Ordre de grandeur calculé le 16/12 : le contrat de 2 100 KU × 4 laisserait environ 550 KU de manque d'ici P4. À recalculer.
4. **Stock de fibre S.** Environ 5 658 KU restent en fin de P1, et le plan actuel n'en consomme presque plus (B n'est plus produit, A-MR est à 90 %). Le service de stockage est facturé à partir de P2 [U13, U28]. Que faire de ce stock est une question ouverte.
5. **Stock de B-MR.** S'il en reste, garder un prix qui l'écoule : le deuxième trimestre est la haute saison de B.
6. **Congés payés** : 3,5 % en P1, 4 % en P2, **21 % en P3**, 4,5 % en P4 [§4.7 p.43]. La capacité de P3 chute : le stock se prépare en P2.
7. **Financement** : rembourser le court terme de P1, réception des 2 500 K€, nouvelles capacités d'emprunt à lire à l'écran « Messages ».
8. **Budgets 087 et 088** recalés sur les indicateurs RSE du résultat.
9. Si l'équipe modifie son diagnostic ou ses objectifs : formulaires à envoyer avant jeudi 9:00.

## 6. Points ouverts

- **Règle de qualité entre A-TO et A-MR.** Le manuel interdit plus de 10 points d'écart entre deux produits de même nature sous la même marque [§3.2.2.2 p.27-28]. En DE2, le logiciel a accepté A-MR à qualité 0 [U32]. L'équipe applique le manuel. Question 18 de `AI_CONTEXT/06_QUESTIONS_FOR_ANIMATOR.md`, à poser à l'animateur.
- **089 = 18** : l'équipe pense que l'écran peut refuser cette valeur. À confirmer.
- **Notation 60 / 40** : comment elle se combine avec la grille de l'assemblée générale, et sur quelle période se mesure le résultat opérationnel [question 31].
- **« Max 2 canaux »** : voir section 2.
- **Document stratégique de 4 pages** : il doit être un travail original de l'équipe, et tout usage d'IA doit y être documenté [`BLACKBOARD_CONTENT/2026- Strategic Audit and Planning.pdf` p.2].
- Autres points en attente : liste « Still waiting for » de `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`.

## 7. Façon de travailler demandée par l'équipe

- Réponses en français, vocabulaire du jeu en anglais tel qu'affiché.
- Un jeu de décisions = **les 65 champs**, chacun avec sa raison, dans un fichier `.md` et son PDF, plus les contrôles à faire à l'écran et les résultats attendus en trois scénarios.
- L'équipe conteste les chiffres : expliquer le raisonnement et dire ce que chaque option coûte. Quand elle a tranché, appliquer sans rouvrir le débat.
- Le 16/12 à 17:20, l'équipe a fait annuler des retouches de texte de l'IA sur le fichier officiel (ligne de statut, repli de 089, contrôles ajoutés) : le fichier est revenu à sa version de 17:15. Lecture de l'IA, non confirmée : un fichier validé ne se retouche que sur demande précise.
- Le stock de B est un stock de grande surface : il ne peut pas être vendu en traditionnel [§2.2.3 p.21]. « Écouler B » veut dire le vendre en MR.
- Règles permanentes du projet : `CLAUDE.md` (citer chaque règle et chaque chiffre, ne rien inventer, vérifier chaque recommandation contre les conseils du professeur).

## 8. Fichiers et outils

| Besoin | Fichier |
|---|---|
| Décisions officielles du vrai jeu | `DECISION/<période>/DECISION_FINAL_OFFICIAL.md` et `.pdf`. Pour P1 : fait |
| Fichiers d'essai, à ne pas confondre | `DECISION/P1/DECISIONS_FINAL.md` (DE1), `DECISION/P1/DECISIONS_POST_ANALYSE.md`, `DECISION/P2/DECISIONS_FINAL.md` (DE2) |
| Résultats | `RESULTAT/P1/` et `RESULTAT/P2/` contiennent aujourd'hui **les essais** DE1 et DE2. Les résultats du vrai jeu y arriveront aussi : vérifier la date du PDF avant de le lire, et nommer l'analyse `ANALYSE_P1_REEL.md`, `ANALYSE_P2_REEL.md`… |
| Journal du vrai jeu | `AI_CONTEXT/GAME_LOG/P1.md` à `P8.md` (chiffres seulement). Les essais sont dans `DE1.md` et `DE2.md` |
| Règles annoncées en cours de jeu | `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, lignes U01 à U33 |
| Conseils du professeur et notes de l'équipe | `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, A0 à A10, R1, N1 à N10 |
| Calcul de la P1 | `STRATEGY_REVIEW/_build/p1_real_calc.py` : fonction `p1(ventes, production, …)`. Lancé seul, il affiche le contrôle sur DE1 |
| Autres calculs | `_build/model.py` (8 trimestres, hypothèses d'avant les essais), `p1_calc.py`, `p2_test_calc.py` |
| PDF d'un jeu de décisions | `python DECISION/_build/build_final_pdf.py P1 DECISION_FINAL_OFFICIAL` |
| Manuel | Les chapitres découpés ne sont pas dans ce dossier. Ils sont dans `../BUSINESS_GAME_CLAUDE/BLACKBOARD_CONTENT/MIRAGE_MANUAL_SPLIT/`. Les fiches de `AI_CONTEXT/` suffisent presque toujours |

Sur un autre poste, les scripts demandent Python avec `markdown` et `openpyxl`, et Playwright avec Chromium pour les PDF : `pip install markdown openpyxl playwright`, puis `python -m playwright install chromium`. Les PDF du jeu se lisent en entier avec l'outil de lecture, sans plage de pages.

Le dossier jumeau `../BUSINESS_GAME_CLAUDE/` n'a pas été mis à jour depuis le matin du 16/12 : ne pas s'y fier pour l'état du jeu.

## 9. Ce qui est périmé

- **`STRATEGY_REVIEW/MIRAGE_STRATEGY_U33_T05.md`, version 1.3 (13:24).** Écrite avant les résultats des essais. Restent valables : la ligne directrice, le modèle de coûts, les garde-fous financiers, les règles de revue. Sont remplacés par ce fichier : le portefeuille (elle prévoit A-TO et B-MR seulement), les prix, les hypothèses de demande, le jeu de décisions de P1 et les objectifs chiffrés. À refaire une fois les résultats de la vraie P1 reçus.
- `_build/model.py` : mêmes hypothèses de demande que la version 1.3.
- `DECISION/P1/DECISIONS_POST_ANALYSE.md` : base du jeu officiel, dépassée par lui (elle n'a ni A-MR ni la spécialisation sur A).
