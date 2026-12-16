---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Couverture documentaire et contrôles de fidélité
content_type: validation
---

# Couverture documentaire et contrôles de fidélité

## Ce qui a été vérifié

La couverture des pages est de **165/165**, dont deux séparateurs. Chaque page a un repère distinct dans la base et dans l’export. Ce décompte ne mesure ni la justesse de chaque transcription ni l’exhaustivité des interprétations. Ces deux derniers taux ne sont pas établis.

| Objet | Résultat et portée du contrôle |
| --- | --- |
| Source | PDF, copie d’archive et ressource 01 identiques octet pour octet par SHA-256. |
| Structure | Les sept chapitres, l’introduction, les annexes, les mémos, les formulaires, l’historique, l’index et les comptes dans 17 volumes. 287 signets recensés. Les 257 sections numérotées ont été retrouvées à leur page de début. |
| Corps natifs | 131 pages avec contenu. Sur 108 pages, identité dans l’ordre après normalisation des blancs, des marqueurs de présentation et des listes. Sur les 23 pages réorganisées, contrôle des caractères et des nombres avec leurs multiplicités. |
| Texte non disponible | Pages 37 et 84 sans corps, conservées comme séparateurs. Les 32 captures ont été traitées séparément. |
| Tableaux | 91 panneaux recensés sur 51 pages, 91 représentés selon la convention de l’audit. 23 panneaux natifs et 68 panneaux d’écran. Le nombre de tables Markdown varie lorsque deux panneaux partagent une grille ou qu’un panneau contient des sous-tableaux. |
| Images | 34 fichiers PNG, dont couverture, diagramme de la p. 30 et 32 captures. Le diagramme a également une transcription textuelle. Le PDF conserve les mises en page. |
| Transcriptions d’écran | Les 3 422 valeurs brutes ou codes réapparaissent sur leur page avec les multiplicités attendues. 3 278 nombres relus avec signes, milliers, points décimaux et pourcentages, 144 codes. Aucune collision de clé période et cellule. |
| Export | Les cinq documents 02 à 06 présentent une seule fois les 165 marqueurs en ordre croissant. Le corps de chaque page de la base se retrouve dans le fichier prévu. |
| Index | 1253 lignes de repérage conservées dans Analytical_Entries.csv. Les pages 137 à 162 sont aussi reproduites en anglais. 601 couples page et section retenus pour rapprochement avec les signets. |
| Saisie | 75 identifiants distincts contrôlés par rapprochement des lignes des p. 92–96 et 98–99. Les 300 cellules historiques et les unités du modèle sont rapprochées des grilles. 16 prévisions vides laissées vides. |
| Registres | 581 passages ou entrées de règles, contexte compris, dont 106 entrées du registre de contraintes. Les extraits ont été recherchés par page après normalisation. Les liens vers les décisions, délais, nœuds et arêtes ont été testés. |
| Calcul | 138 fiches, dont 59 explicites, 63 déduites, 3 approximations et 13 mécanismes inconnus sans expression. Les 125 exemples ont été calculés puis réévalués avec une arithmétique décimale distincte. |
| Temps et dépendances | 35 fiches temporelles, dont 21 lignes de l’annexe 2. 78 nœuds, 94 relations orientées et 91 entrées terminologiques. |
| Fichiers | Ouverture de chaque JSON avec détection des clés répétées et nombres non finis, des CSV avec contrôle de la largeur et des en-têtes et des métadonnées YAML. Intégrité ZIP des classeurs et absence de cellules fusionnées. |
| Excel | Réouverture par openpyxl des 9 onglets, contrôle de 96 584 positions de données y compris les blancs, puis 19 778 pour P0. Modèle vierge vérifié. Les CSV des six séries principales sont rapprochés des tables du classeur. |
| Cohérence | 417 rapprochements, 352 exacts, 65 avec écart dans les tolérances. Les quatre bilans s’équilibrent. Voir les [détails](DATA_VALIDATION_REPORT.md) et les [lignes de calcul](RECONCILIATIONS.csv). |
| Évaluation préparée | 104 questions distinctes avec références, corrigés et critères. Les 416 lignes de notation sont vierges. Aucun essai conversationnel n’a été effectué. |

## Lecture des tests de fidélité

Le [journal page par page](PAGE_CHECKS.csv) donne les deux chemins, le type de vérification, les nombres de panneaux, de grilles et de cellules. Les mots, images et signets sont inventoriés dans [PAGE_INVENTORY.csv](PAGE_INVENTORY.csv) et [PDF_OUTLINE.csv](PDF_OUTLINE.csv). Les grilles textuelles et les répertoires de comptes sont également disponibles dans [NATIVE_TABLES.json](../HISTORICAL_DATA/NATIVE_TABLES.json). Les références de source gardent la pagination physique du PDF.

Le test de conservation des caractères et des nombres recherche les manques. Sur un tableau, ce contrôle seul ne prouve ni l’ordre des colonnes ni le rattachement de chaque chiffre. La comparaison dans l’ordre ignore la typographie, les séparateurs Markdown et les blancs. Les notes et exceptions sont maintenues dans le texte des pages. Leur classification sémantique reste partiellement heuristique. Un paragraphe peut cumuler une règle, un exemple et une réserve. Le décompte des passages ne constitue donc pas un nombre de règles indépendantes.

La double lecture des captures a comparé 3 482 groupes de glyphes, incluant des libellés de colonnes, avec deux seuils et révision des ambiguïtés. Les deux lectures des chiffres et signes concordent après arbitrage. Les séparateurs ont fait l’objet d’un contrôle de format séparé. Les mêmes images et conventions sont utilisées aux deux passes. Une erreur commune, une cellule omise, une unité mal interprétée ou une inversion de colonne restent possibles. Les positions en pixels et les images d’origine permettent la vérification.

## Renvois et points ouverts

- Sur 601 renvois [contrôlés dans l’index](INDEX_CROSS_REFERENCES.csv), 598 pointent sur la page de début du signet. Un écart d’une page concerne la p. 158. Deux écarts de deux pages concernent les p. 156 et 161. Ce test n’établit ni la pertinence de tous les renvois textuels ni l’exactitude des numéros imprimés.
- Comparer chaque numéro litigieux avec la feuille effective et les communications de simulation. Les tableaux de [divergences](INCONSISTENCIES.md) conservent les deux lectures. L’annexe de trésorerie, le coût de A, la base des créances irrécouvrables, les taux et l’unité du prix de revente M1 méritent une vérification humaine.
- Les majorations des heures supplémentaires sont laissées vides dans la transcription de l’annexe p. 78. Le texte p. 41–42 les précise. Les prévisions historiques D121 à D124 ne sont pas imprimées. Les mécanismes de demande, d’élasticité, les seuils R&D futurs et certains paramètres de notation restent indisponibles.
- Les tests des expressions vérifient les exemples chiffrés. Ils ne reproduisent pas les mécanismes internes du jeu. Avant une recommandation, vérifier l’horizon, le signe, les unités, la date d’effet et les hypothèses dans les pages citées.
