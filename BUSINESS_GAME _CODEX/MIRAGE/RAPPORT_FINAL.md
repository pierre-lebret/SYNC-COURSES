---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Rapport final de préparation du projet Mirage
content_type: final_report
---

# Rapport final de préparation du projet Mirage

## Livrable et périmètre

Le dossier [CHATGPT_EXPORT](CHATGPT_EXPORT/) contient les treize ressources du projet, le texte d’instructions et le guide. Le seul document exploité pour les règles et les données de départ est le manuel anglais 2026–2027, v2.3. Les notes personnelles, les annonces extérieures et les objectifs de l’équipe n’ont pas été incorporés. Les décisions figurant dans le manuel sont des données d’exemple.

Le PDF de départ est intact. Son empreinte SHA-256 est `48031a5e9e6bcb752f5f622c8409de467158ff4f652031951f6a071c8e0fce2f`. La comparaison avec les deux copies livrées a réussi.

## Utilisation dans ChatGPT

1. Suivez le [guide](CHATGPT_EXPORT/IMPORT_GUIDE.md). Importez 00 à 12, puis collez le contenu de 13 à partir de « Tu es l’analyste » dans les instructions du projet.
2. Précisez l’entreprise, la période, le produit, le canal, l’objectif et les contraintes propres au groupe. Exemple de premier contrôle à demander au projet.

   > Pour Firm 1 à la clôture de P0, rapproche le bilan, la trésorerie et l’annexe p. 83 avec Python. Explique chaque écart en K€, cite les pages et donne les engagements certains pour P1. Ne suppose pas de nouveaux contrats.

3. Pour chaque nouveau trimestre, utilisez le [modèle](DYNAMIC_DATA/PERIOD_TEMPLATE/) dans une copie distincte. Datez les avis officiels et leurs effets. Faites évoluer l’état courant et le classeur seulement après rapprochement des résultats, puis remplacez les anciennes versions importées.

Le regroupement libère des emplacements pour les périodes suivantes. La capacité du projet cible n’a pas été fournie. Le guide indique les priorités si la capacité est réduite. Aucune connexion au compte ChatGPT, aucun téléversement en ligne et aucun test d’ingestion dans un projet réel n’ont été réalisés.

## Inventaire de l’export

| Fichier | Rôle |
| --- | --- |
| [00_MASTER_INDEX.md](CHATGPT_EXPORT/00_MASTER_INDEX.md) | Point d’entrée et matrice de navigation anglais–français. |
| [01_ORIGINAL_MANUAL.pdf](CHATGPT_EXPORT/01_ORIGINAL_MANUAL.pdf) | Manuel de référence, copie binaire. |
| [02_MARKETS_MARKETING_OPERATIONS_HR.md](CHATGPT_EXPORT/02_MARKETS_MARKETING_OPERATIONS_HR.md) | Pages 1–44. Introduction, marchés, marketing, fabrication et ressources humaines. |
| [03_FINANCE_ACCOUNTING_COMPETITION.md](CHATGPT_EXPORT/03_FINANCE_ACCOUNTING_COMPETITION.md) | Pages 45–76. Finance, comptabilité et concurrence. |
| [04_APPENDICES_MEMOS_DECISIONS.md](CHATGPT_EXPORT/04_APPENDICES_MEMOS_DECISIONS.md) | Pages 77–99. Annexes, mémos, formulaires et décisions historiques. |
| [05_HISTORICAL_RESULTS.md](CHATGPT_EXPORT/05_HISTORICAL_RESULTS.md) | Pages 100–136. Résultats illustrés transcrits par trimestre et écran. |
| [06_ANALYTICAL_INDEX_AND_ACCOUNTS.md](CHATGPT_EXPORT/06_ANALYTICAL_INDEX_AND_ACCOUNTS.md) | Pages 137–165. Index analytique intégral et répertoires de comptes. |
| [07_DECISION_REGISTRY.json](CHATGPT_EXPORT/07_DECISION_REGISTRY.json) | Champs de décision, dépendances, risques et alertes de concordance. |
| [08_RULES_AND_CONSTRAINTS.json](CHATGPT_EXPORT/08_RULES_AND_CONSTRAINTS.json) | Extraits des règles et contraintes avec pages et classification. |
| [09_CALCULATIONS_TIME_DEPENDENCIES.json](CHATGPT_EXPORT/09_CALCULATIONS_TIME_DEPENDENCIES.json) | Expressions, exemples, échéances, liens de dépendance et valeurs de référence. |
| [10_HISTORICAL_RESULTS.xlsx](CHATGPT_EXPORT/10_HISTORICAL_RESULTS.xlsx) | Classeur historique normalisé à neuf feuilles. |
| [11_CURRENT_STATE.json](CHATGPT_EXPORT/11_CURRENT_STATE.json) | État de référence à la clôture de P0. |
| [12_DATA_DICTIONARY_AND_CHECKS.md](CHATGPT_EXPORT/12_DATA_DICTIONARY_AND_CHECKS.md) | Écarts de source, données, échéances et vérifications des calculs. |
| [13_CHATGPT_PROJECT_INSTRUCTIONS.md](CHATGPT_EXPORT/13_CHATGPT_PROJECT_INSTRUCTIONS.md) | Texte à configurer dans les instructions du projet. |
| [IMPORT_GUIDE.md](CHATGPT_EXPORT/IMPORT_GUIDE.md) | Procédure d’installation, test initial, mises à jour et archivage. |

L’[inventaire SHA-256](VALIDATION/MANIFEST_SHA256.csv) recense tous les fichiers livrés sauf le manifeste lui-même, avec leur chemin, taille et empreinte. Les dossiers locaux conservent notamment les 17 volumes, les registres séparés, les CSV, le classeur, les 34 images de référence, les modèles de période et les contrôles. Les [scripts Python](REPRODUCTION/README.md) sont indépendants de l’utilisation dans ChatGPT.

## Travaux et résultats

- L’[audit préalable](VALIDATION/EXTRACTION_AUDIT.md) recense les 165 pages, 287 signets et 257 sections numérotées. La couche native contient 48 901 mots selon le comptage par blancs. Le corps anglais est conservé par page, avec des métadonnées et des repères de source distincts.
- Les 91 panneaux recensés ont été représentés. La lecture par coordonnées des tableaux natifs a été complétée par deux passes de reconnaissance des glyphes des 32 captures et des inspections visuelles ciblées. Les résultats de P−3 à P0 comprennent 3 278 nombres et 144 codes. L’historique des décisions conserve 300 cellules dont 16 prévisions vides.
- Les 75 identifiants de la feuille ont été rapprochés de l’historique. 43 champs portent une remarque de vérification, dont des renvois anciens et des différences d’unités ou de libellés. L’index déploie 91 termes avec équivalents de recherche. Les registres recensent 581 passages et entrées dont 106 contraintes ou conventions de saisie, 35 fiches temporelles et 94 liens de dépendance.
- Les 138 fiches de calcul distinguent 59 relations explicites, 63 déductions, 3 approximations et 13 mécanismes inconnus. Le recalcul des 125 exemples a réussi. Le classeur contient également 37 observations économiques, 248 lignes de prix de matières, 36 lignes de ventes et 79 entrées de référence P−3.
- Les [tests de couverture](VALIDATION/COVERAGE_REPORT.md) ont vérifié la présence des 165 pages, la conservation du texte et des nombres selon la mise en page, les références internes, les types de fichiers et la fidélité des tables exportées. Les 417 [rapprochements](VALIDATION/RECONCILIATIONS.csv) donnent 352 égalités exactes et 65 écarts dans les tolérances enregistrées. Les quatre bilans s’équilibrent. Les divergences entre textes et états sont traitées séparément.

## Arbitrages et vérifications avant P1

| Point | Décision retenue et suite à donner |
| --- | --- |
| Chiffres P0 | Les écrans p. 129–131 donnent 11 576 K€ de ventes HT, +254 K€ de résultat et 37 877 K€ de bilan. L’état courant repose sur ces pages. La fiche de la p. 83 utilise notamment +175 K€ de résultat. |
| Trésorerie | Le bilan p. 130 donne 0 − 702 = **−702 K€**. Les flux affichés p. 131 donnent 147 + 14 258 − 15 108 = −703 K€ avant le découvert. L’écart de 1 K€ est conservé. L’annexe p. 83 imprime −873 K€ et évoque −871 K€. |
| Firme et engagements | Firm 1 et les choix historiques de Firm X servent à représenter le départ commun. Confirmer l’identifiant réel. Une livraison contractuelle de 2 000 000 U de matière S est encore prévue en P1 p. 29. Vérifier les commandes avant d’en ajouter. |
| Numéros et unités | Le modèle p. 92–96 sert à identifier les champs en cas de divergence avec le texte. Vérifier le formulaire effectif, notamment D24, D94 et D123–124. Le mémo p. 89 imprime 64 000 K€ par M1, tandis que les deux ventes rapportent 128 K€ ensemble. |
| Règles à confirmer | Rechercher les avis datés concernant le produit C, les opérations sur titres, les critères FIN007, les tarifs et les taux. Le manuel ne révèle pas toutes les réponses du marché et ne permet pas de compléter les barèmes manquants. |

La [liste des divergences](VALIDATION/INCONSISTENCIES.md) détaille les autres écarts. La couverture des pages est établie. La transcription cellule par cellule n’a pas fait l’objet d’une double saisie indépendante. L’interprétation des conditions et exceptions et l’exhaustivité des relations causales restent à contrôler pour les décisions sensibles.

## Évaluation comparative

Le [protocole](VALIDATION/BENCHMARK_PROTOCOL.md) prévoit quatre configurations à modèle et niveau de raisonnement identiques. Les 104 questions couvrent 13 familles. Le [corrigé](VALIDATION/BENCHMARK_QUESTIONS.json) est séparé des [questions](VALIDATION/QUESTIONS_ONLY.csv) et de la [grille de notation](VALIDATION/BLIND_SCORECARD.csv). Les cases sont vierges. Aucun score de modèle n’est disponible.
