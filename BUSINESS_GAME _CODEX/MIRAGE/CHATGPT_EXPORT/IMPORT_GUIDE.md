---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Installer et mettre à jour le projet Mirage
content_type: import_guide
---

# Installer et mettre à jour le projet Mirage

## Première installation

1. Créez un projet privé pour Mirage. Respectez les droits d’utilisation du manuel signalés p. 2. Le dossier contient toutes les ressources de départ.
2. Ouvrez 13_CHATGPT_PROJECT_INSTRUCTIONS.md et copiez dans les instructions du projet tout le texte à partir de « Tu es l’analyste ». Conservez le guide et le fichier 13 en local.
3. Ajoutez les **13 fichiers numérotés de 00 à 12**. Le PDF 01 reste la référence. Vérifiez que le projet reconnaît les noms et que le classeur s’ouvre. L’index 00 est le point d’entrée.
4. Si l’interface refuse une extension de texte, conservez l’original, importez une copie UTF-8 dont seule l’extension devient .txt et indiquez cette correspondance au projet. Les registres JSON se lisent aussi comme texte. Si le classeur ne peut pas être lu, les résultats sont dans 05 et les saisies et mémos dans 04.
5. Contrôlez avec le test de démarrage ci-dessous avant toute recommandation réelle. N’importez ni les corrigés du benchmark, ni les copies de travail, ni les scripts.

## Ordre de priorité selon la place disponible

La capacité du projet cible n’a pas été fournie. Comptez les places effectivement affichées et réservez idéalement au moins deux places aux prochains résultats et avis. Ce regroupement ne suppose aucun plafond particulier.

| Priorité | Ressources | Intérêt |
| --- | --- | --- |
| Noyau | 00_MASTER_INDEX.md, 01_ORIGINAL_MANUAL.pdf, 10_HISTORICAL_RESULTS.xlsx, 11_CURRENT_STATE.json, 12_DATA_DICTIONARY_AND_CHECKS.md | Orientation, source, calculs, état et avertissements. À capacité très réduite, privilégier 01, 10 et 11. |
| Règles et recherche | 02 à 06 | Manuel consultable en texte, annexes et intégralité de l’index. |
| Analyse transversale | 07 à 09 | Décisions, règles, contraintes, formules, délais, valeurs et graphe. |

Une configuration réduite entraîne des renvois vers des fichiers absents. Indiquez au modèle les fichiers présents et demandez d’utiliser les pages du PDF pour les éléments manquants. Le jeu complet de 00 à 12 reste recommandé. Les comptes rendus de validation et le benchmark sont conservés hors des données à importer.

## Test de démarrage

> À partir de P0, vérifie la trésorerie nette et les engagements matière pour P1. Cite les écrans, explique l’écart avec l’annexe 3 et distingue les décisions déjà prises des nouvelles commandes.

Le bilan p. 130 donne 0 K€ de Cash et 702 K€ de découvert, soit −702 K€ nets. L’écran p. 131 laisse 1 K€ d’écart de reconstitution avec les nombres arrondis. La p. 29 indique que 2 000 000 U de S restent à livrer en P1. Aucun contrat N en cours n’y est signalé. Une nouvelle saisie s’ajouterait aux engagements.

## Exemple d’analyse à demander

> Prépare la décision de Q à partir des dernières données officielles. Compare le maintien et deux plans de production A-TO/B-MR à hypothèses de ventes identiques. Indique les hypothèses et leurs seuils de rupture. Vérifie les contrats, la qualité, les capacités et les effectifs. Utilise Python, montre les stocks et la trésorerie TTC jusqu’à Q+2, teste le risque de découvert et fournis les numéros et unités de la feuille. Signale les données à confirmer.

Ajoutez la firme, le dernier trimestre clos, les objectifs mesurables, le mémo, les éventuelles décisions déjà soumises et les limites de risque. Pour valider une proposition, demandez une seconde recherche des exceptions et des raisons de la rejeter.

## Passer à la période suivante

1. Archivez localement les résultats et les décisions effectivement saisis. Conservez l’original du dernier état et le manuel. N’écrasez aucune donnée historique.
2. Ajoutez les résultats officiels, le mémo et les communications. Inscrivez pour chaque communication l’émetteur, la date, la période d’effet, la fin éventuelle et les règles modifiées. Les versions antérieures restent pertinentes pour leurs périodes.
3. Reprenez les colonnes de Results, Decisions et Economic dans le classeur 10. Les clés des cellules historiques servent au repérage. Pour une nouvelle mise en page, attribuez des identifiants sans collision et notez le fichier, l’écran et la page. Contrôlez unités, soldes, stocks d’ouverture, contrats en cours, emprunts et échéances. Séparez chiffres publiés et scénarios.
4. Faites produire un nouvel état selon 11. Vérifiez chaque montant et sa provenance. Ne faites avancer current_period qu’après publication et validation des résultats. Les avis pour l’avenir modifient les hypothèses applicables et les engagements, jamais les résultats clos.
5. Remplacez dans le projet la version précédente de l’état et le classeur consolidé après vérification. Maintenez un seul fichier d’avis datés par campagne et gardez le plus récent résultat brut à portée. Archivez hors projet les doublons et fichiers de travail après contrôle des sources conservées. Pour revenir sur un ancien trimestre, joignez à nouveau sa pièce d’origine si nécessaire.

## Limites à garder en tête

La configuration a été préparée sur le manuel seul. Les notes personnelles, annonces et objectifs du groupe ne sont pas inclus. Firm 1 désigne l’exemple du manuel. La double lecture des captures a été contrôlée avec les états et des inspections visuelles ciblées. Les registres sont des aides de recherche dérivées. La liste des divergences ouvre le fichier 12. Vérifiez en priorité la numérotation des champs, l’autorisation des opérations boursières, les critères de C, les taux actuels, le prix M1 de P−1 et les pourcentages FIN007. Aucun résultat de performance d’un modèle n’est présumé.
