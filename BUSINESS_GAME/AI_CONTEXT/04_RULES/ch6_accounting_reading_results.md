# Chapter 6 — Accounting: how to read the result screens

Scope: facts stated in chapter 6 (p.56-72), organised as a reading guide for the results listing. References are `[§section p.page]`. Split PDF: `06 - Chapter 6 - Accounting.pdf`. Values of periods -3 to 0: `../DATA/`.

## 1. The results listing

At the end of each quarter the firm receives an income statement, a balance sheet, a recapitulating stocks chart, an operations analytical chart and a capital flow chart. Income statement and balance sheet are shown in a synthetic manner, followed by a screen detailing certain accounts; account wording is simplified on screen [chapter 6 introduction p.57].

### Printed listing in the manual: 8 pages per period [p.102-136]

| Page of the listing | Screens printed on it |
|---|---|
| Page 1 | Income Statement; Expenses |
| Page 2 | Incomes; Balance Sheet |
| Page 3 | Detail of Balance Sheet; Cash situation |
| Page 4 | Operating/Product; Profit/Product |
| Page 5 | Stocks; General Infos |
| Page 6 | Messages; Competition |
| Page 7 | Stock Market; Raw Materials |
| Page 8 | Studies + ABC |

Taken in this order, the fifteen printed screens are: 1 Income Statement, 2 Expenses, 3 Incomes, 4 Balance Sheet, 5 Detail of Balance Sheet, 6 Cash situation, 7 Operating/Product, 8 Profit/Product, 9 Stocks, 10 General Infos, 11 Messages, 12 Competition, 13 Stock Market, 14 Raw Materials, 15 Studies + ABC. The manual does not print this list, but this numbering by position agrees with every screen number its text quotes (1, 2, 3, 4, 6, 7, 10, 11, 12, 13).

### Names used in the manual text and the printed screen they correspond to

The right-hand column is a matching by content; the manual does not give this table.

| Name in the manual text | Ref | Printed screen |
|---|---|---|
| Screen 1 "Results" / "Income Statement" | [§6.5.2.1 p.68; §5.2.2.3.2 p.50] | Income Statement |
| Screen 2 "Expenses", real name "Detail of the expenses" | [§6.5.2.1 p.68] | Expenses |
| Screen 3 "Revenues", real name "Detail of the revenues" | [§6.5.2.1 p.68] | Incomes |
| Screen 4 "Balance Sheet" | [§5.2.2.3.1 p.50] | Balance Sheet |
| "Detail balance sheet" | [§6.5.2.1 p.68] | Detail of Balance Sheet |
| Screen 6 "Treasury" | [§5.2.2.3.3 p.50] | Cash situation |
| Screen 7 "Expenses / Revenues", also "Operation / revenue"; real name "Cost accounting per revenue – expenses" | [§6.5.1 p.66; §6.5.2.1 p.68; §6.5.2.3 p.69] | Operating/Product |
| "Result / revenue", real name "Cost accounting per revenue – result" | [§6.5.2.1 p.68] | Profit/Product |
| "Inventory", "Stocks" | [§6.5.2.2 p.68; §6.5.2.3 p.69] | Stocks |
| Screen 10 "General Information", "Gener Info" | [§6.5.1 p.67; §3.4.5 p.35] | General Infos |
| Screen 11 "MESSAGES" | [§5.2.2.1.1 p.48; §5.2.3.1 p.51] | Messages |
| Screen 12, information on the competition | [§2.7 p.24] | Competition |
| Screen 13, stock market newsletter; "Stock market listings and information" | [§5.3.2.1 p.53; §7.4 p.76] | Stock Market |
| "Raw materials" | [§6.5.2.2 p.68] | Raw Materials |
| Screens 15 to 18, results of the specific studies | [§2.7 p.24] | Studies + ABC is the 15th printed screen; no printed screen corresponds to 16 to 18 |

§5.2.2.3.2 p.50 places the finished goods stocks on "screen 3 under «Detailed Expenses»". On the printed listing the opening and closing finished goods inventories are on the third screen, "Incomes" (lines FP OPENING INVENTORY, FP CLOSING INVENTORY), which §6.5.2.1 p.68 calls "Revenues".

### Hyper accounting [§6.5.1 p.66]
- Cumulated accounts shown in yellow with a yellow arrow open a detail window when clicked, sometimes with secondary and tertiary windows. They are mainly on "Results", also on "Balance sheet", "Treasury" and "General information".
- These windows are not directly printable; the period can be changed inside a window.
- Spreadsheet output: files DEC_Fi.xls and RES_Fi.xls, from the tab "Special editions" [§6.5.4 p.71].

## 2. Income statement: what each line contains

| Line on the screen | Account in the manual | Content | Ref |
|---|---|---|---|
| Raw materials used | RAW MATERIALS CONSUMED | Purchases minus the variation of raw material inventory (closing − opening) | [referenced accounts p.164] |
| Other expenses → Technical services purchases | EXTERNAL TECHNICAL SERVICES | Energy of administrative and overhead departments; miscellaneous fees; energy of manufacturing lines; subcontracted packaging; surveys and consulting; maintenance of M1 and M2 lines; cost of recycled packaging | [§6.1.1.1.1 p.57] |
| Other expenses → Administrative services purchases | EXTERNAL ADMINISTRATIVE SERVICES | Advertising; promotion; miscellaneous management expenses; variable manufacturing costs; mission expenses of the sales department; hiring costs of sales representatives and workers | [§6.1.1.1.2 p.57-58] |
| Other expenses → Transportation | TRANSPORT AND TRAVELING | Travelling of the sales department; travelling of personnel and administrative staff; transport on sales | [§6.1.1.1.3 p.58] |
| Taxes | TAXES AND DUTIES | Diverse taxes and duties; excludes VAT and corporate tax | [§6.1.1.2 p.58] |
| Personnel expenses → Salaries | WAGES AND SALARIES | Total payroll: sales representatives (fixed, commission, bonus), sales management, training of new representatives, workers (including seasonal, temporary unemployment, overtime), production management, administrative department; plus retirement and severance pay | [§6.1.1.3.1 p.58-59] |
| Personnel expenses → Health and pensions coverage | WELFARE COSTS | Social security contributions (45 % of payroll in period -3) and social advantages granted | [§6.1.1.3.2 p.59] |
| Personnel expenses → To paid vacation account | ALLOCATION TO PROVISIONS FOR PAID VACATION | 8.25 % of payroll including social security contributions, every quarter | [§6.1.1.3.3 p.59; §6.1.1.3.5 p.60] |
| Personnel expenses → From paid vacation account | RECOVERY OF PROVISIONS FOR PAID VACATION | Paid leave actually taken in the quarter | [§6.1.1.3.4 p.59] |
| Depreciation | — | Equipment depreciation (machines) and other depreciation | [§6.2.1.1 p.62] |
| Financial expenses | FINANCIAL EXPENSES | Interest on loans and overdrafts; discount granted to customers who pay immediately; premium on discounted bills; premium on early repayment | [§6.1.1.4 p.60] |
| Exceptional expenses → Bad debts | EXCEPTIONAL EXPENSES ON ADMINISTRATION OPERATIONS | Losses on debts that have become unredeemable, "evaluated for each period at 1% of the turnover taxes attained during the previous quarter" | [§6.1.1.5.1 p.60] |
| Exceptional expenses → Other operating expenses | same account | Other expenses "such as administrative penalties or damages" | [§6.1.1.5.1 p.60] |
| Exceptional expenses → New issue expenses, Sale of assets | EXCEPTIONAL EXPENSES ON FINANCIAL TRANSACTIONS | Issuance costs of a capital increase (6 %); residual book value of assets sold (M1 machines, shares) | [§6.1.1.5.2 p.61] |
| Income tax or prov. / Income tax refund | TAX ON CORPORATE GAINS OR RECOVERY OF THE PROVISION FOR TAXES | Corporate tax, and at year end the adjustment | [§6.1.1.5.3 p.61; §6.1.2.3.3 p.62] |
| Sales, exclusive of tax | PRE-TAX SALES | Sales after deducting rebates granted to the MR channel; includes clearance and contract sales | [§6.1.2.1 p.61] |
| +Inventory variation | INVENTORY VARIATION / STOCKED PRODUCTION | Closing inventory minus opening inventory of finished goods | [§6.1.2.1 p.61] |
| Financial revenues | FINANCIAL REVENUES | Dividends received; interest on the 1 480 000 € loan (2 % per period, i.e. 29 600 €); interest on short-term receipts | [§6.1.2.2 p.61] |
| Exceptional revenues | EXCEPTIONAL REVENUES | Subsidies or damages; resale of financial assets, subscription rights, proceeds of original M1 machines sold | [§6.1.2.3 p.62] |

- Identity given by the manual: Closing Inventory = Open inventory + Production − Sales, hence Production = Sales + (Closing Inventory − Open inventory). The income statement compares production costs of the period with production sold plus production stocked [§6.1.2.1 p.61].
- The manual's "Anglo-Saxon accounting" remark: the French presentation used here balances through stocked production, instead of deducting the cost of goods sold from sales [§6.5.2.3 p.69].
- None of the three "Other expenses" categories is subject to VAT in Mirage [§6.1.1.1.1 p.57; §6.1.1.1.2 p.58; §6.1.1.1.3 p.58].

### Fixed items of period -3 and their index

| Item | Value in period -3 | Varies with | Ref |
|---|---:|---|---|
| Energy of administrative and overhead departments | 75 600 € | GPI | [§6.1.1.1.1 p.57] |
| Miscellaneous expenses (fees) | 85 200 € | GPI | [§6.1.1.1.1 p.57] |
| Miscellaneous management expenses | 96 600 € | GPI | [§6.1.1.1.2 p.58] |
| Travelling of personnel and administrative staff | 24 000 € | GPI | [§6.1.1.1.3 p.58] |
| Taxes and duties | 55 000 € | GPI | [§6.1.1.2 p.58] |
| Sales department management, quarterly payroll | 59 084.55 € | wage index | [§6.1.1.3.1 p.59] |
| Administrative department, quarterly payroll | 752 000 € | wage index | [§6.1.1.3.1 p.59] |
| Depreciation of buildings, per quarter | 84 000 € | — | [§6.2.1.1 p.62] |

Variable items per unit, per machine or per person: `../03_INTERDEPENDENCIES.md`, section 3.

### Breakdown of "Other expenses" in period -3, in K€ [§6.5.2.4 p.70]

| External Technical Services | | External Administrative Services | | Transportation and Traveling | |
|---|---:|---|---:|---|---:|
| Energy, administrative and overhead departments | 76 | Advertising | 200 | Traveling of sales department (3,6 x 38) | 137 |
| Miscellaneous expenses (fees) | 85 | Promotion (0.60 x 568.487) | 341 | Traveling of workers and administrative staff | 24 |
| Energy manufacturing lines (1 x 470) | 470 | Miscellaneous management expenses | 97 | Transports on sales (0.24 x 568.487) | 136 |
| Packaging (0.6 x 470) | 282 | Varying manufacturing costs (0.2 x 470) | 94 | | |
| Surveys and consulting (ABC: 10 + 10 + 2) | 22 | Sales department mission expenses (2.4 x 38) | 91 | | |
| Maintenance (15 x 9) | 135 | Hiring expenses (1 x 6 + 0 x 0.4) | 6 | | |
| Royalties of styling agencies | 0 | | | | |
| **Total** | **1 070** | **Total** | **829** | **Total** | **297** |

Total other expenses: 1 070 + 829 + 297 = 2 196 [§6.5.2.4 p.70].

### Paid vacation mechanism [§6.1.1.3.5 p.60; §6.5.1 p.66-67]
- Allocation: 8.25 % of payroll (including social security contributions) every period.
- Recovery: 3.5 % in periods 1 and 5, 4 % in periods 2 and 6, 21 % in periods 3 and 7. In periods 0, 4 and 8 the normal rate is around 4.5 % but depends on the balance of the provision; it was 3.58 % in period 0.
- So 4.75 % of payroll goes to "PROVISIONS FOR PAID VACATION" (liabilities) in periods 1 and 5, 4.25 % in periods 2 and 6; in periods 3 and 7, 12,75 % of payroll expenses are recovered and the balance normally turns into "ADVANCE ON PAID VACATION" (assets). The accounts are balanced at the end of periods 0, 4 and 8.
- Personnel expenses of the income statement therefore differ from the amount disbursed. Example of period 0, in K€: wages and salaries 3 365 and welfare 1 514, i.e. 4 879 disbursed; allocation 403; advance of 225 existing at the end of period -1; recovery 178; personnel costs 5 104 [§6.5.1 p.66-67].
- Period 0 personnel costs by destination, in K€: manufacturing labor 3 224, wages of the sales department 561, administrative salaries 1 320 [§6.5.1 p.66]. On the cost accounting screen they are line 2 of production costs (direct labor force), line 2 of commercial costs (sales department salaries) and line 1 of administrative costs [§6.5.1 p.66].
- In cost accounting, personnel amounts are to be understood with welfare costs and paid vacation expenses included [§6.1.1.3 p.58].
- Multiplier of paid vacation in period 0: 1.0460. "To obtain the actual company personnel expenses of period 0 from the disbursements of « Wages and salaries and labor expenses », you must multiply the value of this disbursement by 1.0460"; the manual derives it from "8.25% – 3.6% = 4.6 %" [§6.5.1 p.67].
- Periods 0, 4 and 8: "the allocation is always 8.25 % of the payroll expenses". "The balance, divided by the wage costs, determines the rate of paid vacation of the periods 0, 4 and 8. This balance also constitutes the recovery of the period." If an advance remains in the balance sheet after charging the allocation, no leave is granted in periods 0, 4 and 8, and the following periods begin with a non-balanced advance account [§6.1.1.3.5 p.60].

### Corporate tax [§6.1.1.5.3 p.61]
- Rate 50 % at the beginning of the game; 34 % in period 1. **Game update:** 42 % announced instead (`../GAME_LOG/RULE_UPDATES.md` U09); 34 % applied in the result of the real period 1 (U51).
- In case of gains the tax is paid during the period as a down payment on annual taxation; in case of losses no tax is due.
- At the end of the fiscal year (periods 0, 4 and 8) the annual profit is calculated; an overpayment is refunded, first as a reduction of the last payment, then as a reimbursement shown as exceptional revenue.
- Period 0: refund of 18 K€, shown in exceptional revenues and in collections as "TAX REFUND" [§6.1.2.3.3 p.62].

## 3. Balance sheet

### Assets
- Depreciation: constructions linearly over 20 years (1.25 % per quarter); all other assets linearly over 5 years (5 % per quarter); land is not depreciable [§6.2.1.1 p.62].
- Gross values and quarterly depreciation [§6.2.1.1 p.62]:

| Asset | Gross value | Quarterly depreciation | Line on the screen "Detail of Balance Sheet" |
|---|---:|---:|---|
| Buildings | 6 719 000 € | 84 000 € | Building |
| Manufacturing M lines | 2 536 000 € | 126 800 € | Building, Material, Tools |
| 20 M1 machines (period -3) | 5 400 000 € | 270 000 € | Building, Material, Tools |
| Miscellaneous office material | 1 084 000 € | 54 200 € | Building, Material, Tools |
| Other miscellaneous material and vehicles | 528 000 € | 26 400 € | Other tangible assets |

- All materials were put into service in period -10 [§6.2.1.1 p.62].
- Cost accounting: depreciation of machines (127 + 270 = 397 K€ in period -3) goes to production costs; other depreciation (164) to administrative costs; total 561 K€ [§6.2.1.1 p.62].
- No new investment is considered in buildings, office material, transport or M machines. Only M1 machines can be sold. Residual book value of an M1 machine in period 0: 121.5 K€ [§6.2.1.1 p.62].
- Financial assets: the 1 480 000 € loan granted in period -5 at 2 % per quarter, and the portfolio of shares of competing firms valued at the stock market rate [§6.2.1.2 p.63].
- Inventories of raw materials and finished goods: average weighted pre-tax unit cost [§6.2.1.3 p.63].
- Accounts receivable: customer debts including tax ("Client receivables"); advances on paid vacation ("Account on paid vacations"); miscellaneous debt = VAT on purchases to be recovered ("Miscellaneous Debts (TVA)") [§6.2.1.4 p.63].
- Cash: balance of cash transactions and any short-term receipts [§6.2.1.5 p.63].

### Liabilities
- Capital: 15 million euros, 750 000 shares of 20 euros [§6.2.2.1.1 p.64]. Share premium: credited only by a capital increase [§6.2.2.1.2 p.64].
- Reserves: each period, increased by the profit or decreased by the loss of the previous period, and reduced by dividends decided in the period [§6.2.2.1.3 p.64].
- Reserve of reassessment of financial assets: neutralizes the valuation of the share portfolio at market rate [§6.2.2.1.4 p.64].
- Result of the period: net profit or loss after corporate tax [§6.2.2.1.5 p.64].
- Long term loans: any loan for more than one period; a constant fraction of principal repaid each period [§6.2.2.2.1 p.64].
- Short term loans and overdrafts: repaid the next quarter [§6.2.2.2.2 p.64].
- Supplier debts: purchases inclusive of tax to be paid next quarter [§6.2.2.3.1 p.64].
- Fiscal and social debts: VAT to be paid next quarter on the sales of the past quarter; provisions for paid vacation [§6.2.2.3.2 p.64-65].

## 4. Cash [§6.3 p.65]
- The "Treasury" screen follows collections and disbursements line by line. The manual also asks to watch the cash provided by operations, by investment and by external financing; Appendix 3 gives the method [p.83].
- "CASH" concerns liquid assets after possible investments in short-term receipts.

## 5. VAT [§6.4 p.65-66]
- Only raw materials, new machines and finished goods are subject to VAT, at a single rate of 20 % of pre-tax prices. Second hand M1 machines are sold internationally and are not subject to it [§6.4.1 p.65].
- VAT does not appear in the income statement, which is a pre-tax account [§6.4.1 p.65].
- VAT on sales: disbursed one quarter after delivery, on sales net of rebates, independent of when the customer pays. Shown in "FISCAL DEBTS" at the end of Q-1, then disbursed as "VAT ON Q-1 SALES" [§6.4.2 p.65].
- VAT on purchases: recovered one quarter after actual payment, i.e. one quarter after delivery for what is paid immediately (new machines, spot raw materials) and two quarters after delivery for what is payable in 90 days [§6.4.3 p.66].
- VAT is 20 % of the pre-tax amount, i.e. 16.66 % of the amount including tax [§6.4.3 p.66].
- The VAT recovered in period Q appears under "RECOVERY OF THE VAT ON PURCHASES SETTLED Q -1" of the collections. It is calculated from two treasury lines of period Q-1, both including tax: "PURCHASES AND MATERIAL Q-1 AND SPOT" and "MACHINE PURCHASES" [§6.4.3 p.66]. Printed lines matched by content: "Reimbursment of VAT/purchases", "Raw materials purchased, TI", "Purchase of machines" [screen Cash situation, p.104].
- Example of period -3: 2 940 000 € including tax of raw materials delivered in period -4 and paid in period -3 give 490 000 € of VAT; 2 880 000 € delivered in period -3 and payable in period -2 give 480 000 € [§6.2.1.4.3 p.63].
- VAT on unredeemable debts is paid to the State and is not retrievable [§6.1.1.5.1 p.60].

## 6. Cost accounting

- Purpose: distribute revenues and expenses per product-channel [§6.5.2.1 p.68].
- On "Operating/Product" (manual: "Expenses / revenues"): production costs concern the units **produced** in the period; commercial and administrative costs refer to the units **sold**. The three parts add up to the operation expenses of the period [§6.5.2.3 p.69].
- On "Profit/Product" (manual: "Result / revenue"): only products sold. The product cost per unit sold is the weighted average of opening stock and production of the period [§6.5.2.3 p.69].
- The "Stocks" screen values units at industrial cost price only: production costs, excluding commercial and administrative costs [§6.5.2.2 p.68].
- Inventory valuation is at weighted average cost, the only method accepted by the Inland Revenue in Mirage [§6.5.2.2 p.68].
- Administrative costs are the same per unit sold for every product and channel [§6.5.2.3 p.69].
- Fixed expenses are divided in proportion to quantities, not values, over all units sold or only the units concerned [§6.5.5 p.71-72].

### Composition of cumulated lines, period -3 values in K€
| Line | Components | Ref |
|---|---|---|
| Other commercial expenses | Transports on sales 136 + mileage allowance of sales representatives 137 + daily allowance of sales representatives 91 = 364 | [§6.5.2.5 p.70] |
| Other direct production costs | Energy of manufacturing lines 470 + packaging 282 + varying manufacturing costs 94 = 846 | [§6.5.2.6 p.71] |
| Other administrative expenses | Energy of administrative services; miscellaneous fees; hiring expenses; miscellaneous management expenses; depreciation of office material, buildings and other assets; travelling of administrative staff | [§6.5.2.7 p.71] |
| Administrative costs in the cost accounting | Administrative wages; taxes and duties; royalties to the recycled packaging; other administrative expenses | [§6.5.2.3 p.69] |

### Worked example of the manual, period 0 [§6.5.2.3 p.69]
- Unit production cost: 13.01 € for A on TO, 14.28 € for B on MR. Production: 420 000 units of A for 5466 K€, 120 000 units of B for 1 714 K€, total 7 180 K€.
- A on TO: opening stock 474 194 units valued 6 009 K€; available for sale 894 194 units; unit value 12.83 €.
- Commercialization costs of the unit of A sold: 2.66 € as printed (total commercial costs 1 650 K€, for 467154 units of A and 93722 units of B sold). The screen shows 2.80 for A-TO [screen Profit/Product, P0, p.132]; see `../05_KNOWN_ISSUES.md`.
- Administrative cost per unit sold 3.37 € (560 876 units sold).

### Break-even [§6.5.6 p.72]
- "The break-even point is the quantity of a product which must be sold on a channel to balance the costs."
- Unit contribution = net income from the sale of one unit (minus rebates) − its variable cost (variable manufacturing or purchase cost, plus variable commercialization and administrative costs if any).
- Break-even point of a product-channel = fixed costs divided by the unit contribution.
- The manual suggests using the DEC and RES spreadsheets for this.
