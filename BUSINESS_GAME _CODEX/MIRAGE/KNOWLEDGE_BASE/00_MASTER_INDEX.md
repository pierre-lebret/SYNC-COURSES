---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Mirage 2.3 • Index principal
content_type: derived_navigation
---

# Mirage 2.3 • Index principal

## Commencer une recherche

Préciser le trimestre, la firme, le produit et le canal. Repérer le thème ci-dessous, puis chercher les termes anglais dans l’index analytique original du fichier 06. Suivre les flèches et les numéros de sections, lire les paragraphes avant et après le passage, et vérifier les chiffres dans les états. Pour une saisie, croiser 04 et 07, puis lire les alertes de 12. Les numéros du modèle p. 92–96 sont la référence de navigation. Respecter l’écran et les communications de la période.

**Point de départ P0** • Résultat 254 K€, bilan 37 877 K€, trésorerie nette calculée −702 K€ (p. 129–131). L’annexe p. 83 utilise d’autres nombres. Pour P1, une livraison de S de 2 000 000 U reste engagée p. 29. Les critères de fabrication de C sont à vérifier p. 13, 29 et 44. Aucun avis extérieur au manuel n’a été incorporé.

## Fichiers du jeu d’import

| Fichier | Pages ou portée | Usage |
| --- | --- | --- |
| 00_MASTER_INDEX.md | 1–165 | Point d’entrée, matrice des questions, glossaire, décisions et sommaire de recherche. |
| 01_ORIGINAL_MANUAL.pdf | 1–165 | Autorité de référence du manuel v 2.3. Les pages sont celles du PDF. |
| 02_MARKETS_MARKETING_OPERATIONS_HR.md | 1–44 | Introduction, marchés, prix, marketing, achats, usines et ressources humaines. |
| 03_FINANCE_ACCOUNTING_COMPETITION.md | 45–76 | Financement, comptabilité, TVA, seuil de rentabilité et concurrence. |
| 04_APPENDICES_MEMOS_DECISIONS.md | 77–99 | Valeurs de référence, délais, exemple de trésorerie, mémos, modèle et saisies historiques. |
| 05_HISTORICAL_RESULTS.md | 100–136 | Transcription des écrans avec périodes, montants, signes et colonnes. À relire dans le PDF en cas de doute. |
| 06_ANALYTICAL_INDEX_AND_ACCOUNTS.md | 137–165 | Index analytique complet et comptes référencés. Chercher aussi les termes voisins et les renvois fléchés. |
| 07_DECISION_REGISTRY.json | 91–99 et chapitres | 75 champs du modèle. Consulter description, source_references, dépendances et écarts de numérotation. |
| 08_RULES_AND_CONSTRAINTS.json | 3–96 | Passages anglais, types et origines. Chercher constraint_id pour les contraintes et lire le paragraphe en contexte. |
| 09_CALCULATIONS_TIME_DEPENDENCIES.json | 11–135 | Formules avec exemples, échéances, dépendances et annexe 1. Métadonnées de calcul. |
| 10_HISTORICAL_RESULTS.xlsx | 12–136 | Résultats, décisions, prix, ventes, mémos, contrôles et dictionnaire de variables. Utiliser Python. |
| 11_CURRENT_STATE.json | P0 | État de référence P0 et engagements. Remplacer par la dernière version validée. |
| 12_DATA_DICTIONARY_AND_CHECKS.md | Transversal | Divergences, guide des colonnes et des variables, échéancier, dépendances et protocole de calcul. |
| 13_CHATGPT_PROJECT_INSTRUCTIONS.md | Configuration | À copier dans les instructions du projet. |

## Matrice thématique et dépendances entre chapitres

| Question | Sections | Pages | Décisions liées | À croiser |
| --- | --- | --- | --- | --- |
| Prévoir les ventes | 1.2–1.4, 2.2–2.9, 7.1–7.2 | 12–14, 20–25, 74–75 | 11–66, 71–79 | Sales, Competition, Studies, saisonnalité |
| Fixer le prix catalogue et la remise MR | 2.2, 6.1.2.1, 7.1 | 20–21, 61, 74 | 11/21, 31/41, 51/61, 22/42/62 | Competition, Incomes, Profit/Product |
| Évaluer publicité et promotion | 2.3–2.4, 6.1.1.1, 7.2 | 22, 57–58, 74 | 12/23/32/43/52/63, 78/79 | Decisions, Operating/Product |
| Changer la qualité | 2.6, 3.2.2, 5.2.1.3, 6.5.2.2 | 23, 27–28, 48, 68 | 14/25/34/45/54/65, 80–83 | Stocks, RM prices, Cash situation |
| Choisir un emballage | 2.6, 4.8.5, 6.1.1.1.1 | 23, 44, 57 | 15/26/35/46/55/66 | Stocks, Profit/Product, contrat |
| Lancer C | 1.3.2.2, 3.3.1, 3.4.2.2, 4.8.6 | 13, 29–30, 33, 44, 81 | 51–55, 61–66, 90, 93, 96 | avis R&D, General Infos, machines et trésorerie |
| Commander N et S | 1.6.2, 3.2.3–4, 5.2.1, 6.4 | 15–16, 28–29, 48, 65–66, 81 | 80–83, production et qualité | RM prices, Raw Materials, contrats antérieurs |
| Augmenter la production | 3.2–3.5, 4.4–4.7, 5.2, 6.5 | 27–36, 41–43, 48–51, 68–72 | 13/24/33/44/53/64, 80–94 | Stocks, General Infos, Operating/Product |
| Acheter, vendre ou entretenir une machine | 3.4, 5.2, 6.2.1, 6.4 | 33–35, 48–51, 62, 65, 81 | 86, 89–94 | Economic, bilan détaillé, Messages |
| Ajuster les effectifs ouvriers | 3.3.2, 3.5.1, 4.1–4.7 | 30–31, 36, 39–43, 60, 81 | 89, 90, 94, 95, 101 | General Infos, Free Studies |
| Recruter ou transférer des vendeurs | 2.1, 4.2, 6.1.1.3 | 18–20, 40, 58–59, 81 | 71, 72, 75, 76 | Studies, coût complet et délais |
| Simuler les charges sociales | 4.2–4.7, 6.1.1.3, 6.5.1 | 40–43, 59–60, 66–67 | 72, 76, 94, 95, 101 | Expenses, Detail of Balance Sheet |
| Choisir une étude et vérifier F | 7.1–7.3, 6.1.1.1.1 | 74–76, 57, 78, 82 | 73, 74 | Reference P-3, Studies, Decisions |
| Préparer la trésorerie et la TVA | 5.2.1, 5.3.1, 6.3–6.4 | 48, 53, 65–66, 81–83, 131 | 80–83, 91–93, 97–108, 123–124 | Cash situation, bilan et décalages |
| Choisir l’emprunt et prévenir le défaut | 5.2.2, 5.4, 6.2.2 | 48–51, 55, 64, 82 | 97, 98, 102–104, 106 | Messages, dernier bilan et mémo |
| Comprendre FIN007 | 5.2.2.3, 5.3.1, prévisions | 48–51, 53, 96, 134 | 121–124 | ratios, trésorerie, écarts de libellés |
| Augmenter le capital | 5.2.3, 6.1.1.5, 6.2.2.1 | 51–52, 61, 64, 82, 95 | 107–108, 106 | visa, publication, Stock Market |
| Verser des dividendes ou négocier un titre | 5.1.1, 5.3.2, 7.4 | 46–47, 53–54, 76, 82, 96 | 105, 131–135 | Stock Market, Firm Portfolio 1, avis M.C.S.E.O. |
| Calculer une marge et le point mort | 6.5.2, 6.5.5–6 | 68–72, 132–133 | prix, promotion, production, 78–79 | Profit/Product, Stocks, coûts fixes et variables |
| Rapprocher le résultat et le bilan | 6.1–6.5, Appendix 3 | 57–72, 83, 129–133, 164–165 | ensemble des flux | Results, Reconciliations, dictionnaire et écarts |
| Revérifier un numéro de décision | modèle, historique, annexe 2 | 81–82, 91–99, 138–162 | tous | 07, Decisions, dossier des écarts |
| Déterminer les engagements pour P1 | 3.2.3, 3.3.2, 5.2, 6.4 | 29, 31, 48–51, 65–66, 99, 130–135 | 80–83, 94, 97–108 | 11, Messages, lettres et avis applicables |

## Repères du manuel et du classeur

| Période | Mémo | Saisies | Income Statement | Balance Sheet | Cash situation | Profit/Product | Stocks | Messages | Raw Materials | Studies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| -3 | 87 | 98–99 | 102 | 103 | 104 | 105 | 106 | 107 | 108 | 109 |
| -2 | 88 | 98–99 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 |
| -1 | 89 | 98–99 | 120 | 121 | 122 | 123 | 124 | 125 | 126 | 127 |
| 0 | 90 | 98–99 | 129 | 130 | 131 | 132 | 133 | 134 | 135 | 136 |

## Lexique de recherche anglais et français

Les synonymes sont des pistes de recherche. Les mots du manuel font foi.

| Terme | Français | Anglais associé | Page |
| --- | --- | --- | --- |
| Universe | univers, groupe de concurrents | competing firms | 4 |
| CEA | marché géographique, zone économique | common economic area | 6 |
| TO | détaillants, réseau traditionnel | traditional outlets, retailers | 12 |
| MR | grande distribution, supermarchés | mass retailers, supermarkets | 12 |
| Product A | produit A, saisonnalité | collections, seasonal pattern | 12 |
| Product B | produit B, lancement | new product, launch | 13 |
| Product C | produit C, diversification | launch criteria, feasibility | 13 |
| Imports | importations, concurrence étrangère | foreign competition, IMPOR | 14 |
| Price General Index | inflation, indice général des prix | GPI, General price index | 15 |
| Wage index | indice des salaires, pouvoir d’achat | company wage index, purchasing power | 16 |
| GCI | indice de l’entreprise | General company index | 80 |
| Sales force | commerciaux, vendeurs | salespeople, sales representatives | 18 |
| Commission | commission sur CA | TO sales commission | 18 |
| Quarterly bonus | prime trimestrielle | MR bonus | 19 |
| Transfers | transferts commerciaux | sales force management | 19 |
| Traveling expenses | frais kilométriques | mileage allowance | 20 |
| Mission expenses | indemnités de déplacement | daily allowance | 20 |
| Catalogue price | tarif, prix catalogue | list price, selling price | 20 |
| Discount | remise commerciale MR | MR channel discount | 20 |
| Rebates | ristournes additionnelles | net-net price, discounts on sales | 21 |
| Sale refusal | refus de vente | manufacturing obligation | 21 |
| Resale below cost | revente à perte | resale threshold | 21 |
| Price elasticity | sensibilité au prix | persistence, image | 21 |
| Advertising | publicité, budget institutionnel | advertising budget | 22 |
| Promotion | promotion sur les ventes | sales promotion | 22 |
| Launch | lancement, montée en charge | launching period | 23 |
| Recycled packaging | emballage recyclé, redevances | royalties, packaging supplier | 23 |
| Substitution | reports entre canaux ou produits | channel to channel reports | 24 |
| CSR | RSE, responsabilité sociale | Corporate Social Responsibility | 44 |
| R&D | innovation, recherche et développement | Research and Development Indicator | 44 |
| Raw materials | matières premières, N naturel, S synthétique | RM, material N, material S | 27 |
| Quality | qualité, proportion de N | composition, percentage points | 27 |
| Clearance sales | soldes, liquidation | clearance, discounter | 28 |
| Supplying contract | approvisionnement, livraison | quarterly orders, multi-quarterly contracts | 28 |
| Spot purchases | achat d’urgence, rupture matière | stock depletion, price markup | 29 |
| Workshop M | atelier commun | first stage | 29 |
| M1 | lignes A et B | workshops M1, original lines | 30 |
| M2 | lignes C | workshops M2 | 30 |
| Workers | ouvriers, personnel permanent | blue collars, permanent staff | 31 |
| Retirement | départ en retraite | odd quarter | 31 |
| Lay offs | licenciements, indemnité | severance pay | 31 |
| Overtime | heures supplémentaires | OT, scheduled overtime | 33 |
| Maintenance | entretien, usure | wear and tear, maintenance contract | 34 |
| Second hand | occasion, cession de machine | transfer price, residual value | 34 |
| Reconditioning | reconditionnement | original machines | 35 |
| TCi | capacité théorique | maximum theoretical capacity | 36 |
| RCi | capacité réelle | maximum real capacity | 36 |
| RPi | production demandée | required production | 36 |
| Na, Nn | ouvriers disponibles et nécessaires | workers available, workers necessary | 36 |
| Payroll | masse salariale, traitements | wages, salaries | 40 |
| Social effort | effort social, avantages | social advantages | 41 |
| Seasonal staff | saisonniers, renfort | part time workers | 41 |
| Temporary unemployment | chômage technique | technical unemployment | 41 |
| Absenteeism | absentéisme, présence | attendance, disponibility | 42 |
| Strike | grève, conflit | strike rate | 42 |
| Paid vacation | congés payés | paid leave, pvr | 43 |
| Dividends | dividendes, distribution | dividend per share | 46 |
| M.C.S.E.O. | autorité boursière, visa | Monitoring Commission of Stock Exchange Operations | 47 |
| Working capital | fonds de roulement, BFR | supplier accounts, customer accounts | 47 |
| Commercial discount | escompte client | immediate payment, cash sales | 48 |
| LT | emprunt long terme | long term loan | 48 |
| Early repayment | remboursement anticipé | prepayment, penalty | 49 |
| Bank discount | escompte bancaire | drafts, bills of exchange | 49 |
| ST | prêt court terme | short term loan | 50 |
| Overdraft | découvert | short term bank debt | 50 |
| FIN007 | notation bancaire, taux de crédit | bonus, premium, R1, R2, R3, R4 | 50 |
| Capital increase | augmentation de capital | issue, issuing price, share premium | 51 |
| Subscription rights | droits de souscription | SR, preferential right | 52 |
| Short-term receipts | placement automatique | treasury investments | 53 |
| Securities | titres, actions, portefeuille | stock market, holdings | 53 |
| Bankruptcy | faillite, cessation de paiement | suspension of payment | 55 |
| Income statement | compte de résultat | charges, revenues | 57 |
| Technical services | services techniques externes | technical services purchases | 57 |
| Tax on corporate gains | impôt sur les sociétés | corporate tax, tax refund | 61 |
| Depreciation | amortissement | residual book value | 62 |
| Balance sheet | bilan, actif, passif | assets, liabilities | 62 |
| Receivables | créances clients | client receivables, customer debts | 63 |
| Equity | capitaux propres, réserves | net equity, registered capital | 64 |
| Cash flow | trésorerie, flux | treasury, cash situation, collections, disbursements | 65 |
| VAT | TVA, HT, TTC | Value Added Tax, tax inclusive, TI | 65 |
| Inventory | stocks, coût moyen pondéré | weighted average cost, finished goods, FG, FP | 68 |
| Cost accounting | comptabilité analytique | industrial cost, direct costs | 69 |
| Break-even point | seuil de rentabilité | unit contribution, direct costing | 72 |
| Coded surveys | études payantes | surveys A–G, market research | 74 |
| Survey F | productivité, restructuration | R.A.P.T., RATP | 75 |
| Survey G | parts de marché, marché potentiel | stock depletion, potential market | 75 |
| S.F.C. | capacité d’autofinancement | self-financing capacity | 133 |
| KU | milliers d’unités | thousand of units | 92 |
| K€ | milliers d’euros | KE, thousand of euros | 92 |
| BoP, EoP | début, fin de période | beginning, end of a period | 82 |
| FE | frais financiers | financial expenses | 82 |

## Numéros du modèle

| D | Champ officiel | Unité | Feuille | Sections à consulter | Écart signalé |
| --- | --- | --- | --- | --- | --- |
| 11 | Selling price of product ATO | €/U | 92 | 2.2.1, 2.2.2, 2.2.3, 2.2.6, 2.9.2, 6.4.2 |  |
| 12 | Promotion of product ATO | €/U | 92 | 2.4, 2.2.5, 6.1.1.1.2 |  |
| 13 | Production of product ATO | KU | 92 | 3.2.4, 3.3.1, 3.4.2.1, 3.5.1, 3.5.2, 3.5.3, 4.4.2, 6.5.2.2, 1.3.1 | voir 07, 12 |
| 14 | Quality of product ATO | % | 92 | 2.6, 3.2.2.1, 3.2.2.2, 3.2.2.3, 6.5.2.2 |  |
| 15 | Recycled Packaging for product ATO | (yes or no) | 92 | 2.6, 4.8.5, 6.1.1.1.1 |  |
| 21 | Selling price tariff of product AMR | €/U | 92 | 2.2.1, 2.2.2, 2.2.3, 2.2.6, 2.9.2, 6.4.2 |  |
| 22 | Rebate granted to supermarkets on the sale of product AMR | % | 92 | 2.2.1, 2.2.2, 2.2.5, 6.1.2.1 |  |
| 23 | Promotion of product AMR | €/U | 92 | 2.4, 2.2.5, 6.1.1.1.2 |  |
| 24 | Production of product AMR | KU | 92 | 3.2.4, 3.3.1, 3.4.2.1, 3.5.1, 3.5.2, 3.5.3, 4.4.2, 6.5.2.2, 1.3.1 | voir 07, 12 |
| 25 | Quality of product AMR | % | 92 | 2.6, 3.2.2.1, 3.2.2.2, 3.2.2.3, 6.5.2.2 |  |
| 26 | Recycled Packaging for product AMR | (yes or no) | 92 | 2.6, 4.8.5, 6.1.1.1.1 |  |
| 31 | Selling price of product BTO | €/U | 92 | 2.2.1, 2.2.2, 2.2.3, 2.2.6, 2.9.2, 6.4.2 |  |
| 32 | Promotion of product BTO | €/U | 92 | 2.4, 2.2.5, 6.1.1.1.2 |  |
| 33 | Production of product BTO | KU | 92 | 3.2.4, 3.3.1, 3.4.2.1, 3.5.1, 3.5.2, 3.5.3, 4.4.2, 6.5.2.2, 1.3.1 |  |
| 34 | Quality of product BTO | % | 92 | 2.6, 3.2.2.1, 3.2.2.2, 3.2.2.3, 6.5.2.2 |  |
| 35 | Recycled Packaging for product BTO | (yes or no) | 92 | 2.6, 4.8.5, 6.1.1.1.1 |  |
| 41 | Selling price tariff of product BMR | €/U | 93 | 2.2.1, 2.2.2, 2.2.3, 2.2.6, 2.9.2, 6.4.2 |  |
| 42 | Rebate granted to supermarkets on the sale of product BMR | % | 93 | 2.2.1, 2.2.2, 2.2.5, 6.1.2.1 |  |
| 43 | Promotion of product BMR | €/U | 93 | 2.4, 2.2.5, 6.1.1.1.2 |  |
| 44 | Production of product BMR | KU | 93 | 3.2.4, 3.3.1, 3.4.2.1, 3.5.1, 3.5.2, 3.5.3, 4.4.2, 6.5.2.2, 1.3.1 |  |
| 45 | Quality of product BMR | % | 93 | 2.6, 3.2.2.1, 3.2.2.2, 3.2.2.3, 6.5.2.2 |  |
| 46 | Recycled Packaging for product BMR | (yes or no) | 93 | 2.6, 4.8.5, 6.1.1.1.1 |  |
| 51 | Selling price of product CTO | €/U | 93 | 2.2.1, 2.2.2, 2.2.3, 2.2.6, 2.9.2, 6.4.2, 1.3.2.2, 3.3.1 | voir 07, 12 |
| 52 | Promotion of product CTO | €/U | 93 | 2.4, 2.2.5, 6.1.1.1.2, 1.3.2.2, 3.3.1 | voir 07, 12 |
| 53 | Production of product CTO | KU | 93 | 3.2.4, 3.3.1, 3.4.2.1, 3.5.1, 3.5.2, 3.5.3, 4.4.2, 6.5.2.2, 1.3.2.2, 1.3.1 | voir 07, 12 |
| 54 | Quality of product CTO | % | 93 | 2.6, 3.2.2.1, 3.2.2.2, 3.2.2.3, 6.5.2.2, 1.3.2.2, 3.3.1 | voir 07, 12 |
| 55 | Recycled Packaging for product CTO | (yes or no) | 93 | 2.6, 4.8.5, 6.1.1.1.1, 1.3.2.2, 3.3.1 | voir 07, 12 |
| 61 | Selling price of product CMR | €/U | 93 | 2.2.1, 2.2.2, 2.2.3, 2.2.6, 2.9.2, 6.4.2, 1.3.2.2, 3.3.1 |  |
| 62 | Rebate granted to supermarkets on the sale of product CMR | % | 93 | 2.2.1, 2.2.2, 2.2.5, 6.1.2.1, 1.3.2.2, 3.3.1 |  |
| 63 | Promotion of product CMR | €/U | 93 | 2.4, 2.2.5, 6.1.1.1.2, 1.3.2.2, 3.3.1 |  |
| 64 | Production of product CMR | KU | 93 | 3.2.4, 3.3.1, 3.4.2.1, 3.5.1, 3.5.2, 3.5.3, 4.4.2, 6.5.2.2, 1.3.2.2, 1.3.1 | voir 07, 12 |
| 65 | Quality of product CMR | % | 93 | 2.6, 3.2.2.1, 3.2.2.2, 3.2.2.3, 6.5.2.2, 1.3.2.2, 3.3.1 |  |
| 66 | Recycled Packaging for product CMR | (yes or no) | 93 | 2.6, 4.8.5, 6.1.1.1.1, 1.3.2.2, 3.3.1 |  |
| 71 | Number of sales representatives on the traditional network | U | 94 | 2.1.3, 2.1.3.1, 2.1.3.2, 2.1.3.5, 4.5.2, 6.1.1.3, 2.1.3.3 |  |
| 72 | Percentage of commission granted to the sales representatives of the traditional network | % | 94 | 2.1.2.2, 4.2.2, 6.1.1.3 |  |
| 73 | Code of the survey against payment wished for (from A to D) • | (Code Letters) | 94 | 7.2, 7.2.8, 7.2.6, 6.1.1.1.1 |  |
| 74 | Code of the survey against payment wished for (from E to G) | (Code Letters) | 94 | 7.2, 7.2.8, 7.2.6, 6.1.1.1.1 |  |
| 75 | Number of sales representatives on the supermarket network | U | 94 | 2.1.3, 2.1.3.1, 2.1.3.2, 2.1.3.5, 4.5.2, 6.1.1.3, 2.1.3.3 |  |
| 76 | Quarterly bonus granted to each sales representative of the supermarket network | € | 94 | 2.1.2.3, 4.2.2, 6.1.1.3 |  |
| 78 | Budget allocated advertising TO | K€ | 94 | 2.3, 2.8, 6.1.1.1.2 | voir 07, 12 |
| 79 | Budget allocated advertising MR | K€ | 94 | 2.3, 2.8, 6.1.1.1.2 | voir 07, 12 |
| 80 | Quantity of raw material N ordered per period | KU | 94 | 1.6.2, 3.2.3, 3.2.3.1, 3.2.3.2, 3.2.3.3, 3.2.3.4, 5.2.1.2, 6.4.3 | voir 07, 12 |
| 81 | Duration of the supply contract | periods (0 to 4) | 94 | 1.6.2, 3.2.3, 3.2.3.1, 3.2.3.2, 3.2.3.3, 3.2.3.4, 5.2.1.2, 6.4.3 | voir 07, 12 |
| 82 | Quantity of raw material S ordered per period | KU | 94 | 1.6.2, 3.2.3, 3.2.3.1, 3.2.3.2, 3.2.3.3, 3.2.3.4, 5.2.1.2, 6.4.3 | voir 07, 12 |
| 83 | Duration of the supply contract | periods (0 to 4) | 94 | 1.6.2, 3.2.3, 3.2.3.1, 3.2.3.2, 3.2.3.3, 3.2.3.4, 5.2.1.2, 6.4.3 | voir 07, 12 |
| 86 | Signature of the maintenance contract for the period | (yes or no) | 94 | 3.4.3.1, 3.4.3.2, 6.1.1.1.1 | voir 07, 12 |
| 87 | Water and Solvent Recycling Budget | K€ | 94 | 3.1, 4.8.5 | voir 07, 12 |
| 88 | Budget for Suitable Adjustments | K€ | 94 | 3.1, 4.8.5 | voir 07, 12 |
| 89 | Number of M1 machines operational | U | 94 | 3.3.1, 3.4.2.3, 3.5.1, 3.5.3, 4.4.1 | voir 07, 12 |
| 90 | Number of M2 machines operational | U | 94 | 3.3.1, 3.4.2.3, 3.5.1, 3.5.3, 4.4.1 | voir 07, 12 |
| 91 | Number of original M1 machines on sale | U | 94 | 3.4.4, 3.4.5, 6.2.1.1, 6.4.1 | voir 07, 12 |
| 92 | Number of machines M1 bought | U | 95 | 3.3.1, 3.4.2.2, 6.2.1.1, 6.4.3 | voir 07, 12 |
| 93 | Number of machines M2 bought | U | 95 | 3.3.1, 3.4.2.2, 6.2.1.1, 6.4.3 | voir 07, 12 |
| 94 | Number of blue collars hired or laid off | U | 95 | 3.3.2.2.1, 3.3.2.2.2, 3.3.2.2.3, 3.5.1, 4.4.1 | voir 07, 12 |
| 95 | Variation of the buying power | % | 95 | 1.6.3, 4.2.1, 4.6, 6.1.1.3 | voir 07, 12 |
| 96 | Research and Development | K€ | 95 | 1.3.2.2, 3.3.1, 4.8.6 | voir 07, 12 |
| 97 | Amount of the long term loan taken out | K€ | 95 | 5.2.2.1.1, 5.2.2.1.2, 5.2.2.1.4, 5.2.2.3 | voir 07, 12 |
| 98 | Duration of the long term loan taken out | periods (0 to 8) | 95 | 5.2.2.1.1, 5.2.2.1.2, 5.2.2.1.4, 5.2.2.3 | voir 07, 12 |
| 101 | Social effort | % | 95 | 4.3.1, 4.3.2, 4.8.5, 6.1.1.3 | voir 07, 12 |
| 102 | Amount of the short term loan taken out | K€ | 95 | 5.2.2.2.2, 5.2.2.2.3, 5.2.2.3, 5.4 | voir 07, 12 |
| 103 | Bill of exchange (draft) discounted by the bank | K€ | 95 | 5.2.2.2.1, 5.2.2, 6.4.2 | voir 07, 12 |
| 104 | Rate of commercial discount granted to customers paying immediately | % | 95 | 5.2.1.3, 6.4.2 | voir 07, 12 |
| 105 | Global amount of dividends distributed | K€ | 95 | 5.1.1.1.4, 6.2.2.1.3 | voir 07, 12 |
| 106 | Early repayment of the last L.T. loan taken out | (yes or no) | 95 | 5.2.2.1.3, 5.2.2.1.4 | voir 07, 12 |
| 107 | Number of new shares on offer | KU | 95 | 5.2.3.1, 5.2.3.2, 5.2.3.3.1, 5.2.3.3.2, 5.2.3.3.3 | voir 07, 12 |
| 108 | Issue price proposed for one share | €./share | 95 | 5.2.3.1, 5.2.3.2, 5.2.3.3.1, 5.2.3.3.2, 5.2.3.3.3 | voir 07, 12 |
| 121 | Pre-tax sales planned for the following period | K€ | 96 | 5.2.2.3.3 |  |
| 122 | Result planned for the following period | K€ | 96 | 5.2.2.3.3 | voir 07, 12 |
| 123 | Total Collections planned for the following period | K€ | 96 | 5.2.2.3.3, 5.2.2.3.4, 5.3.1, 6.3 | voir 07, 12 |
| 124 | Total disbursements planned for the following period | K€ | 96 | 5.2.2.3.3, 5.2.2.3.4, 5.3.1, 6.3 | voir 07, 12 |
| 131 | Number of shares of firm 1 bought or sold | U | 96 | 5.3.2.1, 5.3.2.2, 5.3.2.3, 7.4 | voir 07, 12 |
| 132 | Number of shares of firm 2 bought or sold | U | 96 | 5.3.2.1, 5.3.2.2, 5.3.2.3, 7.4 | voir 07, 12 |
| 133 | Number of shares of firm 3 bought or sold | U | 96 | 5.3.2.1, 5.3.2.2, 5.3.2.3, 7.4 | voir 07, 12 |
| 134 | Number of shares of firm 4 bought or sold | U | 96 | 5.3.2.1, 5.3.2.2, 5.3.2.3, 7.4 | voir 07, 12 |
| 135 | Number of shares of firm 5 bought or sold | U | 96 | 5.3.2.1, 5.3.2.2, 5.3.2.3, 7.4 | voir 07, 12 |

## Sommaire détaillé

Les 287 signets indiquent les pages de début. Les titres de chapitres intermédiaires sont aussi conservés. Les relations aux décisions sont documentaires. Une absence dans la colonne n’exclut aucun effet indirect.

| Fichier | p. | Signet original | D liées | Autres § cités |
| --- | --- | --- | --- | --- |
| 02 | 4 | Introduction |  |  |
| 02 | 7 | Table of content |  |  |
| 02 | 11 | Chapter 1 The company, its products, its markets |  |  |
| 02 | 11 | 1.1. General situation of the company |  | 6.4 |
| 02 | 11 | 1.2. The current market: product A |  |  |
| 02 | 11 | 1.2.1. Characteristics of product A |  | 3.3.1 |
| 02 | 12 | 1.2.2. Current market of product A |  |  |
| 02 | 12 | 1.2.2.1. Seasonality of product A |  |  |
| 02 | 12 | 1.2.2.2. Advertising and promotion |  | 2.3, 2.4 |
| 02 | 12 | 1.3. The development prospects of the company | 13, 24, 33, 44, 51, 52, 53, 54, 55, 61, 62, 63, 64, 65, 66, 96 |  |
| 02 | 12 | 1.3.1. Development prospects of the supermarket network | 13, 24, 33, 44, 53, 64 |  |
| 02 | 13 | 1.3.2. Launch prospects of new products | 51, 52, 53, 54, 55, 61, 62, 63, 64, 65, 66, 96 |  |
| 02 | 13 | 1.3.2.1. Product B |  | 3.3.1 |
| 02 | 13 | 1.3.2.2. Product C | 51, 52, 53, 54, 55, 61, 62, 63, 64, 65, 66, 96 | 3.3.1 |
| 02 | 13 | 1.3.3. Potential of products A, B and C according to the distribution network |  | 7.2.7 |
| 02 | 14 | 1.4. Foreign Competition |  | 7.1 |
| 02 | 14 | 1.5. Other sales prospects |  |  |
| 02 | 14 | 1.5.1. Clearance sales |  | 3.2.2.3 |
| 02 | 15 | 1.5.2. Selling under contract |  |  |
| 02 | 15 | 1.6. The general economic environment | 80, 81, 82, 83, 95 | 4.8 |
| 02 | 15 | 1.6.1. General Price index |  |  |
| 02 | 15 | 1.6.2. Raw material prices | 80, 81, 82, 83 | 3.2.3 |
| 02 | 16 | 1.6.3. Wage index of the company | 95 | 4.2 |
| 02 | 16 | 1.6.4. Information relating to the competition |  | 7.1, 7.2 |
| 02 | 18 | Chapter 2 Marketing: sales force, pricing, advertising, promotion, product differentiation, market surveys |  |  |
| 02 | 18 | 2.1. Sales force | 71, 72, 75, 76 |  |
| 02 | 18 | 2.1.1. Composition |  |  |
| 02 | 18 | 2.1.2. Wages | 72, 76 | 4.5.2, 7.2.1, 4.3.1 |
| 02 | 18 | 2.1.2.1. Executives and secretaries |  |  |
| 02 | 18 | 2.1.2.2. Wages of the sales representatives of the TO channel (Decision n 72) | 72 |  |
| 02 | 19 | 2.1.2.3. Wages of the sales representatives of the MR channel (Decision n 76) | 76 |  |
| 02 | 19 | 2.1.3. Sales force management (Decisions n 71 and 75) | 71, 75 |  |
| 02 | 19 | 2.1.3.1. Hiring | 71, 75 |  |
| 02 | 19 | 2.1.3.2. Lay offs | 71, 75 | 4.5.2, 4.6 |
| 02 | 19 | 2.1.3.3. Transfer from one distribution network to the other | 71, 75 |  |
| 02 | 20 | 2.1.3.4. Retirement |  |  |
| 02 | 20 | 2.1.3.5. Implementation of decisions relating to the sales force | 71, 75 |  |
| 02 | 20 | 2.1.4. Traveling and mission expenses |  |  |
| 02 | 20 | 2.1.4.1. Traveling expenses (mileage allowance) |  |  |
| 02 | 20 | 2.1.4.2. Mission expenses (daily allowance) |  |  |
| 02 | 20 | 2.2. Pricing (Decisions n 11, 21, 31, 41, 51 and 61) - Discounts (Decisions n 22, 42 and 62) - Sale refusal | 11, 12, 21, 22, 23, 31, 32, 41, 42, 43, 51, 52, 61, 62, 63 |  |
| 02 | 20 | 2.2.1. Pricing. Discounts | 11, 21, 22, 31, 41, 42, 51, 61, 62 | 2.2.2, 7.1 |
| 02 | 21 | 2.2.2. Rebates | 11, 21, 22, 31, 41, 42, 51, 61, 62 |  |
| 02 | 21 | 2.2.3. Sale refusal. Manufacturing Obligation | 11, 21, 31, 41, 51, 61 |  |
| 02 | 21 | 2.2.4. Margins observed at resale |  |  |
| 02 | 21 | 2.2.5. Resale below cost. Threshold. Net-net price. Legal aspects | 12, 22, 23, 32, 42, 43, 52, 62, 63 |  |
| 02 | 21 | 2.2.6. Persistence and price elasticity. Pricing and image policy | 11, 21, 31, 41, 51, 61 |  |
| 02 | 22 | 2.3. Advertising (Decision n 78) | 78, 79 |  |
| 02 | 22 | 2.3.1. Persistence and elasticity |  |  |
| 02 | 22 | 2.4. Promotion (Decisions n 12, 23, 32, 43, 52, and 63) | 12, 23, 32, 43, 52, 63 |  |
| 02 | 22 | 2.4.1. Customer rebates |  |  |
| 02 | 22 | 2.4.2. Distributor discounts |  |  |
| 02 | 22 | 2.4.3. Rebate on persistence and price elasticity |  |  |
| 02 | 23 | 2.5. Sales during launch periods |  |  |
| 02 | 23 | 2.6. Product differentiations. Quality. Recycling Packaging. | 14, 15, 25, 26, 34, 35, 45, 46, 54, 55, 65, 66 | 3.2.2, 6.1.1.1.1 |
| 02 | 23 | 2.6.1. Quality of persistence and price elasticity |  |  |
| 02 | 24 | 2.7. Market surveys |  |  |
| 02 | 24 | 2.8. Image of your company and its products | 78, 79 |  |
| 02 | 24 | 2.9. Nature of products sold. Product to product and channel to channel reports | 11, 21, 31, 41, 51, 61 |  |
| 02 | 24 | 2.9.1. Nature of product sold |  |  |
| 02 | 24 | 2.9.2. Product to product and channel to channel reports | 11, 21, 31, 41, 51, 61 |  |
| 02 | 27 | Chapter 3 Purchases, manufacturing |  |  |
| 02 | 27 | 3.1. Current Challenges in Textile Production: Towards Sustainable and Responsible Production | 87, 88 |  |
| 02 | 27 | 3.2. Raw Materials | 13, 14, 24, 25, 33, 34, 44, 45, 53, 54, 64, 65, 80, 81, 82, 83 |  |
| 02 | 27 | 3.2.1. Raw material N and raw material S |  |  |
| 02 | 27 | 3.2.2. Use of raw materials. Product quality | 14, 25, 34, 45, 54, 65 |  |
| 02 | 27 | 3.2.2.1. Combination of N and S (Decisions n 14, 25, 34, 45, 54 and 65) | 14, 25, 34, 45, 54, 65 |  |
| 02 | 27 | 3.2.2.2. Quality change (Decisions n 14, 25, 34, 45, 54 and 65) | 14, 25, 34, 45, 54, 65 |  |
| 02 | 28 | 3.2.2.3. Clearance sales kick off: selling price of articles on sale | 14, 25, 34, 45, 54, 65 |  |
| 02 | 28 | 3.2.3. Raw material order (Decisions n 79, 80, 81 and 82) | 80, 81, 82, 83 |  |
| 02 | 28 | 3.2.3.1. Quarterly orders (quarterly contracts) | 80, 81, 82, 83 |  |
| 02 | 28 | 3.2.3.2. Multi-quarterly contracts | 80, 81, 82, 83 |  |
| 02 | 29 | 3.2.3.3. Breach of supplying contracts | 80, 81, 82, 83 |  |
| 02 | 29 | 3.2.3.4. Stock depletion of raw material N or S – Spot purchases | 80, 81, 82, 83 |  |
| 02 | 29 | 3.2.4. Quantities of raw materials necessary for production of A, B, C | 13, 24, 33, 44, 53, 64 |  |
| 02 | 29 | 3.3. Production: Technical process and production staff | 13, 24, 33, 44, 51, 52, 53, 54, 55, 61, 62, 63, 64, 65, 66, 89, 90, 92, 93, 94, 96 |  |
| 02 | 29 | 3.3.1. Technical process | 13, 24, 33, 44, 51, 52, 53, 54, 55, 61, 62, 63, 64, 65, 66, 89, 90, 92, 93, 96 | 3.4.4, 3.3.2.2 |
| 02 | 30 | 3.3.2. Production Staff | 94 |  |
| 02 | 30 | 3.3.2.1. Permanent staff – Seasonal staff - Permanent workers in temporary unemployment (cf. § 3.5) |  | 4.2.2.2, 4.7 |
| 02 | 31 | 3.3.2.2. Management of permanent workers | 94 |  |
| 02 | 31 | 3.3.2.2.1. Hiring (Decision n 94) | 94 |  |
| 02 | 31 | 3.3.2.2.2. Retirement | 94 |  |
| 02 | 31 | 3.3.2.2.3. Lay offs (Decision N 94) | 94 | 4.6 |
| 02 | 32 | 3.4. Production capacity | 13, 24, 33, 44, 53, 64, 86, 89, 90, 91, 92, 93 |  |
| 02 | 32 | 3.4.1. Determination of the factory production capacity |  |  |
| 02 | 32 | 3.4.1.1. Maximum theoretical capacity excluding overtime |  | 3.4.3 |
| 02 | 32 | 3.4.1.2. Maximum real capacity excluding overtime |  | 4.5 |
| 02 | 32 | 3.4.2. Increase of the production capacity | 13, 24, 33, 44, 53, 64, 89, 90, 92, 93 |  |
| 02 | 32 | 3.4.2.1. Overtime – Maximum overtime capacity (cf. § 4.4.2) | 13, 24, 33, 44, 53, 64 |  |
| 02 | 33 | 3.4.2.1.1. Overtime planning |  | 3.5 |
| 02 | 33 | 3.4.2.1.2. Compensation of absenteeism with overtime |  |  |
| 02 | 33 | 3.4.2.2. Acquisition of new production lines (Decisions n 89 and 90) | 92, 93 |  |
| 02 | 33 | 3.4.2.3. Service order launch of the machines in case of partial running of the equipment | 89, 90 | 3.4.3 |
| 02 | 33 | 3.4.3. Production capacity reduction - Maintenance | 86 |  |
| 02 | 34 | 3.4.3.1. Equipment wear and tear over one period | 86 |  |
| 02 | 34 | 3.4.3.1.1. Operational machines M1 and M2 |  |  |
| 02 | 34 | 3.4.3.1.2. Inactive machines M1 and M2 |  |  |
| 02 | 34 | 3.4.3.2. Maintenance (Decision n 86) | 86 |  |
| 02 | 34 | 3.4.4. Transfer of original M1 machines (Decision n 91). Payment of the selling price. Suspension of activity of the sold machines. VAT regime on transfer | 91 | 6.1.2.3.2, 6.1.1.5.2 |
| 02 | 35 | 3.4.5. Status of M1 Machines in Period 0 | 91 | 6.2.1.1, 3.4.3.1 |
| 02 | 35 | 3.5. Determination of the production target | 13, 24, 33, 44, 53, 64, 89, 90, 94 |  |
| 02 | 35 | 3.5.1. Operating machines (Decisions n 86 and 87). Staff available – Operational staff (cf. § 3.3.2.1& 4.4.1) | 13, 24, 33, 44, 53, 64, 89, 90, 94 | 4.7 |
| 02 | 36 | 3.5.2. Theoretical production capacity. Real production capacity. (cf. § 3.4.1) | 13, 24, 33, 44, 53, 64 | 3.4.3 |
| 02 | 36 | 3.5.3. Production decision (Decisions n 13, 24, 33, 44, 53 and 64) Real production - Capacity overrun | 13, 24, 33, 44, 53, 64, 89, 90 |  |
| 02 | 39 | Chapter 4 Personnel and human resources management |  |  |
| 02 | 39 | 4.1. Company staff: Permanent staff, and seasonal staff |  |  |
| 02 | 39 | 4.1.1. Permanent company staff |  | 2.1.1, 3.3.2, 2.1.3, 3.3.2.2, 7.2.6, 3.3.2.2.2, 3.4.1, 4.4.1.2, 3.4.2.1, 4.4.2 |
| 02 | 39 | 4.1.2. Seasonal staff and part time workers |  | 3.4.1 |
| 02 | 40 | 4.2. Payment of the staff employed by the company | 72, 76, 95 | 2.1.2 |
| 02 | 40 | 4.2.1. Evolution of the purchasing power (Decision n 95) – Wage index of the company | 95 | 4.5, 4.6 |
| 02 | 40 | 4.2.2. Payment of the Staff | 72, 76 |  |
| 02 | 40 | 4.2.2.1. Sales Department (cf. § 2.1.2) |  | 2.1.2.2, 2.1.2.3 |
| 02 | 40 | 4.2.2.2. Production Department (cf. § 3.3.2 and § 4.4) |  | 4.4 |
| 02 | 41 | 4.2.2.3. Administrative Department |  |  |
| 02 | 41 | 4.3. Social security charges | 101 |  |
| 02 | 41 | 4.3.1. Social security contributions | 101 |  |
| 02 | 41 | 4.3.2. Social effort (Decision n 101) | 101 |  |
| 02 | 41 | 4.4. Personnel expenses | 13, 24, 33, 44, 53, 64, 89, 90, 94 |  |
| 02 | 41 | 4.4.1. Personnel: Permanent staff, seasonal and part time staff, temporary unemployment (cf. § 3.3.2.1) | 89, 90, 94 |  |
| 02 | 41 | 4.4.1.1. Cost of seasonal or part time staff (cf. also supra § 4.1.2) |  |  |
| 02 | 41 | 4.4.1.2. Cost of temporary unemployment |  |  |
| 02 | 42 | 4.4.2. Cost of overtime (cf. § 3.4.2.1) | 13, 24, 33, 44, 53, 64 |  |
| 02 | 42 | 4.5. Absenteeism and behavior at the workplace | 71, 75 |  |
| 02 | 42 | 4.5.1. Personnel |  | 4.8 |
| 02 | 42 | 4.5.2. Sales representatives | 71, 75 |  |
| 02 | 42 | 4.6. Strikes | 95 |  |
| 02 | 43 | 4.7. Paid vacation |  |  |
| 02 | 43 | 4.8. Social indexes | 15, 26, 35, 46, 55, 66, 87, 88, 96, 101 |  |
| 02 | 43 | 4.8.1. General indexes |  |  |
| 02 | 43 | 4.8.2. Indexes of the Production Department |  |  |
| 02 | 43 | 4.8.3. Indexes of the Sales Department |  |  |
| 02 | 43 | 4.8.4. Published indexes |  | 7.1, 7.2 |
| 02 | 44 | 4.8.5. Corporate Social Responsibility (CSR) Indicator | 15, 26, 35, 46, 55, 66, 87, 88, 101 |  |
| 02 | 44 | 4.8.6. Research and Development (R&D) Indicator | 96 |  |
| 03 | 46 | Chapter 5 Finance |  |  |
| 03 | 46 | 5.1. Presentation of the financial environment of the company | 105 |  |
| 03 | 46 | 5.1.1. Stock market | 105 | 5.3.2.1 |
| 03 | 46 | 5.1.1.1. The registered share capital and the shares | 105 |  |
| 03 | 46 | 5.1.1.1.1. The registered share capital |  |  |
| 03 | 46 | 5.1.1.1.2. Stock market value of shares |  | 5.3.2.2 |
| 03 | 46 | 5.1.1.1.3. Stock market performance index |  |  |
| 03 | 46 | 5.1.1.1.4. Dividends (Decision n 105) | 105 |  |
| 03 | 47 | 5.1.1.2. Stock exchange and financial market |  | 5.3.2, 5.2.3 |
| 03 | 47 | 5.1.2. Banks |  |  |
| 03 | 47 | 5.2. The company resources | 80, 81, 82, 83, 97, 98, 102, 103, 104, 106, 107, 108, 121, 122, 123, 124 |  |
| 03 | 47 | 5.2.1. The management of working capital | 80, 81, 82, 83, 104 |  |
| 03 | 47 | 5.2.1.1. Inventory management |  |  |
| 03 | 48 | 5.2.1.2. Management of supplier accounts | 80, 81, 82, 83 |  |
| 03 | 48 | 5.2.1.3. Customer account management - Commercial discount for immediate payment (Decision n 104) | 104 |  |
| 03 | 48 | 5.2.2. Bank loans and assistance | 97, 98, 102, 103, 106, 121, 122, 123, 124 |  |
| 03 | 48 | 5.2.2.1. Long term loans | 97, 98, 106 |  |
| 03 | 48 | 5.2.2.1.1. Principle | 97, 98 | 5.2.2.1.3 |
| 03 | 49 | 5.2.2.1.2. Mechanism (Decisions n 93 and 94) and accounting effects | 97, 98 |  |
| 03 | 49 | 5.2.2.1.3. Early repayment (Decision n 106) | 106 | 5.2.3 |
| 03 | 49 | 5.2.2.1.4. Limitation of the number of simultaneous long term loans | 97, 98, 106 | 5.2.2.1.1 |
| 03 | 49 | 5.2.2.2. Short term banking assistance | 102, 103 |  |
| 03 | 49 | 5.2.2.2.1. Mobilization of debts (Bank discount: Decision n 103) - Discount rate | 103 | 5.2.2.3 |
| 03 | 50 | 5.2.2.2.2. Short term loan (Decision n 102) | 102 |  |
| 03 | 50 | 5.2.2.2.3. Overdraft - Overdraft rate | 102 | 5.4 |
| 03 | 50 | 5.2.2.3. Adjustment of the interest rates on short and long term loans by the FIN007 rating agency of banking risks | 97, 98, 102, 121, 122, 123, 124 |  |
| 03 | 50 | 5.2.2.3.1. R1 « Balance Sheet Structure » ratio |  |  |
| 03 | 50 | 5.2.2.3.2. R2 « Circulation of Finished Goods Stock » ratio |  |  |
| 03 | 50 | 5.2.2.3.3. « Forecast Quality» ratio | 121, 122, 123, 124 |  |
| 03 | 51 | 5.2.2.3.4. Establishment of the memo by the FIN007 agency. Value of the customized bonus / premium. | 123, 124 |  |
| 03 | 51 | 5.2.3. Capital increase (Decisions n 101 and 102) | 107, 108 |  |
| 03 | 51 | 5.2.3.1. General principle of capital increase | 107, 108 |  |
| 03 | 52 | 5.2.3.2. Procedure | 107, 108 |  |
| 03 | 52 | 5.2.3.3. Accounting effects of capital increase | 107, 108 |  |
| 03 | 52 | 5.2.3.3.1. Issuing costs | 107, 108 |  |
| 03 | 52 | 5.2.3.3.2. Registered share capital and share premium | 107, 108 |  |
| 03 | 52 | 5.2.3.3.3. Subscription rights | 107, 108 |  |
| 03 | 52 | 5.2.3.4. Stock purchased by public authorities (cf. § 5.4) |  |  |
| 03 | 53 | 5.3. The company investments | 123, 124, 131, 132, 133, 134, 135 |  |
| 03 | 53 | 5.3.1. The short term investments: the short-term receipts | 123, 124 | 5.2.2.3.3 |
| 03 | 53 | 5.3.2. Buying stock by trading on the Stock exchange – Stock market transactions (Decisions n 108 to 112) | 131, 132, 133, 134, 135 |  |
| 03 | 53 | 5.3.2.1. General principle of stock exchange transactions. Declaration of exceeding threshold. Execution limit of the orders. Prohibition of self-control. | 131, 132, 133, 134, 135 |  |
| 03 | 54 | 5.3.2.2. Placing purchase and sale orders | 131, 132, 133, 134, 135 |  |
| 03 | 54 | 5.3.2.3. Accounting effects of stock market transactions | 131, 132, 133, 134, 135 |  |
| 03 | 54 | 5.3.2.3.1. Purchase of shares |  |  |
| 03 | 54 | 5.3.2.3.2. Reassessment of the shares held in the portfolio |  |  |
| 03 | 54 | 5.3.2.3.3. Resale of shares |  |  |
| 03 | 55 | 5.4. Suspension of payment - Company bankruptcy | 102 | 5.2.2.2.3 |
| 03 | 57 | Chapter 6 Accounting |  |  |
| 03 | 57 | 6.1. Income statement | 12, 15, 22, 23, 26, 32, 35, 42, 43, 46, 52, 55, 62, 63, 66, 71, 72, 73, 74, 75, 76, 78, 79, 86, 95, 101 |  |
| 03 | 57 | 6.1.1. Expense accounts | 12, 15, 23, 26, 32, 35, 43, 46, 52, 55, 63, 66, 71, 72, 73, 74, 75, 76, 78, 79, 86, 95, 101 |  |
| 03 | 57 | 6.1.1.1. “OTHER EXPENSES” account | 12, 15, 23, 26, 32, 35, 43, 46, 52, 55, 63, 66, 73, 74, 78, 79, 86 |  |
| 03 | 57 | 6.1.1.1.1. “EXTERNAL TECHNICAL SERVICES” | 15, 26, 35, 46, 55, 66, 73, 74, 86 | 7.2, 3.4.3, 6.4.1 |
| 03 | 57 | 6.1.1.1.2. “EXTERNAL ADMINISTRATIVE SERVICES” | 12, 23, 32, 43, 52, 63, 78, 79 | 2.3, 2.4, 2.1.4.2, 2.1.3.1, 3.3.2.2.1, 6.4.1 |
| 03 | 58 | 6.1.1.1.3. “TRANSPORT AND TRAVELING” |  | 2.1.4.1, 6.4.1 |
| 03 | 58 | 6.1.1.2. “TAXES AND DUTIES” account |  |  |
| 03 | 58 | 6.1.1.3. “COMPANY PERSONNEL EXPENSES” account - Allocation of paid vacation | 71, 72, 75, 76, 95, 101 |  |
| 03 | 58 | 6.1.1.3.1. “WAGES AND SALARIES” |  | 2.1.2.2, 4.2.1, 2.1.2.3, 2.1.2.1, 2.1.3.1, 4.2.2.2, 4.2.2.3, 3.3.2.2, 2.1.3.2 |
| 03 | 59 | 6.1.1.3.2. “WELFARE COSTS” |  | 4.3.1, 4.3.2 |
| 03 | 59 | 6.1.1.3.3. “ALLOCATION TO PROVISIONS FOR PAID VACATION” |  |  |
| 03 | 59 | 6.1.1.3.4. “RECOVERY OF PROVISIONS FOR PAID VACATION” |  | 4.7 |
| 03 | 60 | 6.1.1.3.5. Recording the balance allocation-recovery in the balance sheet |  |  |
| 03 | 60 | 6.1.1.4. “FINANCIAL EXPENSES” account |  | 5.2.1.3, 5.2.2.2.1, 5.2.2.1.3 |
| 03 | 60 | 6.1.1.5. “EXCEPTIONAL EXPENSES” accounts |  |  |
| 03 | 60 | 6.1.1.5.1. “EXCEPTIONAL EXPENSES ON ADMINISTRATION OPERATIONS” |  |  |
| 03 | 61 | 6.1.1.5.2. “EXCEPTIONAL EXPENSES ON FINANCIAL TRANSACTIONS” |  | 5.3.2.3, 5.2.3.3 |
| 03 | 61 | 6.1.1.5.3. “TAX ON CORPORATE GAINS OR RECOVERY OF THE PROVISION FOR TAXES” |  | 6.1.2.3.3 |
| 03 | 61 | 6.1.2. Revenue accounts | 22, 42, 62 |  |
| 03 | 61 | 6.1.2.1. “REVENUE” account | 22, 42, 62 | 2.2, 3.2.2.3 |
| 03 | 61 | 6.1.2.2. “FINANCIAL REVENUES” account |  | 5.1.1.1.3, 6.1.2.3.2, 6.2.1.2, 5.3.1 |
| 03 | 62 | 6.1.2.3. “EXCEPTIONAL REVENUES” accounts |  |  |
| 03 | 62 | 6.1.2.3.1. “EXCEPTIONAL REVENUES ON ADMINISTRATIVE OPERATIONS” |  |  |
| 03 | 62 | 6.1.2.3.2. “EXCEPTIONAL REVENUES ON FINANCIAL OPERATIONS” |  |  |
| 03 | 62 | 6.1.2.3.3. “RECOVERY OF THE PROVISIONS FOR TAX ON PROFITS” |  | 6.1.1.5.3 |
| 03 | 62 | 6.2. Balance sheet | 91, 92, 93, 105 |  |
| 03 | 62 | 6.2.1. Assets | 91, 92, 93 |  |
| 03 | 62 | 6.2.1.1. “TANGIBLE ASSETS” account. Depreciation | 91, 92, 93 |  |
| 03 | 63 | 6.2.1.2. “FINANCIAL ASSETS” accounts |  | 5.3.2.3 |
| 03 | 63 | 6.2.1.3. Inventory account |  |  |
| 03 | 63 | 6.2.1.4. Debt account |  |  |
| 03 | 63 | 6.2.1.4.1. “CUSTOMER DEBTS AND RELATED ACCOUNTS” |  | 5.2.2.2.1, 5.2.1.3, 3.2.2.3 |
| 03 | 63 | 6.2.1.4.2. “ADVANCES ON PAID VACATION” (cf. § 6.1.1.3) |  |  |
| 03 | 63 | 6.2.1.4.3. “MISCELLANEOUS DEBT” |  | 6.4.3 |
| 03 | 63 | 6.2.1.5. “EQUITY ASSETS” account |  | 5.3.1 |
| 03 | 63 | 6.2.2. Liabilities | 105 |  |
| 03 | 63 | 6.2.2.1. Equity capital accounts | 105 |  |
| 03 | 64 | 6.2.2.1.1. “CAPITAL” |  | 5.1.1.1.1, 5.2.3.3.2 |
| 03 | 64 | 6.2.2.1.2. “SHARE PREMIEUM” |  | 5.2.3.3.2 |
| 03 | 64 | 6.2.2.1.3. “RESERVES” | 105 | 5.1.1.1.4 |
| 03 | 64 | 6.2.2.1.4. “RESERVE OF REASSESSMENT OF FINANCIAL ASSETS” |  | 5.3.2.3 |
| 03 | 64 | 6.2.2.1.5. “RESULT OF THE PERIOD” |  | 6.1.1.5.3, 6.2.2.1.3 |
| 03 | 64 | 6.2.2.2. Bank indebtedness accounts |  |  |
| 03 | 64 | 6.2.2.2.1. “LONG TERM LOANS” |  | 5.2.2.1 |
| 03 | 64 | 6.2.2.2.2. “SHORT TERM LOANS AND OVERDRAFTS” |  | 5.2.2.2.2, 5.2.2.2.3 |
| 03 | 64 | 6.2.2.3. “SUPPLIER, FISCAL AND SOCIAL DEBTS” account |  |  |
| 03 | 64 | 6.2.2.3.1. “SUPPLIER DEBTS” account |  |  |
| 03 | 64 | 6.2.2.3.2. “FISCAL AND SOCIAL DEBTS” account |  |  |
| 03 | 64 | 6.2.2.3.2.1. The “VAT” account (Fiscal debts) |  | 6.4.2 |
| 03 | 65 | 6.2.2.3.2.2. “PROVISIONS FOR PAID VACATION” account (Social debts) |  | 6.1.1.3 |
| 03 | 65 | 6.3. Cash flow | 123, 124 | 5.1 |
| 03 | 65 | 6.4. Rules of disbursement and VAT (Value Added Tax) recovery | 11, 21, 31, 41, 51, 61, 80, 81, 82, 83, 91, 92, 93, 103, 104 |  |
| 03 | 65 | 6.4.1. VAT in the game | 91 |  |
| 03 | 65 | 6.4.2. Disbursement of VAT on sales | 11, 21, 31, 41, 51, 61, 103, 104 | 6.2.2.3.2.1, 6.1.1.5.1 |
| 03 | 66 | 6.4.3. Recovery of the VAT on purchases (cf. § 6.2.1.4.3) | 80, 81, 82, 83, 92, 93 | 6.2.1.4.3 |
| 03 | 66 | 6.5. Cost accounting. Detailed analysis of certain accounts | 13, 14, 24, 25, 33, 34, 44, 45, 53, 54, 64, 65 |  |
| 03 | 66 | 6.5.1. Hyper accounting |  | 4.7 |
| 03 | 68 | 6.5.2. Detail of certain accounts | 13, 14, 24, 25, 33, 34, 44, 45, 53, 54, 64, 65 |  |
| 03 | 68 | 6.5.2.1. Cost accounting screens |  |  |
| 03 | 68 | 6.5.2.2. Inventory valuation | 13, 14, 24, 25, 33, 34, 44, 45, 53, 54, 64, 65 |  |
| 03 | 69 | 6.5.2.3. Production costs, commercial costs, administrative expenses |  |  |
| 03 | 69 | 6.5.2.4. Other expenses |  | 6.1.1.1 |
| 03 | 70 | 6.5.2.5. Other commercial expenses |  | 6.1.1.1.3, 6.1.1.1.2 |
| 03 | 71 | 6.5.2.6. Other direct production costs |  | 6.1.1.1.1, 6.1.1.1.2 |
| 03 | 71 | 6.5.2.7. Other administrative expenses |  | 6.1.1.1.1, 6.1.1.1.2, 6.2.1.1, 6.1.1.1.3 |
| 03 | 71 | 6.5.2.8. Financial expenses |  |  |
| 03 | 71 | 6.5.3. Referenced accounts |  |  |
| 03 | 71 | 6.5.4. Spreadsheet output |  |  |
| 03 | 71 | 6.5.5. Division of fixed expenses in cost accounting |  |  |
| 03 | 72 | 6.5.6. Calculation of the break-even points |  |  |
| 03 | 74 | Chapter 7 Information on the competition |  |  |
| 03 | 74 | 7.1. Free general information |  |  |
| 03 | 74 | 7.2. Coded surveys in return of payment (Decisions n 73 and 74) | 73, 74 |  |
| 03 | 74 | 7.2.1. Sales force and wages of salespeople (survey A) |  |  |
| 03 | 74 | 7.2.2. Quality of the products (survey B) |  |  |
| 03 | 74 | 7.2.3. Brand monitoring (survey C) |  |  |
| 03 | 75 | 7.2.4. Study of relative importance of the variables of marketing mix (survey D) |  |  |
| 03 | 75 | 7.2.5. Survey of the positioning (survey E) |  |  |
| 03 | 75 | 7.2.6. Survey and intervention on productivity (survey F) | 73, 74 |  |
| 03 | 75 | 7.2.7. Market shares, stock depletion, real market, potential market (survey G) |  |  |
| 03 | 75 | 7.2.8. Order of coded surveys | 73, 74 |  |
| 03 | 76 | 7.3. The balance sheet department. Communication of the yearly balance sheets and the income statements of all the firms |  |  |
| 03 | 76 | 7.4. Stock market information | 131, 132, 133, 134, 135 | 5.1.1.1.3 |
| 04 | 78 | Appendix |  |  |
| 04 | 78 | Appendix 1 : Figures of period – 3 |  |  |
| 04 | 81 | Appendix 2 : Synthetic chart of the time lags between a decision and its completion |  |  |
| 04 | 82 | Legend |  |  |
| 04 | 83 | Appendix 3 : Calculation of the Cash Flows of Period Q (Period 0) |  |  |
| 04 | 86 | Historical record of the firm (period -3 to 0) |  |  |
| 04 | 86 | Memo on the economic situation |  |  |
| 04 | 87 | Memo on the economic situation Period -3 |  |  |
| 04 | 88 | Memo on the economic situation Period -2 |  |  |
| 04 | 89 | Memo on the economic situation Period -1 |  |  |
| 04 | 90 | Memo on the economic situation Period 0 |  |  |
| 04 | 91 | Model of decision sheets |  |  |
| 04 | 97 | Past decisions (periods -3 to 0) |  |  |
| 05 | 100 | Results (periods -3 to 0) |  |  |
| 05 | 101 | Results of Period -3 |  |  |
| 05 | 110 | Results of Period -2 |  |  |
| 05 | 119 | Results of Period -1 |  |  |
| 05 | 128 | Results of Period 0 |  |  |
| 06 | 138 | ANALYTICAL INDEX |  |  |
| 06 | 138 | How to use the analytical index? |  |  |
| 06 | 163 | Referenced accounts |  |  |

## Portée de la vérification

Le dossier couvre les 165 pages. Les registres proposent des repères dérivés. Ils ne garantissent pas que chaque nuance ait été classée. En cas d’écart, retrouver le PDF, vérifier le trimestre, puis indiquer les deux lectures et la conséquence pour la décision.

## Concordance avec les fichiers de travail

| Copie sémantique | Pages | Groupe export |
| --- | --- | --- |
| 01_Introduction.md | 1–9 | 02_MARKETS_MARKETING_OPERATIONS_HR.md |
| 02_Company_Products_Markets.md | 10–16 | 02_MARKETS_MARKETING_OPERATIONS_HR.md |
| 03_Marketing.md | 17–25 | 02_MARKETS_MARKETING_OPERATIONS_HR.md |
| 04_Purchases_Manufacturing.md | 26–37 | 02_MARKETS_MARKETING_OPERATIONS_HR.md |
| 05_Human_Resources.md | 38–44 | 02_MARKETS_MARKETING_OPERATIONS_HR.md |
| 06_Finance.md | 45–55 | 03_FINANCE_ACCOUNTING_COMPETITION.md |
| 07_Accounting.md | 56–72 | 03_FINANCE_ACCOUNTING_COMPETITION.md |
| 08_Competition.md | 73–76 | 03_FINANCE_ACCOUNTING_COMPETITION.md |
| 09_Reference_Values.md | 77–80 | 04_APPENDICES_MEMOS_DECISIONS.md |
| 10_Decision_Time_Lags.md | 81–82 | 04_APPENDICES_MEMOS_DECISIONS.md |
| 11_Cash_Flow_Calculation.md | 83–84 | 04_APPENDICES_MEMOS_DECISIONS.md |
| 12_Economic_Context_History.md | 85–90 | 04_APPENDICES_MEMOS_DECISIONS.md |
| 13_Decision_Sheet.md | 91–96 | 04_APPENDICES_MEMOS_DECISIONS.md |
| 14_Analytical_Index.md | 137–162 | 06_ANALYTICAL_INDEX_AND_ACCOUNTS.md |
| 15_Referenced_Accounts.md | 163–165 | 06_ANALYTICAL_INDEX_AND_ACCOUNTS.md |
| 16_Historical_Decisions.md | 97–99 | 04_APPENDICES_MEMOS_DECISIONS.md |
| 17_Historical_Results.md | 100–136 | 05_HISTORICAL_RESULTS.md |
