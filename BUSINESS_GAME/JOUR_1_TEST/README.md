# JOUR_1_TEST — phase d'essai du mercredi 16 décembre 2026

Ce dossier contient **uniquement les deux tours d'essai** DE1 et DE2, joués le 16 décembre avant le vrai jeu. Le jeu est ensuite reparti de la période 0 [`AI_CONTEXT/GAME_LOG/RULE_UPDATES.md` U26] : rien de ces tours n'est acquis, sauf ce qu'ils ont appris.

**Le vrai jeu est ailleurs** : décisions officielles dans `DECISION/<période>/`, résultats officiels dans `RESULTAT/<période>/`. Ne jamais prendre un fichier de ce dossier pour une décision ou un résultat du vrai jeu.

## Contenu

| Dossier | Fichier | Ce que c'est |
|---|---|---|
| `DECISION_TEST/DE1/` | `DECISIONS.md` | Première proposition pour la période 1, tirée de la stratégie v1.0 (avant l'essai) |
| `DECISION_TEST/DE1/` | `DECISIONS_FINAL.md` | Jeu de décisions joué à l'essai DE1 (dépôt de 12:00) |
| `DECISION_TEST/DE1/` | `DECISIONS_POST_ANALYSE.md` | Jeu révisé après le résultat de DE1. Il a servi de base à la vraie D1, puis a été remplacé par `DECISION/P1/DECISION_FINAL_OFFICIAL.md` |
| `DECISION_TEST/DE2/` | `DECISIONS_FINAL.md` | Jeu préparé pour l'essai DE2 (dépôt de 15:00). L'équipe a saisi d'autres valeurs, qu'elle n'a pas conservées [`AI_CONTEXT/GAME_LOG/DE2.md` section 2] |
| `RESULTAT_TEST/DE1/` | `U33 F5 - MIRAGE.pdf` | Pages de résultat de l'essai DE1, période 1 de l'essai (16/12, 13:09), 11 pages en français |
| `RESULTAT_TEST/DE1/` | `ANALYSE_DE1.md` | Analyse de ce résultat |
| `RESULTAT_TEST/DE2/` | `U33 F5 - MIRAGE - P2.pdf` | Pages de résultat de l'essai DE2, période 2 de l'essai (16/12, 16:02), 10 pages en français |
| `RESULTAT_TEST/DE2/` | `ANALYSE_DE2.md` | Analyse de ce résultat : ce que les concurrents ont fait |

## Ce qui se rapporte aux essais mais reste ailleurs

- Transcription des chiffres des deux tours : `AI_CONTEXT/GAME_LOG/DE1.md` et `DE2.md`.
- Règles et paramètres observés pendant les essais : `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, lignes U18 à U32.
- Scripts de calcul des essais : `STRATEGY_REVIEW/_build/p1_calc.py` (DE1) et `p2_test_calc.py` (DE2).
- Ce que les essais ont appris, en résumé : `ETAT_ACTUEL.md`, section « Ce que les deux essais ont appris ».

## Rappel

Les documents du trimestre 2 de l'essai ne sont pas ceux du vrai trimestre 2 : le prix d'occasion d'une M1 était de 50 k€ dans le télex d'essai et il est de 10 k€ dans le vrai télex [`RULE_UPDATES.md` U27 et U39]. Un chiffre lu dans un essai se vérifie donc sur le vrai jeu avant d'être utilisé.
