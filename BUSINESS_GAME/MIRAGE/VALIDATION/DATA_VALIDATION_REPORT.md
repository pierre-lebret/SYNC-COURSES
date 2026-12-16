---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Contrôles des données trimestrielles
content_type: validation
---

# Contrôles des données trimestrielles

## Rapprochements réalisés

Les 32 captures ont été lues par groupes de pixels, avec deux catalogues de glyphes obtenus aux seuils de luminosité 134 et 105. La comparaison porte sur les chiffres, signes et codes, hors ponctuation de groupement et décimale. Le format de la première lecture a été contrôlé séparément. Les positions et les unités ont été rattachées aux colonnes du modèle de chaque écran. Des vérifications visuelles ont porté sur les huit écrans P0, les chiffres ambigus et des pages des autres trimestres. Il ne s'agit pas d'une double saisie indépendante par deux opérateurs.

Les lectures initiales divergentes ont été arbitrées sur image, dont 38 353 K€ p. 112, 6 499 p. 106, 7 499 p. 115, 0,786 p. 117 et 0,78 p. 123. Les deux catalogues concordent finalement sur les chiffres et les signes. Les images de référence sont conservées dans le PDF et les copies locales SOURCE/IMAGES. La table Results conserve 3 278 nombres et 144 codes. Aucun blanc d’enquête ou de prévision n'a été converti en zéro.

| Période | Pages | Actif | Passif | Résultat | Cash | Overdraft | Net calculé | Exact | Écart toléré | À revoir |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| -3 | 102–109 | 35412 | 35412 | 18 | 502 | 0 | 502 | 79 | 14 | 0 |
| -2 | 111–118 | 38353 | 38353 | -305 | 414 | 0 | 414 | 92 | 16 | 0 |
| -1 | 120–127 | 37087 | 37087 | -168 | 147 | 0 | 147 | 88 | 20 | 0 |
| 0 | 129–136 | 37877 | 37877 | 254 | 0 | 702 | -702 | 93 | 15 | 0 |

Montants en K€. Sur 417 comparaisons des écrans, 352 exactes, 65 avec un écart non nul inférieur ou égal au seuil de contrôle et 0 hors seuil. Les seuils sont des conventions de contrôle. Ils ne constituent pas une règle d’arrondi de Mirage. Aucun ajustement des états. Les conflits avec les annexes, le texte et les mémos sont traités à part dans INCONSISTENCIES.md.

Les comparaisons comprennent le bilan, les charges et produits, les soldes de résultat, les sous-totaux, les encaissements et décaissements, les stocks N/S et produits finis, les achats contractuels, les recettes matières, les volumes, la capacité, les reports, les dettes fournisseurs, la TVA, les limites d’emprunt, R1, R2 et le dividende. Pour les unités physiques et l’égalité du bilan, l’écart attendu est nul. Pour les montants présentés en K€, la tolérance est de 0 à 3 K€ selon le nombre de valeurs affichées. Les rapports R1 et R2 utilisent 0,02 point et les dividendes 0,005 €/action. Tous les seuils figurent ligne par ligne dans RECONCILIATIONS.csv et le classeur.

## Écarts non nuls

| Période | Comparaison | Calcul | Affiché | Écart | Unité | Tolérance | Pages |
| --- | --- | --- | --- | --- | --- | --- | --- |
| -3 | Assets | 35413 | 35412 | 1 | K€ | 1 | 103 |
| -3 | Current assets | 24525 | 24526 | -1 | K€ | 2 | 103 |
| -3 | Liabilities | 35413 | 35412 | 1 | K€ | 1 | 103 |
| -3 | Supplier + VAT + vacation provision | 5112 | 5113 | -1 | K€ | 1 | 103, 104 |
| -3 | Payroll charge | 4354 | 4355 | -1 | K€ | 2 | 102 |
| -3 | Depreciation | 562 | 561 | 1 | K€ | 1 | 102 |
| -3 | Operating result | 274 | 275 | -1 | K€ | 1 | 102, 105 |
| -3 | Sum cash in | 12018 | 12017 | 1 | K€ | 3 | 104 |
| -3 | Cash bridge + overdraft | 501 | 502 | -1 | K€ | 2 | 104 |
| -3 | FG flow 1 2 | 11178 | 11177 | 1 | K€ | 2 | 106 |
| -3 | FG flow 7 2 | 11178 | 11177 | 1 | K€ | 2 | 106 |
| -3 | ST headroom | 6498.5 | 6499 | -0.5 | K€ | 1 | 50, 103, 107 |
| -3 | R1 | 75.11577996 | 75.11 | 0.00577996 | percentage points | 0.02 | 50, 103, 107 |
| -3 | R2 | 113.7283805 | 113.73 | -0.0016195 | percentage points | 0.02 | 50, 103, 107 |
| -2 | Assets | 38352 | 38353 | -1 | K€ | 1 | 112 |
| -2 | Tangible assets | 8846 | 8845 | 1 | K€ | 2 | 112, 113 |
| -2 | Supplier + VAT + vacation provision | 6857 | 6858 | -1 | K€ | 1 | 112, 113 |
| -2 | Total charges | 10801 | 10802 | -1 | K€ | 2 | 111 |
| -2 | Depreciation | 562 | 561 | 1 | K€ | 1 | 111 |
| -2 | Expense totals by function | 10590 | 10589 | 1 | K€ | 1 | 111, 114 |
| -2 | Operating margin | 1588 | 1589 | -1 | K€ | 1 | 114 |
| -2 | Sum cash out | 12542 | 12541 | 1 | K€ | 3 | 113 |
| -2 | Cash bridge + overdraft | 415 | 414 | 1 | K€ | 2 | 113 |
| -2 | FG flow 1 2 | 7427 | 7428 | -1 | K€ | 2 | 115 |
| -2 | Stock row sum 4 | 7421 | 7422 | -1 | K€ | 1 | 115 |
| -2 | Stock row sum 16 | 6430 | 6431 | -1 | K€ | 1 | 115 |
| -2 | Stock row sum 18 | 12169 | 12168 | 1 | K€ | 1 | 115 |
| -2 | R1 | 67.51753448 | 67.52 | -0.00246552 | percentage points | 0.02 | 50, 112, 116 |
| -2 | R2 | 123.17961165 | 123.18 | -0.00038835 | percentage points | 0.02 | 50, 112, 116 |
| -2 | Dividend per share | 0.53333333 | 0.53 | 0.00333333 | €/share | 0.005 | 46, 99, 117 |
| -1 | Current assets | 27592 | 27593 | -1 | K€ | 2 | 121 |
| -1 | Equity | 25327 | 25328 | -1 | K€ | 1 | 121 |
| -1 | Liabilities | 37088 | 37087 | 1 | K€ | 1 | 121 |
| -1 | Tangible assets | 8015 | 8014 | 1 | K€ | 2 | 121, 122 |
| -1 | Supplier + VAT + vacation provision | 6509 | 6510 | -1 | K€ | 1 | 121, 122 |
| -1 | Expenses | 8922 | 8923 | -1 | K€ | 3 | 120 |
| -1 | Total revenues | 9334 | 9333 | 1 | K€ | 2 | 120 |
| -1 | Payroll charge | 4173 | 4172 | 1 | K€ | 2 | 120 |
| -1 | Depreciation | 562 | 561 | 1 | K€ | 1 | 120 |
| -1 | Pre-tax sales | 9661 | 9662 | -1 | K€ | 2 | 120, 121 |
| -1 | Cost total line 6 | 5878 | 5877 | 1 | K€ | 2 | 123 |
| -1 | Sum cash out | 14533 | 14534 | -1 | K€ | 3 | 122 |
| -1 | RM to balance | 4791 | 4790 | 1 | K€ | 1 | 121, 126 |
| -1 | Stock row sum 2 | 12169 | 12168 | 1 | K€ | 1 | 124 |
| -1 | Stock row sum 18 | 11683 | 11682 | 1 | K€ | 1 | 124 |
| -1 | RM flow 4 | 1504 | 1505 | -1 | K€ | 1 | 126 |
| -1 | LT headroom before other commitments | 4881.2 | 4881 | 0.2 | K€ | 1 | 48, 49, 121, 125 |
| -1 | R1 | 68.29347211 | 68.29 | 0.00347211 | percentage points | 0.02 | 50, 121, 125 |
| -1 | R2 | 123.42165183 | 123.43 | -0.00834817 | percentage points | 0.02 | 50, 121, 125 |
| -1 | Dividend per share | 0.53333333 | 0.53 | 0.00333333 | €/share | 0.005 | 46, 99, 126 |
| 0 | Debt total | 12494 | 12495 | -1 | K€ | 2 | 130 |
| 0 | Expenses | 10717 | 10718 | -1 | K€ | 3 | 129 |
| 0 | Total charges | 11245 | 11244 | 1 | K€ | 2 | 129 |
| 0 | Total revenues | 11499 | 11498 | 1 | K€ | 2 | 129 |
| 0 | Expenses detail | 2695 | 2696 | -1 | K€ | 1 | 129 |
| 0 | Depreciation | 535 | 534 | 1 | K€ | 1 | 129 |
| 0 | Cash bridge + overdraft | -1 | 0 | -1 | K€ | 2 | 131 |
| 0 | FG flow 5 2 | 6078 | 6077 | 1 | K€ | 2 | 133 |
| 0 | Stock row sum 2 | 11683 | 11682 | 1 | K€ | 1 | 133 |
| 0 | ST headroom | 8920.5 | 8921 | -0.5 | K€ | 1 | 50, 130, 134 |
| 0 | LT headroom before other commitments | 5252.8 | 5253 | -0.2 | K€ | 1 | 48, 49, 130, 134 |
| 0 | R1 | 67.01164295 | 67.01 | 0.00164295 | percentage points | 0.02 | 50, 130, 134 |
| 0 | R2 | 100.37577747 | 100.38 | -0.00422253 | percentage points | 0.02 | 50, 130, 134 |
| 0 | Dividend per share | 0.26666667 | 0.27 | -0.00333333 | €/share | 0.005 | 46, 99, 135 |
| 0 | VAT recovery | 762.83333333 | 763 | -0.16666667 | K€ | 1 | 66, 122, 131 |
