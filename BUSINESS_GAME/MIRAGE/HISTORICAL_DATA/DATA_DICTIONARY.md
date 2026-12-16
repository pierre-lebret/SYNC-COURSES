---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Dictionnaire de données Mirage
content_type: derived_metadata
---

# Dictionnaire de données Mirage

## Comment lire le classeur

Une ligne de **Results** correspond à une cellule renseignée de l'une des 32 captures de Firm 1. La clé de provenance est period + cell_id. Les montants des états et du tableau de trésorerie sont exprimés en K€. Les points décimaux et les virgules de groupement des images sont conservés dans raw_value. Une virgule dans 11,576 donne 11576. Les nombres de value sont utilisables directement. Une absence reste vide en CSV et Excel et vaut null en JSON. Pour les codes, lire code ou raw_value. Aucun remplissage automatique. Un champ vide n'autorise aucune déduction sur un minimum, une valeur par défaut ou un délai.

Toutes les séries sont trimestrielles. P0 est le trimestre de départ. Le rapport imprimé distingue la société illustrative Firm 1, les firmes 1 à 5 dans les panels et IMPOR pour les importations. La feuille historique emploie X. Ne pas en déduire le numéro actuel de l’équipe. Les publications couvrent le même point de départ des firmes p. 4.

| Onglet | Lignes | Contenu et clé de lecture |
| --- | --- | --- |
| Key figures | 80 | Sélection issue de Results pour comparer les quatre trimestres. |
| Results | 3422 | États et études, huit pages par trimestre. Filtrer source_section et scope avant tout agrégat. |
| Decisions | 300 | Une observation par décision et période, y compris les cases vides. Unités de la feuille, libellé et valeur historiques conservés. |
| Economic | 37 | Mémos et écrans. Les taux bancaires sont annualisés. Les taux de congé et de présence concernent le trimestre. |
| RM prices | 248 | Série de 56 taux historiques et 192 tarifs N/S par durée et tranche. Appliquer le bon horizon. |
| Sales | 36 | Douze ventes approximatives de A en KU et 24 ventes par produit-canal en U. Ne pas les sommer ensemble. |
| Reference P-3 | 79 | Valeurs et rubriques de l’annexe 1. Les taux non imprimés restent vides. |
| Variables | 310 | Répertoire des variables de Results avec leurs unités, pages, définitions et restrictions. |
| Reconciliations | 417 | Contrôles par trimestre sur les nombres affichés. delta = calculated − shown. Les seuils de contrôle sont analytiques. |

## Colonnes et conventions

| Champs | Sens |
| --- | --- |
| period, applies_period | Trimestre observé et, si différent et connu, trimestre d’application ou de disponibilité. Pour le LT lire conjointement les libellés T+1/T+2. |
| company, product, channel | Société ou émetteur, produit A/B/C et canal TO/MR. Ne jamais agréger TOTAL avec le détail. |
| scope, column_label | Périmètre et colonne. Le portefeuille de Firm 1 porte sur les titres indiqués dans company. Une étiquette TOTAL désigne un agrégat. |
| metric_id, metric, label | Identifiant de série, désignation ou ligne développée. Conserver les dimensions et la période dans toute jointure. |
| cell_id, pixel_x, pixel_y | Numéro de page interne du listing, rang de la ligne et position de la valeur. Coordonnées en pixels de l’image, origine en haut à gauche. |
| unit, raw_value, code, value | Unité, chaîne imprimée, code non numérique et valeur numérique. % = points de pourcentage sur 100. factor est un multiplicateur. € × KU donne K€. U désigne des unités. |
| material, contract_periods, quantity_band_KU | N ou S, nombre de livraisons du contrat et tranche de volume par trimestre en KU. |
| series, context, category, indexation | Origine de série, extrait ou repère de la ligne, groupe et indice imprimé. GPI, GCI et sit. sont légendés p. 80. |
| decision_id, official_name, sheet_page | Numéro, intitulé et page du modèle. La valeur signée de D94 ou D131–135 représente une variation. D71, 75, 89 et 90 désignent un niveau. |
| printed_label, printed_decision, review_note | Texte ou numéro brut éventuellement divergent et avertissement de lecture. |
| source_page, source_pages, pages, source_section | Page physique du manuel, liste de pages ou section, panneau, mémo. Le chiffre interne de la capture est distinct. |
| extraction_method, verification_status | Méthode et niveau du contrôle. La double lecture des glyphes ne garantit pas l’interprétation du poste. |
| periodicity, definition, restriction | Fréquence, désignation avec contexte et limites. |
| check, calculated, shown, delta, status, tolerance, comment | Libellé, calcul sur les données publiées, valeur comparée, écart signé, classification, tolérance dans la même unité et éventuelle note. |

## Séries complémentaires

Les taux Basic LT annual et Basic ST annual sont les taux de base annuels des mémos p. 87–90. Original M1 resale porte l’unité reproduite dans le mémo, y compris l’anomalie p. 89. Bills drafted est le pourcentage d’effets indiqué p. 87. Les indices en base 100 sont définis p. 15–16. Les prix de matières sont HT par unité, la durée et les volumes sont nécessaires pour choisir une cellule. Les ventes exactes du panneau Stocks sont les unités sorties par le canal. Leur valeur de stock ne mesure pas le chiffre d’affaires.

## Décisions et unités de saisie

Les unités explicites proviennent des p. 92–96. Les lignes historiques renvoient à leur propre page. Les nombres positifs ou négatifs des décisions signées, les codes OUI et NO et les zéros demeurent tels qu’imprimés.

| D | Champ et format | Unité | Page |
| --- | --- | --- | --- |
| 11 | Selling price of product ATO (in € per unit ) | €/U | 92 |
| 12 | Promotion of product ATO (in € per unit sold ) | €/U | 92 |
| 13 | Production of product ATO (in thousands of units ) | KU | 92 |
| 14 | Quality of product ATO (in % of raw material N entering into the composition of one unit ) | % | 92 |
| 15 | Recycled Packaging for product ATO (Type in "yes" or "no") | (yes or no) | 92 |
| 21 | Selling price tariff of product AMR (in € per unit ) | €/U | 92 |
| 22 | Rebate granted to supermarkets on the sale of product AMR (in % of the unit price ) | % | 92 |
| 23 | Promotion of product AMR (in € per unit sold ) | €/U | 92 |
| 24 | Production of product AMR (in thousands of units) | KU | 92 |
| 25 | Quality of product AMR (in % of raw material N entering into the composition of one unit) | % | 92 |
| 26 | Recycled Packaging for product AMR (Type in "yes" or "no") | (yes or no) | 92 |
| 31 | Selling price of product BTO (in € per unit ) | €/U | 92 |
| 32 | Promotion of product BTO (in € per unit sold ) | €/U | 92 |
| 33 | Production of product BTO (in thousands of units) | KU | 92 |
| 34 | Quality of product BTO (in % of raw material N entering into the composition of one unit) | % | 92 |
| 35 | Recycled Packaging for product BTO (Type in "yes" or "no") | (yes or no) | 92 |
| 41 | Selling price tariff of product BMR (en € par unit) | €/U | 93 |
| 42 | Rebate granted to supermarkets on the sale of product BMR (in % of the unit price ) | % | 93 |
| 43 | Promotion of product BMR (en € par unit sold) | €/U | 93 |
| 44 | Production of product BMR (in thousands of units ) | KU | 93 |
| 45 | Quality of product BMR (in % of raw material N entering into the composition of one unit ) | % | 93 |
| 46 | Recycled Packaging for product BMR (Type in "yes" or "no") | (yes or no) | 93 |
| 51 | Selling price of product CTO (in € per unit ) | €/U | 93 |
| 52 | Promotion of product CTO (in € per unit sold ) | €/U | 93 |
| 53 | Production of product CTO (in thousands of units ) | KU | 93 |
| 54 | Quality of product CTO (in % of raw material N entering into the composition of one unit ) | % | 93 |
| 55 | Recycled Packaging for product CTO (Type in "yes" or "no") | (yes or no) | 93 |
| 61 | Selling price of product CMR (in € per unit ) | €/U | 93 |
| 62 | Rebate granted to supermarkets on the sale of product CMR (in % of the unit price ) | % | 93 |
| 63 | Promotion of product CMR (in € per unit sold ) | €/U | 93 |
| 64 | Production of product CMR (in thousands of units ) | KU | 93 |
| 65 | Quality of product CMR (in % of raw material N entering into the composition of one unit ) | % | 93 |
| 66 | Recycled Packaging for product CMR (Type in "yes" or "no") | (yes or no) | 93 |
| 71 | Number of sales representatives on the traditional network (in units) | U | 94 |
| 72 | Percentage of commission granted to the sales representatives of the traditional network (in % of pre-tax sales) | % | 94 |
| 73 | Code of the survey against payment wished for (from A to D) • (Refer to the participant manual, § 7.2.1 to 7.2.4). Type in“no“ if you do not want any of those surveys | (Code Letters) | 94 |
| 74 | Code of the survey against payment wished for (from E to G) (Refer to the participant manual, § 7.2.1 to 7.2.7) Type in“no“ if you do not want any of those surveys | (Code Letters) | 94 |
| 75 | Number of sales representatives on the supermarket network (in units) | U | 94 |
| 76 | Quarterly bonus granted to each sales representative of the supermarket network (in € per sales representative) | € | 94 |
| 78 | Budget allocated advertising TO (in thousands of euros) | K€ | 94 |
| 79 | Budget allocated advertising MR (in thousands of euros) | K€ | 94 |
| 80 | Quantity of raw material N ordered per period (in thousands of units ) | KU | 94 |
| 81 | Duration of the supply contract (in number of periods, 4 at the most) | periods (0 to 4) | 94 |
| 82 | Quantity of raw material S ordered per period (in thousands of units ) | KU | 94 |
| 83 | Duration of the supply contract (in number of periods, 4 at the most) | periods (0 to 4) | 94 |
| 86 | Signature of the maintenance contract for the period (Type in "yes" or "no") | (yes or no) | 94 |
| 87 | Water and Solvent Recycling Budget (in thousands of euros) | K€ | 94 |
| 88 | Budget for Suitable Adjustments (in thousands of euros) | K€ | 94 |
| 89 | Number of M1 machines operational (in units) | U | 94 |
| 90 | Number of M2 machines operational (in units) | U | 94 |
| 91 | Number of original M1 machines on sale (in units) | U | 94 |
| 92 | Number of machines M1 bought (in units) | U | 95 |
| 93 | Number of machines M2 bought (in units) | U | 95 |
| 94 | Number of blue collars hired or laid off (in positive units if hired, negative otherwise) | U | 95 |
| 95 | Variation of the buying power (in % of variation, positive in case of increase, negative otherwise) | % | 95 |
| 96 | Research and Development (in thousands of euros) | K€ | 95 |
| 97 | Amount of the long term loan taken out (in thousands of euros) | K€ | 95 |
| 98 | Duration of the long term loan taken out (in number of quarters.) | periods (0 to 8) | 95 |
| 101 | Social effort (in % of the payroll) | % | 95 |
| 102 | Amount of the short term loan taken out (in thousands of euros) | K€ | 95 |
| 103 | Bill of exchange (draft) discounted by the bank (in thousands of euros) | K€ | 95 |
| 104 | Rate of commercial discount granted to customers paying immediately (rate in % of the sale undertaken with the customer) | % | 95 |
| 105 | Global amount of dividends distributed (in thousands of euros) | K€ | 95 |
| 106 | Early repayment of the last L.T. loan taken out (Type in “yes“ or “no“) | (yes or no) | 95 |
| 107 | Number of new shares on offer (in thousands of units) | KU | 95 |
| 108 | Issue price proposed for one share (in euros per share) | €./share | 95 |
| 121 | Pre-tax sales planned for the following period (in thousands of euros) | K€ | 96 |
| 122 | Result planned for the following period (in thousands of euros) | K€ | 96 |
| 123 | Total Collections planned for the following period (in thousands of euros) | K€ | 96 |
| 124 | Total disbursements planned for the following period (in thousands of euros) | K€ | 96 |
| 131 | Number of shares of firm 1 bought or sold (in positive units in case of purchase, negative otherwise) | U | 96 |
| 132 | Number of shares of firm 2 bought or sold ((in positive units in case of purchase, negative otherwise) | U | 96 |
| 133 | Number of shares of firm 3 bought or sold (in positive units in case of purchase, negative otherwise) | U | 96 |
| 134 | Number of shares of firm 4 bought or sold (in positive units in case of purchase, negative otherwise) | U | 96 |
| 135 | Number of shares of firm 5 bought or sold (in positive units in case of purchase, negative otherwise) | U | 96 |

## Variables de résultats

Les clés courtes, les précautions détaillées et les colonnes d’origine se trouvent aussi dans Variables. Les restrictions d’une famille s’appliquent à toutes ses lignes.

### Balance Sheet

Solde de clôture. Overdraft au passif.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Balance Sheet • Accounts payable, tax and social debts | K€ | 103, 112, 121, 130 |
| Balance Sheet • Accounts receivable | K€ | 103, 112, 121, 130 |
| Balance Sheet • Cap + Reserves | K€ | 103, 112, 121, 130 |
| Balance Sheet • Cash | K€ | 103, 112, 121, 130 |
| Balance Sheet • Circulating assets | K€ | 103, 112, 121, 130 |
| Balance Sheet • Debts | K€ | 103, 112, 121, 130 |
| Balance Sheet • Financial assets | K€ | 103, 112, 121, 130 |
| Balance Sheet • Finished goods in stock | K€ | 103, 112, 121, 130 |
| Balance Sheet • Fixed assets | K€ | 103, 112, 121, 130 |
| Balance Sheet • Long term debt | K€ | 103, 112, 121, 130 |
| Balance Sheet • Net equity | K€ | 103, 112, 121, 130 |
| Balance Sheet • Net result | K€ | 103, 112, 121, 130 |
| Balance Sheet • Overdraft | K€ | 103, 112, 121, 130 |
| Balance Sheet • Raw materials in stock. | K€ | 103, 112, 121, 130 |
| Balance Sheet • Short term debt | K€ | 103, 112, 121, 130 |
| Balance Sheet • Tangible assets | K€ | 103, 112, 121, 130 |
| Balance Sheet • TOTAL ASSET | K€ | 103, 112, 121, 130 |
| Balance Sheet • TOTAL LIABILITIES | K€ | 103, 112, 121, 130 |

### Cash situation

Flux TTC si imposable. Les soldes et financements sous TOTAL se traitent séparément.

Valeur affichée après financement. Vérifier séparément le découvert du bilan.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Cash situation • Adm External + except. exp. | K€ | 104, 113, 122, 131 |
| Cash situation • BORROWINGS, ST (T)+ LT (T-1) | K€ | 104, 113, 122, 131 |
| Cash situation • Capital increase | K€ | 104, 113, 122, 131 |
| Cash situation • Cash payments,TI,from period T | K€ | 104, 113, 122, 131 |
| Cash situation • Clearance Sales (Ti) from T | K€ | 104, 113, 122, 131 |
| Cash situation • Cont. purchases/F.P.(TI) from T | K€ | 104, 113, 122, 131 |
| Cash situation • Cont.Purchases/F.P.(TI) T-1 | K€ | 104, 113, 122, 131 |
| Cash situation • Cont.Sales/F.P.(TI), from T-1 | K€ | 104, 113, 122, 131 |
| Cash situation • Cont.Sales of F.P.(Ti) from T | K€ | 104, 113, 122, 131 |
| Cash situation • Dividends | K€ | 104, 113, 122, 131 |
| Cash situation • Exceptional revenues | K€ | 104, 113, 122, 131 |
| Cash situation • Financial expenses | K€ | 104, 113, 122, 131 |
| Cash situation • Financial operations | K€ | 104, 113, 122, 131 |
| Cash situation • Financial revenues+div+rights | K€ | 104, 113, 122, 131 |
| Cash situation • Invoices factored to bank,(TI),from T | K€ | 104, 113, 122, 131 |
| Cash situation • Loan repayments | K€ | 104, 113, 122, 131 |
| Cash situation • Loans | K€ | 104, 113, 122, 131 |
| Cash situation • Loans repayments | K€ | 104, 113, 122, 131 |
| Cash situation • Net cash previous period T-1 | K€ | 104, 113, 122, 131 |
| Cash situation • Net cash this period | K€ | 104, 113, 122, 131 |
| Cash situation • Net sales, TI, period T-1 | K€ | 104, 113, 122, 131 |
| Cash situation • Overdraft | K€ | 104, 113, 122, 131 |
| Cash situation • Overdraft repayment | K€ | 104, 113, 122, 131 |
| Cash situation • Personnel | K€ | 104, 113, 122, 131 |
| Cash situation • Purchase of machines | K€ | 104, 113, 122, 131 |
| Cash situation • Raw materials purchased, TI | K€ | 104, 113, 122, 131 |
| Cash situation • Reimbursment of VAT/purchases | K€ | 104, 113, 122, 131 |
| Cash situation • Sale of securities | K€ | 104, 113, 122, 131 |
| Cash situation • Sales of machines | K€ | 104, 113, 122, 131 |
| Cash situation • Securities purchased | K€ | 104, 113, 122, 131 |
| Cash situation • Short term receipts cashed | K€ | 104, 113, 122, 131 |
| Cash situation • Short term receipts purchased | K€ | 104, 113, 122, 131 |
| Cash situation • Tax reimbursement | K€ | 104, 113, 122, 131 |
| Cash situation • Taxes | K€ | 104, 113, 122, 131 |
| Cash situation • technical services + shipping | K€ | 104, 113, 122, 131 |
| Cash situation • TOTAL Cash in | K€ | 104, 113, 122, 131 |
| Cash situation • TOTAL Cash out | K€ | 104, 113, 122, 131 |
| Cash situation • VAT on sales T-1 | K€ | 104, 113, 122, 131 |

### Competition

Firm 1 à 5 et IMPOR, prix MR net et prix TO catalogue. Promotions IMPOR absentes.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Competition • MR Net price | €/U | 107, 116, 125, 134 |
| Competition • MR Promotion | €/U | 107, 116, 125, 134 |
| Competition • MR Sales | U | 107, 116, 125, 134 |
| Competition • TO Price | €/U | 107, 116, 125, 134 |
| Competition • TO Promotion | €/U | 107, 116, 125, 134 |
| Competition • TO Sales | U | 107, 116, 125, 134 |

### Detail of Balance Sheet

Lire colonne et nature du poste, brut, amortissement ou net.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Detail of Balance Sheet • Account on paid vacations • RECEIVABLES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Building • Depreciation Cumulated | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Building • Gross | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Building • Net | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Building, Material, Tools • Depreciation Cumulated | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Building, Material, Tools • Gross | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Building, Material, Tools • Net | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Capital • EQUITY AND RESERVES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Client receivables • RECEIVABLES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Holding securities • FINANCIAL ASSETS | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Land • Gross | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Land • Net | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Long-term loans • FINANCIAL ASSETS | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Miscelleanous Debts (TVA) • RECEIVABLES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Other tangible assets • Depreciation Cumulated | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Other tangible assets • Gross | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Other tangible assets • Net | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Portofolio value reassessment and of the financial assets • EQUITY AND RESERVES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Provision on paid vacations • DEBTS | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Receivables on contract sales • RECEIVABLES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Reserves • EQUITY AND RESERVES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Share issuing premium • EQUITY AND RESERVES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Stock purchased by administrations • EQUITY AND RESERVES | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • Supplier debts • DEBTS | K€ | 104, 113, 122, 131 |
| Detail of Balance Sheet • VAT • DEBTS | K€ | 104, 113, 122, 131 |

### Expenses

Détail des charges. Éviter de cumuler lignes et sous-totaux.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Expenses • Administrative services purchases | K€ | 102, 111, 120, 129 |
| Expenses • Bad debts | K€ | 102, 111, 120, 129 |
| Expenses • DEPRECIATION | K€ | 102, 111, 120, 129 |
| Expenses • Equipment depreciation | K€ | 102, 111, 120, 129 |
| Expenses • EXCEPTIONAL EXPENSES | K€ | 102, 111, 120, 129 |
| Expenses • EXPENSES | K€ | 102, 111, 120, 129 |
| Expenses • External purchases of finished products | K€ | 102, 111, 120, 129 |
| Expenses • From paid vacation account | K€ | 102, 111, 120, 129 |
| Expenses • Health and pensions coverage | K€ | 102, 111, 120, 129 |
| Expenses • -Inventory variation (CI-II) | K€ | 102, 111, 120, 129 |
| Expenses • New issue expenses | K€ | 102, 111, 120, 129 |
| Expenses • Other depreciation | K€ | 102, 111, 120, 129 |
| Expenses • OTHER EXPENSES | K€ | 102, 111, 120, 129 |
| Expenses • Other operating expenses | K€ | 102, 111, 120, 129 |
| Expenses • PERSONNEL EXPENSES | K€ | 102, 111, 120, 129 |
| Expenses • Purchases | K€ | 102, 111, 120, 129 |
| Expenses • RAW MATERIALS USED | K€ | 102, 111, 120, 129 |
| Expenses • Salaries | K€ | 102, 111, 120, 129 |
| Expenses • Sale of assets | K€ | 102, 111, 120, 129 |
| Expenses • Technical services purchases | K€ | 102, 111, 120, 129 |
| Expenses • To paid vacation account | K€ | 102, 111, 120, 129 |
| Expenses • Transportation | K€ | 102, 111, 120, 129 |

### FEE PAYING STUDIES A/B/C

Mesure publiée par société. Quality et Style ont des colonnes distinctes.

Mesure publiée par société. Quality et Style ont des colonnes distinctes. Le rapprochement avec Recycled packaging reste à confirmer.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| FEE PAYING STUDIES A/B/C • Advertising MR | K€ | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Advertising TO | K€ | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • MR Salesforce Nb | people | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • MR Salesforce Wage | €/month | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Quality • Quality/Style A-MR | % | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Quality • Quality/Style A-TO | % | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Quality • Quality/Style B-MR | % | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Quality • Quality/Style B-TO | % | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Quality • Quality/Style C-MR | % | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Quality • Quality/Style C-TO | % | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Style • Quality/Style A-MR | code | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Style • Quality/Style A-TO | code | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Style • Quality/Style B-MR | code | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Style • Quality/Style B-TO | code | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Style • Quality/Style C-MR | code | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • Style • Quality/Style C-TO | code | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • TO Salesforce Nb | people | 109, 118, 127, 136 |
| FEE PAYING STUDIES A/B/C • TO Salesforce Wage | €/month | 109, 118, 127, 136 |

### FREE STUDIES

Mesure sociale publiée par société.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| FREE STUDIES • Av. Wage of workers (excluding overtime) | €/month | 109, 118, 127, 136 |
| FREE STUDIES • Expenses + Soc. Avtges | % | 109, 118, 127, 136 |
| FREE STUDIES • Number of workers | workers | 109, 118, 127, 136 |

### Firm Portfolio 1

Portefeuille détenu par Firm 1, company désigne le titre.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Firm Portfolio 1 • portfolio of Firm 1 • Bought | K€ | 108, 117, 126, 135 |
| Firm Portfolio 1 • portfolio of Firm 1 • Bought | shares | 108, 117, 126, 135 |
| Firm Portfolio 1 • portfolio of Firm 1 • Final Stock | K€ | 108, 117, 126, 135 |
| Firm Portfolio 1 • portfolio of Firm 1 • Final Stock | shares | 108, 117, 126, 135 |
| Firm Portfolio 1 • portfolio of Firm 1 • Initial Stock | K€ | 108, 117, 126, 135 |
| Firm Portfolio 1 • portfolio of Firm 1 • Initial Stock | shares | 108, 117, 126, 135 |
| Firm Portfolio 1 • portfolio of Firm 1 • Sold | K€ | 108, 117, 126, 135 |
| Firm Portfolio 1 • portfolio of Firm 1 • Sold | shares | 108, 117, 126, 135 |

### General Infos

Mesure affichée. Utiliser T+1 ou T+2 si précisé, effectifs de fin de période et salaires mensuels.

Capacité des lignes indiquées. Aucune correction de présence incluse.

S.F.C. = Net Res.+Depr. excluding sales of assets, p. 133. Mesure affichée. Utiliser T+1 ou T+2 si précisé, effectifs de fin de période et salaires mensuels.

Plafond ST communiqué pour le trimestre suivant.

Nombre de lignes en service, à rapprocher de Chains operating.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| General Infos • Aver. wage of MR salesforce (E) | €/month | 106, 115, 124, 133 |
| General Infos • Aver. wage of TO salesforce (E) | €/month | 106, 115, 124, 133 |
| General Infos • Chains operating M1 | U/period | 106, 115, 124, 133 |
| General Infos • Chains operating M2 | U/period | 106, 115, 124, 133 |
| General Infos • Chains (per period) M1 | U/period | 106, 115, 124, 133 |
| General Infos • Chains (per period) M2 | U/period | 106, 115, 124, 133 |
| General Infos • Disponibility of personnel (excluding strike) | % | 106, 115, 124, 133 |
| General Infos • Dividend per share (E) | €/share | 106, 115, 124, 133 |
| General Infos • Invoices factored to Bank (KE) | K€ | 106, 115, 124, 133 |
| General Infos • LT Loan Capacity (T+2) (KE) | K€ | 106, 115, 124, 133 |
| General Infos • LT Loan to be received on T+1 | K€ | 106, 115, 124, 133 |
| General Infos • Max. Theoretical Cap./for M1 | machines | 106, 115, 124, 133 |
| General Infos • Max. Theoretical Cap./for M2 | machines | 106, 115, 124, 133 |
| General Infos • Number of workers end of period | workers | 106, 115, 124, 133 |
| General Infos • Overtime rate | % | 106, 115, 124, 133 |
| General Infos • Price General Index end of period | index | 106, 115, 124, 133 |
| General Infos • Rate of paid vacations | % | 106, 115, 124, 133 |
| General Infos • Rate of seasonal staff | % | 106, 115, 124, 133 |
| General Infos • Rate of Technical Unemployment | % | 106, 115, 124, 133 |
| General Infos • S.F.C. (KE) | K€ | 106, 115, 124, 133 |
| General Infos • S.F.C. / Net Assets | % | 106, 115, 124, 133 |
| General Infos • S.F.C. / Sales (without VAT) | % | 106, 115, 124, 133 |
| General Infos • Share price (E) | €/share | 106, 115, 124, 133 |
| General Infos • ST Loan Capacity (T+1) (KE) | K€ | 106, 115, 124, 133 |
| General Infos • Stock Market Perf. Index | index | 106, 115, 124, 133 |
| General Infos • Strike Rate | % | 106, 115, 124, 133 |
| General Infos • Wage index of the cpy end of period | index | 106, 115, 124, 133 |
| General Infos • With (M1) | machines | 106, 115, 124, 133 |
| General Infos • With (M2) | machines | 106, 115, 124, 133 |

### Income Statement

Période, montant affiché. Distinguer bénéfice et perte.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Income Statement • Closing inventory | K€ | 102, 111, 120, 129 |
| Income Statement • Depreciation | K€ | 102, 111, 120, 129 |
| Income Statement • Exceptional expenses | K€ | 102, 111, 120, 129 |
| Income Statement • Exceptional revenues | K€ | 102, 111, 120, 129 |
| Income Statement • Expenses | K€ | 102, 111, 120, 129 |
| Income Statement • External Purchases, FP | K€ | 102, 111, 120, 129 |
| Income Statement • Financial expenses | K€ | 102, 111, 120, 129 |
| Income Statement • Financial revenues | K€ | 102, 111, 120, 129 |
| Income Statement • Income tax or prov. | K€ | 102 |
| Income Statement • Income tax refund | K€ | 129 |
| Income Statement • +Inventory variation | K€ | 102, 111, 120, 129 |
| Income Statement • Loss period | K€ | 102, 111, 120, 129 |
| Income Statement • -Opening inventory | K€ | 102, 111, 120, 129 |
| Income Statement • Other expenses | K€ | 102, 111, 120, 129 |
| Income Statement • Personnel expenses | K€ | 102, 111, 120, 129 |
| Income Statement • Profit period | K€ | 102, 111, 120, 129 |
| Income Statement • Raw materials used | K€ | 102, 111, 120, 129 |
| Income Statement • Revenues | K€ | 102, 111, 120, 129 |
| Income Statement • Sales, exclusive of tax | K€ | 102, 111, 120, 129 |
| Income Statement • Taxes | K€ | 102, 111, 120, 129 |
| Income Statement • Total expenses | K€ | 102, 111, 120, 129 |
| Income Statement • Total revenues | K€ | 102, 111, 120, 129 |

### Incomes

Détail des produits. Discounts on sales se retranche.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Incomes • Cashed in dividends | K€ | 103, 112, 121, 130 |
| Incomes • Clearance sales | K€ | 103, 112, 121, 130 |
| Incomes • Contract sales | K€ | 103, 112, 121, 130 |
| Incomes • Discounts on sales | K€ | 103, 112, 121, 130 |
| Incomes • EXCEPTIONAL REVENUES | K€ | 103, 112, 121, 130 |
| Incomes • FINANCIAL REVENUES | K€ | 103, 112, 121, 130 |
| Incomes • FP CLOSING INVENTORY | K€ | 103, 112, 121, 130 |
| Incomes • FP INVENTORY VARIATION | K€ | 103, 112, 121, 130 |
| Incomes • FP OPENING INVENTORY | K€ | 103, 112, 121, 130 |
| Incomes • New issue rights | K€ | 103, 112, 121, 130 |
| Incomes • On regular operations | K€ | 103, 112, 121, 130 |
| Incomes • Operations on securities | K€ | 103, 112, 121, 130 |
| Incomes • Other financial operations | K€ | 103, 112, 121, 130 |
| Incomes • Other financial revenues | K€ | 103, 112, 121, 130 |
| Incomes • Regular sales | K€ | 103, 112, 121, 130 |
| Incomes • REVENUES | K€ | 103, 112, 121, 130 |
| Incomes • SALES, EXCLUSIVE OF TAX | K€ | 103, 112, 121, 130 |

### Management ratios (in percentages)

R3 et R4 affichés en %. Le facteur FIN007 est sans dimension.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Management ratios (in percentages) • Bonus / Penalty coefficient on future loans rate | factor | 107, 116, 125, 134 |
| Management ratios (in percentages) • Net equity / Total Liabilities | % | 107, 116, 125, 134 |
| Management ratios (in percentages) • Quality of cash in forecasts | % | 107, 116, 125, 134 |
| Management ratios (in percentages) • Quality of cash out forecasts | % | 107, 116, 125, 134 |
| Management ratios (in percentages) • Stocks of finished products | % | 107, 116, 125, 134 |

### Messages

Montant publié et horizon précisé par le libellé et applies_period.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Messages • Loan Capacity in T+1 to be received in T+2 | K€ | 107, 116, 125, 134 |
| Messages • LT Loan requested in T to be received in T+1 | K€ | 107, 116, 125, 134 |
| Messages • ST Loan Capacity in T+1 (KE) | K€ | 107, 116, 125, 134 |

### Operating/Product

Colonnes produit en €/U et TOTAL en K€. Production et ventes ont des dénominateurs différents.

Colonnes produit en €/U et TOTAL en K€. Production et ventes ont des dénominateurs différents. Le rapprochement avec Recycled packaging reste à confirmer.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Operating/Product • Administrative costs | K€ | 105, 114, 123, 132 |
| Operating/Product • Administrative salaries | K€ | 105, 114, 123, 132 |
| Operating/Product • Advertising | €/U | 105, 114, 123, 132 |
| Operating/Product • Advertising | K€ | 105, 114, 123, 132 |
| Operating/Product • Direct labor | €/U | 105, 114, 123, 132 |
| Operating/Product • Direct labor | K€ | 105, 114, 123, 132 |
| Operating/Product • Equipment depreciation | €/U | 105, 114, 123, 132 |
| Operating/Product • Equipment depreciation | K€ | 105, 114, 123, 132 |
| Operating/Product • Expenses | K€ | 105, 114, 123, 132 |
| Operating/Product • Maintenance | €/U | 105, 114, 123, 132 |
| Operating/Product • Maintenance | K€ | 105, 114, 123, 132 |
| Operating/Product • Marketing and selling | €/U | 105, 114, 123, 132 |
| Operating/Product • Marketing and selling | K€ | 105, 114, 123, 132 |
| Operating/Product • Other administrative overhead expenses | K€ | 105, 114, 123, 132 |
| Operating/Product • Other commercial expenses | €/U | 105, 114, 123, 132 |
| Operating/Product • Other commercial expenses | K€ | 105, 114, 123, 132 |
| Operating/Product • Other direct costs | €/U | 105, 114, 123, 132 |
| Operating/Product • Other direct costs | K€ | 105, 114, 123, 132 |
| Operating/Product • Production costs | €/U | 105, 114, 123, 132 |
| Operating/Product • Production costs | K€ | 105, 114, 123, 132 |
| Operating/Product • Raw materials | €/U | 105, 114, 123, 132 |
| Operating/Product • Raw materials | K€ | 105, 114, 123, 132 |
| Operating/Product • Sales Dept. salaries | €/U | 105, 114, 123, 132 |
| Operating/Product • Sales Dept. salaries | K€ | 105, 114, 123, 132 |
| Operating/Product • Sales Promotion | €/U | 105, 114, 123, 132 |
| Operating/Product • Sales Promotion | K€ | 105, 114, 123, 132 |
| Operating/Product • Storage costs | K€ | 105, 114, 123, 132 |
| Operating/Product • Style agency | K€ | 105, 114, 123, 132 |
| Operating/Product • Taxes | K€ | 105, 114, 123, 132 |

### Profit/Product

Prix et coûts par unité vendue. Operating Res.(KE) et TOTAL en K€. Les coûts présentés en positif sont à déduire.

Prix et coûts par unité vendue. Operating Res.(KE) et TOTAL en K€. Les coûts présentés en positif sont à déduire. Le rapprochement avec Recycled packaging reste à confirmer.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Profit/Product • -Administ. Expenses | €/U | 105, 114, 123, 132 |
| Profit/Product • -Administ. Expenses | K€ | 105, 114, 123, 132 |
| Profit/Product • Average Margin | €/U | 105, 114, 123, 132 |
| Profit/Product • Average Margin | K€ | 105, 114, 123, 132 |
| Profit/Product • clearance • Clearance sales | €/U | 105, 114, 123, 132 |
| Profit/Product • clearance • Clearance sales | K€ | 105, 114, 123, 132 |
| Profit/Product • clearance • Margin / Clearance Sales | €/U | 105, 114, 123, 132 |
| Profit/Product • clearance • Margin / Clearance Sales | K€ | 105, 114, 123, 132 |
| Profit/Product • clearance • -Product costs | €/U | 105, 114, 123, 132 |
| Profit/Product • clearance • -Product costs | K€ | 105, 114, 123, 132 |
| Profit/Product • contracts • Margin / Contracts | €/U | 105, 114, 123, 132 |
| Profit/Product • contracts • Margin / Contracts | K€ | 105, 114, 123, 132 |
| Profit/Product • contracts • -Product costs | €/U | 105, 114, 123, 132 |
| Profit/Product • contracts • -Product costs | K€ | 105, 114, 123, 132 |
| Profit/Product • contracts • Sales / Contracts | €/U | 105, 114, 123, 132 |
| Profit/Product • contracts • Sales / Contracts | K€ | 105, 114, 123, 132 |
| Profit/Product • contracts • -Shipping cost | €/U | 105, 114, 123, 132 |
| Profit/Product • contracts • -Shipping cost | K€ | 105, 114, 123, 132 |
| Profit/Product • market • Margin / Market | €/U | 105, 114, 123, 132 |
| Profit/Product • market • Margin / Market | K€ | 105, 114, 123, 132 |
| Profit/Product • market • -Marketing and selling | €/U | 105, 114, 123, 132 |
| Profit/Product • market • -Marketing and selling | K€ | 105, 114, 123, 132 |
| Profit/Product • market • -Product costs | €/U | 105, 114, 123, 132 |
| Profit/Product • market • -Product costs | K€ | 105, 114, 123, 132 |
| Profit/Product • market • Sales / Market | €/U | 105, 114, 123, 132 |
| Profit/Product • market • Sales / Market | K€ | 105, 114, 123, 132 |
| Profit/Product • Operating Res.(KE) | K€ | 105, 114, 123, 132 |
| Profit/Product • Operating Result | €/U | 105, 114, 123, 132 |
| Profit/Product • Operating Result | K€ | 105, 114, 123, 132 |
| Profit/Product • -Style | €/U | 105, 114, 123, 132 |
| Profit/Product • -Style | K€ | 105, 114, 123, 132 |

### Raw Materials

Par matière. Flux du trimestre ou stock au début et à la fin.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Raw Materials • Final Inventory | K€ | 108, 117, 126, 135 |
| Raw Materials • Final Inventory | U | 108, 117, 126, 135 |
| Raw Materials • Initial inventory | K€ | 108, 117, 126, 135 |
| Raw Materials • Initial inventory | U | 108, 117, 126, 135 |
| Raw Materials • Purchases | K€ | 108, 117, 126, 135 |
| Raw Materials • Purchases | U | 108, 117, 126, 135 |
| Raw Materials • RM Used | K€ | 108, 117, 126, 135 |
| Raw Materials • RM Used | U | 108, 117, 126, 135 |

### Raw Materials / Price

Tarif HT pour le trimestre suivant selon quantité par période et durée.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Raw Materials / Price • Price (ex VAT) | €/U | 108, 117, 126, 135 |

### Stock Market

Une ligne par titre et indicateur. T−1 désigne le cours précédent.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Stock Market • Dividend Distributed | €/share | 108, 117, 126, 135 |
| Stock Market • Nbshares Issued | shares | 108, 117, 126, 135 |
| Stock Market • Perf. Index | index | 108, 117, 126, 135 |
| Stock Market • Price proposed. | €/share | 108, 117, 126, 135 |
| Stock Market • Price T | €/share | 108, 117, 126, 135 |
| Stock Market • Share Capital | K€ | 108, 117, 126, 135 |
| Stock Market • Stock T-1 | €/share | 108, 117, 126, 135 |

### Stocks

Stocks et mouvements en U ou au coût industriel en K€. Les montants Sales (KE) correspondent aux coûts sortis.

Stocks et mouvements en U ou au coût industriel en K€. Les montants Sales (KE) correspondent aux coûts sortis. Le rapprochement avec Recycled packaging reste à confirmer.

| Mesure et portée | Unité | Pages |
| --- | --- | --- |
| Stocks • Clearance sales (KE) | K€ | 106, 115, 124, 133 |
| Stocks • Clearance sales (U) | U | 106, 115, 124, 133 |
| Stocks • Contract Purch. (KE) | K€ | 106, 115, 124, 133 |
| Stocks • Contract Purch. • Quality | % | 106, 115, 124, 133 |
| Stocks • Contract Purch. (U) | U | 106, 115, 124, 133 |
| Stocks • Contracts/Sales (KE) | K€ | 106, 115, 124, 133 |
| Stocks • Contracts/Sales (U) | U | 106, 115, 124, 133 |
| Stocks • Final Stock (KE) | K€ | 106, 115, 124, 133 |
| Stocks • Final Stock (U) | U | 106, 115, 124, 133 |
| Stocks • Initial Stock (KE) | K€ | 106, 115, 124, 133 |
| Stocks • Initial Stock (U) | U | 106, 115, 124, 133 |
| Stocks • Production (KE) | K€ | 106, 115, 124, 133 |
| Stocks • Production • Quality | % | 106, 115, 124, 133 |
| Stocks • Production (U) | U | 106, 115, 124, 133 |
| Stocks • Sales (KE) | K€ | 106, 115, 124, 133 |
| Stocks • Sales (U) | U | 106, 115, 124, 133 |
| Stocks • Spot Purchases (KE) | K€ | 106, 115, 124, 133 |
| Stocks • Spot Purchases (U) | U | 106, 115, 124, 133 |
| Stocks • Stock Quality (%) | % | 106, 115, 124, 133 |
| Stocks • Style agency | code | 106, 115, 124, 133 |
