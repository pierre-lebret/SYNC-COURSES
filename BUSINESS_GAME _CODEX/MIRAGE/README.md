---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Mirage 2026–2027 • Manuel v2.3 et données de départ
content_type: project_guide
---

# Mirage 2026–2027 • Manuel v2.3 et données de départ

## Installer le projet

Le [guide d’import](CHATGPT_EXPORT/IMPORT_GUIDE.md) est le point de départ. Le dossier [CHATGPT_EXPORT](CHATGPT_EXPORT/) est autonome.

1. Ajoutez au projet les treize fichiers numérotés de 00 à 12. Le [PDF 01](CHATGPT_EXPORT/01_ORIGINAL_MANUAL.pdf) conserve la pagination et les images originales.
2. Collez le texte des [instructions 13](CHATGPT_EXPORT/13_CHATGPT_PROJECT_INSTRUCTIONS.md) à partir de « Tu es l’analyste » dans les instructions du projet. Gardez les corrigés hors du projet.
3. Vérifiez le point de départ en demandant à ChatGPT de réconcilier la trésorerie P0 avec les pages 83 et 129 à 131, en distinguant le solde de caisse, le découvert et la trésorerie nette.

Le bilan de l’exemple Firm 1 donne **0 K€ en caisse et 702 K€ de découvert**. La trésorerie nette calculée est **−702 K€**. L’annexe p. 83 utilise d’autres montants. Vérifiez les données officielles de votre firme dès leur publication.

## Consulter la base locale

| Besoin | Ressource |
| --- | --- |
| Connaître les résultats du traitement | [Rapport final](RAPPORT_FINAL.md) et [couverture vérifiée](VALIDATION/COVERAGE_REPORT.md) |
| Retrouver une règle, un champ ou une page | [Index maître](CHATGPT_EXPORT/00_MASTER_INDEX.md), [volumes anglais](KNOWLEDGE_BASE/) et [index original](KNOWLEDGE_BASE/14_Analytical_Index.md) |
| Préparer une décision | [Registre des champs](STRUCTURED_KNOWLEDGE/DECISION_REGISTRY.json), [délais](STRUCTURED_KNOWLEDGE/TIME_LAGS.md) et [dépendances](STRUCTURED_KNOWLEDGE/DEPENDENCIES.md) |
| Calculer et rapprocher les données | [Classeur](HISTORICAL_DATA/Historical_Results.xlsx), [dictionnaire](HISTORICAL_DATA/DATA_DICTIONARY.md) et [calculs](STRUCTURED_KNOWLEDGE/CALCULATIONS.md) |
| Vérifier une anomalie | [Divergences](VALIDATION/INCONSISTENCIES.md), [vérifications numériques](VALIDATION/DATA_VALIDATION_REPORT.md) et [captures](SOURCE/IMAGES/) |
| Actualiser l’entreprise | [État P0](DYNAMIC_DATA/CURRENT_STATE.json), [dossier initial](DYNAMIC_DATA/PERIOD_00/), [modèle de période](DYNAMIC_DATA/PERIOD_TEMPLATE/) et [stratégie](STRATEGY/) |
| Comparer les configurations | [Protocole](VALIDATION/BENCHMARK_PROTOCOL.md) et [questions sans corrigés](VALIDATION/QUESTIONS_ONLY.csv) |
| Auditer les livrables | [Inventaire et empreintes](VALIDATION/MANIFEST_SHA256.csv) et [reproduction en Python](REPRODUCTION/README.md) |

Pour un nouveau trimestre, copiez le modèle dans un dossier distinct et archivez les décisions saisies, les avis datés et les résultats. Après contrôle, mettez à jour l’état courant, le classeur consolidé et leurs versions importées. Conservez les anciennes versions hors du projet. La procédure détaillée figure dans le guide.
