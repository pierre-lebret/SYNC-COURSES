# Mirage strategy

Universe 33, Team 05, firm 5. Single reference for periods P1 to P8.

**Status: version 1.3 of 16 December 2026. Validated by the team for P1.** It merges the strategy charter v0.2 and the corporate strategy v0.1 and replaces both. It takes in the documents of Quarter 1, the professor's advice and the team's guideline. This is not the 4-page "Strategic Audit and Planning" to hand in. It is the internal reference behind it.

**Warning, 16 December 2026, 13:30.** The results of the test round DE1 (period 1) contradict the demand assumptions of this version: B-MR sold 50 KU for 90 planned, A-TO 541 KU for 560, and both markets react to price far more than assumed. The cost side of the model is confirmed. This document must be re-based before the next real decision. Figures: `AI_CONTEXT/GAME_LOG/DE1.md`. Analysis: `RESULTAT/P1/ANALYSE_DE1.md`.

**Warning, 16 December 2026, 19:45.** This version was not re-based before the real decision D1. Still valid: the guideline (section 2.1), the cost model, the financial guardrails (section 6.3) and the review routine. Replaced by `ETAT_ACTUEL.md` (folder root) and by `DECISION/P1/DECISION_FINAL_OFFICIAL.md`: the portfolio (the team now specialises in product A, sold on TO and MR; B is no longer produced, its MR stock is sold off, B-TO is not launched), the prices (A at 20.60 €, B-MR at 19.00 € net), the demand assumptions, the P1 decision set of section 9 and the quantified objectives of section 5. To be rewritten once the results of the real period 1 are in.

## 1. How to use this document

**Order of authority.** (1) Information received in the game, logged in `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md` (rows U01 to U16 today). (2) Facts of the manual and of the P0 screens, in `AI_CONTEXT/`. (3) The professor's advice, `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`. (4) This document: the team's choices, calculations and assumptions.

| Mark | Meaning |
|---|---|
| `[§3.4.2.2 p.33]`, `[screen Stocks, P0, p.133]`, `[U13]` | Fact from the manual, from a result screen, or from a row of `RULE_UPDATES.md` |
| **CALC** | Computed for this document. The script is `STRATEGY_REVIEW/_build/model.py` |
| **ASSUMPTION** | A hypothesis of the team, to be replaced by an observed value as soon as there is one |
| **DECISION** | A choice of the team. It changes only at a review (section 6.4) and the change is logged in section 11.4 |

**For an AI assistant.** Before proposing decisions for a period, read `RULE_UPDATES.md`, `PROFESSOR_ADVICE.md`, the log of the last round, then this document. Check each proposal against sections 2.3 and 6. Say so when a proposal departs from a DECISION or from the professor's advice. Recompute with the screens of the period: the euro figures below rest on sales scenarios and on an inflation of 4.5 % per quarter. They are orders of magnitude, not forecasts.

This document was prepared with an AI assistant (Claude) from the team's diagnosis, the team's 4-page draft, the manual and the documents of the game. The 4-page document must remain the team's own writing and must document its use of AI [`2026- Strategic Audit and Planning.pdf`, p.2].

## 2. The strategy on one page

### 2.1 Guideline (DECISION)

A premium brand that people can afford, in the manner of Sandro: superior material, a price that holds, few discounts, a strong social and environmental commitment. Growth every year, financed without financial risk.

**How the team is graded** (team note of 16 December): 60 % on the operating result, 40 % on the CSR result. Two consequences. The first indicator of this document is the operating result, before the net result. CSR is funded as a line of the plan, not as an option.

### 2.2 Six choices (DECISION)

1. **Two product-channels for eight quarters: A-TO and B-MR.** A-TO is the premium core. B-MR sells its stock in year 1, then is produced again in year 2. No B-TO, no A-MR, no product C.
2. **Fill the lines.** Labour is a fixed cost. The 18 original M1 are reconditioned in P2 (+44 % of capacity per line) and no new machine is bought.
3. **Lowest cost.** Survey F in P1. No seasonal staff in the quarters of paid vacation. Raw material N bought on four-period contracts.
4. **Stock is now a cost.** From P2 the stock pays a storage service [U13]. Finished goods and raw materials are kept close to need.
5. **CSR is 40 % of the grade.** Recycled packaging on both product-channels, budgets 87 and 88, social effort, research and development, no lay-off, every whole crew of permanent workers on a line. The amounts are calibrated on the two test rounds.
6. **Cash first.** No overdraft. Working capital financed by short-term credit, investment by a long-term loan. No dividend.

### 2.3 Where the professor's advice is applied

Items A0 to A9 of `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`.

| Advice of the professor | Answer of this document |
|---|---|
| A1. The more a machine with fixed costs produces, the lower the unit cost | Choices 1 and 2: reconditioned lines carry A and B. One more unit of A costs 8.79 € and one more unit of B 7.34 €, for prices of 21.80 € and 20.83 € net (section 3.2) |
| A2. Calculate the cost price | Unit economics of section 3.2, recomputed after each result |
| A3. Calculate the working capital | Cash budget of P1 (section 3.5). Stock value from 17.8 M€ to 9.2 M€ in year 1 |
| A4. Is a new machine worth it? | No, at 550 K€ [U14]. Reconditioning costs 5.33 € per unit of capacity, a new M1 that replaces an original line 17.91 € (section 5.4) |
| A5. Consistent distribution, at most two channels, no change of strategy | Choice 1. The two product-channels of P0 are kept for the whole game |
| A6. Produce at the lowest cost | Choices 2, 3 and 4 |
| A7. Use surveys, but only those that improve production. Purchase contracts in advance | Survey F once. Survey G from P1, at the team's request. A, B, C, D and E are not bought. N contracts of four periods in P1 and P5 |
| A8. Payroll, production cost | Survey F cuts the payroll of supervision and administration by 12 % [§7.2.6 p.75]. Permanent workers all on the lines |
| A9. Cash. Working capital by short-term credit, investment by long-term credit | Bills discounted and short-term loan in P1. Long-term loan of 2,000 K€ for the reconditioning and the research budget (section 7.4) |
| A0. CSR | Section 4.3 |

Reading retained for A5, after the team's answer: at most two product-channels, which also means one product on each of the two channels TO and MR. Reading retained for A7: "contrats d'achat en avance" are the multi-period raw material contracts (decisions 80 to 83).

### 2.4 Objectives in short

| | Last 4 quarters | Floor | Central (announced) | Ambition |
|---|---:|---:|---:|---:|
| Year 1 revenue, M€ | 40.9 | 46.1 | ≥ 55 | ≥ 58 |
| Year 2 revenue, M€ | | 54.9 | ≥ 60 | ≥ 75 |
| Year 1 operating result, M€ | 1.1 | −3.5 | ≥ −0.3 | ≥ +3.6 |
| Year 2 operating result, M€ | | +3.2 | ≥ +8.8 | ≥ +13.8 |
| Operating result P1 to P8, M€ | | −0.2 | ≥ +8.5 | ≥ +17.4 |
| Net result P1 to P8, M€ | −0.2 | −5.5 | ≥ +1.8 | ≥ +8.4 |
| Cash at each quarter end | 0, overdraft 702 K€ | ≥ 400 K€, no overdraft | same | same |
| CSR | Not displayed at P0 | | Rank set at G0 | 1st of the five firms |

Revenue targets are those of the previous version, kept at the team's request. Floor: low scenario with the prudent response of section 6.3. Central: central scenario. Ambition: high scenario for the results, the team's 4-page draft for revenue. All results are **CALC**.

**What the numbers say (CALC, section 5).** Year 1 is the year that pays: survey F (596 K€), the reconditioning (1,440 K€), the CSR budgets and the new storage cost. The central scenario gives 53.6 M€ of revenue and an operating result of −0.3 M€ in year 1 (+1.8 M€ before F and the reconditioning), then 66.0 M€ and +8.9 M€ in year 2. These figures carry the price of B held at 22.40 € with no extra volume counted: a B volume 12 % higher, the break-even of that choice, adds 1.0 M€ over the game. Under the same rules, the logic of the previous version (B-MR run off then closed, no reconditioning, CSR budgets at zero) gives +3.8 M€ over the eight quarters against +8.6 M€ for this plan.

## 3. Starting point

### 3.1 The firm at the end of P0

| Item | Value | Source |
|---|---|---|
| Sales and operating result of P0 | 11,576 K€ and 733 K€. Net result 254 K€ | [screen Income Statement, P0, p.129] |
| Last four quarters | 40,890 K€ of sales, 1,139 K€ of operating result, −201 K€ of net result. **CALC** | [`RES_F05.XLS`] |
| Finished goods | A-TO 427,040 U (0.91 quarter of P0 sales). B-MR 434,681 U (4.64 quarters). 11,557 K€ | [screen Stocks, P0, p.133] |
| Raw materials | N 4,559 KU, 3,662 K€. S 3,708 KU, 2,622 K€, plus a last delivery of 2,000 KU in P1 | [screen Raw Materials, P0, p.135; §3.2.3.2 p.29] |
| Cash | 0, with an overdraft of 702 K€ at twice the short-term rate | [screen Balance Sheet, P0, p.130] |
| Equity and debt | Net equity 25,382 K€, 67 % of the balance sheet. Long-term debt 4,900 K€ | [p.130; screen Messages, P0, p.134] |
| Means | 18 original M1 at 34,295 U each. 560 workers. 35 TO and 12 MR sales representatives | [§3.4.5 p.35; screen General Infos, P0, p.133] |
| Markets in P0 | A-TO 2,580 KU, firm 18.1 %, imports 9.5 % at 17.81 €. B-MR 605 KU, firm 15.5 %, imports 22.6 % at 17.35 €. **CALC** | [screen Competition, P0, p.134] |

### 3.2 What one unit earns

P0 accounts per unit sold, in € [screen Profit/Product, P0, p.132]:

| Per unit | A-TO | B-MR |
|---|---:|---:|
| Net price | 20.60 | 20.83 |
| Cost of units sold | 12.83 | 13.98 |
| Selling and marketing | 2.80 | 3.64 |
| Contribution before administration | 4.97 | 3.21 |
| Operating result after administration | 1.60 | −0.16 |

These are full costs: they include the wages of the workers, which are paid whether the lines run or not. What one more unit costs in P1 is different (**CALC**):

| One more unit in P1 | A-TO | B-MR |
|---|---:|---:|
| Net price | 21.80 | 20.83 |
| Raw material | 5.51 (5 N at the contract price) | 3.86 (3.5 N. The 3.5 S are already paid) |
| Energy, packaging, variable costs | 2.15 | 2.15 |
| Transport, promotion, commission, packaging royalty | 1.13 | 1.34 |
| **Contribution** | **13.01** | **13.49** |

This is why volume moves the result, and why B-MR, which looks loss-making in the P0 accounts, is worth producing once its stock is sold: it uses lines and workers that are already paid, and synthetic fibre that is already bought.

### 3.3 What Quarter 1 changed

| Fact | Consequence for the plan |
|---|---|
| Storage service from P2: 70 K€ plus 1 %, 2 % and 4 % of the stock value by slice [U13] | The P0 stock (17,841 K€) would cost 484 K€ a quarter (**CALC**). The S stock, which the previous version left unused, now costs 2 to 4 % of 4,036 K€ each quarter |
| Reconditioning: 80 K€ per original M1, +15,000 U per quarter each, once, whole fleet, expensed at once [U15] | 1,440 K€ for 270,000 U a quarter |
| New M1 at 550 K€, M2 at 330 K€ [U14] | Twice the indexed price the previous version used (351.5 K€) |
| Second-hand M1 at 5 K€ [U07] | An original M1 is never sold: book value 121.5 K€ [§3.4.4 p.34] |
| Corporate tax 42 % instead of 34 % [U09] | Net results are lower. The operating result is not affected |
| Rates 23 % long term, 25 % short term [U08] | Bank discount at 5.6 % a quarter, short-term loan at 6.25 %, overdraft at 12.5 % (**CALC**, annual rate / 4) |
| Capital increase forbidden in P1 to P3, share dealing in P1 and P2 [U11, U12] | No equity financing. Debt only |
| Decisions 87, 88 and 96 documented, recycled packaging linked to the CSR indicator [U01 to U04] | Section 4.3 |
| Product C: R&D index above 50 [U05] | Not pursued: it would be a third product-channel |
| Possible control of industrial prices [U10] | Price rises stay at the level of inflation |

### 3.4 Paid vacation and capacity

Twenty workers retire at the start of each odd quarter and cannot be replaced [§3.3.2.2.2 p.31]. Paid vacation takes 3.5, 4, 21 and 4.5 % of the workforce in the four quarters of a year [§4.7 p.43]. Workshop M always needs 200 workers and each line 20 [§3.3.1 p.29].

| | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Permanent workers | 540 | 540 | 520 | 520 | 500 | 500 | 480 | 480 |
| On paid vacation | 19 | 22 | 109 | 23 | 18 | 20 | 101 | 22 |
| Lines they can serve | 16.1 | 15.9 | 10.5 | 14.8 | 14.1 | 14.0 | 9.0 | 12.9 |
| Capacity of those lines, original M1, KU | 510 | 478 | 319 | 447 | 447 | 447 | 255 | 383 |
| Same lines reconditioned, KU | 734 | 688 | 458 | 642 | 642 | 642 | 367 | 550 |
| Production planned, A + B, KU | 433 | 436 | 389 | 524 | 650 | 630 | 497 | 668 |
| Lines in service | 16 | 15 | 10 | 14 | 15 | 14 | 11 | 15 |
| Seasonal workers | 0 | 0 | 0 | 0 | 18 | 0 | 41 | 42 |
| Technical unemployment, % of workers | 0.2 | 3.4 | 2.1 | 3.2 | 0 | 0 | 0 | 0 |

**CALC.** Lines = [workers × (1 − vacation rate) − 200] / 20 [§3.5.1 p.36]. Capacity = whole lines × capacity per line × 0.93. **ASSUMPTION:** attendance of 93 % as in P0, no hiring. Planned production and lines: central scenario.

Reading. In P3 and P7 a fifth of the workers are away: the original lines they can serve make 319 and 255 KU, less than the quarter needs. The previous version answered with a stock built one quarter ahead and with seasonal staff paid 150 % [§4.4.1.1 p.41]. With the reconditioning, P3 is covered without any seasonal staff, and P7 with two crews of seasonal staff. The stock built in P6 for P7 is kept (section 7.2). The cost of paid vacation is also provisioned at 8.25 % of the payroll each quarter [§6.1.1.3.3 p.59]: the personnel expense of P3 and P7 is lower than the cash paid.

### 3.5 The cash position of P1

Budget of P1 in K€, central scenario. **CALC.**

| Receipts already written in the P0 balance sheet | | Payments of P1 | |
|---|---:|---|---:|
| Collections on P0 sales | 9,411 | Overdraft and its interest | 790 |
| VAT refund on purchases paid in P0 | 763 | Raw materials delivered in P0 | 4,577 |
| Financial revenue | 30 | VAT on P0 sales | 2,315 |
| | | Personnel | 4,979 |
| | | Services, transport, duties, of which survey F 596 and budgets 87 and 88 150 | 3,722 |
| | | Research and development | 100 |
| | | Loan repayments and long-term interest | 432 |
| **Total** | **10,204** | **Total** | **16,916** |

The gap before financing is **−6,712 K€** (−6,601 in the low scenario, −6,848 in the high one). It hardly depends on P1 sales, which are collected in P2. Two causes: 4,341 K€ of P0 sales were collected early thanks to the 7.5 % discount, and P1 pays the raw materials delivered in P0 [screen Cash situation, P0, p.131]. Financing in section 7.4.

## 4. Positioning and portfolio

### 4.1 Portfolio (DECISION)

| Product-channel | Role | Choice |
|---|---|---|
| A-TO | Premium core | About 1,920 KU a year, share of at least 18 %. 100 % natural fibre. Price follows inflation, premium built step by step |
| B-MR | Volume on lines already paid | Year 1: no production, the 435 KU in stock are sold with the P0 levers. Year 2: produced at the pace of sales, about 100 KU a quarter, at 50 % N. It uses 3.5 U of the S stock per unit |
| B-TO, A-MR, C-TO, C-MR | Excluded | A third product-channel is ruled out (advice A5). A in mass retail would set the TO retailers against the firm [§1.3.1 p.13] |

Why B stays in mass retail and does not move to traditional outlets: the stock is there and must be sold there, the B-MR market is eight times the B-TO market (605 KU against 74 KU in P0), and the government intends to favour supermarkets [Telex P1, TX10]. Moving B would be the change of strategy the professor warns against. What would reopen the question at G4: a B-MR contribution below 5 € per unit two quarters in a row, or imports above 35 % of the B-MR market.

### 4.2 Premium translated into game levers (DECISION)

| Trait | Decisions | Rule |
|---|---|---|
| A price that holds | 11, 41 | A-TO: follow the last published inflation, rounded to 0.05 €. B-MR: held at 22.40 € in P1, then the rule of section 7.1. Never lowered. On A-TO, a premium over the mean price of the other domestic firms of 0 to +3 % at P4 and +3 to +5 % at P8, only while the share holds. No rise above inflation while a price control is announced [U10] |
| Superior material | 14, 45 | A at 100 % N, never lowered. B-MR at 50 % N while the S stock lasts. A step of +10 points is examined at G4 |
| Strong brand, few discounts | 78, 12, 43 | TO advertising raised by 50 K€ a quarter when the share follows, capped at 5 % of sales. Promotion 0.30 € on A-TO, 0.80 € on B-MR, rebate 7 % |
| Responsible product | 15, 46 | Recycled packaging on both product-channels, every period |

The image is built from all decisions on price, advertising, promotion and quality and from their stability [§2.8 p.24]. Two working rules follow: one lever moved at a time, and a price that is never reversed.

### 4.3 Corporate social responsibility: 40 % of the grade (DECISION)

**What is known.** The results show a "CSR" tab with an overall indicator and three named components: "Waste Management and Recycling" (decision 87), "Adaptations and Accessibility" (decision 88), each from 0 to 100, and recycled packaging, whose weight is proportional to the number of product-channels activated. The same tab shows a "Research and Development Index" (decision 96). No weight is given [U01 to U04]. Decisions on human resources also influence the indicator [§4.8.5 p.44], and the rate of technical unemployment is published with each result [§4.8.1-4.8.3 p.43].

| Lever | Decision | Rule | Cost (CALC, central) | Effect on the operating result |
|---|---|---|---|---|
| Recycled packaging, A-TO and B-MR | 15, 46 | YES every period. Two product-channels out of two | 2 % of net sales: 1,071 K€ in year 1, 1,319 K€ in year 2 | Full. Of which B-MR 180 and 224 K€ |
| Recycling budget | 87 | 75 K€ a quarter, recalibrated on the CSR tab | 300 K€ a year | Full |
| Adapted arrangements | 88 | 75 K€ a quarter, recalibrated on the CSR tab | 300 K€ a year | Full |
| Social effort | 101 | 0.5 % of the payroll, once, in P1. Cannot be reduced [§4.3.2 p.41] | 25 to 32 K€ a quarter with social charges | Full |
| Employment | 94, 89 | No lay-off. Every whole crew of 20 permanent workers runs a line: technical unemployment below 4 % | 320 K€ over the game against a policy at 10 % | Full |
| Research and development | 96 | 100 K€ a quarter from P1 to P5 | 500 K€ of cash | 189 K€ over the game: amortized over 4 years [U04] |
| Natural fibre | 14 | A at 100 % N | None | None |

**What it adds up to (CALC).** About 1.8 M€ in year 1 and 2.0 M€ in year 2, packaging included and research excluded, 3.2 % of revenue. Without the budgets 87 and 88, the social effort and the research budget, the operating result of the eight quarters would be 1.6 M€ higher. That is the price of the 40 %.

**Calibration on the two tests.** The amounts that move the indicators are not given. DE1 and DE2 are entered with the same commercial decisions and two levels of CSR effort (section 9). The rule, at G0 and after each result: a component in the lower half of its 0 to 100 scale gets 25 K€ more; a component in the upper half stays where it is. Each step of 25 K€ on both budgets costs 0.2 M€ of operating result a year.

**Why 75 K€ and not 100 (DECISION, v1.2).** Nothing says which amount moves the indicators. The two budgets are fully expensed and can be changed every period: starting at 75 and raising on evidence costs less than starting at 100. The research budget stays at 100 K€: it weighs 6 K€ a quarter on the operating result per 100 K€ spent, and its benefit needs an index above 50, which a slower budget may never reach.

**Research and development.** It serves two things: the index of the CSR tab, and a cut of up to 15 % in the raw material used once the index is above 50 [U04]. An index above 50 is "rarely" reached in two or three periods, and up to 20 % of a period's budget can be lost. Stop rule: if the index is below 25 at the end of P3, the budget stops. Product C is not a goal.

## 5. Quantified objectives

### 5.1 Three scenarios (ASSUMPTION)

| Sales in KU | P1 | P2 | P3 | P4 | Year 1 | Year 2 |
|---|---:|---:|---:|---:|---:|---:|
| A-TO low | 500 | 451 | 344 | 420 | 1,715 | 1,715 |
| A-TO central | 560 | 505 | 385 | 470 | 1,920 | 1,978 |
| A-TO high | 620 | 559 | 426 | 520 | 2,125 | 2,231 |
| B-MR low / central / high | 60 / 90 / 120 | 70 / 100 / 130 | 85 / 120 / 155 | 65 / 95 / 120 | 280 / 405 / 525 | 280 / 425 / 545 |

Central A-TO is the same quarter of last year, rounded, then +3 % in year 2. Low and high are −10.7 % and +10.7 %. B-MR central continues the 94 to 107 KU of the last two quarters, then +5 % in year 2. None of these lines is a forecast. They frame decisions.

Other assumptions: inflation of 4.5 % a quarter. Price of A raised by the same rate after P1. Price of B held at 22.40 € in P1, then raised by the same rate from that level, with no extra B volume counted. Rates and tax of Quarter 1 unchanged. No sales uplift counted for recycled packaging, advertising or the CSR budgets, while their cost is counted. No saving of raw material counted for research and development.

### 5.2 Objectives at the end of year 1 (P4) and year 2 (P8)

| KPI | Reference | Floor Y1 | Central Y1 | Ambition Y1 | Floor Y2 | Central Y2 | Ambition Y2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Revenue excl. tax, M€ | 40.9 | 46.1 | ≥ 55 (model 53.6) | ≥ 58 | 54.9 | ≥ 60 (model 66.0) | ≥ 75 |
| Operating result, M€ | 1.1 | −3.5 | −0.3 | +3.6 | +3.2 | +8.9 | +13.8 |
| Operating result before F and reconditioning, M€ | 1.1 | −1.4 | +1.8 | +5.7 | +3.2 | +8.9 | +13.8 |
| Net result, M€ | −0.2 | −6.0 | −2.5 | +1.0 | +0.5 | +4.3 | +7.4 |
| A-TO sales, KU | 1,927 | 1,715 | 1,920 | 2,125 | 1,715 | 1,978 | 2,231 |
| A-TO share | 18.1 % | ≥ 17 % | ≥ 18 % | ≥ 18 % | ≥ 17 % | ≥ 18 % | ≥ 18 % |
| A-TO premium on other domestic firms | 0 % | 0 % | 0 to +3 % | +5 % | 0 % | +3 to +5 % | +8 % |
| B-MR sales, KU | 220 | 280 | 405 | 525 | 280 | 425 | 545 |
| Finished goods at year end, KU | 862 | 405 | 318 | 369 | 305 | 361 | 414 |
| Stock value at year end, M€ | 17.8 | 11.6 | 9.2 | 9.3 | 10.2 | 9.1 | 9.1 |
| Storage cost over the year, K€ | 0 | 888 | 719 | 629 | 841 | 727 | 727 |
| R2, finished stock / quarterly sales | 100.4 % | 54 % | 37 % | 30 % | 32 % | 29 % | 29 % |
| FIN007 rating (rate coefficient) | 7 (1.05) | 5 (0.95) | 4 (0.85) | 4 | 4 | 4 | 4 |
| R1, equity / total liabilities | 67.0 % | 64 % | 71 % | 68 % | 63 % | 73 % | 75 % |
| Short-term financing in use at year end, M€ | 0.7 | 7.6 | 2.8 | 0 | 9.1 | 1.9 | 0 |
| Equity at year end, M€ | 25.4 | 18.8 | 22.9 | 26.4 | 18.6 | 27.2 | 33.8 |
| Strikes, lay-offs | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 |
| Technical unemployment, highest quarter | 10.3 % (P-3) | ≤ 10 % | < 4 % | < 4 % | ≤ 10 % | < 4 % | < 4 % |
| Recycled packaging, product-channels | 0 of 2 | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| CSR indicator, rank among the five firms | Not displayed at P0 | | Set at G0 | Top 2 | | Set at G4 | 1st |

How the levels are built. **Central** and **Ambition:** central and high scenarios with the plan unchanged, except revenue, where the targets of the previous version are kept. **Floor:** low scenario. Its result lines use the prudent response of section 6.3. Its stock, financing, ratio and equity lines are those of the plan left unchanged, the worst case. **Reference:** P0 for stocks and ratios, the last four quarters for flows. All model lines are **CALC**.

### 5.3 Reading the table

- **Year 1 invests, year 2 collects.** In the central scenario the operating result goes from −0.3 M€ to +8.9 M€. The net result of year 1 is −2.5 M€: it also carries 1.7 M€ of financial expenses, mostly the bank discount on a P1 gap of 6.7 M€.
- **The year-1 revenue target is 1.4 M€ above the central model.** The previous version reached it with B-TO, which is dropped, and with a higher price of B. The gap is about 60 KU of A-TO, or the extra B-MR volume expected from the held price, or the uplift of packaging and advertising: the model counts none of them.
- **Volume decides.** A volume 11 % below the central case costs about 10 M€ of operating result over the game (+8.6 against −1.5 M€, plan unchanged). This is the fixed labour cost. It is also why the prudent response exists.
- **The firm stays solid in the low case.** Equity at 18.6 M€, R1 above 60 %, no overdraft, a short-term loan of 2.0 M€ at most for a ceiling above 4.8 M€.
- When objectives conflict, the order is: cash safety, operating result, CSR indicator, net result, volume (**DECISION**).
- The manual says the assessment compares results with "the target goals you had set for yourself" [Introduction p.5]. The central level is the one to announce.

### 5.4 What each lever is worth (CALC, operating result P1 to P8)

| Lever | Central | Low | High |
|---|---:|---:|---:|
| Reconditioning in P2 rather than never | +3.5 M€ | +0.3 M€ | +6.1 M€ |
| Reconditioning in P3 rather than P2 | 0 | 0 | −0.4 M€ |
| Reconditioning in P5 rather than P2 | −0.9 M€ | −0.2 M€ | −2.4 M€ |
| Two new M1 in P3 instead of the reconditioning | −1.8 M€ | +0.4 M€ | −3.8 M€ |
| B-MR produced again in year 2 rather than closed | +5.4 M€ | +1.8 M€ | +7.5 M€ |
| Price of B held at 22.40 € in P1 rather than 23.70 €, same volumes | −1.1 M€ | −0.8 M€ | −1.5 M€ |
| Same, with B volume 12 % higher | −0.2 M€ | +0.2 M€ | −0.2 M€ |
| Same, with B volume 20 % higher | +0.6 M€ | +0.8 M€ | +0.7 M€ |
| Survey F in P1 rather than never | +2.1 M€ | +2.1 M€ | +2.1 M€ |
| Survey F in P1 rather than in P2 | +0.4 M€ | +0.4 M€ | +0.4 M€ |
| Budgets 87 and 88 at 75 K€ each rather than 50 | −0.4 M€ | −0.4 M€ | −0.4 M€ |
| Budgets 87 and 88 at 75 K€ each rather than 100 | +0.4 M€ | +0.4 M€ | +0.4 M€ |
| Recycled packaging on B-MR | −0.4 M€ | −0.3 M€ | −0.5 M€ |
| Technical unemployment below 4 % rather than up to 10 % | −0.3 M€ | −0.7 M€ | −0.2 M€ |
| Research and development, 500 K€ | −0.2 M€ | −0.2 M€ | −0.2 M€ |
| The whole plan against the logic of the previous version | +4.8 M€ | −0.9 M€ | +8.8 M€ |
| N contract of P1 at 1,100 KU a period rather than 1,250 | 0 | +0.1 M€ | 0 |
| No N order in P1, later lists rising as in the past six years | −0.9 M€ | −0.3 M€ | −1.3 M€ |

Reading the reconditioning. The cumulated gain turns positive in P5 in the central scenario, in P4 in the high one, in P8 in the low one. In the low scenario it gives back a little more than it cost. Capacity bought: 5.33 € per unit and per quarter, against 8.46 € for a new M1 and 17.91 € when the new M1 replaces an original line because workers are the limit.

Other reference values: 100 K€ more advertising pays for itself above 7.7 KU of additional A-TO sales. Recycled packaging on A-TO pays for itself above +3.4 % of sales. A unit made by seasonal staff carries 4.61 € of labour on an original line and 3.21 € on a reconditioned one.

## 6. Risk control

### 6.1 Reversibility (DECISION)

| Class | Decisions | Sizing rule |
|---|---|---|
| **Reversible next quarter** | Prices, promotion, advertising, production, lines in service, recycled packaging, budgets 87, 88 and 96, survey G, bank discount, short-term loan | Decide on the central scenario. One lever at a time, because price and image persist [§2.2.6 p.21; §2.8 p.24] |
| **Costly to undo** | N contract (80, 81): about 0.2 € per unit left to deliver [§3.2.3.3 p.29]. Long-term loan (97, 98): 1 % of the capital per remaining period [§5.2.2.1.3 p.49]. Purchasing power (95) | Size on the low scenario |
| **Irreversible** | Reconditioning: once, whole fleet [U15]. Survey F: once [§7.2.6 p.75]. Social effort (101): cannot be reduced. New M1: cannot be resold [§3.4.4 p.34]. Quality moved by more than 10 points [§3.2.2.3 p.28] | The three conditions below |

### 6.2 Three conditions for an irreversible decision (DECISION)

1. The hypothesis has been observed: in a real result, in a test round, or as a rule written by the game.
2. The low scenario stays without overdraft, financing included.
3. It pays back before P8 in the low scenario.

| Decision | 1. Observed | 2. Low scenario | 3. Payback | Verdict |
|---|---|---|---|---|
| Survey F in P1 | Rule of the manual | Yes | 3 quarters | Go in P1 |
| N contract, 1,100 KU × 4 in P1 | A sold 1,926 KU last year: 9.6 M units of N | Yes | Consumed within the year, 1,269 KU left in the low case | Go in P1 |
| Social effort 0.5 % in P1 | Rule of the manual: human resources move the CSR indicator | Yes: 25 K€ a quarter | Return is the CSR indicator | Go in P1. Any further step needs a measured effect |
| Reconditioning in P2 | Rule of the notice. Needs the P1 result | Yes, with the long-term loan | P5 central, P8 low | Go in P2 if the three checks of G1 pass (section 6.4) |
| New M1, M2, product C | | | Not before P8 at 550 K€ | No |

### 6.3 Financial guardrails (DECISION)

- **No overdraft.** Cash at each quarter end of at least 400 K€ in the low scenario, the reserve the manual calls necessary [§5.3.1 p.53].
- **Working capital by short-term credit:** bank discount first (5.6 % a quarter), then the short-term loan (6.25 %). Bank discount requested at 45 % of the low-scenario sales at most: the ceiling is 50 % of turnover [§5.2.2.2.1 p.49]. Short-term loan below 50 % of the stock value of the last balance sheet [§5.2.2.2.2 p.50]: as stocks fall, this ceiling falls too, from 8.9 M€ in P1 to about 4.2 M€ in P8 in the central case.
- **Investment by long-term credit:** one loan of 2,000 K€ over 8 periods, requested in P1. Long-term debt stays below 6.2 M€ for a ceiling of 40 % of equity [§5.2.2.1.1 p.48].
- **Equity at 60 % of the balance sheet or more.** Short-term loan plus overdraft far below capital and reserves, the bankruptcy test [§5.4 p.55].
- **Customer discount (104) at 0. Dividends at 0** for the whole game: they weigh neither on the operating result nor on CSR, and they take cash.
- **Forecasts 123 and 124 entered every period.** With R3 and R4 below 10, the FIN007 rating goes from 7 to 5, then 4 [§5.2.2.3 p.50-51].

**Prudent response (DECISION).** Triggered when A-TO sales are at or below the low scenario two quarters in a row, or when the short-term loan exceeds 2 M€ two quarters in a row. Budgets 87 and 88 at 50 K€ each, research budget stopped, technical unemployment accepted up to 10 %, advertising held. Worth +1.2 M€ of operating result over the game in the low scenario and +0.9 M€ in the central one (**CALC**). The reconditioning and survey F are not part of it: they hold in the low case.

### 6.4 Reviews

| Review | When | Evidence needed | Decisions unlocked |
|---|---|---|---|
| **G0** | After DE1 and DE2, Wednesday 15:30 to 17:30 | The four indicators of the CSR tab at the two levels of effort. Production with 14 and 16 lines. Cash at the end of the test. Content of survey G | Final P1 set. Amounts of 87, 88 and 96. CSR target |
| **G1** | After the D1 result, before D2 | A-TO sales at 500 KU or more. Reconditioning price of P2 at 100 K€ per machine or less. Cash of P1 as budgeted | Reconditioning in P2. If one check fails: P3, decided at G2 |
| **G2** | After the D2 result | B-MR stock at or below 250 KU. Storage cost as computed | Stock targets. Reconditioning if postponed |
| **G4** | After the D4 result, year-1 review | Year-1 objectives against actuals. Accounts of the five firms [§7.1 p.74]. N price list of the end of P4 | N contract of P5. B-MR production of year 2. Quality step on B. Objectives re-based |
| **G6** | Before D6 | Remaining quarters against payback | Nothing irreversible after it |

## 7. Functional policies (DECISION)

### 7.1 Marketing and sales

- **Price of A-TO (11):** 21.80 € in P1 (+5.8 %). Then the last published inflation, rounded to 0.05 €. Never lowered, one move per quarter.
- **Price of B (41):** held at 22.40 € in P1 (DECISION of the team, v1.3). Reasons: 435 KU in stock that pay storage from P2, a channel where buyers watch prices [§2.2.6 p.21-22], imports at 17.35 € net, a warning against price rises [U10]. At unchanged volume it costs 107 K€ of operating result in P1 and 1.1 M€ over the game; it pays above about 12 % more B volume, a market share going from 15.5 % to about 17.4 % (**CALC**). Rule after the P1 result: share at 17.4 % or more, B follows inflation from 22.40 €; below, B catches up by inflation plus one to two points a quarter. Rebate (42) at 7 %. An additional rebate of about 1 % per 100,000 U sold is granted automatically [§2.2.2 p.21].
- **Promotion:** A-TO 0.30 €, B-MR 0.80 €.
- **Advertising TO (78):** 400 K€ in P1, to read the effect of the packaging alone. Then +50 K€ a quarter while the A-TO share is at 18 % or more: 600 K€ in P7. No MR advertising.
- **Recycled packaging (15, 46):** both product-channels from P1, no stop-and-go. Its effect is incomplete in the launch period and carries over two periods after a stop [§2.6 p.23].
- **Sales force (71, 75):** 35 TO and 12 MR, unchanged. Both channels are kept.
- **Surveys (73, 74):** F once in P1. G every period from P1: market shares, stock-outs and the potential market of the next quarter [§7.2.7 p.75]. It is the input of the sales forecast. A, B, C, D and E are not bought. "N" is entered in decision 73, as the entry screen asks [U17].

### 7.2 Production and purchasing

- **Lines in service (89):** one line for every whole crew of 20 permanent workers present, and more only when the production needs it. 16 in P1. Fewer than 20 workers stay on technical unemployment.
- **Reconditioning:** YES in P2, once. Not entered in a test round unless the animator confirms that the game restarts from P0.
- **Paid vacation.** P3: the 10 reconditioned lines the workers can serve make 458 KU for 389 KU to produce. P7: the lines they can serve make 367 KU for about 500 KU to produce. The answer is a stock of A built in P6 (target 0.65 of the next quarter's sales instead of 0.50) and two crews of seasonal staff. Overtime (+20 % up to 10 % of hours) is used before a further seasonal line [§4.4 p.41-42].
- **Stock of A.** Production = sales forecast + closing target − opening stock. Closing target: 0.50 of the next quarter's sales, 0.60 at the end of P2, 0.65 at the end of P6, 0.55 at the end of P8, the eve of the peak quarter. A leaner target loses more in seasonal staff than it saves in storage (**CALC**: −0.5 M€).
- **B-MR.** No production while the stock covers the quarter. Then production = sales + 0.35 of the next quarter − stock: about 100 KU a quarter from P5 in the central case, from P4 in the high one. Quality entered at 50 every period.
- **Maintenance (86):** YES every period. Without it all machines lose 5 % of capacity, reconditioned ones included [U15].
- **Machines:** no purchase. No sale of an original M1.
- **N (80, 81):** contract of 1,100 KU × 4 periods in P1 at 1.102 € [screen Raw Materials, P0, p.135]: 4,849 K€ in total. The stock of P0 (4,559 KU) covers the production of P1 and P2 and leaves 214 KU: the contract is signed in P1 for its price, not for a need of the quarter. Its size is the need of year 1 in the central case (4,351 KU) with no cushion: about 200 KU are added in P4 in the central case, 1,900 KU in the high one, at the list of the end of P3, the cheapest of the lists that follow (**CALC** on [§1.6.2 p.15-16]: lists of the end of the first, second and third quarters at +36 %, +27 % and +3 % on average over the list of the end of the previous year). Second contract of four periods in P5, about 2,850 KU a period in the central case, sized at G4 on the low case. Orders are placed in the first quarter of each year: the list published at the end of the fourth quarter has been the lowest of the year, six years out of six (**CALC** on [§1.6.2 p.15-16]). A contract is never re-entered by mistake: quantities add up [§3.2.3.2 p.28]. If the high case shows in P3, a one-period order covers P4.
- **S (82, 83):** no purchase during the game. The 5,708 KU held are used by B: about 4,200 KU left at P8 in the central case.

### 7.3 Human resources

- **Workers (94):** no hiring, no lay-off. Retirements reduce the headcount from 560 to 480.
- **Purchasing power (95) at 0.** Wages already follow inflation [§4.2.1 p.40]. Trigger: the average worker wage of competitors, published free of charge [§4.8.4 p.43], above ours by more than 3 % (**ASSUMPTION** for the threshold), or any strike rate above 0. Then half of the gap is caught up.
- **Social effort (101):** 0.5 % in P1, once.
- **Survey F in P1:** 12 % off the payroll of administration and production supervision, then one more point per period. First saving 210 K€ a quarter (**CALC**).

### 7.4 Finance

- **P1 (CALC):** bank discount (103) of 5,400 K€, cost 304 K€. Short-term loan (102) of 2,300 K€, 144 K€ of interest paid in P2. Cash at the end of P1: 795, 684 and 548 K€ in the low, central and high scenarios. One package holds in all three.
- **Long-term loan (97, 98):** 2,000 K€ over 8 periods, requested in P1, received in P2. It pays the reconditioning (1,440 K€) and the research budget.
- **Each period:** cash budget in three scenarios before entering 102 and 103, then forecasts 123 and 124.
- **Short-term financing in use (CALC, central):** 7.5, 5.3, 2.7, 2.8, 2.9, 1.6, 0.1 and 1.9 M€ from P1 to P8, all by bank discount after P1.
- **No capital increase, no share dealing.**

## 8. Eight-quarter roadmap, central scenario

| Period | A-TO sales, KU (low, central, high) | B-MR sales, KU | Production A + B, KU | Lines, seasonal workers | Price A, € | Ads, K€ | Stock value, M€ | Operating result, K€ | Actions and conditions |
|---|---|---:|---|---|---:|---:|---:|---:|---|
| **P1**, Q1 | 500, 560, 620 | 90 | 433 + 0 | 16, 0 | 21.80 | 400 | 16.1 | 244 | Surveys F and G. N contract. Packaging on A-TO and B-MR. 87, 88 and 96. Social effort. Long-term loan requested. No dividend |
| **P2**, Q2 | 451, 505, 559 | 100 | 436 + 0 | 15, 0 | 22.78 | 450 | 13.2 | −1,267 | Reconditioning if G1 passes. First storage cost |
| **P3**, Q3 | 344, 385, 426 | 120 | 389 + 0 | 10, 0 | 23.81 | 500 | 11.0 | 18 | 21 % of workers on vacation. Peak of B. Research index read against 25 |
| **P4**, Q4 | 420, 470, 520 | 95 | 524 + 0 | 14, 0 | 24.88 | 500 | 9.2 | 729 | Year-1 review. Stock built for the first-quarter peak |
| **P5**, Q1 | 500, 577, 651 | 95 | 548 + 102 | 15, 18 | 26.00 | 550 | 8.4 | 2,311 | N contract of year 2. B-MR produced again |
| **P6**, Q2 | 451, 520, 587 | 105 | 518 + 112 | 14, 0 | 27.17 | 550 | 8.3 | 2,422 | Stock of A built for P7. Nothing irreversible after G6 |
| **P7**, Q3 | 344, 397, 447 | 125 | 381 + 116 | 11, 41 | 28.39 | 600 | 8.5 | 1,547 | 21 % on vacation. Takeover rules known (conference Friday 9:00) |
| **P8**, Q4 | 420, 484, 546 | 100 | 569 + 99 | 15, 42 | 29.67 | 600 | 9.1 | 2,608 | Finish clean: maintenance, advertising, normal stock, no clearance |

All lines are **CALC** on the central scenario, except the sales range of A-TO.

## 9. P1 reference decision set

To be recomputed at G0 with the result of the tests. "Fixed" means set by a DECISION of this document. "G0" means the value depends on the tests.

| N° | Decision | P0 | P1 | Status and reason |
|---|---|---:|---:|---|
| 11 | Selling price A-TO, € | 20.60 | 21.80 | Fixed. Follows inflation |
| 12 | Promotion A-TO, € per unit sold | 0.30 | 0.30 | Fixed |
| 13 | Production A-TO, KU | 420 | 433 | G0. 560 of sales + 300 of closing stock − 427 of opening stock |
| 14 | Quality A-TO, % of N | 100 | 100 | Fixed |
| 15 | Recycled packaging A-TO | NO | YES | Fixed. Line 015 is on the entry screen [U17] |
| 21 to 26, 31 to 35 | A-MR, B-TO | 0, NO | 0, NO | Fixed. Excluded |
| 41 | Selling price B-MR, € | 22.40 | 22.40 | Fixed for P1. Held, then the rule of section 7.1 |
| 42 | Rebate to supermarkets, % | 7.00 | 7.00 | Fixed |
| 43 | Promotion B-MR, € per unit sold | 0.80 | 0.80 | Fixed |
| 44 | Production B-MR, KU | 120 | 0 | Fixed. 4.64 quarters in stock |
| 45 | Quality B-MR, % of N | 50 | 50 | Fixed |
| 46 | Recycled packaging B-MR | NO | YES | G0 |
| 51 to 55, 61 to 66 | C-TO, C-MR | | | Not on the entry screen of P1 [U17] |
| 71, 75 | Sales representatives TO, MR | 35, 12 | 35, 12 | Fixed |
| 72, 76 | Commission TO, bonus MR | 0.50 %, 600 € | 0.50 %, 600 € | Fixed |
| 73 | Surveys A to D | ABC | N | Fixed. Advice A7. The entry screen reads "or N" [U17] |
| 74 | Surveys E to G | NO | FG | Fixed. F never entered twice |
| 78, 79 | Advertising TO, MR, K€ | 400, 0 | 400, 0 | Fixed |
| 80, 81 | Raw material N: KU per period, periods | 0, 0 | 1,100, 4 | Fixed. Quantity inside the 1,000 to 1,500 bracket, no cushion (section 7.2) |
| 82, 83 | Raw material S | 0, 0 | 0, 0 | Fixed. 2,000 KU already due in P1 |
| 86 | Maintenance contract | YES | YES | Fixed |
| 87, 88 | Recycling budget, adapted arrangements, K€ | 0, 0 | 75, 75 | Fixed for P1. Raised by 25 K€ if the component is in the lower half of its scale |
| No number | Recondition original M1 | N | N | Fixed in P1. YES in P2 if G1 passes. Line without number in the Production block [U17] |
| 89 | M1 machines operational | 17 | 16 | G0. One line per whole crew of permanent workers |
| 90 to 93 | M2 operational, M1 on sale, M1 and M2 bought | 0 | 0 | Fixed |
| 94 | Workers hired or laid off | 0 | 0 | Fixed |
| 95 | Variation of the buying power, % | 2.00 | 0.00 | Fixed |
| 96 | Research and development, K€ | 0 | 100 | G0 |
| 97, 98 | Long-term loan, K€ and periods | 0, 0 | 2,000, 8 | Fixed. Received in P2 |
| 101 | Social effort, % | 0 | 0.5 | G0 |
| 102 | Short-term loan, K€ | 0 | 2,300 | G0. So that the high scenario still ends P1 above 400 K€ |
| 103 | Bills discounted by the bank, K€ | 0 | 5,400 | G0. 45 % of the low-scenario sales |
| 104 | Discount for immediate payment, % | 7.50 | 0.00 | Fixed |
| 105 | Dividends, K€ | 200 | 0 | Fixed |
| 106 to 108 | Early repayment, capital increase | NO, 0 | NO, 0 | Fixed. Capital increase forbidden [U12] |
| 121, 122 | Pre-tax sales and result planned, K€ | | 14,083 and about −340 | G0. Central scenario, with the financing of section 7.4 |
| 123, 124 | Collections and disbursements planned, K€ | | 17,904 and 17,220 | G0. 10,204 + 5,400 + 2,300, and 16,916 + 304 |
| 131 to 135 | Shares | 0 | 0 | Fixed. Forbidden in P1 and P2 [U11]. 135 is our own share [U16] |

**Commitments taken in P1:** the N contract (4,849 K€ over four quarters), survey F (596 K€), the long-term loan (2,000 K€) and the social effort. Everything else can be changed in P2.

**The two test rounds.** Same commercial decisions in both, so that the CSR tab is read on one change only.

| | DE1, low effort | DE2, high effort |
|---|---|---|
| 87 and 88, K€ each | 50 | 150 |
| 96, K€ | 0 | 300 |
| Recycled packaging | A-TO only | A-TO and B-MR |
| Lines in service (89) | 14: 41 workers on technical unemployment, 7.6 % | 16: none |
| Social effort (101) | 0 | 0.5 % |
| Reconditioning | NO | YES, only if the animator confirms that the game restarts from P0 |

What to read: the four indicators of the CSR tab and the overall CSR indicator at the two levels. A-TO and B-MR units sold. Actual production with 14 and 16 lines. Cash at the end. With the reconditioning in DE2, the capacity displayed and the number of workers a reconditioned line needs. The other four firms also test unusual settings: the readings are signs, not elasticities.

**Condition.** If the animator does not confirm that the game restarts from P0 after the tests, both tests use the P1 reference set and the reconditioning stays at NO.

## 10. Triggers and responses

| Signal | Threshold | Response |
|---|---|---|
| A-TO sales | At or below the low scenario two quarters in a row | Prudent response of section 6.3 |
| A-TO market share [screen Competition; survey G] | Below 17 % two periods in a row | Hold the price. Promotion up to 0.40 €, one advertising step. Last resort: raise the price by less than inflation |
| A competitor cuts its A-TO price | Any | No reaction in the first period. Then the rule above |
| A-TO closing stock | Above 0.75 quarter of next-quarter central sales | Lower the next production. Quality is never touched |
| B-MR market share after the P1 result [screen Competition; survey G] | 17.4 % or more, or below | At or above: B follows inflation from 22.40 €. Below: B catches up by inflation plus one to two points a quarter |
| B-MR stock | Above 250 KU at the end of P2 | Rebate +1 to +2 points, then promotion +0.20 €, one change at a time. Each quarter of delay costs storage |
| B-MR contribution per unit | Below 5 € two quarters in a row | No production in year 2. Question of section 4.1 reopened at G4 |
| Imports on B-MR | Above 35 % of the market | Same |
| Total stock value | Above 12 M€ at the end of P3 | Next N delivery reduced by a one-period adjustment, production of A cut to the stock target |
| Cash before financing | Worse than budget by more than 1 M€, or a short-term loan above 2 M€ two quarters in a row | Prudent response. No new spending |
| Reconditioning price in the P2 notice | Above 100 K€ per machine | Payback recomputed. Above 150 K€: decided at G4 only |
| Reconditioned line | Needs more than 20 workers, or new decision absent from the screen | Recompute section 3.4 before entering YES |
| Each component of the CSR tab | In the lower half of its scale, or below the median of the five firms | One step of 25 K€ on the budget concerned. Technical unemployment checked first |
| Research and development index | Below 25 at the end of P3 | Budget stopped |
| Technical unemployment | 4 % of permanent workers or more | One more line in service |
| Worker wage of competitors | Above ours by more than 3 % | Decision 95: half of the gap |
| Strike rate | Above 0 | Decision 95 reviewed at once |
| Price of the N contract of P5 | Above 1.20 € per unit in the bracket chosen | Cover two quarters only |
| Base rates of the memo | Short-term rate above 30 % | Part of the short-term need moved to a long-term loan, requested one quarter ahead |
| Inflation of the quarter | Outside 3 to 6 % | All euro objectives re-based |
| Price control | Announced as a rule | Prices follow the rule. Premium objectives suspended |
| Subcontracting, takeover bids | Rules announced (conferences Thursday 17:30 and Friday 9:00) | No dependence on a competitor for A. No bid |

## 11. Review routine, open points, change log

### 11.1 Five checks before each submission

1. **Replace the opening position.** Read the rules of the quarter and the result screens. Reconcile cash, debts, orders, stocks and headcount.
2. **Rebuild demand and contribution.** Prices, promotions and sales of the five firms and of imports. Separate stock-outs, season and price effects.
3. **Balance physical flows by product-channel.** Opening stock + production − sales = closing stock. Check raw materials, workers present after paid vacation, lines.
4. **Run cash through the next two quarters** in the three scenarios, then enter 102, 103, 123 and 124.
5. **One person enters, a second checks against the live screen.** Units: KU for production and raw materials, K€ for budgets and loans, letters for surveys. Record the decision, its reason and what would reverse it.

After each result, one line per objective: target, actual, probable cause, change decided. This is the material of the debriefing.

### 11.2 To ask the animator, and what is assumed meanwhile

| Question | Assumed until answered |
|---|---|
| Does the game restart from P0 after DE1 and DE2? | No: reconditioning at NO in both tests |
| Does the operating result count as a total over the eight quarters, or at the end? How is the CSR result measured? | Total over the game. Overall CSR indicator at the end |
| Does a reconditioned line still need 20 workers? | 20 workers |
| Line 074 of the entry screen reads "Coded Studies (E..H)" [U17]. What is survey H? | Not ordered |
| Short-term capacity "by 60 %" of inventories [U06]: instead of 50 %, or in addition? | 50 % |
| Do 23 % and 25 % apply to loans of P1? Is the tax rate 42 % from P1? | Yes to both |
| Storage service: computed on the stock at the end of the period, paid in the period? | Yes |
| Can hiring offset retirements? | No |
| Price bracket of an order of exactly 1,000 or 1,500 KU | Unknown. Quantities are chosen inside a bracket |
| Do forecasts 121 to 124 concern the period of the decision or the next one? | The period of the decision |
| Is interest charged on the 2,000 K€ loan at 18 %? | Not counted. If charged, about 56 K€ more in P1 |

### 11.3 Assumptions register and limits

| Assumption | Value used | If it is wrong |
|---|---|---|
| Inflation | 4.5 % per quarter | Euro objectives are re-based |
| A-TO volume | 560 KU in P1, range 500 to 620 | ±11 % of volume is about ±10 M€ of operating result over the game |
| B-MR volume | 90 to 125 KU a quarter | Without B-MR in year 2 the central operating result loses 5.4 M€ |
| Extra B-MR volume from the price held at 22.40 € | None counted | Break-even at +12 % of volume. +20 % adds 1.8 M€ over the game |
| Sales uplift from packaging, advertising, CSR | None counted | The central case is then understated |
| Raw material saved by research and development | None counted | Same |
| Attendance | 93 % | Capacity of section 3.4 recomputed |
| Reconditioning | 80 K€ per machine in P2, 20 workers per line | Triggers of section 10 |
| Price of the N contract of P5 | 1.05 € per unit | Trigger at 1.20 € |
| Budgets 87 and 88 | 75 K€ each per quarter | 0.2 M€ a year per step of 25 K€ on both |
| Cost of social effort | 0.5 % of salaries, with social charges | 31 % less if the charges do not apply |

**Limits of the model.** The cost formulas reproduce the P0 screens within 1 K€, the storage example of the telex and the capacity example of the reconditioning notice. Demand is entirely assumed. Competitors are not modelled. After P1, production is planned on the sales of the scenario itself: a real forecast error adds stock or stock-outs. Tax is 42 % of the cumulated profit of the year. The CSR indicator is not modelled: only its cost is.

### 11.4 Change log

| Date | Change | Reason |
|---|---|---|
| 16 Dec. 2026 | Versions 0.1 and 0.2 of the charter, version 0.1 of the corporate strategy | First issues, before the documents of Quarter 1 |
| 16 Dec. 2026 | **Version 1.0.** The two documents merged into this one. Two product-channels only: B-TO and product C dropped, B-MR produced again in year 2. Reconditioning in P2 instead of two new M1. Storage cost, tax 42 %, rates 23 and 25 %, new machine prices in the model. CSR budgets inside the plan, with a calibration on the tests. Surveys reduced to F and G. Long-term loan of 2,000 K€. No dividend. Operating result as first objective. Paid vacation table. Year-1 result targets re-based, revenue targets kept | Documents of Quarter 1 (U01 to U16). Professor's advice (A0 to A9). Team notes of 16 December: grade 60 % operating result and 40 % CSR, paid vacation, market survey from the start, premium guideline with financial safety |
| 16 Dec. 2026 | **Version 1.1.** N contract of P1 reduced from 1,250 to 1,100 KU a period. All figures recomputed | The N stock already covers P1 and P2. The 1,250 KU held a cushion of about 650 KU that was not justified. Same price bracket, 661 K€ less commitment, lower short-term financing in P2 to P4 |
| 16 Dec. 2026 | **Version 1.2.** Budgets 87 and 88 at 75 K€ each instead of 100. Research budget kept at 100 K€. Calibration by steps of 25 K€. All figures recomputed | Decision of the team. No amount is documented; the two budgets are fully expensed and reversible each period |
| 16 Dec. 2026 | **Version 1.3.** Price of B-MR held at 22.40 € in P1 instead of 23.70 €. Rule on the market share for the following quarters. All figures recomputed, with no extra volume counted | Decision of the team: large stock, storage cost from P2, price-sensitive channel. Break-even at about 12 % more B volume |
