# Modèles de décisions — P1 à P8

Transcription des deux captures de `P1`, avec les **65 champs**, leurs libellés anglais, leur ordre et l’historique **P-3 à P0**. Les huit périodes retenues sont **P1 à P8**, conformément au calendrier du jeu décrit dans [le contexte](../AI_CONTEXT/00_START_HERE.md).

## Classeur Excel

Ouvrir [DECISIONS_P1_P8.xlsx](DECISIONS_P1_P8.xlsx). Chaque période a son onglet : saisir les décisions dans la **colonne G jaune**, puis utiliser l’onglet **SYNTHESE** pour les comparer. L’accueil indique le nombre de champs renseignés et donne accès aux onglets.

Les listes YES/NO facilitent les choix binaires. Une cellule vide reste une décision à renseigner ; un zéro saisi reste visible dans la synthèse. Les formules se recalculent à l’ouverture dans Excel ou un tableur compatible. Aucun choix de stratégie n’est prérempli.

## Fichiers Markdown

| Période | Formulaire |
|---|---|
| P1 | [P1/DECISIONS.md](P1/DECISIONS.md) |
| P2 | [P2/DECISIONS.md](P2/DECISIONS.md) |
| P3 | [P3/DECISIONS.md](P3/DECISIONS.md) |
| P4 | [P4/DECISIONS.md](P4/DECISIONS.md) |
| P5 | [P5/DECISIONS.md](P5/DECISIONS.md) |
| P6 | [P6/DECISIONS.md](P6/DECISIONS.md) |
| P7 | [P7/DECISIONS.md](P7/DECISIONS.md) |
| P8 | [P8/DECISIONS.md](P8/DECISIONS.md) |

Un [modèle vierge réutilisable](TEMPLATE_DECISION.md) est également disponible. Dans chaque formulaire, renseigner la colonne de décision et, si nécessaire, les notes. **Excel et Markdown sont deux supports indépendants, sans synchronisation automatique** : choisir celui que l’équipe utilisera pour consigner ses décisions.

## Conventions de transcription

- Les valeurs historiques sont celles des [capture 1](P1/image.png) et [capture 2](P1/image%20copy.png). Elles restent fixes dans chaque formulaire.
- Les numéros à trois chiffres sont conservés. `Recondition original M1` n’a pas de numéro sur l’écran ; un tiret occupe sa colonne N°.
- `-N-`, `YES`, `N` et `ABC` sont conservés tels qu’affichés dans l’historique. Pour les futures décisions binaires, le classeur propose YES/NO.
- Les libellés `Coded Studies (E..H) or N`, `Contract Duration 1 to 4` et `Nb of quarters 2 to 8` reprennent exactement l’écran. Aucun champ PRODUCT C n’est visible dans ces captures. Voir aussi [RULE_UPDATES, U17](../AI_CONTEXT/GAME_LOG/RULE_UPDATES.md).
- K€ = milliers d’euros ; KU = milliers d’unités ; U / Nb = unités. Les pourcentages sont saisis en points : 7 signifie 7 %, 0,50 signifie 0,50 %. Référence : [conventions du jeu](../AI_CONTEXT/00_START_HERE.md).
- Ces modèles reproduisent l’écran de P1. Si le formulaire évolue au cours du jeu, ajouter les nouveaux champs à la période concernée. Ils ne valident pas les règles économiques ou la disponibilité des options.

## Source de génération

La transcription se trouve dans [_build/build_templates.py](_build/build_templates.py). Le script nécessite `openpyxl` et refuse de remplacer un livrable existant pour préserver toute saisie de l’équipe. Les captures originales restent dans `P1`.
