# 02 — Starting position: the firm at the end of period 0

Scope: values read in the manual and on the result screens of period 0. Facts only: no ratio, trend or judgement is added. For the four periods side by side, open the tables in `DATA/`. References: `[§section p.page]` for the manual text, `[screen X, p.N]` for a result screen of period 0 unless another period is named. Amounts in K€ unless stated.

## 1. Frame

- Period 0 runs from October 1st to December 31st; the fiscal year runs from January 1st to December 31st; period 1 starts a new fiscal year [§1.1 p.11].
- At period 0 all competing firms are in a strictly identical commercial, financial and operating situation [Introduction p.4]. The result screens show identical values for firms 1 to 5 [screen Competition, p.134; screen Studies + ABC, p.136].
- Until now all firms practiced identical commercial policies through tacit agreement; the Council for Fair Competition will henceforth strictly prohibit such agreements [§1.1 p.11].
- The team manages the firm as salaried managers; the capital is held by public investors [Introduction p.4].
- A universe generally has 5 firms, occasionally 4 or 6 [Introduction p.4].

## 2. Products, prices and sales in period 0

| | A-TO | B-MR | Source |
|---|---:|---:|---|
| Catalogue price (decision 11 / 41) | 20.60 | 22.40 | [p.98] |
| Rebate to supermarkets (decision 42) | — | 7.00 % | [p.98] |
| Price on the Competition screen (TO Price / MR Net price) | 20.60 | 20.83 | [screen Competition, p.134] |
| Promotion per unit sold | 0.30 | 0.80 | [p.98; screen Competition, p.134] |
| Quality (% of raw material N) | 100 | 50 | [p.98; screen Stocks, p.133] |
| Recycled packaging | NO | NO | [p.98] |
| Production (units) | 420,000 | 120,000 | [screen Stocks, p.133] |
| Sales (units) | 467,154 | 93,722 | [screen Stocks, p.133] |
| Final stock (units) | 427,040 | 434,681 | [screen Stocks, p.133] |
| Final stock (K€) | 5,480 | 6,077 | [screen Stocks, p.133] |

- Sales, exclusive of tax: 11,576. Regular sales 11,723, discounts on sales 147 [screen Incomes, p.130].
- Product-channels B-TO, C-TO, A-MR, C-MR: never produced or sold by the firm in periods -3 to 0 [p.98; screens Stocks p.106, 115, 124, 133].
- Product A is distributed exclusively through the TO channel, about 6 000 points of sale [§1.2.2 p.12]. Product B was launched on the MR channel in period -2 by the firm and its competitors [§1.3 p.12].
- Advertising budget: 400 on TO, 0 on MR [p.99; screen Studies + ABC, p.136].
- Surveys ordered every period from -3 to 0: A, B, C [p.98].

### Sales of product A on TO, in thousands of units [§1.2.2.1 p.12]

| Period | -11 | -10 | -9 | -8 | -7 | -6 | -5 | -4 | -3 | -2 | -1 | 0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Units ('000) | 505 | 421 | 338 | 436 | 532 | 443 | 354 | 451 | 568 | 506 | 385 | 467 |

### Sales of product B on MR since launch [§2.5 p.23; screens Stocks p.115, 124, 133]

| Period | -2 | -1 | 0 |
|---|---:|---:|---:|
| Units | 19,743 | 106,854 | 93,722 |

### Imports in period 0 [screen Competition, column IMPOR, p.134]

| | A TO | A MR | B TO | B MR | C TO | C MR |
|---|---:|---:|---:|---:|---:|---:|
| Price (TO Price / MR Net price) | 17.81 | 16.19 | 19.89 | 17.35 | 31.22 | 28.91 |
| Sales (units) | 244,608 | 61,152 | 73,500 | 136,500 | 13,860 | 9,240 |

## 3. Production means

- 18 M1 machines, all original ("old") machines; maximum theoretical capacity 617,310 units for the period. 17 were in service in period 0: 583,015 units [screen General Infos, p.133; §3.3.1 p.30; §3.4.5 p.35].
- Two M1 machines were sold in period -1 [p.99; §3.3.1 p.30].
- No M2 machine, no M2 workshop [§3.3.1 p.30; screen General Infos, p.133].
- Workshop M has unlimited capacity and needs no replacement [§3.3.1 p.30].
- A maintenance contract was signed in each of periods -3 to 0 [p.99].
- Initial capacity of these M1 machines was 65,000 units each; the manual attributes the lower capacity to a lack of maintenance before period -3 and to past floods [§3.4.5 p.35].
- Residual book value of an M1 machine in period 0: 121 500 € [§3.4.4 p.34]. Second hand price in the period 0 memo: 60 000 Euros per unit [p.90]. **Game update:** 5 k€ per machine in Quarter 1, 10 k€ in Quarter 2, 20 K€ in Quarter 3 (`GAME_LOG/RULE_UPDATES.md` U07, U39, U66).
- New machines, values of period -3 (prices vary with the general price index). M1 machine: price 270 000 €, capacity 65 000 units. M2 machine: price 160 000 €, capacity 60 000 units per period [§3.4.2.2 p.33]. **Game update:** orders of period 1 at €550,000 (M1) and €330,000 (M2); reconditioning of the original M1 offered at €80,000 per machine (`GAME_LOG/RULE_UPDATES.md` U14, U15).

## 4. Raw materials

| End of period 0 | N | S | Source |
|---|---:|---:|---|
| Final inventory (units) | 4,559,090 | 3,707,500 | [screen Raw Materials, p.135] |
| Final inventory (K€) | 3,662 | 2,622 | [screen Raw Materials, p.135] |
| Purchases of the period (units) | 3,000,000 | 2,000,000 | [screen Raw Materials, p.135] |
| Raw material used in the period (units) | 2,520,000 | 420,000 | [screen Raw Materials, p.135] |

- Contracts: N, 3 000 KU per period over 4 periods ordered in period -3; S, 2 000 KU per period over 4 periods ordered in period -2 [p.99].
- At the end of period 0 the firm is not bound by any contract for N; one delivery of 2 000 000 units of S is still to come in period 1 [§3.2.3.2 p.29].
- Price list published at the end of period 0, applicable to period 1 (orders below 1000 KU, 1 period): N 1.224, S 1.019 € per unit. Full grid: `DATA/history_costs_stocks_production.md` [screen Raw Materials, p.135].

## 5. Staff

| | Value | Source |
|---|---:|---|
| Permanent workers at the end of period 0 | 560 | [screen General Infos, p.133; §4.1.1 p.39] |
| Sales representatives on TO | 35 | [p.98; screen Studies + ABC, p.136] |
| Sales representatives on MR | 12 | [p.98; screen Studies + ABC, p.136] |
| Av. wage of workers (excluding overtime), € | 1,063 | [screen Studies + ABC, p.136] |
| Aver. wage of TO salesforce, € | 1,971 | [screen General Infos, p.133] |
| Aver. wage of MR salesforce, € | 2,621 | [screen General Infos, p.133] |
| Rate of paid vacations, % | 3.6 | [screen General Infos, p.133] |
| Disponibility of personnel (excluding strike), % | 93.0 | [screen General Infos, p.133] |
| Overtime rate, strike rate, rate of technical unemployment, rate of seasonal staff, % | 0.0 each | [screen General Infos, p.133] |

- Sales management: one Sales Manager, two regional managers, a secretariat [§2.1.1 p.18].
- Commission of TO representatives 0.50 %; quarterly bonus of MR representatives 600 € [p.98-99].
- Variation of the buying power decided: 1.00 % in period -1, 2.00 % in period 0 [p.99].
- Social security contributions: 45 % in period 0. No social advantages granted by the predecessors [§4.3.1 p.41; §6.1.1.3.2 p.59].
- No hiring or lay-off of workers in periods -3 to 0; no sales representative hired in period 0 [p.99; §2.1.3.1 p.19].

## 6. Indexes at the end of period 0

| | Value | Source |
|---|---:|---|
| Price General Index (base 100 at the end of period -4) | 119.22 | [screen General Infos, p.133; §1.6.1 p.15] |
| Wage index of the company (base 100 in period -3) | 115.72 | [screen General Infos, p.133; §1.6.3 p.16] |

## 7. Income statement of period 0 [screen Income Statement, p.129]

| Charges | | Revenues | |
|---|---:|---|---:|
| Raw materials used | 2,321 | Sales, exclusive of tax | 11,576 |
| External Purchases, FP | 0 | +Inventory variation | -125 |
| Other expenses | 2,696 | Revenues | 11,451 |
| Taxes | 62 | Financial revenues | 30 |
| Personnel expenses | 5,104 | Exceptional revenues | 0 |
| Depreciation | 534 | Income tax refund | 18 |
| Expenses | 10,718 | Total revenues | 11,498 |
| Financial expenses | 411 | | |
| Exceptional expenses | 116 | | |
| Total expenses | 11,244 | | |
| Profit period | 254 | Loss period | 0 |

- Results of the previous periods: profit 18 in period -3, loss 305 in period -2, loss 168 in period -1 [screens Income Statement, p.102, 111, 120].
- The income tax refund of 18 comes from the losses of the year; it also appears in the collections [§6.1.2.3.3 p.62; screen Cash situation, p.131].
- Corporate tax rate: 50 % at the beginning of the game, 34 % in period 1 [§6.1.1.5.3 p.61]. **Game update:** "the rate will fall from 50% to 42%" (`GAME_LOG/RULE_UPDATES.md` U09); 34 % applied in the result of the real period 1 (U51).

### Unit figures of period 0 [screens Operating/Product and Profit/Product, p.132]

| € per unit | A-TO | B-MR |
|---|---:|---:|
| Production costs (units produced in the period) | 13.01 | 14.28 |
| Sales / Market | 20.60 | 20.83 |
| -Product costs (units sold) | 12.83 | 13.98 |
| -Marketing and selling | 2.80 | 3.64 |
| Margin / Market | 4.97 | 3.21 |
| -Administ. Expenses | 3.37 | 3.37 |
| Operating Result | 1.60 | -0.16 |
| Operating Res.(KE) | 748 | -15 |

## 8. Balance sheet at the end of period 0 [screen Balance Sheet, p.130]

| Assets | | Liabilities | |
|---|---:|---|---:|
| Tangible assets | 7,480 | Cap + Reserves | 25,128 |
| Financial assets | 1,480 | Net result | 254 |
| Fixed assets | 8,960 | Net equity | 25,382 |
| Raw materials in stock. | 6,284 | Long term debt | 4,900 |
| Finished goods in stock | 11,557 | Short term debt | 0 |
| Accounts receivable | 11,076 | Accounts payable, tax and social debts | 6,892 |
| Cash | 0 | Overdraft | 702 |
| Circulating assets | 28,917 | Debts | 12,495 |
| TOTAL ASSET | 37,877 | TOTAL LIABILITIES | 37,877 |

Detail [screen Detail of Balance Sheet, p.131]: capital 15,000; reserves 10,128; client receivables 9,550; Miscellaneous Debts (TVA) 1,526; supplier debts 4,577; VAT 2,315; provision on paid vacations 0; long-term loans (financial asset) 1,480.

## 9. Cash and financing

- Net cash at the end of period 0: 0, with an overdraft of 702. Net cash at the end of period -1: 147 [screen Cash situation, p.131].
- Total cash in 14,258; total cash out 15,108 [screen Cash situation, p.131].
- The overdraft is automatic, repayable the following quarter, at twice the normal rate of a short term loan [§5.2.2.2.3 p.50].
- Basic annual rates of the period 0 memo: 22 % long term, 24 % short term [p.90]. **Game update:** 23 % and 25 % in period 1, 21 % and 23 % in period 2, 19 % and 21 % in period 3 (`GAME_LOG/RULE_UPDATES.md` U08, U37, U60).
- Long term debt: 4,900 [screen Balance Sheet, p.130]. Two loans are running [§5.2.2.1.1 p.48-49; §5.2.2.1.4 p.49]:
  - the initial exceptional loan of 4 million euros over 10 years, 100 000 Euros of capital per quarter, 10 % per year (written by the manual as "2.5% per quarter on the outstanding amounts owed"), which cannot be prepaid;
  - a 2 000 K€ loan over 8 periods borrowed in period -3 at 18 % per year, with six periods of reimbursement remaining in period 0.
- Loans repayments paid in period 0: 350 [screen Cash situation, p.131].
- Borrowing capacities displayed for period 1: ST Loan Capacity in T+1 8,921; Loan Capacity in T+1 to be received in T+2 5,253 [screen Messages, p.134].
- Management ratios displayed: Net equity / Total Liabilities 67.01 %; Stocks of finished products 100.38 %; Quality of cash in forecasts 100.00 %; Quality of cash out forecasts 100.00 %; Bonus / Penalty coefficient on future loans rate 1.05 [screen Messages, p.134].
- Discount for immediate payment decided in period 0: 7.50 %. Cash payments from period T: 4,341 [p.99; screen Cash situation, p.131].
- No bills discounted, no short term loan in periods -3 to 0 [p.99]. The banker accepts discounting up to 50 % of turnover [§5.2.2.2.1 p.49].
- Financial asset: a 1 480 000 € loan granted in period -5 to a foreign company at 2 % per quarter; repayment is not expected before 4 years and cannot be requested earlier [§6.2.1.2 p.63].
- S.F.C. (self-financing capacity, as defined on the screen) 789 [screen General Infos, p.133].

## 10. Shares and dividends

- 750 000 shares of 20 € nominal, capital 15 million euros, entirely held on the financial market; the firm owns no stock portfolio [§5.1.1.1.1 p.46].
- Share price: 26.76 at the end of period 0; 27.33 at the end of period -1 [screen Stock Market, p.135].
- Dividends: 200 paid in period 0, 0.27 per share. Previous periods: 300, 400, 400 [p.99; screen Stock Market, p.135].
- Stock Market Perf. Index: 0.00 [screen Stock Market, p.135].

## 11. Things the manual says about this starting point

- "A careful review of the results of the firm from period -3 until period 0 is likely to inform you of the general and cost accounting of your firm, its financial situation as well as certain market reactions." [§1.1 p.11]
- In period 0 the company "had a free cash flow which was negative" and resorted to a bank overdraft [Appendix 3 note 2 p.83]. The amounts of Appendix 3 do not all match the screens: see `05_KNOWN_ISSUES.md`.
- Figures of prices, wages and costs "do not necessarily reflect the current economic situation, notably in period 0. It is up to you to manage this data in a relative manner." [Introduction p.5]
