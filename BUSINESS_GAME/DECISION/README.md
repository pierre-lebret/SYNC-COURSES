# DECISION — décisions du vrai jeu, P1 à P8

Ce dossier ne contient que le **vrai jeu**. Les décisions des deux tours d'essai du 16 décembre (DE1, DE2) sont dans `../JOUR_1_TEST/DECISION_TEST/`.

## Ce qu'il y a dans chaque période

| Fichier | Rôle |
|---|---|
| `P<n>/DECISION_FINAL_OFFICIAL.md` et `.pdf` | Le jeu de décisions officiel de la période : **toutes les lignes de l'export, une par une**, avec la valeur exacte et la raison de chacune |
| `P<n>/DECISION_P<n>_OFFICIAL.XLS` | L'export du jeu après la saisie. C'est lui qui fait foi sur ce qui a été saisi |
| `P<n>/ANALYSE_DOCUMENTS_P<n>.md` | L'analyse des documents du trimestre (note de conjoncture, télex, avis) |
| `P<n>/DECISIONS.md` | Formulaire vierge de la période, pour préparer à la main |

| Période | État | Fichier officiel |
|---|---|---|
| P1 | Jouée le 16/12. Fichier aligné sur l'export | [P1/DECISION_FINAL_OFFICIAL.md](P1/DECISION_FINAL_OFFICIAL.md), [P1/DECISION_P1_OFFICIAL.XLS](P1/DECISION_P1_OFFICIAL.XLS) |
| P2 | Préparée le 16/12 à 22:40, révisée à 23:10 (B-TO lancé, salaires +1 %). À saisir : dépôt jeudi 17/12 à 10:30 | [P2/DECISION_FINAL_OFFICIAL.md](P2/DECISION_FINAL_OFFICIAL.md) et son PDF. Analyse des documents : [P2/ANALYSE_DOCUMENTS_P2.md](P2/ANALYSE_DOCUMENTS_P2.md). Formulaire vierge : [P2/DECISIONS.md](P2/DECISIONS.md) |
| P3 | Documents du trimestre reçus en avance. Dépôt jeudi 17/12 à 12:30 | À faire. Analyse des documents : [P3/ANALYSE_DOCUMENTS_P3.md](P3/ANALYSE_DOCUMENTS_P3.md). Formulaire vierge : [P3/DECISIONS.md](P3/DECISIONS.md) |
| P4 | — | [P4/DECISIONS.md](P4/DECISIONS.md) |
| P5 | — | [P5/DECISIONS.md](P5/DECISIONS.md) |
| P6 | — | [P6/DECISIONS.md](P6/DECISIONS.md) |
| P7 | — | [P7/DECISIONS.md](P7/DECISIONS.md) |
| P8 | — | [P8/DECISIONS.md](P8/DECISIONS.md) |

## Règle des fichiers officiels

Un `DECISION_FINAL_OFFICIAL.md` reprend **les 82 lignes de l'export des décisions**, dans l'ordre de l'export, sans exception :

| Bloc | Lignes | Nombre |
|---|---|---:|
| PRODUCT A | 011 à 015, 021 à 026 | 11 |
| PRODUCT B | 031 à 035, 041 à 046 | 11 |
| PRODUCT C | 051 à 055, 061 à 066 | 11 |
| MARKETING | 071 à 076, 078, 079 | 8 |
| SUPPLY & MAINTENANCE | 080 à 083, 086 | 5 |
| PRODUCTION | 089 à 093, Recondition original M1, 094, 095 | 8 |
| CSR | 087, 088, 096, Apply for EcoCert Label (Y/N) | 4 |
| FINANCES & STK MKT | 097, 098, 101 à 110 | 12 |
| FORECASTS | 121 à 124 | 4 |
| PURCHASE OR SALE OF STOCKS | 131 à 138 | 8 |
| **Total** | | **82** |

- Chaque ligne a sa propre rangée, avec la valeur exacte à saisir et sa raison. Aucune ligne sautée, aucun regroupement du type « 031 à 034 = 0 », aucun « inchangé » à la place de la valeur.
- Une ligne à 0, NO ou N, ou une ligne inutilisable pendant la période, est écrite comme les autres.
- Le nombre de lignes est compté et écrit dans le fichier.
- Le fichier contient aussi les contrôles à faire à l'écran et les résultats attendus en trois scénarios.
- Une fois le tour joué et l'export déposé, le fichier est aligné sur l'export et les écarts entre le préparé et le saisi sont listés.

L'écran de saisie de P1 montrait 65 de ces lignes [`../AI_CONTEXT/GAME_LOG/RULE_UPDATES.md` U17]. Les 17 autres (produit C, label EcoCert, 109, 110, 136 à 138) sont dans l'export [U34] ; on ne sait pas encore si l'écran de P2 les affiche.

## Formulaires vierges et classeur

- [TEMPLATE_DECISION.md](TEMPLATE_DECISION.md) et `P2/DECISIONS.md` à `P8/DECISIONS.md` : les 65 lignes de l'écran de P1 dans les tableaux par bloc, avec l'historique P-3 à P0, puis les 17 lignes de l'export dans une section à part.
- [DECISIONS_P1_P8.xlsx](DECISIONS_P1_P8.xlsx) : un onglet par période, 65 lignes, décisions en colonne G, onglet SYNTHESE. Les 17 lignes de l'export n'y sont pas. L'onglet P1 porte les valeurs saisies en P1 (lignes 025, 121 et 122 alignées sur l'export le 16/12).
- Excel et Markdown ne sont pas synchronisés. **La référence est le fichier `DECISION_FINAL_OFFICIAL.md`, puis l'export.**

## Conventions

- Libellés anglais et numéros à trois chiffres comme dans le jeu. `Recondition original M1` et `Apply for EcoCert Label (Y/N)` n'ont pas de numéro.
- L'export affiche `-N-` pour NO. On saisit YES ou NO.
- K€ = milliers d'euros ; KU = milliers d'unités ; U / Nb = unités. Les pourcentages sont en points : 7 signifie 7 %, 0,50 signifie 0,50 %.
- Les exports `.XLS` sont du texte tabulé en UTF-16, pas des classeurs : `iconv -f UTF-16 -t UTF-8 "P1/DECISION_P1_OFFICIAL.XLS"`.

## Outils (`_build/`)

- `build_final_pdf.py` : fabrique le PDF d'un fichier de décisions. `python DECISION/_build/build_final_pdf.py P1 DECISION_FINAL_OFFICIAL`. Demande `markdown` et Playwright avec Chromium.
- `build_templates.py` : a créé les formulaires vierges et le classeur à partir de l'écran de P1 (65 lignes). Il refuse d'écraser un fichier existant. Les formulaires ont été complétés à la main le 16/12 avec les 17 lignes de l'export : ne pas le relancer sans y reporter ces lignes.
