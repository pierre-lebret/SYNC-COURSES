---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Audit préalable du manuel
content_type: extraction_audit
---

# Audit préalable du manuel

Source locale `Mirage Manual EN 2026-2027.pdf` • 4,372,337 octets • SHA-256 `48031a5e9e6bcb752f5f622c8409de467158ff4f652031951f6a071c8e0fce2f`. PDF 1.7, Microsoft Word, couverture v 2.3. Audit effectué sur les flux originaux avant reconstruction.

## Couche native

- 165 pages physiques. Avec PyMuPDF 1.28.2, concaténation des sorties `get_text()` sans séparateur ajouté, espaces et retours compris, on obtient 48,901 mots (segments non blancs), 317,812 caractères Unicode, 253,642 hors blancs et 82,369 tokens avec tiktoken o200k_base. Ce dernier comptage est un indicateur pour le modèle cible. Les captures en sont exclues.
- Après retrait du bandeau et du folio, puis jonction par saut de ligne, 48,245 mots et 306,869 caractères. Les 165 pages ont une couche texte, dont 131 avec contenu hors bandeau, version de couverture comprise. Pages sans corps textuel natif • 37, 84, 102–109, 111–118, 120–127, 129–136. Les pages 37 et 84 sont des séparateurs.
- 42 placements d'images, p. 1 (couverture illustrée et titre), 30 (neuf placements des sept ressources du diagramme 3.2.1, ateliers et flux), 102–109, 111–118, 120–127, 129–136 (32 captures, huit par trimestre). Aucun autre graphique de séries détecté. Les filets des tableaux vectoriels ne fournissent pas toujours la structure des cellules.
- 287 signets PDF dont 257 entrées numérotées. Les pages de titre précèdent souvent les signets. Le découpage conserve ces pages. P. 85–90, contexte et mémos. P. 91–96, modèle. P. 97–99, décisions. P. 100–136, états des périodes −3 à 0. Index et comptes p. 137–165.
- Le relevé lexical SOURCE_HITS.csv contient 78 mentions candidates de décisions, 166 de renvois et 201 de relations quantitatives. Les recherches par motifs servent au repérage. Les taux, exemples et références répétées ne sont pas autant de règles. Les relations sont souvent verbales, par exemple matières p. 27–29, capacités p. 32–36, paie p. 40–43, ratios p. 50–51, amortissements p. 62, coûts p. 66–72 et flux p. 83.

## Inventaire de 91 blocs tabulaires sur 51 pages

Unité de comptage • panneau titré par page, suites comptées sur chaque page, deux grilles de seuils et un barème p. 51, trois familles de frais p. 70, un seul panneau d'études p. 109 et homologues. Le formulaire de garde p. 91 et les répertoires textuels sont conservés à part. PAGE_INVENTORY.csv décrit chaque page et PDF_OUTLINE.csv chaque signet.

| Page | Panneaux |
| --- | --- |
| 12 | Seasonality of product A |
| 15 | Raw materials N |
| 16 | Raw materials S |
| 29 | Example: mechanism of contract signing |
| 51 | FIN007 R1/R3 • FIN007 R2/R4 • FIN007 Rating |
| 70 | External Technical Services • External Administrative Services • Transportation and Traveling |
| 78 | Figures of period – 3 |
| 79 | Figures of period – 3 (cont.) |
| 80 | Figures of period – 3 (cont.) |
| 81 | Time lags |
| 82 | Time lags (cont.) |
| 83 | Calculation of the Cash Flows |
| 92 | Model of decision sheets |
| 93 | Model of decision sheets |
| 94 | Model of decision sheets |
| 95 | Model of decision sheets |
| 96 | Model of decision sheets |
| 98 | Entering decisions |
| 99 | Entering decisions (cont.) |
| 102 | Income Statement • Expenses |
| 103 | Incomes • Balance Sheet |
| 104 | Detail of Balance Sheet • Cash situation |
| 105 | Operating/Product • Profit/Product |
| 106 | Stocks • General Infos |
| 107 | Messages • Competition |
| 108 | Stock Market • Firm Portfolio 1 • Raw Materials • Price (ex VAT) at end of period for raw materials/ applicable next period |
| 109 | Studies + ABC |
| 111 | Income Statement • Expenses |
| 112 | Incomes • Balance Sheet |
| 113 | Detail of Balance Sheet • Cash situation |
| 114 | Operating/Product • Profit/Product |
| 115 | Stocks • General Infos |
| 116 | Messages • Competition |
| 117 | Stock Market • Firm Portfolio 1 • Raw Materials • Price (ex VAT) at end of period for raw materials/ applicable next period |
| 118 | Studies + ABC |
| 120 | Income Statement • Expenses |
| 121 | Incomes • Balance Sheet |
| 122 | Detail of Balance Sheet • Cash situation |
| 123 | Operating/Product • Profit/Product |
| 124 | Stocks • General Infos |
| 125 | Messages • Competition |
| 126 | Stock Market • Firm Portfolio 1 • Raw Materials • Price (ex VAT) at end of period for raw materials/ applicable next period |
| 127 | Studies + ABC |
| 129 | Income Statement • Expenses |
| 130 | Incomes • Balance Sheet |
| 131 | Detail of Balance Sheet • Cash situation |
| 132 | Operating/Product • Profit/Product |
| 133 | Stocks • General Infos |
| 134 | Messages • Competition |
| 135 | Stock Market • Firm Portfolio 1 • Raw Materials • Price (ex VAT) at end of period for raw materials/ applicable next period |
| 136 | Studies + ABC |

## Risques à traiter

Les pages 12, 15, 16 et 51 restituent parfois les grilles après le corps de texte. Les montants financiers sont alignés à droite, avec une virgule de groupement dans les images et un espace dans le texte. Les colonnes de délais p. 81–82, les exposants et les montants négatifs imposent une lecture géométrique. Les prévisions vierges p. 99 et les cellules de majoration p. 78 exigent une valeur absente. La p. 83 diffère des états p. 129–131, même avant arrondi. Le n° de l'augmentation de capital p. 51 diverge du modèle. Comparer les numéros aux p. 92–96. Les libellés historiques « CI », « Style agency » et les références d'index doivent rester visibles.

## Arborescence originale

- p. 4 · Introduction
- p. 7 · Table of content
- p. 11 · Chapter 1 The company, its products, its markets
  - p. 11 · 1.1. General situation of the company
  - p. 11 · 1.2. The current market: product A
    - p. 11 · 1.2.1. Characteristics of product A
    - p. 12 · 1.2.2. Current market of product A
      - p. 12 · 1.2.2.1. Seasonality of product A
      - p. 12 · 1.2.2.2. Advertising and promotion
  - p. 12 · 1.3. The development prospects of the company
    - p. 12 · 1.3.1. Development prospects of the supermarket network
    - p. 13 · 1.3.2. Launch prospects of new products
      - p. 13 · 1.3.2.1. Product B
      - p. 13 · 1.3.2.2. Product C
    - p. 13 · 1.3.3. Potential of products A, B and C according to the distribution network
  - p. 14 · 1.4. Foreign Competition
  - p. 14 · 1.5. Other sales prospects
    - p. 14 · 1.5.1. Clearance sales
    - p. 15 · 1.5.2. Selling under contract
  - p. 15 · 1.6. The general economic environment
    - p. 15 · 1.6.1. General Price index
    - p. 15 · 1.6.2. Raw material prices
    - p. 16 · 1.6.3. Wage index of the company
    - p. 16 · 1.6.4. Information relating to the competition
- p. 18 · Chapter 2 Marketing: sales force, pricing, advertising, promotion, product differentiation, market surveys
  - p. 18 · 2.1. Sales force
    - p. 18 · 2.1.1. Composition
    - p. 18 · 2.1.2. Wages
      - p. 18 · 2.1.2.1. Executives and secretaries
      - p. 18 · 2.1.2.2. Wages of the sales representatives of the TO channel (Decision n 72)
      - p. 19 · 2.1.2.3. Wages of the sales representatives of the MR channel (Decision n 76)
    - p. 19 · 2.1.3. Sales force management (Decisions n 71 and 75)
      - p. 19 · 2.1.3.1. Hiring
      - p. 19 · 2.1.3.2. Lay offs
      - p. 19 · 2.1.3.3. Transfer from one distribution network to the other
      - p. 20 · 2.1.3.4. Retirement
      - p. 20 · 2.1.3.5. Implementation of decisions relating to the sales force
    - p. 20 · 2.1.4. Traveling and mission expenses
      - p. 20 · 2.1.4.1. Traveling expenses (mileage allowance)
      - p. 20 · 2.1.4.2. Mission expenses (daily allowance)
  - p. 20 · 2.2. Pricing (Decisions n 11, 21, 31, 41, 51 and 61) - Discounts (Decisions n 22, 42 and 62) - Sale refusal
    - p. 20 · 2.2.1. Pricing. Discounts
    - p. 21 · 2.2.2. Rebates
    - p. 21 · 2.2.3. Sale refusal. Manufacturing Obligation
    - p. 21 · 2.2.4. Margins observed at resale
    - p. 21 · 2.2.5. Resale below cost. Threshold. Net-net price. Legal aspects
    - p. 21 · 2.2.6. Persistence and price elasticity. Pricing and image policy
  - p. 22 · 2.3. Advertising (Decision n 78)
    - p. 22 · 2.3.1. Persistence and elasticity
  - p. 22 · 2.4. Promotion (Decisions n 12, 23, 32, 43, 52, and 63)
    - p. 22 · 2.4.1. Customer rebates
    - p. 22 · 2.4.2. Distributor discounts
    - p. 22 · 2.4.3. Rebate on persistence and price elasticity
  - p. 23 · 2.5. Sales during launch periods
  - p. 23 · 2.6. Product differentiations. Quality. Recycling Packaging.
    - p. 23 · 2.6.1. Quality of persistence and price elasticity
  - p. 24 · 2.7. Market surveys
  - p. 24 · 2.8. Image of your company and its products
  - p. 24 · 2.9. Nature of products sold. Product to product and channel to channel reports
    - p. 24 · 2.9.1. Nature of product sold
    - p. 24 · 2.9.2. Product to product and channel to channel reports
- p. 27 · Chapter 3 Purchases, manufacturing
  - p. 27 · 3.1. Current Challenges in Textile Production: Towards Sustainable and Responsible Production
  - p. 27 · 3.2. Raw Materials
    - p. 27 · 3.2.1. Raw material N and raw material S
    - p. 27 · 3.2.2. Use of raw materials. Product quality
      - p. 27 · 3.2.2.1. Combination of N and S (Decisions n 14, 25, 34, 45, 54 and 65)
      - p. 27 · 3.2.2.2. Quality change (Decisions n 14, 25, 34, 45, 54 and 65)
      - p. 28 · 3.2.2.3. Clearance sales kick off: selling price of articles on sale
    - p. 28 · 3.2.3. Raw material order (Decisions n 79, 80, 81 and 82)
      - p. 28 · 3.2.3.1. Quarterly orders (quarterly contracts)
      - p. 28 · 3.2.3.2. Multi-quarterly contracts
      - p. 29 · 3.2.3.3. Breach of supplying contracts
      - p. 29 · 3.2.3.4. Stock depletion of raw material N or S – Spot purchases
    - p. 29 · 3.2.4. Quantities of raw materials necessary for production of A, B, C
  - p. 29 · 3.3. Production: Technical process and production staff
    - p. 29 · 3.3.1. Technical process
    - p. 30 · 3.3.2. Production Staff
      - p. 30 · 3.3.2.1. Permanent staff – Seasonal staff - Permanent workers in temporary unemployment (cf. § 3.5)
      - p. 31 · 3.3.2.2. Management of permanent workers
        - p. 31 · 3.3.2.2.1. Hiring (Decision n 94)
        - p. 31 · 3.3.2.2.2. Retirement
        - p. 31 · 3.3.2.2.3. Lay offs (Decision N 94)
  - p. 32 · 3.4. Production capacity
    - p. 32 · 3.4.1. Determination of the factory production capacity
      - p. 32 · 3.4.1.1. Maximum theoretical capacity excluding overtime
      - p. 32 · 3.4.1.2. Maximum real capacity excluding overtime
    - p. 32 · 3.4.2. Increase of the production capacity
      - p. 32 · 3.4.2.1. Overtime – Maximum overtime capacity (cf. § 4.4.2)
        - p. 33 · 3.4.2.1.1. Overtime planning
        - p. 33 · 3.4.2.1.2. Compensation of absenteeism with overtime
      - p. 33 · 3.4.2.2. Acquisition of new production lines (Decisions n 89 and 90)
      - p. 33 · 3.4.2.3. Service order launch of the machines in case of partial running of the equipment
    - p. 33 · 3.4.3. Production capacity reduction - Maintenance
      - p. 34 · 3.4.3.1. Equipment wear and tear over one period
        - p. 34 · 3.4.3.1.1. Operational machines M1 and M2
        - p. 34 · 3.4.3.1.2. Inactive machines M1 and M2
      - p. 34 · 3.4.3.2. Maintenance (Decision n 86)
    - p. 34 · 3.4.4. Transfer of original M1 machines (Decision n 91). Payment of the selling price. Suspension of activity of the sold machines. VAT regime on transfer
    - p. 35 · 3.4.5. Status of M1 Machines in Period 0
  - p. 35 · 3.5. Determination of the production target
    - p. 35 · 3.5.1. Operating machines (Decisions n 86 and 87). Staff available – Operational staff (cf. § 3.3.2.1& 4.4.1)
    - p. 36 · 3.5.2. Theoretical production capacity. Real production capacity. (cf. § 3.4.1)
    - p. 36 · 3.5.3. Production decision (Decisions n 13, 24, 33, 44, 53 and 64) Real production - Capacity overrun
- p. 39 · Chapter 4 Personnel and human resources management
  - p. 39 · 4.1. Company staff: Permanent staff, and seasonal staff
    - p. 39 · 4.1.1. Permanent company staff
    - p. 39 · 4.1.2. Seasonal staff and part time workers
  - p. 40 · 4.2. Payment of the staff employed by the company
    - p. 40 · 4.2.1. Evolution of the purchasing power (Decision n 95) – Wage index of the company
    - p. 40 · 4.2.2. Payment of the Staff
      - p. 40 · 4.2.2.1. Sales Department (cf. § 2.1.2)
      - p. 40 · 4.2.2.2. Production Department (cf. § 3.3.2 and § 4.4)
      - p. 41 · 4.2.2.3. Administrative Department
  - p. 41 · 4.3. Social security charges
    - p. 41 · 4.3.1. Social security contributions
    - p. 41 · 4.3.2. Social effort (Decision n 101)
  - p. 41 · 4.4. Personnel expenses
    - p. 41 · 4.4.1. Personnel: Permanent staff, seasonal and part time staff, temporary unemployment (cf. § 3.3.2.1)
      - p. 41 · 4.4.1.1. Cost of seasonal or part time staff (cf. also supra § 4.1.2)
      - p. 41 · 4.4.1.2. Cost of temporary unemployment
    - p. 42 · 4.4.2. Cost of overtime (cf. § 3.4.2.1)
  - p. 42 · 4.5. Absenteeism and behavior at the workplace
    - p. 42 · 4.5.1. Personnel
    - p. 42 · 4.5.2. Sales representatives
  - p. 42 · 4.6. Strikes
  - p. 43 · 4.7. Paid vacation
  - p. 43 · 4.8. Social indexes
    - p. 43 · 4.8.1. General indexes
    - p. 43 · 4.8.2. Indexes of the Production Department
    - p. 43 · 4.8.3. Indexes of the Sales Department
    - p. 43 · 4.8.4. Published indexes
    - p. 44 · 4.8.5. Corporate Social Responsibility (CSR) Indicator
    - p. 44 · 4.8.6. Research and Development (R&D) Indicator
- p. 46 · Chapter 5 Finance
  - p. 46 · 5.1. Presentation of the financial environment of the company
    - p. 46 · 5.1.1. Stock market
      - p. 46 · 5.1.1.1. The registered share capital and the shares
        - p. 46 · 5.1.1.1.1. The registered share capital
        - p. 46 · 5.1.1.1.2. Stock market value of shares
        - p. 46 · 5.1.1.1.3. Stock market performance index
        - p. 46 · 5.1.1.1.4. Dividends (Decision n 105)
      - p. 47 · 5.1.1.2. Stock exchange and financial market
    - p. 47 · 5.1.2. Banks
  - p. 47 · 5.2. The company resources
    - p. 47 · 5.2.1. The management of working capital
      - p. 47 · 5.2.1.1. Inventory management
      - p. 48 · 5.2.1.2. Management of supplier accounts
      - p. 48 · 5.2.1.3. Customer account management - Commercial discount for immediate payment (Decision n 104)
    - p. 48 · 5.2.2. Bank loans and assistance
      - p. 48 · 5.2.2.1. Long term loans
        - p. 48 · 5.2.2.1.1. Principle
        - p. 49 · 5.2.2.1.2. Mechanism (Decisions n 93 and 94) and accounting effects
        - p. 49 · 5.2.2.1.3. Early repayment (Decision n 106)
        - p. 49 · 5.2.2.1.4. Limitation of the number of simultaneous long term loans
      - p. 49 · 5.2.2.2. Short term banking assistance
        - p. 49 · 5.2.2.2.1. Mobilization of debts (Bank discount: Decision n 103) - Discount rate
        - p. 50 · 5.2.2.2.2. Short term loan (Decision n 102)
        - p. 50 · 5.2.2.2.3. Overdraft - Overdraft rate
      - p. 50 · 5.2.2.3. Adjustment of the interest rates on short and long term loans by the FIN007 rating agency of banking risks
        - p. 50 · 5.2.2.3.1. R1 « Balance Sheet Structure » ratio
        - p. 50 · 5.2.2.3.2. R2 « Circulation of Finished Goods Stock » ratio
        - p. 50 · 5.2.2.3.3. « Forecast Quality» ratio
        - p. 51 · 5.2.2.3.4. Establishment of the memo by the FIN007 agency. Value of the customized bonus / premium.
    - p. 51 · 5.2.3. Capital increase (Decisions n 101 and 102)
      - p. 51 · 5.2.3.1. General principle of capital increase
      - p. 52 · 5.2.3.2. Procedure
      - p. 52 · 5.2.3.3. Accounting effects of capital increase
        - p. 52 · 5.2.3.3.1. Issuing costs
        - p. 52 · 5.2.3.3.2. Registered share capital and share premium
        - p. 52 · 5.2.3.3.3. Subscription rights
      - p. 52 · 5.2.3.4. Stock purchased by public authorities (cf. § 5.4)
  - p. 53 · 5.3. The company investments
    - p. 53 · 5.3.1. The short term investments: the short-term receipts
    - p. 53 · 5.3.2. Buying stock by trading on the Stock exchange – Stock market transactions (Decisions n 108 to 112)
      - p. 53 · 5.3.2.1. General principle of stock exchange transactions. Declaration of exceeding threshold. Execution limit of the orders. Prohibition of self-control.
      - p. 54 · 5.3.2.2. Placing purchase and sale orders
      - p. 54 · 5.3.2.3. Accounting effects of stock market transactions
        - p. 54 · 5.3.2.3.1. Purchase of shares
        - p. 54 · 5.3.2.3.2. Reassessment of the shares held in the portfolio
        - p. 54 · 5.3.2.3.3. Resale of shares
  - p. 55 · 5.4. Suspension of payment - Company bankruptcy
- p. 57 · Chapter 6 Accounting
  - p. 57 · 6.1. Income statement
    - p. 57 · 6.1.1. Expense accounts
      - p. 57 · 6.1.1.1. “OTHER EXPENSES” account
        - p. 57 · 6.1.1.1.1. “EXTERNAL TECHNICAL SERVICES”
        - p. 57 · 6.1.1.1.2. “EXTERNAL ADMINISTRATIVE SERVICES”
        - p. 58 · 6.1.1.1.3. “TRANSPORT AND TRAVELING”
      - p. 58 · 6.1.1.2. “TAXES AND DUTIES” account
      - p. 58 · 6.1.1.3. “COMPANY PERSONNEL EXPENSES” account - Allocation of paid vacation
        - p. 58 · 6.1.1.3.1. “WAGES AND SALARIES”
        - p. 59 · 6.1.1.3.2. “WELFARE COSTS”
        - p. 59 · 6.1.1.3.3. “ALLOCATION TO PROVISIONS FOR PAID VACATION”
        - p. 59 · 6.1.1.3.4. “RECOVERY OF PROVISIONS FOR PAID VACATION”
        - p. 60 · 6.1.1.3.5. Recording the balance allocation-recovery in the balance sheet
      - p. 60 · 6.1.1.4. “FINANCIAL EXPENSES” account
      - p. 60 · 6.1.1.5. “EXCEPTIONAL EXPENSES” accounts
        - p. 60 · 6.1.1.5.1. “EXCEPTIONAL EXPENSES ON ADMINISTRATION OPERATIONS”
        - p. 61 · 6.1.1.5.2. “EXCEPTIONAL EXPENSES ON FINANCIAL TRANSACTIONS”
        - p. 61 · 6.1.1.5.3. “TAX ON CORPORATE GAINS OR RECOVERY OF THE PROVISION FOR TAXES”
    - p. 61 · 6.1.2. Revenue accounts
      - p. 61 · 6.1.2.1. “REVENUE” account
      - p. 61 · 6.1.2.2. “FINANCIAL REVENUES” account
      - p. 62 · 6.1.2.3. “EXCEPTIONAL REVENUES” accounts
        - p. 62 · 6.1.2.3.1. “EXCEPTIONAL REVENUES ON ADMINISTRATIVE OPERATIONS”
        - p. 62 · 6.1.2.3.2. “EXCEPTIONAL REVENUES ON FINANCIAL OPERATIONS”
        - p. 62 · 6.1.2.3.3. “RECOVERY OF THE PROVISIONS FOR TAX ON PROFITS”
  - p. 62 · 6.2. Balance sheet
    - p. 62 · 6.2.1. Assets
      - p. 62 · 6.2.1.1. “TANGIBLE ASSETS” account. Depreciation
      - p. 63 · 6.2.1.2. “FINANCIAL ASSETS” accounts
      - p. 63 · 6.2.1.3. Inventory account
      - p. 63 · 6.2.1.4. Debt account
        - p. 63 · 6.2.1.4.1. “CUSTOMER DEBTS AND RELATED ACCOUNTS”
        - p. 63 · 6.2.1.4.2. “ADVANCES ON PAID VACATION” (cf. § 6.1.1.3)
        - p. 63 · 6.2.1.4.3. “MISCELLANEOUS DEBT”
      - p. 63 · 6.2.1.5. “EQUITY ASSETS” account
    - p. 63 · 6.2.2. Liabilities
      - p. 63 · 6.2.2.1. Equity capital accounts
        - p. 64 · 6.2.2.1.1. “CAPITAL”
        - p. 64 · 6.2.2.1.2. “SHARE PREMIEUM”
        - p. 64 · 6.2.2.1.3. “RESERVES”
        - p. 64 · 6.2.2.1.4. “RESERVE OF REASSESSMENT OF FINANCIAL ASSETS”
        - p. 64 · 6.2.2.1.5. “RESULT OF THE PERIOD”
      - p. 64 · 6.2.2.2. Bank indebtedness accounts
        - p. 64 · 6.2.2.2.1. “LONG TERM LOANS”
        - p. 64 · 6.2.2.2.2. “SHORT TERM LOANS AND OVERDRAFTS”
      - p. 64 · 6.2.2.3. “SUPPLIER, FISCAL AND SOCIAL DEBTS” account
        - p. 64 · 6.2.2.3.1. “SUPPLIER DEBTS” account
        - p. 64 · 6.2.2.3.2. “FISCAL AND SOCIAL DEBTS” account
          - p. 64 · 6.2.2.3.2.1. The “VAT” account (Fiscal debts)
          - p. 65 · 6.2.2.3.2.2. “PROVISIONS FOR PAID VACATION” account (Social debts)
  - p. 65 · 6.3. Cash flow
  - p. 65 · 6.4. Rules of disbursement and VAT (Value Added Tax) recovery
    - p. 65 · 6.4.1. VAT in the game
    - p. 65 · 6.4.2. Disbursement of VAT on sales
    - p. 66 · 6.4.3. Recovery of the VAT on purchases (cf. § 6.2.1.4.3)
  - p. 66 · 6.5. Cost accounting. Detailed analysis of certain accounts
    - p. 66 · 6.5.1. Hyper accounting
    - p. 68 · 6.5.2. Detail of certain accounts
      - p. 68 · 6.5.2.1. Cost accounting screens
      - p. 68 · 6.5.2.2. Inventory valuation
      - p. 69 · 6.5.2.3. Production costs, commercial costs, administrative expenses
      - p. 69 · 6.5.2.4. Other expenses
      - p. 70 · 6.5.2.5. Other commercial expenses
      - p. 71 · 6.5.2.6. Other direct production costs
      - p. 71 · 6.5.2.7. Other administrative expenses
      - p. 71 · 6.5.2.8. Financial expenses
    - p. 71 · 6.5.3. Referenced accounts
    - p. 71 · 6.5.4. Spreadsheet output
    - p. 71 · 6.5.5. Division of fixed expenses in cost accounting
    - p. 72 · 6.5.6. Calculation of the break-even points
- p. 74 · Chapter 7 Information on the competition
  - p. 74 · 7.1. Free general information
  - p. 74 · 7.2. Coded surveys in return of payment (Decisions n 73 and 74)
    - p. 74 · 7.2.1. Sales force and wages of salespeople (survey A)
    - p. 74 · 7.2.2. Quality of the products (survey B)
    - p. 74 · 7.2.3. Brand monitoring (survey C)
    - p. 75 · 7.2.4. Study of relative importance of the variables of marketing mix (survey D)
    - p. 75 · 7.2.5. Survey of the positioning (survey E)
    - p. 75 · 7.2.6. Survey and intervention on productivity (survey F)
    - p. 75 · 7.2.7. Market shares, stock depletion, real market, potential market (survey G)
    - p. 75 · 7.2.8. Order of coded surveys
  - p. 76 · 7.3. The balance sheet department. Communication of the yearly balance sheets and the income statements of all the firms
  - p. 76 · 7.4. Stock market information
- p. 78 · Appendix
  - p. 78 · Appendix 1 : Figures of period – 3
  - p. 81 · Appendix 2 : Synthetic chart of the time lags between a decision and its completion
    - p. 82 · Legend
  - p. 83 · Appendix 3 : Calculation of the Cash Flows of Period Q (Period 0)
- p. 86 · Historical record of the firm (period -3 to 0)
  - p. 86 · Memo on the economic situation
    - p. 87 · Memo on the economic situation Period -3
    - p. 88 · Memo on the economic situation Period -2
    - p. 89 · Memo on the economic situation Period -1
    - p. 90 · Memo on the economic situation Period 0
  - p. 91 · Model of decision sheets
  - p. 97 · Past decisions (periods -3 to 0)
  - p. 100 · Results (periods -3 to 0)
    - p. 101 · Results of Period -3
    - p. 110 · Results of Period -2
    - p. 119 · Results of Period -1
    - p. 128 · Results of Period 0
- p. 138 · ANALYTICAL INDEX
  - p. 138 · How to use the analytical index?
  - p. 163 · Referenced accounts
