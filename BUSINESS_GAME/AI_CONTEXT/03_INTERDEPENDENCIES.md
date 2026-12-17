# 03 — Interdependencies: how the functions are linked in the manual

Scope: the links, formulas and time lags that the manual itself states, grouped by chain. Facts only: nothing is calculated or recommended here. References are `[§section p.page]`. Decision numbers are those of the decision sheet (`01_DECISIONS.md`).

The brief of the assignment names this chain: "an increase in your production capacity will require more raw materials, the financing of which will have to be anticipated so as not to weigh on your cash flow. Once manufactured, these products will have to be sold while considering the seasonality specific to the industry and the market's capacity to digest this additional production according to the selling price you will have determined based on your costs. Production, purchasing, finance and marketing are all linked" [`2026- Strategic Audit and Planning.pdf`, p.2].

## 1. Required production → machines → workers → real production

### Symbols used by the manual [§3.5.1 p.36; §3.5.2 p.36; §3.5.3 p.36]
| Symbol | Meaning |
|---|---|
| N | Permanent workers on payroll at the beginning of the period = payroll at the end of the previous period + recruitments − retirements − lay-offs |
| pvr | Paid vacation rate of the period |
| Na | Workers available for M1 and M2 machines: Na = N(1 − pvr) − 200 |
| Nn | Workers needed: Nn = (M1 + M2) x 20, with M1 and M2 the numbers of machines put into operation |
| TCi | Maximum theoretical capacity excluding overtime of the operating machines of type Mi |
| ta | Staff absenteeism rate |
| RCi | Maximum real capacity excluding overtime: RCi = TCi (1 − ta) |
| RPi | Required production on machines Mi (the production decisions) |

### Rules
- Workshop M (first stage, all products) needs 200 people and has unlimited capacity. Each M1 or M2 machine in service needs 20 workers. Intermediate products cannot be stocked [§3.3.1 p.29-30]. If workshop M does not have 200 workers, M1 and M2 cannot produce [§4.1.2 p.39].
- If Nn is greater than Na, the remainder is supplied by seasonal workers. If Nn is smaller, the excess staff becomes temporarily unemployed [§3.5.1 p.36].
- If RPi ≤ RCi: production is achieved, part of the capacity stays unused [§3.5.3 p.36].
- If RCi < RPi ≤ TCi: absenteeism is automatically compensated by overtime [§3.5.3 p.36].
- If RPi > TCi: overtime must be scheduled, which happens automatically. It is possible only if there is no temporary unemployment on the Mi lines: either all Mi lines operate, or some are inactive and there is no temporary unemployment [§3.5.3 p.36; §3.4.2.1.1 p.33].
- "The collective agreement forbids scheduling overtime if there are permanent workers temporarily unemployed. However, you can schedule overtime on the machines of a given workshop whether M1 or M2, if all machines of this workshop are operational." In that case there can simultaneously be temporary unemployment in the other workshop [§3.4.2.1.1 p.33].
- Ceiling: the maximum theoretical capacity including overtime is 1.3 x TCi; workers cannot do more than 30 % overtime, scheduled or compensating absenteeism. Absenteeism also applies to scheduled overtime [§3.5.3 p.36; §3.4.2.1 p.32].
- "Maximum staff availability capable of working including overtime on lines M1 and M2 is thus [N(1-pvr) - 200] x (1-ta) x 1.3 without strikes." [§3.5.3 p.36]
- Overtime in workshops M1 or M2 creates overtime in workshop M. Overtime cannot be assigned to only part of the production staff [§3.4.2.1 p.32].
- If the maximum overtime is already scheduled, absenteeism cannot be compensated and the full scheduled production is not achieved [§3.4.2.1.2 p.33].

### Capacity of the machines
- TCi of a period equals that of the previous period, minus 5 % if no maintenance was undertaken during the previous period [§3.5.2 p.36]. With a maintenance contract (decision 86) capacity at the end of the period is 100 % of capacity at the beginning; without it, 95 % the following period, for all machines, operating or not [§3.4.3.2 p.34].
- Original M1 machines: 617 310 units for 18 machines in period 0, i.e. an average capacity of 34,295 units per machine as printed in the manual [§3.4.5 p.35]. New M1: 65 000 units. New M2: 60 000 units per period [§3.4.2.2 p.33].
- Machines ordered in Q are delivered, operational and paid in Q+1 [§3.4.2.2 p.33]. An original M1 machine sold still runs during the quarter of the sale [§3.4.4 p.34].
- M1 machines make A and B; M2 machines make only C; the machine-hours and labour for one unit of B are identical to those of one unit of A [§3.3.1 p.29-30; §1.3.2.1 p.13].

### Cost of the staffing choice
- Seasonal or part time worker: average wage 150 % of the wage of a permanent worker in the quarter employed [§4.4.1.1 p.41].
- Temporarily unemployed worker: 50 % of the wage of a normal worker, plus insurance costs through social security contributions on the reduced salary; the worker cannot resume work during that quarter [§4.4.1.2 p.41-42].
- Overtime: 20 % increase of the hourly cost for the fraction not exceeding 10 %; 30 % increase for the fraction between 10 % and 30 % of normal working hours [§4.4.2 p.42].
- Absenteeism: short absences that reduce production without reducing costs; cannot be compensated by calling excess staff [§4.5.1 p.42].
- Strike: the cost of strikes represents half of the cost of a normal worker [§4.6 p.42].

## 2. Production → raw materials

- Units of raw material per unit produced: A 5, B 7, C 10 [§3.2.4 p.29].
- The quality decision is the percentage of N per unit; the rest is S [§3.2.2.1 p.27]. N is the natural material giving good quality; S is synthetic, less costly, giving significantly inferior quality, with repercussions on demand in the short to long run [§3.2.1 p.27].
- If stock is insufficient for the required production, spot purchases are made automatically at a markup of 50 % of the highest catalogue price of the quarter, payable immediately [§3.2.3 p.28; §3.2.3.4 p.29].
- The quantities of a contract "automatically arrive at the beginning of each of the periods covered in the contract", without a new order [§3.2.3.2 p.28]. Surplus raw material cannot be resold [§3.2.3.2 p.28].
- Raw materials and finished goods do not become obsolete and cause no physical storage cost; financing the stock can be costly [§5.2.1.1 p.47]. **Game update:** from period 2, "Inventory management" service: 70 K€ fixed plus 1 %, 2 % and 4 % of the end-of-period value of raw material and finished product stocks by slice (0 to 6 000, 6 000 to 12 000, beyond 12 000 K€) (`GAME_LOG/RULE_UPDATES.md` U13). Reminder sent in Quarter 2 (U40); 201 K€ charged in the test game for a stock of 9 532 K€ (U28).

## 3. Activity → costs that follow volume (values of period -3)

| Driver | Cost | Index | Ref |
|---|---|---|---|
| Unit manufactured | Energy of the manufacturing lines 1 € | GPI | [§6.1.1.1.1 p.57] |
| Unit manufactured | Subcontracted packaging 0.60 € | GPI | [§6.1.1.1.1 p.57] |
| Unit manufactured | Variable manufacturing costs 0.20 € | GPI | [§6.1.1.1.2 p.58] |
| Machine in service | Maintenance 9 000 € per quarter, if the contract is signed | GPI | [§3.4.3.2 p.34] |
| Unit sold on TO / on MR | Transport on sales 0.24 € / 0.10 € | GPI | [§6.1.1.1.3 p.58] |
| Unit sold, per product-channel | Promotion budget decided per unit | — | [§2.4 p.22] |
| Pre-tax TO sales | Commission of TO representatives, rate decided | — | [§2.1.2.2 p.18] |
| Net sales price, per product-channel | Recycled packaging fee 2 %, if recycled packaging is chosen for that product-channel | — | [§2.6 p.23] |
| "Turnover taxes attained during the previous quarter" (as printed) | Losses on unredeemable debts, 1 % | — | [§6.1.1.5.1 p.60] |
| Sales representative or sales executive | Travelling 3 600 € and mission 2 400 € per quarter | GPI | [§2.1.4.1 p.20; §2.1.4.2 p.20; §6.1.1.1.2 p.58; §6.1.1.1.3 p.58] |
| Payroll | Social security contributions 45 %; allocation for paid vacation 8.25 % of payroll including contributions | — | [§4.3.1 p.41; §6.1.1.3.3 p.59] |

Fixed items and their index are listed in `DATA/appendix1_period-3_parameters.md` and `04_RULES/ch6_accounting_reading_results.md`.

## 4. Inflation and wages

- "Each quarter, total costs, which vary with inflation, will be increasing proportionate to the general price index of the end of the previous period." The firm has no influence on the index [§1.6.1 p.15].
- Without a decision, wages of all staff rise in proportion to the general price index of the end of the previous period. Decision 95 adds or removes purchasing power. With strict indexation there is a lag between the price index and the wage index [§4.2.1 p.40].
- All wages vary with the wage index of the company [§4.2.2 p.40].
- A significant difference in remuneration with competitors risks lower productivity or strikes; workers and sales representatives know what competitors pay [§4.2.1 p.40; §2.1.2 p.18].

## 5. Sales, purchases → cash: who pays when

| Flow | Timing | Ref |
|---|---|---|
| Sales of finished goods | Customers normally pay in 90 days, i.e. the following quarter | [§5.2.1.3 p.48; §6.2.1.4.1 p.63] |
| Sales with discount for immediate payment (decision 104) | Collected in the quarter; discount charged to financial expenses | [§5.2.1.3 p.48] |
| Bills discounted by the bank (decision 103) | Collected in the quarter; cost 0.9 times the basic short term rate | [§5.2.2.2.1 p.49] |
| VAT on sales | Disbursed one quarter after delivery, on sales net of rebates, whenever the customer pays | [§6.4.2 p.65] |
| Raw materials under contract or quarterly order | Payable in 90 days (Q+1); VAT recovered in Q+2 | [§3.2.3.1 p.28] |
| Spot raw materials, new machines, share purchases | Payable immediately; VAT on spot purchases and machines recovered one quarter after payment | [§5.2.1.2 p.48; §6.4.3 p.66] |
| Second hand M1 machines sold, clearance sales, stock exchange transactions | Settled immediately, in cash | [§5.2.1.3 p.48] |
| Wages and social security contributions | Disbursed in the period (line "Personnel" of the treasury) | [§6.5.1 p.66-67] |
| Unredeemable debts | "Evaluated for each period at 1% of the turnover taxes attained during the previous quarter"; the VAT on them is paid to the State and not retrievable | [§6.1.1.5.1 p.60] |
| Long term loan | Requested in Q, received in Q+1, first capital repayment in Q+2 | [§5.2.2.1.2 p.49; Appendix 2 p.82] |
| Short term loan | Received in the quarter requested, repaid the next quarter | [§5.2.2.2.2 p.50; §6.2.2.2.2 p.64] |
| Overdraft | Automatic; repayable the following quarter | [§5.2.2.2.3 p.50] |
| Dividends | Paid during the quarter they are declared | [§5.1.1.1.4 p.46] |
| Corporate tax | In case of gains, paid during the period as a down payment; adjusted at the end of the fiscal year (periods 0, 4, 8) | [§6.1.1.5.3 p.61] |

Only raw materials, new machines and finished goods are subject to VAT, at 20 % [§6.4.1 p.65]. Full table of time lags: `01_DECISIONS.md`, section 10.

## 6. Stocks → borrowing capacity and rating

- Short term loan ceiling: 50 % of the stocks of finished goods and raw materials of the last published balance sheet [§5.2.2.2.2 p.50]. **Game update:** newsletter of Quarter 1, "by 60% of the value of inventories"; not stated whether it replaces or adds to the 50 % (`GAME_LOG/RULE_UPDATES.md` U06). Newsletter of Quarter 2: "by 80%" (U38). Printed in the test game: 60 % of the stocks at the end of period 1, 80 % at the end of period 2 (U18, U29).
- Long term loan ceiling: total long term loans not above 40 % of the equity capital of the last published balance sheet [§5.2.2.1.1 p.48]. **Game update:** newsletter of Quarter 2: "by 80% of the shareholders' equity" (`GAME_LOG/RULE_UPDATES.md` U38). Printed in the test game: 50 % of equity less the long term debt at the end of period 1, 80 % at the end of period 2 (U18, U29).
- If total short term bank debt (short term loan and overdraft) exceeds equity capital (registered capital and reserves) of the last published balance sheet, the overdraft is terminated and the company is declared bankrupt [§5.2.2.2.3 p.50; §5.4 p.55].
- In case of a shortage of finished goods, customers can turn to competitors "but once they resort to your rivals, they do not always return" [§5.2.1.1 p.48].

### FIN007 rating [§5.2.2.3 p.50-51]
Applies from period 2, introduced in period 1 [§5.2.2 p.48]. It multiplies the basic short and long term rates of the memo. Bank discount and overdraft rates are not adjusted.

| Ratio | Definition | Value | Partial rating |
|---|---|---|---:|
| R1 "Balance Sheet Structure" | Equity capital of the period divided by total liabilities | R1 > 50 | 1 |
| | | 33 < R1 ≤ 50 | 2 |
| | | R1 ≤ 33 | 3 |
| R2 "Circulation of Finished Goods Stock" | Average stock of finished goods (opening + closing, divided by 2) divided by net pre-tax turnover | R2 < 10 | 1 |
| | | 10 ≤ R2 < 50 | 2 |
| | | R2 ≥ 50 | 3 |
| R3 quality of collection forecasts | Absolute value of collections of the period minus the collection forecast | R3 < 10 | 0.5 |
| | | 10 ≤ R3 < 33 | 1 |
| | | R3 ≥ 33 | 1.5 |
| R4 quality of disbursement forecasts | Absolute value of disbursements of the period minus the disbursement forecast | R4 < 10 | 0.5 |
| | | 10 ≤ R4 < 33 | 1 |
| | | R4 ≥ 33 | 1.5 |

The FIN007 notation is the sum of the four partial ratings.

| FIN007 rating | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bonus / premium applied to the rates | 0.75 | 0.85 | 0.95 | 1.00 | 1.05 | 1.15 | 1.25 |

- The reimbursement of short-term receipts is counted in total collections, so it enters R3; the purchase of short-term receipts is made after total disbursements, so it does not enter R4 [§5.2.2.3.3 p.50-51].
- The "Messages" screen prints, under "Management ratios (in percentages)": "Net equity / Total Liabilities", "Stocks of finished products", "Quality of cash in forecasts", "Quality of cash out forecasts", then "Bonus / Penalty coefficient on future loans rate" [screen Messages, p.107, 116, 125, 134]. Matching by content, not given by the manual: these are R1, R2, R3, R4 and the bonus / premium.
- Ratio values and the bonus / premium are published in the results [§5.2.2.3.4 p.51]. Displayed for periods -3 to 0: `DATA/history_market_competition.md`, screen Messages.

## 7. Cost of money [§5.2.2 p.48; §5.3.1 p.53]

| Instrument | Rate |
|---|---|
| Long term and short term loans | Basic annual rate of the memo of the period in which the loan is taken, times the FIN007 bonus / premium from period 2 |
| Overdraft | Twice the short term rate |
| Bank discount | 0.9 times the short term rate |
| Short-term receipts (placement of surplus cash, automatic) | 80 % of the basic rate of short term loans of the resale period |
| Early repayment of the last long term loan (decision 106) | 1 % of outstanding capital times the number of periods normally remaining [§5.2.2.1.3 p.49] |

- Rates of the memo are annual [§5.2.2 p.48]. The manual writes the 10 % per year of the exceptional loan as "2.5% per quarter on the outstanding amounts owed" [§5.2.2.1.1 p.48], and the loan granted by the firm as 2 % per quarter [§6.2.1.2 p.63] for 8.00 % annual in Appendix 1 [p.80].
- Short-term receipts: the manual sets the necessary cash reserve at 400 000 €. "If at the end of the period, your funds exceed this value by over 200 000€, the surplus will automatically be placed by your bank in short-term receipts amounting to 200 000€." Refunded with interest the following period [§5.3.1 p.53].
- The manual invites comparing the cost of the discount for immediate payment with "the marginal funding of your working capital" [§5.2.1 p.47].

## 8. Result → tax → reserves → dividends → share

- The result of a period is the net profit or loss after corporate tax; it is added to reserves the following quarter. Reserves are reduced by dividends decided in the period [§6.2.2.1.3 p.64; §6.2.2.1.5 p.64].
- Corporate tax: 50 % at the beginning of the game, 34 % in period 1. **Game update:** 42 % announced instead (`GAME_LOG/RULE_UPDATES.md` U09); 34 % applied in the result of the real period 1 (U51). Gains on the sale of machines or shares are short term and taxed at the standard rate [§6.1.1.5.3 p.61; §3.4.4 p.35; §5.3.2.3 p.54].
- Dividend ceiling: see decision 105 in `01_DECISIONS.md` [§5.1.1.1.4 p.46].
- The share value "results from the real value of the company, its past financial results, its distributed dividends as well as the interaction between the supply and demand of that share" [§5.1.1.1.2 p.46].
- A capital increase is possible only if the share price is not below the nominal value of 20 €, and a successful one lowers the rate through dilution [§5.2.3.1 p.51; §5.2.3.2 p.52].
- Equity capital feeds the long term loan ceiling, the bankruptcy test and ratio R1 (section 6).

## 9. Marketing variables → demand and image

- The image "is built over time based on all your decisions on prices, advertising, promotion and quality and their variability". Inconsistency of decisions over time has a negative effect. The reactivity of distribution channels is not the same as that of final buyers, mass distribution being the fastest [§2.8 p.24].
- Persistence stated by the manual: price [§2.2.6 p.21], advertising, partly on the following period [§2.3.1 p.22], quality [§2.6.1 p.23]. For promotion the studies conflict [§2.4.3 p.22].
- Elasticities are not identical for each product and on each channel for price, advertising and quality [§2.2.6 p.21; §2.3.1 p.22; §2.6.1 p.23]. For promotion the manual says only that elasticity "was not the same on each channel" [§2.4.3 p.22].
- Sales representatives: their visits "play an important part in the placement and the size of the orders" on TO [§1.2.2.1 p.12].
- Channel interaction: TO retailers threaten reprisals if the same products are distributed on both channels; "no one in the industry is able to predict the result in this scenario" [§1.3.1 p.13]. TO retailers watch MR discounts [§2.2.1 p.20].
- Substitution: when a product is absent from a channel or out of stock, demand can carry over to another brand, another product of the same brand, the other channel, or disappear; these carry-overs depend on price, quality, value for money, image, promotion [§2.9.2 p.24-25].
- Launch period: demand probably halved in the first period of a new product-channel [§2.5 p.23].
- The products of this industry already distributed by supermarkets are mainly imported, relatively cheap and of average quality [§1.3.1 p.12]. All retailers can distribute imported products [§1.1 p.11]. Tariff measures protect local firms; average import prices and quantities sold are published each period [§1.4 p.14].

## 10. Calendar effects

| Game period | Quarter named by the manual | Paid vacation rate [§4.7 p.43] | Other dated events |
|---|---|---:|---|
| P1 | first | 3.5 % | New fiscal year [§1.1 p.11]; corporate tax 34 % [§6.1.1.5.3 p.61], 42 % announced in game (U09); delivery of 2 000 000 units of S [§3.2.3.2 p.29]; share transactions not authorized [§5.3.2 p.53]; FIN007 introduced [§5.2.2 p.48]. In game: capital increases forbidden P1 to P3 (U12); decisions 87, 88, 96 and recycled packaging open (U01 to U04); reconditioning offered (U15) |
| P2 | second | 4 % | FIN007 rating takes effect [§5.2.2 p.48]; stock purchasing still forbidden [§5.3.2.1 p.54]. In game: storage costs start (U13) |
| P3 | third | 21 % | Share transactions "should be starting" [§5.3.2 p.53] |
| P4 | last | around 4.5 % | End of fiscal year: tax adjustment [§6.1.1.5.3 p.61]; yearly balance sheets and income statements of all firms published [§7.1 p.74; §7.3 p.76] |
| P5 | first | 3.5 % | |
| P6 | second | 4 % | |
| P7 | third | 21 % | |
| P8 | last | around 4.5 % | End of fiscal year; yearly accounts published [§7.1 p.74] |

- The rate of the last quarter depends on the balance of the paid vacation accounts; it was 3.58 % in period 0 [§6.1.1.3.5 p.60].
- Retirement: "At the beginning of each odd quarter, 20 permanent workers retire" and cannot be replaced [§3.3.2.2.2 p.31]. Number of workers at the end of periods -3, -2, -1, 0: 580, 580, 560, 560 [screens General Infos, p.106, 115, 124, 133].
- Seasonality of demand: product A has a strong seasonal pattern (table in `02_STARTING_POSITION.md`) [§1.2.2.1 p.12]; the seasonal effect of B is opposite to that of A, amplitude not well known [§1.3.2.1 p.13]; that of C would be the same as A [§1.3.2.2 p.13]. The firm launches its collections twice a year [§1.2.2.1 p.12].
- The automatic adjustment by seasonal workers or temporary unemployment "enables you a certain readjustment to seasonal needs. It also enables you not to let your machines run at a slow pace during the summer quarter." [§3.5.1 p.36]
