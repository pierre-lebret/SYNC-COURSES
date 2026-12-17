# État actuel — fichier de reprise

Dernière mise à jour : **18 décembre 2026, 00:05** (résultats de la vraie P5 et documents du trimestre 6 lus, modèle recalé, analyse avant D6 écrite, **jeu D6 préparé**). À mettre à jour après chaque jeu de décisions et après chaque résultat.

## 0. État au 17 décembre 2026 à 22:50 — ce bloc prévaut sur tout ce qui suit

**Où en est le jeu.**

- **La vraie P5 est jouée et ses résultats sont lus** (publiés à 22:02). Export des décisions : `DECISION/P5/DECISION_P5_OFFICIAL.XLS` ; fichier D5 aligné (10 lignes saisies autrement que préparé [N37]). Résultats : `RESULTAT/P5/RESULTAT_P5_OFFICIAL.XLS`, `RESULTAT_P5_COMPLET.pdf`, transcrits dans `AI_CONTEXT/GAME_LOG/P5.md` section 4 ; analyse `RESULTAT/P5/ANALYSE_P5_REEL.md`.
- **Les documents du trimestre 6 sont lus** : newsletter, telex TX60A à TX64, manuel des offres publiques d'achat, notice du label Mir'EcoCert. Texte : `AI_CONTEXT/GAME_LOG/P6.md` ; règles U109 à U128.
- **L'analyse avant D6 est écrite** : `DECISION/P6/ANALYSE_DOCUMENTS_P6.md` (documents, position d'ouverture, demande, problème de P7, leviers chiffrés, trois plans de production, onze décisions à trancher, cinq questions pour l'animateur).
- **D6 est préparée (17/12 à 23:50, ajustée le 18/12 à 00:05 [N41]), à déposer vendredi 18/12 à 9:00** : `DECISION/P6/DECISION_FINAL_OFFICIAL.md` et son PDF, 82 lignes, 31 changent par rapport à P5 ; les lignes ne sont pas recopiées ici [N12]. Générée par `STRATEGY_REVIEW/_build/build_d6.py`. Exigences de l'équipe [N39] et réponses aux quatre questions [N40] appliquées.
- **À faire dès que l'équipe a saisi** : déposer l'export dans `DECISION/P6/DECISION_P6_OFFICIAL.XLS`, aligner le fichier D6 dessus. Conférence sur les OPA vendredi à 9:00.

**Résultats des cinq périodes.**

| | P1 | P2 | P3 | P4 | P5 |
|---|---:|---:|---:|---:|---:|
| Chiffre d'affaires, K€ | 18 362 | 21 268 | 24 435 | 19 539 | 26 471 |
| Résultat opérationnel, K€ | 1 052 | 1 194 | 3 540 | 1 244 | 3 832 |
| Résultat net, K€ | 287 | 293 | 1 969 | 514 | 2 316 |
| Trésorerie de fin, K€ | 1 202 | 685 | 24 | 6 124 | 2 288 |
| Indicateur RSE | 57,32 | 63,48 | 67,52 | 73,58 | 78,09 |
| Indice R&D | 11,83 | 29,46 | 47,58 | 53,27 | 55,26 |
| Cours de l'action, € | 26,95 | 27,54 | 32,46 | 34,48 | 43,27 |
| Part de marché en valeur | 17,01 % | 16,11 % | 17,45 % | 13,69 % | 16,78 % |

**D5 telle que saisie** (l'export prévaut ; les 82 lignes sont dans `P5.md` section 3). Par rapport au fichier préparé : qualité de B-TO 70 ; qualité de C-MR 40 ; publicité 400 en TO et 400 en MR ; 105 embauches ; R&D 500 ; prévisions arrondies.

**Position d'ouverture de P6** [`P5.md` section 4] : stock de produits finis 121 KU (A-TO 52, B-TO 15, C-TO 40, C-MR 14) ; fibre N 3 098 KU et fibre S 1 193 KU, plus 6 200 KU de N et 2 100 KU de S livrés en P6 par les trois contrats ; 705 ouvriers ; **26 lignes M1 (1 407 KU théoriques) et 3 lignes M2 (180 KU)** ; trésorerie 2 288 K€ dont 1 800 placés ; emprunt long de 4 000 K€ reçu en P6 ; créances clients 28 765 K€ ; à payer en P6 : fibre 13 074 K€, TVA 5 294 K€, machines 1 980 K€ ; taux 9,5 % et 10 %, coefficient 0,75.

**Ce que P5 a appris** (détail : `RESULTAT/P5/ANALYSE_P5_REEL.md`).

- Le produit C s'est vendu à 67 KU sur 120 produits (lancement) ; la firme 2 l'a lancé en même temps, à 52,00 €. C rapporte quand même 1 843 K€ de résultat. Le module C du modèle est validé (coût de C-TO : 20,48 €).
- Pour la première fois, nous avons du stock (121 KU) et plus de capacité que de demande. B-MR reste en rupture (43 %).
- RSE +6,1 % : recyclage +19,8 % (087 = 350), RH +8,0 %, écologie +6,6 %, adaptations −3,9 % à budget constant.
- L'indice R&D suit l'actif net (le professeur avait raison [A12]) : environ 290 K€ par trimestre pour tenir. La baisse de fibre (0,2 % par point au-dessus de 50) vaut aussi pour C.
- Impôt 34 % ; congés payés 3,5 % ; TVA sur achats remboursée d'avance (25 % en P5, 50 % en P6).

**Ce que les documents de P6 apportent** (détail : `DECISION/P6/ANALYSE_DOCUMENTS_P6.md`).

- **Label Mir'EcoCert** [U127] : cinq conditions, toutes remplies en fin de P5 ; A-MR est exactement à la qualité minimale de 30.
- **Délocalisation** [U120, U121] : A à 14,75 ou 15,25 €, B à 16,75 ou 17,25 €, comptant, firme 0 ; qualité et quota non donnés. **Sous-traitance** entre firmes [U122]. Sans intérêt en P6.
- **OPA à partir de P7** [U123, U124] : une offre décidée en D7 aboutit avec les résultats de P8 ; 450 K€ de frais sur le résultat opérationnel pour l'initiateur. Lignes 109 et 110 de l'export.
- **Trimestre annoncé « très dur »** [U119] : grèves probables, campagne GreenWarriors ; quota d'imports rétabli [U125].
- Fibre N à 1,67-2,09 € au tarif de P6 (nos contrats : 1,482 et 1,334 €).

**Les trois constats qui commandent D6.**

1. **Surcapacité** : 26 M1 pour environ 1 270 à 1 310 KU de demande ; 3 M2 pour environ 90 KU de C. La troisième M2 et le second contrat de fibre N, proposés par l'IA en D5, étaient trop larges : 3 800 à 4 400 KU de N en stock fin P6.
2. **P7 est le goulot** : 21 % de congés payés, 19,7 lignes servies avec 750 ouvriers, il manque 300 à 450 KU. Moyens : stock constitué en P6, heures supplémentaires, étude H, saisonniers (à éviter : note RH et label).
3. **Étude H** : calcul à +975 à +2 330 K€ de résultat opérationnel en P6, environ 5 M€ d'ici P8, pour 10 760 K€ taxes comprises. Écartée par l'équipe en P4 [N33] ; offre à confirmer auprès de l'animateur.

**Le jeu D6 en bref** (le détail et les 82 lignes sont dans le fichier). Exigences de l'équipe [N39, A13] : produire plus et monter le stock de produits finis ; investir dans des machines et dans la matière ; label Mir'EcoCert ; RSE +5 à 10 % sur quatre notes ; R&D 290 ; rachat de 5 % de nos actions ; pas d'étude H ni de délocalisation ; qualités à 35 au moins ; trésorerie de fin entre 400 et 1 000 K€. Traduction : production de 1 519 KU (A-TO 615, A-MR 215, B-TO 180, B-MR 395, C-TO 70, C-MR 44) sur 26 M1 et 2 M2 à 4,9 % d'heures supplémentaires, 92 embauches ; A-MR à la qualité 35 ; label demandé ; C à 55,00 € avec remise MR de 12 % ; 45 vendeurs TO, publicité 440 + 440 (500 + 500 choisis, puis ramenés à 440 [N41]) ; 095 = 3.00, 101 = 0.50, 087 = 400, 088 = 250, 096 = 290 ; 4 M1 commandées pour P7 ; fibre S 600 KU sur 2 périodes, aucune fibre N ; 135 = 37500 ; escompte 3 900 ; emprunt long de 1 500 pour P7 ; dividende 200.

**Attendu en P6** (modèle, ventes en hypothèse, aucun effet compté pour la publicité, les vendeurs, la remise de C-MR et le label) : central chiffre d'affaires 30 320, résultat opérationnel 4 268, résultat net 2 497 (+7,8 % sur P5), trésorerie 915, stock de produits finis 278 KU ; bas (−15 %) 25 865 / 2 977 / 1 645 / 1 541 ; haut (+10 %) 33 169 / 5 141 / 3 073 / 493. Avec la politique sociale et commerciale de P5, le résultat opérationnel central serait de 4 667 K€ : les choix de P6 coûtent 399 K€ tant qu'ils ne font pas vendre plus. Le rachat d'actions ne retire qu'environ 26 K€ au résultat net ; il prend environ 1 875 K€ de trésorerie.

**Questions pour l'animateur, vendredi avant 9:00** : offre et prix de l'étude H en P6, saisie « GH » ; qualité et quota des produits délocalisés ; label à qualité 30 exactement ; poids des OPA dans la note ; grèves de P6.

**Modèle.** `STRATEGY_REVIEW/_build/mirage_model.py`, version du 17/12 à 22:50 : vérifié sur P1 à P5 (résultat opérationnel à −3, −9, −2, −31 et −5 K€) ; états `P5R_STATE` (réel) et `P6_STATE` (ouverture). Scénarios de P6 : `STRATEGY_REVIEW/_build/p6_preview_1712.py`, résultats repris dans l'analyse. `build_d5.py` a écrit le fichier D5 ; il n'existe pas encore de `build_d6.py`.

**Fichiers périmés ou à corriger.** `CLAUDE.md` cite `_build/p2_real_calc.py` : le modèle en vigueur est `mirage_model.py`. `AI_CONTEXT/00_START_HERE.md` : paragraphe d'état du 16/12 (les lignes de routage pour P4 à P6 sont ajoutées). Les blocs « 0 bis » (17:25, avant D5) et « 0 ter » (15:05, avant D4) ci-dessous sont gardés pour l'historique.

## 0 bis. État au 17 décembre 2026 à 17:25 (avant D5 ; remplacé par le bloc 0 pour tout ce qui diffère)

**Où en est le jeu.**

- **La vraie P4 est jouée et ses résultats sont lus** (publiés à 16:40). Export des décisions : `DECISION/P4/DECISION_P4_OFFICIAL.XLS` ; fichier D4 aligné (écarts : prévisions 121, 122, 124 seulement). Résultats : `RESULTAT/P4/RESULTAT_P4_OFFICIAL.XLS`, `RESULTAT_P4_COMPLET.pdf`, transcrits dans `AI_CONTEXT/GAME_LOG/P4.md` section 4 ; analyse `RESULTAT/P4/ANALYSE_P4_REEL.md`.
- **Les documents du trimestre 5 sont lus** : texte `AI_CONTEXT/GAME_LOG/P5.md`, règles U96 à U108, analyse `DECISION/P5/ANALYSE_DOCUMENTS_P5.md`.
- **D5 est préparée (17:10)** : `DECISION/P5/DECISION_FINAL_OFFICIAL.md` et son PDF, 82 lignes, 27 changent par rapport à P4 ; les lignes ne sont pas recopiées ici [N12]. **Préparée sans tour de questions, faute de temps** : les choix de l'équipe y sont marqués « proposition de l'IA » (section 1 du fichier). Générée par `STRATEGY_REVIEW/_build/build_d5.py`.
- **À faire dès que l'équipe a saisi** : déposer l'export dans `DECISION/P5/DECISION_P5_OFFICIAL.XLS`, aligner le fichier D5 dessus, noter les choix réellement faits dans `PROFESSOR_ADVICE.md` (N34 les donne comme proposés).

**Résultats des quatre périodes.**

| | P1 | P2 | P3 | P4 |
|---|---:|---:|---:|---:|
| Chiffre d'affaires, K€ | 18 362 | 21 268 | 24 435 | 19 539 |
| Résultat opérationnel, K€ | 1 052 | 1 194 | 3 540 | 1 244 |
| Résultat net, K€ | 287 | 293 | 1 969 | 514 |
| Trésorerie de fin, K€ | 1 202 | 685 | 24 | 6 124 |
| Indicateur RSE | 57,32 | 63,48 | 67,52 | 73,58 |
| Indice R&D | 11,83 | 29,46 | 47,58 | 53,27 |
| Cours de l'action, € | 26,95 | 27,54 | 32,46 | 34,48 |
| Part de marché en valeur | 17,01 % | 16,11 % | 17,45 % | 13,69 % |

**Position d'ouverture de P5** [`P4.md` section 4] : aucun stock de produits finis ; fibre N 2 823 KU (plus 3 100 KU du contrat de P4 livrés en P5, P6, P7), fibre S 722 KU ; 620 ouvriers, 20 départs en retraite en P5 ; **22 lignes M1 (1 147 KU théoriques) et 2 lignes M2 (120 KU)** ; **produit C autorisé** ; trésorerie 6 124 K€ dont 5 600 placés ; créances clients 23 447 K€ ; fournisseurs 8 137 K€, TVA 3 908 K€, machines 2 376 K€ à payer en P5 ; dette long terme 5 375 K€ ; taux 14 %, coefficient 0,75 ; escompte plafonné à 40 % des créances.

**Les 6 124 K€ ne sont pas un excédent.** Calcul du modèle : sans financement, la fin de P5 serait vers −1 840 K€ avec le jeu D5.

**Consignes de l'équipe pour D5 [N34, N35, N36, A11, A12]** : priorité à C-TO (conseil du professeur rapporté par l'équipe) ; embaucher pour les machines neuves ; production adaptée à la saison et aux ruptures de P4 ; plus de machines et de moyens de vente ; spécialisation TO ; trésorerie de fin de période entre 500 et 1 000 K€ ; RSE +2 à +4 % ; préparer P6 à P8.

**Le jeu D5 proposé, en bref** (le détail et les 82 lignes sont dans le fichier) : production de 1 315 KU (A-TO 770, A-MR 195, B-TO 115, B-MR 115, C-TO 80, C-MR 40) sur 24 lignes, 110 embauches ; C à 55,00 € catalogue, 50,05 € net en MR (remise 9 %), qualité 100 ; 4 M1 et 1 M2 commandées pour P6 ; second contrat de fibre N et contrat de fibre S sur quatre périodes ; 40 vendeurs TO, publicité 650 et 200 ; +2 % de salaires, 087 = 350, R&D 800 ; escompte 3 000 ; emprunt long de 4 000 demandé pour P6 ; dividende 200 ; pas de rachat d'actions (135 = 0, option 22500 écrite dans le fichier). Attendu au central : chiffre d'affaires 30 332, résultat opérationnel 5 676, résultat net 3 537, trésorerie de fin 693 K€. **Version du fichier : 17:27**, relue par quatre vérificateurs indépendants (règles, faisabilité, RSE et R&D, rachat d'actions : aucun point bloquant ; 094 porté de 105 à 110). Versions précédentes : 17:10, 17:17, 17:24, après les demandes [N35] (RSE +10 à 20 % sur trois notes, R&D, rachat d'actions) et [N36] (C-MR). Tout en TO donnait 4 913 K€ de résultat opérationnel au central.

**Ce que la P4 a appris** (détail : `RESULTAT/P4/ANALYSE_P4_REEL.md`).

- Tout vendu. Ruptures : 3,15 % en A-TO, 317,57 % en B-MR. Les marchés manquent d'offre : 506 KU non servis en A-TO, 918 KU en B-MR [Study G(2), P4].
- Le produit C est très rentable : la firme 4 le vend 54,00 € en TO ; coût calculé vers 20,60 €. Le marché est petit (375 KU de potentiel) et en rupture.
- Au-dessus de 50, chaque point d'indice R&D retire 0,2 % de fibre à A et B (une observation [U97]).
- RSE : les deux notes les plus basses sont « Ecological impact (machines) » 55,95 et « Waste management and recycling » 63,66.
- Congés payés de P4 : 1,1 % et non 4,5 % ; présence 95,4 %.
- La firme 4 s'envole (cours 54,11 €, 27,9 % du marché) ; F1, F2, F3 reculent.

**Points ouverts.**

- Étude H : non reprise en D5 ; offre et prix de P5 inconnus. Enjeu calculé : de l'ordre de 1,5 M€ de résultat opérationnel par trimestre.
- Partage de C entre TO et MR : à ajuster en D6 selon les ventes et les ruptures de P5.
- Financement de P6 : environ 13 070 K€ de fibre et 1 980 K€ de machines à payer.
- **Rachat d'actions** : l'équipe veut racheter 3 à 5 % de ses actions quand la trésorerie le permet [N35, U103] ; non fait en D5 faute de trésorerie ; unité de la ligne 135 à vérifier à l'écran.
- Le professeur indique que l'indice R&D se déprécie [A12] : garder un budget à chaque période.
- **RSE, lecture des quatre périodes** (calcul, non documenté par le jeu ; détail `RESULTAT/P4/ANALYSE_P4_REEL.md` section 3.4) : chaque note fait la moitié du chemin vers une cible fixée par les décisions du trimestre. La note RH dépend surtout de l'absence de saisonniers : garder une marge d'ouvriers. Attendu en P5 : recyclage +10 à +18 %, RH environ +6 %, impact écologique +3 à +13 %.
- 095 : 2.00 dans le fichier, repli 1.00 (même effet sur la RSE, 75 K€ de moins par trimestre) ; à lire dans l'export.
- Label Mir'EcoCert, contrats de produits finis [U106], effort social (101, 0.50 saisi en P1, cumulatif et acquis [§4.3.2 p.41]) : non utilisés en D5.
- Calendrier de vendredi : conférence sur les offres publiques d'achat à 9:00.

**Modèle.** `STRATEGY_REVIEW/_build/mirage_model.py`, version de 17:10 : vérifié sur P1 à P4 (résultat opérationnel à 3, 9, 2 et 31 K€ près) ; module du produit C ajouté sans vérification ; état `P5_STATE`. Copie de la version de 15:00 : aucune dans le dépôt. `build_d3.py` et `build_d4.py` ne tournent plus tels quels avec cette version.

**Fichiers périmés ou à corriger.** `CLAUDE.md` cite `_build/p2_real_calc.py` : le modèle en vigueur est `mirage_model.py`. `AI_CONTEXT/00_START_HERE.md` : paragraphe d'état du 16/12. Le bloc « 0 bis » ci-dessous décrit l'état de 15:05 (avant D4).

## 0 ter. État au 17 décembre 2026 à 15:05 (avant D4 ; remplacé par le bloc 0 pour tout ce qui diffère)

**Où en est le jeu.**

- **La vraie P3 est jouée et ses résultats sont lus.** Fichier D3 aligné sur l'export : `DECISION/P3/DECISION_FINAL_OFFICIAL.md` ; export `DECISION/P3/DECISION_P3_OFFICIAL.XLS`. Résultats : `RESULTAT/P3/RESULTAT_P3_OFFICIAL.XLS`, `RESULTAT_P3_COMPLET.pdf`, analyse `RESULTAT/P3/ANALYSE_P3_REEL.md`, transcription `AI_CONTEXT/GAME_LOG/P3.md`, règles U79 à U86.
- **Les documents du trimestre 4 sont lus** : texte `AI_CONTEXT/GAME_LOG/P4.md`, règles U87 à U95, analyse `DECISION/P4/ANALYSE_DOCUMENTS_P4.md`.
- **D4 est préparée, à déposer jeudi 17/12 à 16:00** : `DECISION/P4/DECISION_FINAL_OFFICIAL.md` et son PDF, 82 lignes, 23 changent par rapport à P3 ; les lignes ne sont pas recopiées ici [N12]. Choix de l'équipe [N33] : pas d'étude H en P4 ; A à 21,00 € et B à 21,50 € ; R&D 800 K€ ; 4 machines M1 et 2 machines M2 commandées (livrées et payées en P5) ; contrat de fibre N de 3 100 KU × 4 périodes à 1,482 € ; 10 % d'heures supplémentaires au plus (937 KU) ; salaires +2 % ; budgets RSE 250 et 150 ; dividende 200 K€. Résultat attendu au scénario central (calcul) : chiffre d'affaires 19 539 K€, résultat opérationnel 1 389, résultat net 610, trésorerie de fin environ 6 057 K€ (sans escompte ; elle paiera en P5 les machines, 2 376 K€, et la fibre, 8 136 K€). **P4 sera sous P3** : capacité de 937 KU, plus de stock à vendre, plus de reprise de congés payés, fibre plus chère. Fichier vérifié par cinq vérificateurs indépendants (workflow du 17/12 à 15:32). Suite : D5 à 17:30 ; D6 vendredi à 9:00, D7 à 10:30, D8 à 12:00.

**Résultats des trois périodes.**

| | P1 | P2 | P3 |
|---|---:|---:|---:|
| Chiffre d'affaires, K€ | 18 362 | 21 268 | 24 435 |
| Résultat opérationnel, K€ | 1 052 | 1 194 | 3 540 |
| Résultat net, K€ | 287 | 293 | 1 969 |
| Trésorerie de fin, K€ | 1 202 | 685 | 24 |
| Indicateur RSE | 57,32 | 63,48 | 67,52 |
| Indice R&D | 11,83 | 29,46 | 47,58 |
| Cours de l'action, € | 26,95 | 27,54 | 32,46 |
| Part de marché en valeur | 17,01 % | 16,11 % | 17,45 % |

**Position d'ouverture de P4** [`P3.md`] : stock de produits finis 20 KU de A-TO seulement ; fibre N 1 445 KU (plus 2 100 KU livrés en P4, dernière livraison du contrat), fibre S 1 962 KU ; 620 ouvriers ; 18 lignes M1 reconditionnées (887 KU théoriques) ; trésorerie 24 K€ ; créances clients 26 822 K€ à encaisser en P4 ; dette à long terme 6 038 K€ ; plafonds 1 831 K€ à court terme et 10 601 K€ à long terme ; coefficient sur les taux 0,75 ; taux de P4 : 17 % à long terme, 18 % à court terme.

**Choix de l'équipe en vigueur [N24 à N32].**

| Sujet | Choix en vigueur | Référence |
|---|---|---|
| Objectifs | Chiffre d'affaires, résultat net, R&D, RSE, cours de l'action en hausse à chaque période ; pas de résultat net négatif ; trésorerie de fin vers 500 K€ ; surveiller la concurrence | N24, N27 |
| Portefeuille | A-TO, A-MR, B-TO, B-MR, tous produits | N26 |
| Qualités | A-TO 100 ; A-MR 30 (paliers suspendus) ; B-TO 60 ; B-MR 40 | N29, N30 |
| Prix | A 20,60 € depuis P0 ; B 21,00 € ; remises MR 15 % et 7,3 % | N7 |
| R&D | 1 800 K€ en P3 (cumul 3 000 K€) ; à régler en P4 pour passer 50 ; C visé en P5 | N26 |
| Machines | Reconditionnement fait en P2. Aucune M1 ni M2 commandée en P3 | N26 |
| Ouvriers | 620 depuis P3 | N26 |
| Publicité | 450 K€ en TO, 150 K€ en MR en P3 | N25, N31 |
| Budgets RSE | 087 = 200, 088 = 125 en P3 | — |
| Fibre N | Contrat de l'année 2 à signer en D4 | N20 |

**Ce que la P3 a appris** (détail : `RESULTAT/P3/ANALYSE_P3_REEL.md`).

- Trois couples sur quatre ont vendu tout leur stock ; le pic de saison de B a eu lieu (+32 % en B-TO, +40 % en B-MR).
- **La firme 4 vend déjà le produit C** (64 KU à 56,00 € en TO, 36 KU à 51,52 € net en MR), a 920 ouvriers et 25,65 % du marché. F1, F2 et F3 reculent.
- **Les heures supplémentaires au-delà de 10 % coûtent environ trois fois l'heure normale** (loi empirique, deux points) : ne pas dépasser 10 %.
- La composante RH de la RSE a monté malgré 11 % de saisonniers.
- Indice R&D : il croît comme le cumul dépensé à la puissance 0,52 ; 600 à 1 000 K€ en P4 doivent suffire pour passer 50.

**Ce que les documents de P4 apportent** (détail : `DECISION/P4/ANALYSE_DOCUMENTS_P4.md`).

- **Étude H** [U94] : ateliers M à 100 ouvriers au lieu de 200, 10 à 25 % de matière en moins, environ 11 000 K€ taxes comprises payés dans le trimestre, une seule fois.
- Catastrophe nucléaire sur une région de coton [U92] et guerre du pétrole [U89] : hausses probables des fibres N et S.
- Quota d'imports gelé à 20 % en P4 [U91] ; plafond d'escompte renégocié pour P5 [U88] ; TVA sur achats rendue plus tôt à partir de P5 [U90].

**Premiers calculs pour D4** (modèle de 15:00 ; demande estimée, hypothèse) :

| P4, 10 % d'heures supplémentaires | Chiffre d'affaires, K€ | Résultat opérationnel, K€ | Résultat net, K€ |
|---|---:|---:|---:|
| Prix inchangés | 19 320 | 1 687 | 807 |
| Prix relevés d'environ 2 % (A 21,00 ; B 21,50 ; remises 13 % et 6,3 %) | 19 635 | 2 141 | 1 107 |
| Prix relevés et étude H (gain de matière de 17,5 %) | 19 635 | 3 238 | 1 831 |

La capacité (852 KU en heures normales, 937 KU à 10 % d'heures supplémentaires) est sous la demande estimée (environ 1 350 KU à prix inchangés). La P3 avait vendu 250 KU de stock et profité de la reprise de congés payés : le chiffre d'affaires de P4 sera sous celui de P3 sans heures supplémentaires chères.

**Pour D5 (jeudi 17:30)** : lire l'indice R&D et l'autorisation de produire C ; si oui, prix, qualité, production et promotion de C, 090 = 2 ; 089 = 22 ; environ 105 embauches pour les 6 lignes neuves ; commande de fibre S (il en restera environ 714 KU) ; étude H à rediscuter (les machines neuves donnent un poste aux 100 ouvriers libérés) ; plafonds d'emprunt et d'escompte de P5 ; ne pas ressaisir 080 et 081.

**Ce que l'IA ne sait pas, à lui dire en début de session.**

1. D4 a-t-elle été saisie telle que préparée ? Déposer l'export dans `DECISION/P4/DECISION_P4_OFFICIAL.XLS`.
2. Les résultats de P4 : `RESULTAT/P4/RESULTAT_P4_OFFICIAL.XLS` et `RESULTAT_P4_COMPLET.pdf`.
3. Ce qui est dit aux conférences (coût de revient à 13:45, sous-traitance à 17:30, OPA vendredi à 9:00).

**Modèle de calcul.** `STRATEGY_REVIEW/_build/mirage_model.py` (17/12 à 15:00) : `period(état, décisions, demande)`, états d'ouverture de P1 à P4, étude H, commandes de fibre, machines M1 neuves. Écart sur le résultat opérationnel avec les ventes réelles : −3 K€ en P1, −9 K€ en P2, −2 K€ en P3. Ce qu'il ne contient pas encore : le produit C et les machines M2 ; une loi de demande (les ventes restent des scénarios). `build_d3.py` a écrit le fichier D3 avec la version de 11:50 du modèle et ne tourne plus avec celle de 15:00.

**Fichiers périmés ou absents.**

- `AI_CONTEXT/00_START_HERE.md` : paragraphe d'état du 16/12. `CLAUDE.md` cite `_build/p2_real_calc.py` : le modèle à jour est `mirage_model.py`.
- `DECISION/P3/ANALYSE_DOCUMENTS_P3.md` : aperçu de P3 dépassé.
- Absents de cette copie du dossier : `UNIVERS_33_FIRM_5_STRATEGIC_DOCUMENT.txt` (il reste le `.docx` et le `.pdf` dans `STRATEGY_REVIEW/`), `STRATEGY_REVIEW/MIRAGE_STRATEGY_U33_T05.md`, `model.py`, `build_pdf.py`.

Ce fichier dit où en est le jeu, ce que l'équipe a décidé et ce qui reste ouvert. Il contient des choix de l'équipe et des calculs : ce n'est pas une fiche de faits comme celles de `AI_CONTEXT/`. Là où il contredit `STRATEGY_REVIEW/MIRAGE_STRATEGY_U33_T05.md`, c'est lui qui vaut (section 9).

## 1. Où en est le jeu

- Univers 33, équipe 05, **firme 5** [`AI_CONTEXT/GAME_LOG/RULE_UPDATES.md` U16].
- Mercredi 16/12 : deux tours d'essai, DE1 et DE2, puis **le jeu est reparti de la période 0** [U26]. Tout ce qui concerne les essais est rangé dans `JOUR_1_TEST/`.
- **La vraie P1 est jouée et ses résultats sont complets** : export `RESULTAT/P1/RESULTAT_P1_OFFICIAL.XLS` et pages de résultat `RESULTAT/P1/RESULTAT_P1_COMPLET.pdf` (concurrents, études D et G, onglet RSE, plafonds d'emprunt, tarif des fibres). Analyse : `RESULTAT/P1/ANALYSE_P1_REEL.md`. Décisions saisies : `DECISION/P1/DECISION_FINAL_OFFICIAL.md`.
- **Les documents du trimestre 2 sont reçus et analysés** : `AI_CONTEXT/GAME_LOG/P2.md` (texte), `DECISION/P2/ANALYSE_DOCUMENTS_P2.md` (analyse).
- **Les documents de la période 3 sont reçus en avance** (note de conjoncture et télex, en français) : `AI_CONTEXT/GAME_LOG/P3.md` (texte), `DECISION/P3/ANALYSE_DOCUMENTS_P3.md` (analyse, avec ce qui se prépare dès P2).
- **D2 est préparée, pas encore saisie** : `DECISION/P2/DECISION_FINAL_OFFICIAL.md` et son PDF, 82 lignes. Version de 23:10 (B-TO lancé, salaires +1 %), complétée à 23:20 par une **variante avec reconditionnement**, à activer si l'animateur donne le prix (section 10 du fichier), et par l'arbitrage sur la fibre N (section 11). **Dépôt jeudi 17/12 à 10:30.**
- Suite du calendrier [`NOTE PERSONNEL BUSINESS GAME/02 - PLANNING.md`] : jeudi 9:00, envoi obligatoire des formulaires diagnostic et objectifs s'ils sont modifiés ; D2 à 10:30, D3 à 12:30, D4 à 16:00, D5 à 17:30 ; D6 vendredi à 9:00, D7 à 10:30, D8 à 12:00 ; présentation de 10 minutes le vendredi à 14:30. Conférences : jeudi 10:30 (prévoir les ventes), 13:45 (coût de revient), 17:30 (sous-traitance), vendredi 9:00 (OPA).

**Ce que l'IA ne sait pas, à lui dire en début de session :**

1. D2 a-t-elle été saisie telle que préparée ? Déposer l'export dans `DECISION/P2/DECISION_P2_OFFICIAL.XLS`.
2. **Le prix du reconditionnement des M1 en P2 : à demander à l'animateur jeudi avant 10:30.** La phrase à dire et les pages à montrer sont dans `AI_CONTEXT/06_QUESTIONS_FOR_ANIMATOR.md`, question 36. Dire à l'IA la réponse et laquelle des deux versions de D2 a été saisie.
3. Les résultats de P2, dès qu'ils sortent : export dans `RESULTAT/P2/RESULTAT_P2_OFFICIAL.XLS` et pages dans `RESULTAT/P2/RESULTAT_P2_COMPLET.pdf`.
4. S'il existe d'autres documents pour les périodes 2 et 3 (MirageInfo, avis MirageService sur les machines ou le reconditionnement) : les déposer dans `BLACKBOARD_CONTENT/`.
5. Qu'a-t-il été dit au débriefing de 18:00 du 16/12 ? Le document stratégique de 4 pages (`UNIVERS_33_FIRM_5_STRATEGIC_DOCUMENT.txt`, version réécrite du 17/12) a-t-il été remis, et l'équipe l'a-t-elle retouché ?

## 2. Positionnement et choix stratégiques en vigueur

Ligne directrice de l'équipe : **premium à la manière de Sandro, RSE forte, sécurité financière, croissance régulière** [N5]. Notation notée par l'équipe : 60 % sur le résultat opérationnel, 40 % sur le résultat RSE [N3].

**Objectifs donnés le 16/12 au soir [N13]** : faire monter ensemble le résultat net, le chiffre d'affaires, l'indicateur RSE et l'indice R&D (pour obtenir l'autorisation de produire C au plus vite) ; finir chaque période entre 500 et 1 000 K€ de trésorerie ; verser un petit dividende quand c'est possible ; « une entreprise saine où on a envie d'investir ».

| Sujet | Choix en vigueur | Décidé | Référence |
|---|---|---|---|
| Portefeuille | **A sur les deux canaux, et B en traditionnel à partir de P2.** B-MR n'est plus produit. La spécialisation sur A seul [N9] a été modifiée le 16/12 à 23:05 | Équipe | N8, N9, N19 |
| A-TO | Cœur de l'activité. Prix catalogue 20,60 € depuis P0. Qualité 100. Pas de guerre des prix | Équipe | N7 |
| A-MR | Même prix catalogue, remise 15 %. **Qualité : 20 en P1, 30 en P2, puis +10 par période** | Équipe, 16/12 vers 22:20 | N14 |
| B-TO | **Lancé en P2** : 50 KU à 21,00 €, qualité 50, emballage recyclé. B est contre-saisonnier : il vend quand A est au creux | Équipe, 16/12 vers 23:05 | N19 |
| B-MR | Aucune production. 273 KU en stock, à vendre en P2. Prix catalogue de B ramené à 21,00 € (un seul prix catalogue par produit), remise 7,3 % : prix net inchangé | Équipe | N8, N19 |
| Règles du manuel | **Le manuel prévaut.** La qualité de A-MR y revient par paliers de 10 points | Équipe | N10, N14 |
| Résultats | Pas de jeu de décisions « de test » qui sacrifie le résultat | Équipe | N6 |
| R&D | **1 000 K€ par période** à partir de P2 | Équipe, 16/12 vers 22:20 | N15 |
| Reconditionnement des M1 | **NO en P2 tant que le prix n'est pas connu, visé en P3.** Si l'animateur donne le prix avant le dépôt et qu'il ne dépasse pas 120 K€ par machine : YES en P2 (variante prête) | Équipe, 16/12 vers 22:20 et 23:15 | N16, N21 |
| Ouvriers | **+40 permanents en P2** (580), à la place des saisonniers. **Pouvoir d'achat +1 % en P2** | Équipe, 16/12 vers 22:20 et 23:05 | N17, N19 |
| RSE | Emballage recyclé sur tous les couples vendus. 087 = 150 et 088 = 100 en P2. Effort social 0,5 %, acquis | Équipe (plan approuvé) | — |
| Achats | Contrat de fibre N de 2 100 KU par période de P1 à P4, à 1,041 €. Aucun achat de S. **Pas de contrat supplémentaire de N en P2 ; contrat de l'année 2 visé en P4** (arbitrage confié à l'IA) | Équipe et IA, 16/12 à 23:20 | A7, R1, N20 |
| Études | G à chaque période ; B une fois en P2 ; F une seule fois, achetée en P1 | Équipe | A7, N4 |
| Financement | Escompte pour le besoin courant, long terme pour l'investissement. Dividende de 100 K€ en P2 | Équipe (plan approuvé) | A9, N13 |
| Classement des fichiers | Les essais dans `JOUR_1_TEST/`, le vrai jeu dans `DECISION/` et `RESULTAT/` | Équipe | N11 |
| Fichiers de décisions | Toutes les lignes de l'export, une par une, avec la bonne valeur | Équipe | N12 |
| Contexte | Toute information nouvelle est écrite dans le dossier dans la même session | Équipe | N18 |

Par rapport aux conseils du professeur :

- **Suivis** : A1 et A6 (18 lignes, coût de production de A-TO à 14,07 €), A3 (le stock et le financement court baissent en P2), A7 (étude F, contrat de fibre), A9 (pas de découvert), A0 (RSE).
- **Reporté** : A10 et A4 (reconditionnement en P3, faute de prix).
- **Écart assumé** : A5, « max 2 canaux » et « ne pas changer de stratégie ». Quatre couples produit-canal vendent en P2 (A-TO, A-MR, B-TO, stock de B-MR), sur les deux canaux. Raison donnée : B est contre-saisonnier et la P3 est le creux de A. Les quatre concurrents servent trois ou quatre couples.
- **Exceptions voulues** à A7 : les études de marché G, D en P1 et B en P2.

## 3. La vraie P1 : résultat et enseignements

Décisions saisies : `DECISION/P1/DECISION_FINAL_OFFICIAL.md` (82 lignes). Trois lignes différaient du fichier préparé : 025 = 20 (préparé 90), 121 = 21000, 122 = 400. 089 = 18 a été accepté.

| | Réalisé P1 | Scénario central prévu |
|---|---:|---:|
| Ventes A-TO / A-MR / B-MR, KU | 666 / 92 / 161 | 690 / 90 / 230 |
| Chiffre d'affaires, K€ | 18 362 | 20 056 |
| Résultat opérationnel, K€ | 1 052 | 1 331 |
| Résultat net, K€ | 287 | 414 |
| Trésorerie de fin, K€ | 1 202 (402 + 800 placés) | 946 |
| Stock fin A-TO / A-MR / B-MR, KU | 246 / 8 / 273 | 222 / 10 / 205 |

Fin de P1 : fibre N 4 134 KU, fibre S 5 308 KU, stock total 14 630 K€, capitaux propres 25 669 K€, dette à long terme 4 550 K€, cours de l'action 26,95 € (3e sur cinq).

Ce que les pages de résultat ont appris (détail dans `RESULTAT/P1/ANALYSE_P1_REEL.md`) :

- **Concurrents.** A-TO : F4 à 19,40 € (881 KU), nous à 20,60 € (666 KU, 2e), F3 à 20,80 €, F1 et F2 à 21,30 €. B-MR net : de 18,90 à 20,18 €, nous à 18,77 € (le moins cher, 2e en volume). A-MR net : de 16,88 à 19,17 €, nous à 17,51 €. Trois firmes vendent B en traditionnel entre 20,40 et 21,70 €.
- **Part de marché en valeur** : 17,0 %, 2e derrière la firme 4 (22,2 %).
- **Résultat par produit** : A-TO +1 180 K€ ; A-MR −60 et B-MR −68 après répartition des frais administratifs, mais positifs avant (environ 185 et 363 K€).
- **Étude D** : en traditionnel, prix 1,0, qualité 0,71, force de vente 0,57, publicité 0,43, promotion 0,29. En grande surface, prix 1,0, publicité 0,50, force de vente 0,38, qualité 0,25, promotion 0,25.
- **Étude G** : imports en rupture partout (81 % sur A-TO, 166 % sur A-MR, 142 % sur B-MR). Marché potentiel de A-MR : 939 KU pour 318 vendus par les firmes.
- **RSE 57,32** : machines 51,25 ; ressources humaines 55,47 ; éthique financière 75,00 ; recyclage 47,00 ; accessibilité 61,77. La composante des ressources humaines est 7 points sous l'essai DE1 : seule différence, 7,2 % de saisonniers.
- **Indice R&D 11,83** pour 200 K€. Avec 8,37 pour 100 K€ à l'essai, l'indice suit à peu près 0,837 × la racine du cumul dépensé (hypothèse) : il faudrait 3,3 à 3,9 M€ cumulés pour dépasser 50.
- **Finance** : plafonds de P2 à 8 778 K€ (court terme) et 5 784 K€ (long terme) ; coefficient 0,95 ; impôt appliqué 34 % et non 42 % [U51].
- **Règles précisées** : l'emballage recyclé coûte 2 % du prix catalogue par unité vendue [U52] ; un point de remise automatique en grande surface au-delà de 100 000 unités [U36] ; les budgets 087 et 088 entrent dans le coût de production [U52].
- **Le modèle de coûts** (`STRATEGY_REVIEW/_build/p2_real_calc.py`) retombe à 3 K€ près sur la vraie P1 et à 2 K€ près sur l'essai DE2.

## 4. Ce que les deux essais ont appris

Tout est dans `JOUR_1_TEST/`. Ce sont des enseignements d'essai, à vérifier sur le vrai jeu.

- **Sensibilité au prix** : environ 5 % de volume par point de prix sur A-TO, 10 % ou plus en grande surface. Confirmé par la vraie P1.
- **Pas de guerre des prix générale**, mais des concurrents qui s'étendent sur trois ou quatre couples. Confirmé par la vraie P1.
- **Casser les prix sans stock échoue** (DE2) : stratégie écartée [N7].
- **Saisons.** A baisse de 10 à 17 % au deuxième trimestre à prix égal. Le marché de B double au deuxième trimestre. Pas encore vérifié dans le vrai jeu.
- **Tarif de la fibre N** : +40 % à la fin de P1 (confirmé dans le vrai jeu), puis +15 % à l'essai.
- **Mécanique financière** : un crédit court terme paie ses intérêts à la période suivante ; un emprunt long ne porte pas d'intérêt le trimestre où il est reçu ; les heures supplémentaires coûtent 14 % de plus que les majorations du manuel (une observation) [U58].
- **Les documents d'essai ne sont pas ceux du vrai jeu** : le télex d'essai du trimestre 2 donnait 50 k€ pour une M1 d'occasion, le vrai 10 k€.

## 5. D2 (vraie P2) : le jeu préparé

**Le fichier qui fait foi est `DECISION/P2/DECISION_FINAL_OFFICIAL.md`** (version de 23:10) : les 82 lignes, la raison de chacune, les 17 contrôles avant validation. Elles ne sont pas recopiées ici [N12]. 31 lignes changent par rapport à P1. Les changements de fond :

| Sujet | P1 | P2 |
|---|---|---|
| Production | 485 KU de A-TO, 100 KU de A-MR | 440 KU de A-TO, 170 KU de A-MR, **50 KU de B-TO**, sur 18 lignes avec environ 13 % d'heures supplémentaires |
| **B en traditionnel** | Absent | **Lancé à 21,00 €, qualité 50** |
| Prix catalogue de B | 22,40 € | 21,00 € sur les deux canaux ; remise de B-MR à 7,3 %, soit 19,05 € net au-delà de 200 KU |
| Qualité de A-MR | 20 | 30 |
| Ouvriers | 540, 7,2 % de saisonniers | 580, presque aucun saisonnier |
| **Salaires** | Inflation seule | **+1 % de pouvoir d'achat** |
| Promotion de B-MR | 0,90 € | 0,60 € |
| Publicité en grande surface | 0 | 60 K€ |
| R&D | 200 K€ | 1 000 K€ |
| Budgets RSE 087 / 088 | 100 / 75 K€ | 150 / 100 K€ |
| Études | D, F, G | B, G |
| Fibre | Contrat de N signé | Rien à saisir : le contrat court |
| Financement | 3 500 de court terme, 6 000 d'escompte, 2 500 d'emprunt long demandé | 4 300 d'escompte seulement |
| Dividende | 0 | 100 K€ |
| Reconditionnement | NO | NO |

**Résultats attendus** (calcul de `p2_real_calc.py`, impôt à 34 %) :

| | Bas | Central | Haut | P1 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO / A-MR / B-TO / B-MR, KU | 520 / 120 / 25 / 220 | 573 / 160 / 40 / 273 | 613 / 178 / 50 / 273 | 666 / 92 / 0 / 161 |
| Chiffre d'affaires, K€ | 17 504 | 20 612 | 21 962 | 18 362 |
| Résultat opérationnel, K€ | 502 | 1 204 | 1 526 | 1 052 |
| Résultat net, K€ | −174 | 349 | 562 | 287 |
| Trésorerie de fin, K€ | 1 016 | 698 | 530 | 1 202 |
| Valeur du stock, K€ | 10 837 | 8 570 | 7 601 | 14 630 |

La version de 22:40, sans B-TO ni hausse des salaires, donnait au central 19 770 K€ de chiffre d'affaires, 1 063 K€ de résultat opérationnel et 270 K€ de résultat net.

Indice R&D attendu en fin de P2 : 29 à 32 (hypothèse). RSE : hausse attendue des composantes ressources humaines, recyclage et accessibilité, et un quatrième couple sous emballage recyclé.

**Réserves à connaître :**

1. La demande de B-TO est une hypothèse : 40 KU en trimestre de lancement, quand les trois firmes présentes en ont vendu 76 à 86 chacune dans le leur.
2. La vente des 273 KU de B-MR à 19,05 € suppose que le marché de B double au 2e trimestre, comme aux essais.
3. À 1 000 K€ de R&D par période, le seuil de 50 serait franchi vers la fin de P5 (hypothèse) : C autorisé pour P6.
4. Le scénario bas reste en perte (−174 K€).

## 6. Points ouverts

- **La P3 restera un trimestre déficitaire, même préparée.** A y est à son creux de saison (0,68 des ventes du premier trimestre), 21 % des ouvriers sont en congé, et les documents de la période 3 annoncent une « vive augmentation des importations ». Aperçu calculé sur hypothèses, dans `DECISION/P3/ANALYSE_DOCUMENTS_P3.md` :

  | P3 selon ce qui est fait | Chiffre d'affaires, K€ | Résultat opérationnel, K€ | Saisonniers |
  |---|---:|---:|---:|
  | A seul, reconditionnement payé en P3 (plan de 22:40) | 11 866 | −1 757 | 0 % |
  | **B-TO lancé en P2, reconditionnement payé en P3** | 14 596 | −1 023 | 0 % |
  | B-TO lancé en P2, pas de reconditionnement | 14 596 | −346 | 21 % |

  Le lancement de B-TO en P2 améliore donc la P3 d'environ 0,7 M€. Le reste dépend du reconditionnement : le payer en P3 (1 440 K€ à 80 K€ par machine) creuse ce trimestre mais donne la capacité sans saisonniers pour la suite.
- **Fibre N : « s'envole littéralement », avec un risque de pénurie** [MirageNews P3 p.1]. Notre contrat à 1,041 € couvre jusqu'en P4 (calcul : environ 1 900 KU en stock fin P4). **Arbitrage du 16/12 à 23:20 [N20] : pas de contrat en P2, contrat de l'année 2 visé en P4.** Raisons : le tarif d'aujourd'hui est celui de fin de premier trimestre, le plus haut de l'année sept ans sur sept, et celui de fin de troisième trimestre le plus bas sept ans sur sept [§1.6.2 p.15-16] ; un contrat de P2 coûtait environ 0,2 M€ de résultat en P2 et 0,3 M€ en P3 ; il ne gagnait que si le tarif de fin de P3 dépassait environ 1,90 € (1,714 € aujourd'hui). À revoir en P3 si le tarif de fin de P2 n'a presque pas monté ou si des quantités limitées sont annoncées. Autres leviers pour l'année 2 : la part de fibre S dans les produits, la R&D, les prix de vente.
- **Reconditionnement : le faire en P2 vaut environ 0,5 M€ de plus qu'en P3, à prix égal** (calcul avec le jeu révisé : il supprime les 13 % d'heures supplémentaires de P2). À 80 K€ par machine, le résultat opérationnel serait de 218 K€ en P2 et d'environ +494 K€ en P3, contre 1 204 et −1 023 s'il est payé en P3. Tout dépend du prix, que seul l'animateur peut donner.
- **Climat social** : la note de P3 évoque des « mouvements sociaux de grande ampleur ». Réponse prise en P2 : +1 % de pouvoir d'achat.
- **Prix du reconditionnement et des machines** en P2 et P3 : publié nulle part [U47, U59]. À demander à l'animateur.
- **Règle de qualité entre A-TO et A-MR** : le manuel interdit plus de 10 points d'écart sous la même marque [§3.2.2.2 p.27-28] sans dire si cela vaut entre TO et MR. Le logiciel accepte 100 et 20 [U35]. Question 18 pour l'animateur. L'étude B commandée en P2 dira ce que font les concurrents.
- **Label EcoCert** : une ligne existe dans l'export des décisions [U34] mais pas à l'écran de P2 [U59]. Conditions inconnues.
- **Indice R&D** : la loi en racine du cumul est une hypothèse sur trois observations. La lecture de fin de P2 la confirmera ou non, et dira s'il faut accélérer.
- **Taux d'impôt** : 34 % en P1 [U51]. Inconnu ensuite.
- **Notation 60 / 40** et place du résultat net dans la note [N3, N13 ; question 31].
- **« Max 2 canaux »** : voir section 2.
- **Document stratégique de 4 pages** : `UNIVERS_33_FIRM_5_STRATEGIC_DOCUMENT.txt` (racine du dossier), en anglais, environ 2 100 mots, 4 pages dans Word en Calibri 11. **Réécrit le 17/12 à la demande de l'équipe [N23]** : il se place en P0, juste avant la première décision, part du constat initial (découvert, stock de B, perte de l'année, cours en baisse, machines vieilles) et ne donne que des chiffres de fin de P0 et des faits du manuel, avec leurs références. Aucun chiffre des essais, de P1 ni des documents des trimestres. La section « 4. Use of AI » contient le paragraphe validé par l'équipe. À faire par l'équipe : relire et réécrire avec ses mots, comme ce paragraphe l'affirme.
- **Objectifs annoncés dans ce document (niveau prudent, N22)** : chiffre d'affaires d'environ 70 M€ en année 1 puis +5 % ; résultat opérationnel d'au moins 1,5 M€ puis 3 M€ ; indicateur RSE 62 fin P4 et 66 fin P8 ; indice R&D au-dessus de 50 fin P6, C produit dès P7 ; trésorerie entre 0,5 et 1 M€ ; dividende de 100 K€ par trimestre bénéficiaire ; cours au-dessus de 27 € fin P4 et 30 € fin P8. Le jeu compare les résultats aux objectifs que l'équipe s'est fixés [Introduction p.5] : ce sont désormais ceux de référence.
- Autres points en attente : liste « Still waiting for » de `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`.

**Ce qui est déjà prévu pour D3 (jeudi 12:30)** : produire B-TO pour sa haute saison (environ 120 KU, à ajuster sur les ventes de P2) et décider si B-MR est produit à nouveau ; 025 = 40 ; 096 = 1 000 ; reconditionnement si son prix est connu et proche de 80 K€ par machine ; lire le tarif de la fibre N et décider d'un contrat ; emprunt long terme à 19 % pour P4 si le besoin se confirme (aucun besoin en P3 d'après l'aperçu : trésorerie de fin au-dessus de 1 500 K€) ; achats d'actions ouverts à partir de P3, non prévus.

## 7. Façon de travailler demandée par l'équipe

- Réponses en français, vocabulaire du jeu en anglais tel qu'affiché.
- **Essais et vrai jeu séparés** [N11] : `JOUR_1_TEST/` pour DE1 et DE2, `DECISION/` et `RESULTAT/` pour le vrai jeu seulement.
- **Un fichier de décisions officiel contient toutes les lignes, avec les bonnes valeurs** [N12] : les 82 lignes de l'export, une par une, dans l'ordre, chacune avec sa valeur exacte et sa raison. Aucune ligne sautée, aucun regroupement, aucun « inchangé ». Le nombre de lignes est compté et écrit dans le fichier.
- **Le contexte est tenu à jour dans la même session** [N18] : chaque fait, document, décision ou choix nouveau est écrit dans le dossier, pour que toute l'équipe et toute nouvelle session partent du même état.
- Quand l'équipe dépose des fichiers à trier, l'IA les lit, les range, met à jour le contexte, puis supprime le dossier de tri.
- Avant un jeu de décisions, l'IA pose à l'équipe les questions de fond (quatre pour D2, puis une sur les mesures de préparation de la P3), et applique les réponses sans rouvrir le débat. Elle signale une fois, chiffres à l'appui, ce qui lui paraît risqué pour les périodes suivantes.
- Les documents d'une période peuvent arriver avant le dépôt de la précédente : l'IA les lit tout de suite et dit ce qu'ils changent à la décision en cours.
- Le stock de B est un stock de grande surface : il ne peut pas être vendu en traditionnel [§1.3.1 p.12-13].
- Règles permanentes du projet : `CLAUDE.md`.

## 8. Fichiers et outils

| Besoin | Fichier |
|---|---|
| Décisions du vrai jeu | `DECISION/<période>/DECISION_FINAL_OFFICIAL.md` et `.pdf` ; l'export du jeu après saisie, `DECISION_<période>_OFFICIAL.XLS`. P1 : fait, aligné sur l'export. **P2 : préparé, à saisir** |
| Résultats du vrai jeu | `RESULTAT/<période>/RESULTAT_<période>_OFFICIAL.XLS` (export), `RESULTAT_<période>_COMPLET.pdf` (pages de résultat) et `ANALYSE_<période>_REEL.md`. P1 : complet |
| Documents d'un trimestre | PDF dans `BLACKBOARD_CONTENT/`. Texte complet dans `AI_CONTEXT/GAME_LOG/P1.md`, `P2.md`, `P3.md`. Analyse dans `DECISION/<période>/ANALYSE_DOCUMENTS_<période>.md` (fait pour P2 et P3) |
| Phase d'essai, à ne pas confondre | `JOUR_1_TEST/` et son `README.md` |
| Formulaires vierges | `DECISION/TEMPLATE_DECISION.md`, `DECISION/P2/DECISIONS.md` à `P8/DECISIONS.md`, classeur `DECISION/DECISIONS_P1_P8.xlsx` |
| Journal du vrai jeu | `AI_CONTEXT/GAME_LOG/P1.md` (décisions, export et pages de résultat), `P2.md` (documents du trimestre et jeu préparé), `P3.md` (documents reçus en avance) |
| Règles annoncées ou observées | `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, lignes U01 à U67 |
| Conseils du professeur et choix de l'équipe | `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, A0 à A10, R1, N1 à N23 |
| **Calcul d'une période** | `STRATEGY_REVIEW/_build/p2_real_calc.py` : fonction `period(état, décisions, demande)`, contrôlée sur la vraie P1 et sur l'essai DE2 ; `next_state` enchaîne sur la période suivante, et le script donne un aperçu de P3. Pour D3 : y mettre l'état réel de fin de P2 et le jeu D3 |
| Anciens calculs | `p1_real_calc.py` (P1, remplacé par le précédent), `model.py` (8 trimestres, hypothèses d'avant les essais), `p1_calc.py` et `p2_test_calc.py` (essais) |
| PDF d'un jeu de décisions | `python DECISION/_build/build_final_pdf.py P2 DECISION_FINAL_OFFICIAL` |
| Document stratégique de 4 pages | `UNIVERS_33_FIRM_5_STRATEGIC_DOCUMENT.txt` (texte brut en anglais, écrit depuis P0, avec la section IA validée par l'équipe) |
| Manuel | Chapitres découpés dans `BLACKBOARD_CONTENT/MIRAGE_MANUAL_SPLIT/` |

Les exports du jeu (`.XLS`) sont du texte tabulé en UTF-16 : `iconv -f UTF-16 -t UTF-8 "RESULTAT/P1/RESULTAT_P1_OFFICIAL.XLS"`. Les PDF se lisent en entier avec l'outil de lecture, sans plage de pages.

Sur un autre poste, les scripts demandent Python avec `markdown`, et Playwright avec Chromium pour les PDF : `pip install markdown playwright`, puis `python -m playwright install chromium`.

## 9. Ce qui est périmé

- **`STRATEGY_REVIEW/MIRAGE_STRATEGY_U33_T05.md`, version 1.3.** Écrite avant les essais. Restent valables : la ligne directrice, les garde-fous financiers, les règles de revue. Tout le reste (portefeuille, prix, demande, objectifs chiffrés, calcul du reconditionnement) est remplacé par ce fichier.
- `_build/model.py` : mêmes hypothèses que la version 1.3.
- `DECISION/DECISIONS_P1_P8.xlsx` : 65 lignes par période ; l'onglet P1 est à jour, **l'onglet P2 n'est pas rempli**. La référence est le fichier officiel.
- `DECISION/P2/ANALYSE_DOCUMENTS_P2.md` : écrit avant les pages de résultat ; ses calculs « en deux cas » sont tranchés par des lignes **Tranché**.
- Tout le contenu de `JOUR_1_TEST/` : c'est de l'essai.
