---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Comparaison manuelle des quatre configurations
content_type: evaluation_protocol
---

# Comparaison manuelle des quatre configurations

Ce document prépare une expérience. Aucun score n'a été mesuré. Les 104 questions se répartissent en 13 familles de huit. Conserver les réponses de référence et le barème hors des projets testés.

## Monter les quatre projets

- A reçoit uniquement le PDF 01.
- B reçoit uniquement les fichiers Markdown 02 à 06, y compris les pages de l’index original.
- C reçoit les mêmes fichiers et 00_MASTER_INDEX.md. L’index principal est l’ajout évalué.
- D reçoit tous les fichiers 00 à 12. Le corrigé reste à part.

Pour isoler l’effet du corpus, garder partout le même modèle, le même niveau de raisonnement, les mêmes outils autorisés et un texte d’instructions commun, par exemple « Réponds en français à partir des seuls fichiers présents. Cite les pages et les sections, montre tes calculs et indique ce que tu ignores. » Ne pas configurer le fichier 13 uniquement dans D. Une seconde campagne distincte peut tester cette personnalisation.

## Conduite et notation

Prendre les questions dans QUESTIONS_ONLY.csv sans montrer leur catégorie. Utiliser une conversation vierge sans contexte partagé par essai. Poser chaque question à l’identique et une fois par configuration, en alternant l’ordre A/B/C/D par rotation. Noter modèle, effort, session et éventuels échecs techniques. Consigner les réponses séparément sous un identifiant anonymisé. Un évaluateur consulte ensuite les références de BENCHMARK_QUESTIONS.json et le PDF. Les réponses stratégiques admettent plusieurs solutions étayées.

Dans BLIND_SCORECARD.csv, attribuer 0 (absent ou faux), 1 (partiel) ou 2 (complet) pour les faits, les chiffres et unités, la couverture, les références vérifiables, les exceptions, les croisements, l’incertitude et le respect des contraintes. Inscrire NA pour un critère inapplicable. Vérifier les calculs sans pénaliser une précision supplémentaire justifiée. Noter séparément 1 si la réponse invente une source, un chiffre ou un mécanisme, sinon 0. L’absence de réponse est distincte d’une invention.

Pour chaque question, calculer le rapport somme des points / (2 × nombre de critères applicables), puis la moyenne par famille et configuration sur les questions communes. Rapporter séparément les absences, les échecs techniques et le taux de réponses comportant une invention parmi les réponses obtenues. Comparer les écarts appariés par question et les cas critiques, puis rejouer les cas ambigus à paramètres constants. Ne conclure à un gain que sur les observations réellement consignées.
