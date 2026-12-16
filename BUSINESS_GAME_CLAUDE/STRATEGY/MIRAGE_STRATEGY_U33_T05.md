# Mirage strategy charter

Universe 33, Team 05. Working reference for periods P1 to P8.

**Status: DRAFT, not yet validated by the team.** Version 0.2 of 16 December 2026, written before the test rounds DE1 and DE2. Version 0.2 adds corporate social responsibility (section 4.4) and its effects on the other sections. This is not the 4-page "Strategic Audit and Planning" to hand in. It is the longer internal reference behind it.

## 1. How to use this document

**Purpose.** One stable description of what the firm is trying to do over the eight quarters, so that every decision round starts from the same strategy, including when the team works with an AI assistant.

**Order of authority.** (1) Information received in the game: memo, message, result screen, animator, conference. It is logged in `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`. (2) Facts of the manual and of the P0 screens, in `AI_CONTEXT/`. (3) This charter: the team's choices, calculations and assumptions.

| Mark | Meaning |
|---|---|
| `[§3.4.2.2 p.33]`, `[screen Stocks, P0, p.133]` | Fact from the manual or from a result screen. Page numbers are those printed in the manual |
| **CALC** | Computed for this charter. Inputs and formula are given. The script is `STRATEGY/_build/model.py` |
| **ASSUMPTION** | A hypothesis of the team, to be replaced by an observed value as soon as there is one |
| **DECISION** | A choice of the team. It changes only at a review (section 6.5) and the change is logged in section 11 |

**For an AI assistant working with this charter.**

- Before proposing decisions for a period, read `RULE_UPDATES.md`, the log of the last round, then this charter.
- Check each proposed decision against the guardrails of section 6.3. Say so explicitly when a proposal departs from a DECISION written here.
- Recompute with the screens of the period. The euro figures below rest on sales scenarios and on an inflation of 4.5 % per quarter. They are orders of magnitude, not forecasts.
- Never fill a gap of the manual with a real-world rule [Introduction p.5]. What is unknown is listed in section 11.
- Decision numbers are those of the decision sheet (`AI_CONTEXT/01_DECISIONS.md`).

This charter was prepared with an AI assistant (Claude) from the team's diagnosis, the team's 4-page draft and the manual. The 4-page document must remain the team's own writing and must document its use of AI [`2026- Strategic Audit and Planning.pdf`, p.2].

## 2. The strategy on one page

**Positioning.** Become the "accessible luxury" brand of the universe in traditional outlets (TO): 100 % natural fibre on product A, a consistent price, brand advertising, recycled packaging. The price premium is earned step by step. It is not declared on day one.

**Six choices (DECISION).**

1. **A-TO is the core.** Defend its volume and its share (18.1 % in P0) before anything else. It produced 748 K€ of operating result in P0, against −15 K€ for B-MR [screen Profit/Product, P0, p.132].
2. **Turn stock into cash.** Sell the 434,681 units of B-MR without producing more, and stop buying what the firm already holds.
3. **Grow only on tested ground.** B-TO starts small in P2, product C stays an option, A stays out of mass retail (MR).
4. **Buy productivity, not capacity for hoped-for sales.** Survey F in P1 and two new M1 lines for P3, both justified by the volume A already sells.
5. **Protect cash first.** No planned overdraft, no customer discount, no dividend until results allow it.
6. **Make responsibility part of the brand, and measure it.** Recycled packaging from P1, 100 % natural fibre on A and, once the B-MR stock is sold, on B-TO step by step, no lay-off. The CSR budgets whose effect the manual does not document (87, 88) and the irreversible one (101) are tested before they are funded (section 4.4).

**Golden rule.** A sales objective never justifies an irreversible commitment before the hypothesis behind it has been tested. Each irreversible decision must pass three conditions (section 6.2).

**Objectives in short** (detail in section 5).

| | Last 4 quarters | Floor | Central (announced) | Ambition |
|---|---:|---:|---:|---:|
| Year 1 revenue, M€ | 40.9 | 47.5 | ≥ 55 | ≥ 58 |
| Year 1 net result, M€ | −0.2 | −1.6 | ≥ +1.2 | ≥ +1.5 |
| Year 2 revenue, M€ | | 54.5 | ≥ 60 | ≥ 75 |
| Year 2 net result, M€ | | +1.1 | ≥ +2.5 | ≥ +4.0 |
| Cash at each quarter end | 0, overdraft 702 K€ | ≥ 400 K€, no overdraft | same | same |

Floor: result of the low sales scenario with the plan unchanged. Central: central scenario, rounded down. Ambition: targets of the team's 4-page draft.

**What the numbers say (CALC, section 5).** The central scenario lands at 56.3 M€ and +1.4 M€ in year 1, close to the ambition. The ambition is therefore not out of reach. What separates a cautious plan from an aggressive one is the size of the commitments made before knowing which scenario is true: a volume 11 % below the central case turns +1.4 M€ into −1.6 M€.

**Reviews.** G0 after the two tests (Wednesday 15:30). G1 after the D1 result, before D2. G3 before D4. G4 after the D4 result, the year-1 review. G6 before D6, the last moment for an irreversible commitment. Content in section 6.5.

## 3. Starting point

### 3.1 The firm at the end of P0

| Item | Value | Source |
|---|---|---|
| Sales and profit of P0 | 11,576 K€ and 254 K€ | [screen Income Statement, P0, p.129] |
| Last four quarters | 40,890 K€ of sales, −201 K€ of result (18 − 305 − 168 + 254). **CALC** | [screens Income Statement, p.102-129] |
| A-TO in P0 | 467,154 U at 20.60 €. Operating result +1.60 € per unit, 748 K€ | [screen Profit/Product, P0, p.132] |
| B-MR in P0 | 93,722 U at 20.83 € net. Operating result −0.16 € per unit, −15 K€ | same |
| Finished goods | A-TO 427,040 U, 0.91 quarter of P0 sales. B-MR 434,681 U, 4.64 quarters. **CALC** | [screen Stocks, P0, p.133] |
| Raw materials | N 4,559,090 U. S 3,707,500 U plus a last delivery of 2,000,000 U in P1 | [screen Raw Materials, P0, p.135; §3.2.3.2 p.29] |
| Cash | 0, with an overdraft of 702 K€ charged at twice the short-term rate | [screen Balance Sheet, P0, p.130; §5.2.2.2.3 p.50] |
| Equity and debt | Net equity 25,382 K€, 67.01 % of the balance sheet. Long-term debt 4,900 K€ | [p.130; screen Messages, P0, p.134] |
| Dividends and share | 1,300 K€ paid in four quarters. Share price from 33.60 € to 26.76 € | [screens Cash situation and Stock Market, p.104-135] |
| Means | 18 original M1 at 34,295 U each (65,000 new). 560 workers. 35 TO and 12 MR sales representatives | [§3.4.5 p.35; screen General Infos, P0, p.133] |
| Competition | Five identical firms at P0. The tacit agreement on commercial policy is now prohibited | [Introduction p.4; §1.1 p.11] |

Markets in P0 [screen Competition, P0, p.134], shares **CALC** as firm sales / (5 × firm sales + imports):

| Product-channel | Market, units | Firm | Imports | Import price, € |
|---|---:|---:|---:|---:|
| A-TO | 2,580,378 | 18.1 % | 9.5 % (6.8 % in P-3) | 17.81 |
| B-MR | 605,110 | 15.5 % | 22.6 % | 17.35 |
| B-TO | 73,500 (292,294 over four quarters) | absent | 100 % | 19.89 |
| C-TO and C-MR | 23,100 | absent | 100 % | 31.22 and 28.91 |

### 3.2 Four constraints that run through the eight quarters

**1. Labour is a fixed cost, and it shrinks.** Twenty workers retire at the start of each odd quarter and the manual says they cannot be replaced [§3.3.2.2.2 p.31]. Paid vacation takes 21 % of the workforce in P3 and P7 [§4.7 p.43].

| | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Permanent workers | 540 | 540 | 520 | 520 | 500 | 500 | 480 | 480 |
| Lines they can serve | 16.1 | 15.9 | 10.5 | 14.8 | 14.1 | 14.0 | 9.0 | 12.9 |
| Real capacity, original M1 only, KU | 510 | 478 | 319 | 447 | 447 | 447 | 255 | 383 |
| Real capacity with 2 new M1, KU | 567 | 536 | 376 | 504 | 504 | 504 | 312 | 440 |

**CALC.** Lines = [workers × (1 − paid vacation rate) − 200] / 20 [§3.5.1 p.36]. Capacity = whole lines × 34,295 U (65,000 U for a new line) × 0.93. **ASSUMPTION:** attendance of 93 % as in P0, no hiring.

A alone sold between 385 and 568 KU per quarter last year. Without new machines the firm needs seasonal staff, paid 150 % of a normal wage [§4.4.1.1 p.41], in P3, in P7 and during most of year 2.

The other side of a fixed labour cost: as long as no line is added, one more unit of A costs about 8.79 € (N at the contract price 5.51, energy, packaging and variable costs 2.15, transport 0.29, promotion 0.30, commission 0.11, packaging royalty 0.44) for a price of 21.80 €. That is 13.01 € of contribution per unit. **CALC.** Volume is what moves the result.

**2. Two opposite seasons.** A sells about 30 % of its year in the first quarter and 20 % in the third. B has the opposite season, with an amplitude "not really well known" [§1.2.2.1 p.12; §1.3.2.1 p.13]. The quarter where B peaks is the one where a fifth of the workers are on leave.

**3. Inflation and the price of money.** The price index rose by 3, 4, 5 then 6 % per quarter. Indexed costs and wages follow without any decision [§1.6.1 p.15; §4.2.1 p.40]. Base rates of the P0 memo: 22 % long term, 24 % short term. The same memo announces a levy on household incomes, no ceiling on interest rates, a possible restructuring of the sector with strikes, and a ban on automatic wage indexation whose effect on the game is not confirmed [memo P0, p.90].

**4. Dormant stocks.** The S stock, 5,707,500 U and 4,036 K€ after the P1 delivery (**CALC**), is used by B only: 2.8 U for one unit of B at 60 % N. It will not be consumed during the game. The B-MR stock (6,077 K€) is cash waiting to be collected.

### 3.3 The cash position is weaker than the overdraft suggests

Budget of P1 in K€, central scenario, survey F included, customer discount at 0. **CALC.**

| Receipts already written in the P0 balance sheet | | Payments of P1 | |
|---|---:|---|---:|
| Collections on P0 sales (9,550 − 1 % of 13,891) | 9,411 | Overdraft and its interest | 786 |
| VAT refund on purchases paid in P0 | 763 | Raw materials delivered in P0 | 4,577 |
| Financial revenue | 30 | VAT on P0 sales | 2,315 |
| | | Personnel | 4,846 |
| | | Services, transport, duties | 3,587 |
| | | Loan repayments and long-term interest | 433 |
| **Total** | **10,204** | **Total** | **16,544** |

The gap before financing is **−6,341 K€** (−6,242 in the low scenario, −6,605 in the high one). It hardly depends on P1 sales, which are collected in P2. Two causes: 4,341 K€ of P0 sales were collected early thanks to the 7.5 % discount and are missing from P1 receipts, and P1 pays the 4,577 K€ of raw materials delivered in P0 [screen Cash situation, P0, p.131].

From P2 the picture improves: the S contract ends, the N contract is smaller, and B-MR stock turns into cash. Short-term financing in use falls from 7.1 M€ at the end of P1 to 1.8 M€ at the end of P4 in the central scenario (**CALC**).

## 4. Positioning and portfolio

### 4.1 "Accessible luxury" translated into game levers (DECISION)

| Trait | Decisions | Rule |
|---|---|---|
| Premium but accessible price | 11, 31, 41 | Follow inflation first. A premium over the mean A-TO price of the other domestic firms is built only when the share holds: 0 to +3 % at P4 and +3 to +5 % at P8 in the central case, +5 % and +8 % as ambition |
| Superior material | 14, 34 | A at 100 % N, never lowered. B-TO at 60 % N until the animator confirms whether the 10-point rule applies between channels [§3.2.2.2 p.27-28], then +10 points a quarter once the B-MR stock is sold (section 4.4) |
| Strong brand, few discounts | 78, 12 | Advertising raised by steps of 100 K€ when the share follows, capped at 5 % of sales. Promotion on A-TO at 0.30 €, never above 0.40 € |
| Selective distribution | 71, 75, 21 to 26 | TO first. A is not sold in MR: TO retailers threaten reprisals and "no one in the industry is able to predict the result" [§1.3.1 p.13] |
| Responsible product | 15, 35, 87, 88, 101 | Recycled packaging on A-TO from P1 and on B-TO from its launch: 2 % of net sales, can be stopped at any time [§2.6 p.23]. The other CSR levers and their conditions are in section 4.4 |

The manual says the image is built from all decisions on price, advertising, promotion and quality and from their stability, and that "an image takes time to build but seconds to break" [§2.8 p.24]. Two working rules follow: one lever moved at a time, and a price that is never reversed.

### 4.2 Portfolio (DECISION)

| Product-channel | Role | Choice |
|---|---|---|
| A-TO | Core, pays for everything | Hold about 1,930 KU a year and a share of at least 18 %. Price follows inflation |
| B-MR | Cash release | No production. Sell the stock with the P0 levers (7 % rebate, 0.80 € of promotion). Exit or restart decided at G4 on the margin observed |
| B-TO | Tested growth | Tested in DE1 and DE2. Launch in P2 with 35 KU. Demand is "probably by half" in the launch period [§2.5 p.23] and normal in P3, the peak of B. Scaled only on sell-through |
| C-TO | Option | No M2 machine and no R&D budget until the launch criteria are published [§1.3.2.2 p.13]. Decided at G4 |
| A-MR, C-MR | Excluded | Channel conflict with TO retailers, cheaper imports already in place |

### 4.3 Where an advantage can come from

The five firms start with the same product, the same price and the same costs. Four differences can be built:

- **Cost.** Survey F and new M1 lines lower the unit cost whatever the market does.
- **Cash.** A firm that does not pay 48 % a year on an overdraft or 7.5 % to be paid early can keep investing when others have to cut.
- **Brand consistency.** A stable price, constant quality, growing advertising and recycled packaging, on the channel where the firm is already known.
- **Responsibility.** The packaging suppliers grant exclusivity to their client and never work for imported products [§2.6 p.23]. Natural fibre and recycled packaging separate the firm from imports, which sell A at 17.81 € against 20.60 € [screen Competition, P0, p.134].

### 4.4 Corporate social responsibility (DECISION)

**Why it matters.** The brief asks each team to choose a positioning, "the most ESG-friendly products" being one of the options [`2026- Strategic Audit and Planning.pdf`, p.2], and the professors stressed it. The manual calls CSR a "key focus" and "strategic elements influencing the sustainability and image" of the firms [§3.1 p.27]. A CSR indicator measures carbon footprint, water and energy, working conditions and ethics in the supply chain. "Management decisions affecting human resources, energy consumption, and supplier relations directly influence this indicator", and a high score enhances "the company's image" and strengthens "consumer loyalty" [§4.8.5 p.44]. The manual gives no formula, the P0 screens show no value of the indicator, and decisions 87 and 88 have no documented cost or effect.

**The levers.** Costs are **CALC** on the central scenario (function `csr` of the model).

| Lever | Decision | Rule of this charter | Cost | In the figures of section 5 |
|---|---|---|---|---|
| **Materials** | | | | |
| Natural fibre on A | 14 | 100 % N, never lowered | None: already the case | Yes |
| Natural fibre on B-TO | 34 | 60 % N while B-MR stock remains. From the quarter after the B-MR stock is sold, +10 points a quarter up to 100 %: 70 in P6, 80 in P7, 90 in P8 in the central case, 70 in P8 in the low one. A change of exactly 10 points triggers no clearance [§3.2.2.3 p.28] | 189 KU more N over P6 to P8: 198 K€ of cash, 65 K€ on the result before tax (N at 1.05 € instead of S at its stock value of 0.71 €) | No. Decided at G4 with the exit of B-MR |
| No synthetic fibre bought | 82, 83 | S is made from petrol derivatives [§3.2.1 p.27]. The S already held is used by B only | None | Yes |
| Recycled packaging | 15, 35 | A-TO from P1, B-TO from its launch, every period, no stop-and-go | 2 % of net sales: 936 K€ in year 1 (1.66 % of revenue), 1,204 K€ in year 2 (1.97 %) | Yes |
| **Management** | | | | |
| Water and solvent recycling, suitable adjustments | 87, 88 | 50 K€ each in DE2, to read their effect. From P1, 50 K€ each per quarter if the animator states their purpose or if DE2 moves the CSR indicator. Otherwise 0 | 100 K€ a quarter: 400 K€ a year before tax, 264 K€ after tax | No |
| Social effort | 101 | 0.5 % of the payroll, once, in P2 at the earliest, if the CSR indicator is displayed. Cumulative, cannot be reduced [§4.3.2 p.41] | 18 K€ in P2, 23 K€ in P8, 143 K€ over P2 to P8 before social charges (207 K€ if they apply) | No. Exception to section 6.2 |
| Employment | 94, 95 | No lay-off, wages followed (section 7.3). Strikes and lay-offs at 0 are objectives (section 5.2) | None | Yes |
| Technical unemployment in P1 | 89 | 14 lines leave 41 workers on technical unemployment (7.6 %). "Significant temporary unemployment is likely to lead to social unrest" [§4.4.1.2 p.41-42], and its rate is published with each result [§4.8.1-4.8.3 p.43]. A 15th line brings it to 21 workers (3.9 %) | 60 K€ in P1: half wages of 20 workers with charges, plus the maintenance of one line | No. Chosen at G0 |

**What it adds up to (CALC).** With the packaging only, as in the central case, CSR costs 2.1 M€ over the eight quarters, about 1.8 % of revenue. With every lever funded at its earliest date, 3.1 M€ before tax, plus 60 K€ if a 15th line runs in P1. The central net result then falls from 1.41 to 1.11 M€ in year 1 and from 2.72 to 2.35 M€ in year 2, below the announced central targets (≥ +1.2 and ≥ +2.5 M€). If the levers are funded at G0, the announced central targets become ≥ +1.1 M€ and ≥ +2.3 M€, and the P1 short-term loan (102) rises by 100 K€ (200 K€ with a 15th line) so that the high scenario still ends P1 with 400 K€.

**Order of priority** when cash does not allow everything: (1) recycled packaging and A at 100 % N, whose effect on sales is described by the manual; (2) employment: no lay-off, technical unemployment kept low; (3) B-TO towards 100 % N once the B-MR stock is sold; (4) 87 and 88, once their effect is known; (5) social effort, the only irreversible one.

**Consistency with the 4-page document.** The team's draft sets a CSR target of "top 2" in year 1 and "1st" in year 2, and funds 87 and 88 at 50 K€ each per quarter and 0.5 % of social effort in P2. This charter funds them only on evidence. To settle at G0: either the 4-page target is presented as conditional on the indicator being displayed, or the budgets are funded from P1 and the central targets are re-based as above.

**Presentation angle, not a game rule.** Lowering finished-goods stock from 862 to 374 KU in year 1 (section 5.2) means less fibre and energy spent on goods that do not sell: the energy of the manufacturing lines is 1 € per unit made, indexed [§6.1.1.1.1 p.57].

## 5. Quantified objectives

### 5.1 Three scenarios (ASSUMPTION)

| Sales in KU | P1 | P2 | P3 | P4 | Year 1 | Year 2 |
|---|---:|---:|---:|---:|---:|---:|
| A-TO low | 500 | 451 | 344 | 420 | 1,715 | 1,715 |
| A-TO central | 560 | 505 | 385 | 470 | 1,920 | 1,978 |
| A-TO high | 620 | 559 | 426 | 520 | 2,125 | 2,231 |
| B-MR low / central / high | 60 / 90 / 120 | 70 / 100 / 130 | 85 / 120 / 155 | 65 / 95 / 30 | 280 / 405 / 435 | 155 / 30 / 0 |
| B-TO low / central / high | 0 | 10 / 18 / 25 | 20 / 40 / 60 | 14 / 28 / 45 | 44 / 86 / 130 | 89 / 180 / 320 |

Central A-TO is the same quarter of last year, rounded, then +3 % in year 2. Low and high are −10.7 % and +10.7 %: the 500 / 560 / 620 range of the team's P1 guide applied to every quarter. B-MR central continues the 94 to 107 KU of the last two quarters. B-TO has no history for the firm: the central year 1 (86 KU) is 29 % of last year's import volume on that segment. None of these lines is a forecast. They frame decisions.

Other assumptions: inflation of 4.5 % a quarter, the mean of the last four. Prices of A and B raised by the same rate after P1. Rates of the P0 memo unchanged. No sales uplift counted for recycled packaging or advertising in any scenario, while their cost is counted.

### 5.2 Objectives at the end of year 1 (P4) and year 2 (P8)

| KPI | Reference | Floor Y1 | Central Y1 | Ambition Y1 | Floor Y2 | Central Y2 | Ambition Y2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Revenue excl. tax, M€ | 40.9 | 47.5 | ≥ 55 | ≥ 58 | 54.5 | ≥ 60 | ≥ 75 |
| Net result, M€ | −0.2 | −1.6 | ≥ +1.2 | ≥ +1.5 | +1.1 | ≥ +2.5 | ≥ +4.0 |
| Operating result, M€ | 1.1 | 0.5 | 4.0 | | 3.7 | 5.5 | |
| A-TO sales, KU | 1,927 | 1,715 | 1,920 | 1,905 | 1,715 | 1,978 | 2,010 |
| A-TO share | 18.1 % | ≥ 17 % | ≥ 18 % | ≥ 18 % | ≥ 17 % | ≥ 18 % | ≥ 18 % |
| A-TO premium on other domestic firms | 0 % | 0 % | 0 to +3 % | +5 % | 0 % | +3 to +5 % | +8 % |
| B-TO sales, KU | 0 | 44 | 86 | 300 | 89 | 180 | 400 |
| B-MR stock at year end, KU | 435 | 155 | 30 | 30 | 0 | 0 | |
| Finished goods at year end, KU | 862 | 447 | 374 | ≤ 320 | 270 | 319 | ≤ 300 |
| R2, finished stock / quarterly sales | 100.4 % | 56 % | 40 % | < 50 % | 35 % | 34 % | < 50 % |
| FIN007 rating (rate coefficient) | 7 (1.05) | 5 (0.95) | 4 (0.85) | ≤ 4 | 4 | 4 | ≤ 4 |
| R1, equity / total liabilities | 67.0 % | 68 % | 69 % | > 50 % | 82 % | 78 % | > 50 % |
| Short-term financing in use, M€ | 0.7 | 4.8 | 1.8 | | 5.1 | 2.3 | |
| Dividends over the year, K€ | 1,300 | 0 | 256 | 800 | 189 | 787 | 800 |
| Share price, € | 26.76 | 25.1 | 28.0 | ≥ 30 | 26.0 | 30.0 | ≥ 34 |
| Strikes, lay-offs | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 |
| Recycled packaging, A-TO and B-TO | NO | YES | YES | YES | YES | YES | YES |
| Quality of B-TO at year end, % N | | 60 | 60 | 60 | 70 | 90 | 100 |
| Technical unemployment, highest quarter | 10.3 % (P-3) | 7.6 % | 7.6 % (3.9 % with a 15th line in P1) | | 4.0 % | 0 % | |
| CSR indicator, rank among the five firms | Not displayed at P0 | | Set at G0 if displayed | Top 2 | | Set at G4 | 1st |

How the levels are built. **Floor:** output of the low scenario with the plan unchanged. **Central:** output of the central scenario. For revenue and net result the announced target is the model output rounded down (56.3 and 1.41 in year 1, 61.0 and 2.72 in year 2). **Ambition:** targets of the team's 4-page draft. **Reference:** P0 for stocks and ratios, the last four quarters for flows. All model lines are **CALC**. Share price: book value per share multiplied by 0.79, the ratio observed at P0 (26.76 / 33.84). This is an **ASSUMPTION**, not a model of the game's stock market. CSR rows: rules and costs in section 4.4. Revenue and net result above include the recycled packaging but not the other CSR levers.

### 5.3 Reading the table

- The plan can lose about 1.6 M€ in year 1 without an overdraft and with equity still at 68 % of the balance sheet. That is the risk the firm accepts.
- A volume change of 11 % moves the year-1 result by about 3 M€ (−1.6, +1.4, +3.1 M€). This is the fixed labour cost of section 3.2.
- When objectives conflict, the order is: cash safety, net result, share price, volume (**DECISION**).
- Funding every CSR lever of section 4.4 at its earliest date lowers the central net result by about 0.3 M€ in year 1 and 0.4 M€ in year 2 (**CALC**).
- The manual says the assessment compares results with "the target goals you had set for yourself" [Introduction p.5]. The central level is the one to announce.

### 5.4 What each lever is worth (CALC, central scenario unless stated)

| Lever | Effect |
|---|---|
| Survey F in P1 rather than never | +0.28 M€ on the year-1 net result, +1.19 M€ on year 2. Cost 596 K€, first saving 210 K€, paid back in three quarters |
| Survey F in P1 rather than in P2 | +0.21 M€ in year 1. Waiting one quarter loses 333 K€ of savings before tax |
| Customer discount at 0 with bank discount, rather than 7.5 % | +0.46 M€ in year 1, +0.44 M€ in year 2 |
| Two new M1 from P3 (703 K€) | Cash saved: 345 K€ in P3, 803 K€ by P5. Paid back in three quarters, also in the low scenario (809 K€ by P5). +1.06 M€ of net result over the game |
| A second pair from P5 (768 K€) | 770 K€ saved by P6: paid back in two quarters. +0.73 M€ on year 2 |
| Recycled packaging on A-TO | About 0.44 € per unit. Pays for itself above +3.4 % of A-TO sales. The suppliers estimate "at least 10 %", "not guaranteed" [§2.6 p.23] |
| Decisions 87 and 88 at 50 K€ each from P1 | −264 K€ a year on the net result. Effect not documented |
| Social effort 0.5 % from P2 | 18 to 23 K€ a quarter before social charges, 143 K€ over P2 to P8. Cannot be reduced |
| B-TO from 60 to 90 % N over P6 to P8 | 198 K€ of cash, 65 K€ on the result before tax |
| A 15th line in P1 | 60 K€. Technical unemployment from 41 to 21 workers |
| 100 K€ more advertising | Pays for itself above 7.7 KU of additional A-TO sales in the quarter |
| 510 KU of A produced in P1 rather than 433 | +0.09 M€ in the central scenario, −0.13 M€ in the low one. Not robust: 433 KU is kept |

## 6. Risk-control method

### 6.1 Reversibility ladder

| Class | Decisions | Sizing rule |
|---|---|---|
| **Reversible next quarter** | Prices (11, 31, 41), promotion (12, 32, 43), advertising (78), production (13, 33), lines in service (89), recycled packaging (15, 35), budgets 87 and 88 as far as known, surveys A to E and G (73, 74), bank discount (103), short-term loan (102), dividends (105), customer discount (104) | Decide on the central scenario. One lever at a time, because price and image persist [§2.2.6 p.21; §2.8 p.24] |
| **Costly to undo** | N contract (80, 81): about 0.2 € per unit left to deliver [§3.2.3.3 p.29]. Sales representatives hired: 40,000 € of severance each, P-3 value [§2.1.3.2 p.19]. Long-term loan (97, 98): 1 % of the capital per remaining period [§5.2.2.1.3 p.49]. Purchasing power (95): later wages index on the new base | Size on the low scenario |
| **Irreversible** | New M1 or M2 (92, 93): cannot be resold [§3.4.4 p.34]. Sale of an original M1 (91): no second-hand purchase. Survey F: once only [§7.2.6 p.75]. Social effort (101): cannot be reduced [§4.3.2 p.41]. Quality moved by more than 10 points: the stock is cleared far below cost [§3.2.2.3 p.28] | The three conditions below |

### 6.2 Three conditions for an irreversible decision (DECISION)

1. **The hypothesis has been observed:** in a real result, in a test round, or as a rule written in the manual.
2. **The low scenario stays without overdraft,** financing included.
3. **It pays back in four quarters at most, and before P8.**

| Decision | 1. Observed | 2. Low scenario | 3. Payback | Verdict today |
|---|---|---|---|---|
| Survey F in P1 | Rule written in the manual | Yes, with the financing of section 7.4 | 3 quarters | Go in P1, confirmed at G0 |
| N contract, 1,250 KU × 4 in P1 | The A sold last year (1,926 KU) represents 9.6 M units of N | Yes | Consumed within four quarters, even in the low scenario | Go in P1 |
| Two new M1 ordered in P2 | Needs the D1 result, and the animator's answer on which machines run first | To recheck with P1 actuals | 3 quarters | Pending G1 |
| B-TO at scale, product C, M2, R&D | Not observed, or no rule published | | | Small launch of B-TO only |
| Social effort (101), 0.5 % | Rule written in the manual: human-resources decisions move the CSR indicator [§4.8.5 p.44] | Yes: 18 to 23 K€ a quarter | Cannot be measured: the return is image and loyalty, not cash | Exception below. 0.5 % once, P2 at the earliest, if the indicator is displayed |

**Exception for CSR (DECISION, v0.2).** Condition 3 cannot be checked for a decision whose return is the CSR indicator and the image. The team accepts one exception: social effort capped at 0.5 % of the payroll, entered once. Any further step goes through the three conditions, with a measured effect on the indicator as condition 1.

### 6.3 Financial guardrails (DECISION)

**Year 1, strict.**

- No planned overdraft. Cash at each quarter end of at least 400 K€ in the low scenario. This is the reserve the manual calls necessary [§5.3.1 p.53].
- Financing order: bank discount first (0.9 × the short-term rate, 5.4 % a quarter at the P0 rate), then a short-term loan (6 %), never the overdraft (12 %). Quarterly rate taken as the annual rate / 4 (**ASSUMPTION**).
- Bank discount requested at 45 % of the low-scenario sales at most. The ceiling is 50 % of turnover [§5.2.2.2.1 p.49] and sales are not known when the decision is entered.
- Long-term loans for machines only. Equity at 60 % of the balance sheet or more. Short-term loan plus overdraft far below capital and reserves (25,128 K€), the bankruptcy test [§5.4 p.55].
- Customer discount (104) at 0.
- Dividends: 0 in P1 and P2. Then 30 % of the previous quarter's profit at most, and only if the quarter closes without a short-term loan.
- Forecasts 123 and 124 entered every period. With R3 and R4 below 10, the FIN007 rating goes from 7 to 5 [§5.2.2.3 p.50-51].

**Year 2.** Same rules, unless the G4 review shows the central objectives of year 1 are met. Then the cash floor is judged on the central scenario, and a long-term loan may finance the working capital of B-TO.

### 6.4 Scenario discipline

- Every decision is computed for low, central and high sales.
- Commitments (contracts, loans, machines, hires) are sized on the low scenario. Production is sized on the central one. The stock target absorbs the difference.
- Production of a product-channel = sales forecast + closing stock target − opening stock. For A the closing target is 0.55 to 0.60 of next quarter's sales, and 0.75 before the third quarter.
- After each result, one line per objective: target, actual, probable cause, change decided. This is the material of the debriefing.

### 6.5 Reviews

| Review | When | Evidence needed | Decisions unlocked |
|---|---|---|---|
| **G0** | After DE1 and DE2, Wednesday 15:30 to 17:30 | Actual production with 14 lines, cash at the end of the test, B-TO units sold, content of surveys D, E and G, the CSR indicator if displayed, the animator's answers of section 11 | Final P1 set: lines, financing, survey F, production of A, budgets 87 and 88, CSR target of the 4-page document |
| **G1** | After the D1 result, before D2 (Thursday 10:30) | A-TO sales inside the 500 to 620 KU range, cash as budgeted, price and service order of new M1 known | Order of two M1, launch size of B-TO, first advertising step |
| **G3** | After the D3 result, before D4 (Thursday 16:00) | Three real quarters, N price list published at the end of P3, saving measured on the first two M1 | N contract for year 2, second pair of M1 |
| **G4** | After the D4 result, year-1 review | Year-1 objectives against actuals, accounts of the five firms [§7.1 p.74], rules announced so far | Future of B-MR, product C, year-2 guardrails, objectives re-based, path of B-TO towards 100 % N |
| **G6** | Before D6 (Friday 9:00) | Remaining quarters against payback | Last irreversible commitment. Nothing after it |

## 7. Functional policies (DECISION)

### 7.1 Marketing and sales

- **Price of A-TO (11):** 21.80 € in P1 (+5.8 %). Then the last published inflation, rounded to 0.05 €. Never lowered, one move per quarter.
- **Price of B (31 = 41):** one catalogue price for both channels [§2.2.1 p.20]. 23.70 € in P1, same rule. MR rebate (42) at 7 %. An additional rebate of about 1 % per 100,000 U sold is granted automatically [§2.2.2 p.21].
- **Promotion:** A-TO 0.30 €, B-MR 0.80 €, B-TO 0.30 € at launch.
- **Advertising TO (78):** 400 K€ in P1, to read the effect of the packaging alone. Then +100 K€ per quarter while the A-TO share is at 18 % or more, capped at 5 % of pre-tax sales. No MR advertising.
- **Recycled packaging:** A-TO from P1, B-TO from its launch. Reviewed at G4. Its effect is incomplete in the launch period and carries over two periods after a stop [§2.6 p.23]: no stop-and-go.
- **Sales force (71, 75):** 37 TO and 10 MR in P1 by transfer, free and immediate [§2.1.3.3 p.19]. Hiring only after a real result, with B-TO selling. Never more than 10 % of lay-offs in a period [§2.1.3.2 p.19].
- **Surveys (73, 74):** A, B and C every period, as before. G every period: market shares, stock-outs and the potential market of the next quarter [§7.2.7 p.75]. D and E in P1, E again at P4 and P8. Their usefulness is judged on what the tests return. F once. "NO" is entered when no survey is wanted [§7.2.8 p.75-76].

### 7.2 Production and purchasing

- **Lines in service (89):** the smallest number of lines whose real capacity covers the required production. Technical unemployment stays at or below 10 % of the permanent workers: 10.3 % was reached in P-3 without a strike [screen General Infos, P-3, p.106]. It is also a CSR signal (section 4.4): a 15th line in P1 is weighed at G0.
- **Small gaps:** overtime (+20 % up to 10 % of hours) costs less than a line of seasonal staff (+50 %) [§4.4 p.41-42]. Overtime is impossible while permanent workers are temporarily unemployed, unless all the lines of the workshop run [§3.4.2.1.1 p.33].
- **Maintenance (86):** YES every period. Without it all machines lose 5 % of capacity, with no way back [§3.4.3.2 p.34].
- **New M1 (92):** two ordered in P2 if G1 passes, 351.5 K€ each at list price and 4.5 % inflation (**CALC**). The manual warns of rises above the index [§3.4.2.2 p.33]. A second pair ordered in P4 if G3 passes. No order after P5.
- **Original M1 (91):** no sale in year 1. A sale books a loss of 61,500 € per machine (121,500 − 60,000) and cannot be undone [§3.4.4 p.34; memo P0, p.90].
- **N calendar (80, 81):** contract of 1,250 KU × 4 periods in P1 at 1.102 €, in the "1000 to 1500" bracket [screen Raw Materials, P0, p.135]: 5,510 K€ in total, 1,653 K€ including tax paid each quarter from P2 to P5 (**CALC**). Year-2 contract signed in P4. Orders are avoided in P2 and P6: the list price published at the end of the first quarter has been 28 to 39 % above the one published at the end of the previous fourth quarter, six years out of six (**CALC** on [§1.6.2 p.15-16]). A contract is never re-entered by mistake: quantities add up [§3.2.3.2 p.28].
- **N stock with the P1 contract only (CALC):** 3,644, 2,279 and 1,599 KU at the end of P1, P2 and P3 in the central scenario, 538 KU at the end of P3 in the high one. The first delivery of the year-2 contract is needed in P4.
- **S (82, 83):** no purchase during the game.
- **Quality:** A at 100. B-MR entered at 50 every period, even with no production. B-TO at 60, then +10 points a quarter from the quarter after the B-MR stock is sold, up to 100 (section 4.4). Year-2 N purchases include the N this needs: about 190 KU in the central case.

### 7.3 Human resources

- **Social effort (101):** 0 in P1. 0.5 % once, in P2 at the earliest, if the CSR indicator is displayed (section 4.4, exception of section 6.2).
- **Purchasing power (95) at 0.** Wages already follow inflation [§4.2.1 p.40]: +6 % in P1 (**CALC**, 119.22 / 112.48). Trigger: the average worker wage of competitors, published free of charge [§4.8.4 p.43], above ours by more than 3 % (**ASSUMPTION** for the threshold), or any strike rate above 0. Then half of the gap is caught up with decision 95.
- **Workers (94):** no hiring, no lay-off. Retirements reduce the headcount from 560 to 480.
- **Survey F in P1:** 12 % off the payroll of administration and production supervision, then one more point per period [§7.2.6 p.75].

### 7.4 Finance

- **P1 financing (CALC):** bank discount (103) of 5,400 K€, cost 292 K€. Short-term loan (102) of 1,900 K€, 114 K€ of interest paid in P2. Cash at the end of P1: 766, 667 and 403 K€ in the low, central and high scenarios. One package holds in all three.
- **Each period:** cash budget in three scenarios before entering 102 and 103, then forecasts 123 and 124.
- **Long-term loan (97, 98):** requested in P2 for the two M1 (about 700 K€ over 8 periods), received in P3 when they are paid.
- **No capital increase** while the share is below book value. **No share dealing** until the rules are known: not authorised in P1 and P2 [§5.3.2 p.53-54].

## 8. Eight-quarter roadmap, central scenario

| Period | A-TO sales, KU (low, central, high) | Production A + B-TO, KU | Lines and staff | Price A, € | Ads, K€ | N stock, KU | Short-term financing, M€ | Actions and conditions |
|---|---|---|---|---:|---:|---:|---:|---|
| **P1**, Q1 | 500, 560, 620 | 433 + 0 | 14 original. 41 workers on technical unemployment (7.6 %) | 21.80 | 400 | 3,644 | 7.1 | Survey F. N contract. Packaging on A-TO. 37 / 10 sales reps. Discount 104 at 0. No dividend. 87 and 88 at 50 K€ each if G0 confirms their effect. 15th line if chosen at G0 |
| **P2**, Q2 | 451, 505, 559 | 494 + 35 | 17 original. 22 seasonal | 22.78 | 500 | 2,279 | 5.6 | B-TO launched (35 KU, 60 % N, recycled packaging). Two M1 ordered and long-term loan requested, if G1 passes. Social effort 0.5 % if the CSR indicator is displayed |
| **P3**, Q3 | 344, 385, 426 | 355 + 37 | 2 new + 9 original. 9 seasonal | 23.81 | 600 | 1,599 | 2.4 | 21 % of workers on leave. Peak of B. First dividend if the rule is met |
| **P4**, Q4 | 420, 470, 520 | 540 + 29 | 2 new + 15 original. 43 seasonal | 24.88 | 650 | 2,626 | 1.8 | Year-2 N contract. Second pair of M1 if G3 passes. Survey E. Stock built for the first-quarter peak |
| **P5**, Q1 | 500, 577, 651 | 550 + 38 | 2 new + 15 original. 58 seasonal | 26.00 | 700 | 2,320 | 3.8 | Outcome of G4 applied: B-MR, product C, guardrails, B-TO quality path. Last irreversible commitments. Last B-MR units sold |
| **P6**, Q2 | 451, 520, 587 | 508 + 52 | 2 new + 14 original. 40 seasonal | 27.17 | 700 | 2,158 | 1.6 | Subcontracting rules known (conference Thursday 17:30): compared with seasonal staff for P7. B-TO at 70 % N |
| **P7**, Q3 | 344, 397, 447 | 369 + 52 | 2 new + 10 original. 61 seasonal | 28.39 | 700 | 2,695 | 0.2 | 21 % on leave. Takeover rules known (conference Friday 9:00). B-TO at 80 % N |
| **P8**, Q4 | 420, 484, 546 | 526 + 38 | 2 new + 14 original. 62 seasonal | 29.67 | 700 | 1,207 | 2.3 | Finish clean: maintenance, advertising, normal stock (about 320 KU), no clearance. B-TO at 90 % N |

All lines are **CALC** on the central scenario, except the sales range. The euro figures include the recycled packaging but not the other CSR levers of section 4.4. With the second pair of M1 from P5, seasonal staff in P7 falls from 61 to 21. Year-2 N contract: about 2,600 KU × 4, at a price not known today (1.05 € assumed).

## 9. P1 reference decision set

To be recomputed at G0 with the result of the tests. "Fixed" means set by a DECISION of this charter. "G0" means the value depends on the tests.

| N° | Decision | P0 | P1 | Status and reason |
|---|---|---:|---:|---|
| 11 | Selling price A-TO, € | 20.60 | 21.80 | Fixed. Follows inflation |
| 12 | Promotion A-TO, € per unit sold | 0.30 | 0.30 | Fixed |
| 13 | Production A-TO, KU | 420 | 433 | G0. 560 of sales + 300 of closing stock − 427 of opening stock |
| 14 | Quality A-TO, % of N | 100 | 100 | Fixed |
| 15 | Recycled packaging A-TO | NO | YES | Fixed |
| 21 to 26 | A-MR | 0, NO | 0, NO | Fixed. Excluded |
| 31 to 35 | B-TO | 0, NO | 0, NO | Fixed. Launch in P2 with 31 = 41 |
| 41 | Selling price B-MR, € | 22.40 | 23.70 | Fixed. Follows inflation |
| 42 | Rebate to supermarkets, % | 7.00 | 7.00 | Fixed. Changed only by the trigger of section 10 |
| 43 | Promotion B-MR, € per unit sold | 0.80 | 0.80 | Fixed |
| 44 | Production B-MR, KU | 120 | 0 | Fixed. 4.64 quarters in stock |
| 45 | Quality B-MR, % of N | 50 | 50 | Fixed. Kept at 50 with no production, as a precaution against a clearance |
| 46 | Recycled packaging B-MR | NO | NO | Fixed |
| 51 to 55, 61 to 66 | C-TO, C-MR | 0, NO | 0, NO | Fixed. Product C cannot be manufactured yet |
| 71, 75 | Sales representatives TO, MR | 35, 12 | 37, 10 | Fixed. Transfer, no hiring |
| 72, 76 | Commission TO, bonus MR | 0.50 %, 600 € | 0.50 %, 600 € | Fixed |
| 73 | Surveys A to D | ABC | ABCD | G0. D once |
| 74 | Surveys E to G | NO | EFG | G0. F only if the cash budget holds. Never entered twice |
| 78, 79 | Advertising TO, MR, K€ | 400, 0 | 400, 0 | Fixed |
| 80, 81 | Raw material N: KU per period, periods | 0, 0 | 1,250, 4 | Fixed. Quantity inside a price bracket |
| 82, 83 | Raw material S | 0, 0 | 0, 0 | Fixed. 2,000 KU already due in P1 |
| 86 | Maintenance contract | YES | YES | Fixed |
| 87, 88 | Water and solvent recycling budget, budget for suitable adjustments, K€ | 0 | 0 or 50 each | G0. 50 each if the animator states their purpose or DE2 moves the CSR indicator (section 4.4) |
| 96 | Research and development, K€ | 0 | 0 | Fixed until a rule is known |
| 89 | M1 machines operational | 17 | 14 | G0. 15 if the test shows production below 433 KU, or to halve technical unemployment for about 60 K€ (section 4.4) |
| 90 to 93 | M2 operational, M1 on sale, M1 and M2 bought | 0 | 0 | Fixed. M1 order in P2 |
| 94 | Workers hired or laid off | 0 | 0 | Fixed |
| 95 | Variation of the buying power, % | 2.00 | 0.00 | Fixed |
| 97, 98 | Long-term loan, K€ and periods | 0, 0 | 0, 0 | Fixed. Requested in P2 for the machines |
| 101 | Social effort, % | 0 | 0 | Fixed in P1. 0.5 % from P2 at the earliest (section 4.4) |
| 102 | Short-term loan, K€ | 0 | 1,900 | G0. +100 if 87 and 88 are funded in P1, +100 if a 15th line runs, so that the high scenario still ends P1 with 400 K€ |
| 103 | Bills discounted by the bank, K€ | 0 | 5,400 | G0. 45 % of the low-scenario sales |
| 104 | Discount for immediate payment, % | 7.50 | 0.00 | Fixed |
| 105 | Dividends, K€ | 200 | 0 | Fixed |
| 106 to 108 | Early repayment, capital increase | NO, 0 | NO, 0 | Fixed |
| 121, 122 | Pre-tax sales and result planned, K€ | | 14,192 and about 0 | G0. Central scenario. Survey F costs 596 K€ in the quarter |
| 123, 124 | Collections and disbursements planned, K€ | | 17,504 and 16,836 | G0. 10,204 + 5,400 + 1,900, and 16,544 + 292 |
| 131 to 135 | Shares | 0 | 0 | Fixed. Not authorised in P1 |

**Commitments taken in P1:** the N contract (5,510 K€ over four quarters, for a material A consumes within the year) and survey F (596 K€). Everything else can be changed in P2.

**The two test rounds.** DE1 is this set. DE2 tests the growth hypotheses of the 4-page draft. Differences with DE1: production of A 420 and B-TO 70 at 60 % N with recycled packaging, B at 23.90 €, promotion 0.20 € on A-TO and B-TO, rebate 9 % and promotion 0.60 € on B-MR, 40 and 10 sales representatives, advertising 700 K€, N at 2,000 KU × 4, 16 lines, 3 M1 ordered, R&D 150 K€, decisions 87 and 88 at 50 K€, short-term loan 1,500 K€, long-term loan 1,500 K€ over 8 periods, discount 104 at 5 %, dividends 200 K€.

What to read: B-TO units sold out of 70 KU, which sets the launch size of P2. A-TO sales at the same price with 700 K€ instead of 400 K€ of advertising. The B-MR response to the rebate. Actual production with 14 and with 16 lines. Cash at the end. The CSR indicator, if it is displayed, with 87 and 88 at 50 K€ and recycled packaging on B-TO in DE2, and the rate of technical unemployment with 14 lines in DE1. The other four firms also test unusual settings: the readings are signs, not elasticities.

**Condition.** DE2 is entered only if the animator confirms that the game restarts from P0 after the tests. If not, both tests use this set.

## 10. Triggers and responses

| Signal | Threshold | Response |
|---|---|---|
| A-TO market share [screen Competition; survey G] | Below 17 % two periods in a row | Hold the price. Promotion up to 0.40 €, one advertising step, production cut to the stock target. Last resort: raise the price by less than inflation |
| A competitor cuts its A-TO price | Any | No reaction in the first period. Then the rule above |
| A-TO closing stock | Above 0.75 quarter of next-quarter central sales | Lower the next production. Quality is never touched |
| B-MR stock | Above 250 KU at the end of P2 | Rebate +1 to +2 points, then promotion +0.20 €, one change at a time. Watch the TO retailers [§2.2.1 p.20] |
| B-TO sales in the launch quarter | Below 10 KU, or 18 KU and above | Stay at 20 KU a quarter or less, or raise production toward the high scenario for P3 |
| Cash before financing | Worse than budget by more than 1 M€, or a short-term loan two quarters in a row | Freeze new spending, no dividend, postpone the machine order |
| R2 at P4 | 50 % or more | Lower the stock targets. The rating stays at 5 one more quarter |
| Technical unemployment | Above 10 % of permanent workers | One more line in service |
| Worker wage of competitors | Above ours by more than 3 % | Decision 95: half of the gap |
| Strike rate | Above 0 | Decision 95 reviewed at once. No technical unemployment the next quarter |
| Price of the year-2 N contract | Above 1.20 € per unit in the bracket chosen | Cover two quarters only, review in P5 |
| Price of a new M1 in the period's documentation | Above 400 K€ | Payback recomputed. No order above four quarters |
| Animator: original machines run first | Confirmed | New M1 only with the sale of original M1 (91), or no purchase |
| Base rates of the memo | Short-term rate above 30 % | Part of the short-term need moved to a long-term loan, requested one quarter ahead |
| Inflation of the quarter | Outside 3 to 6 % | All euro objectives re-based |
| Subcontracting and contract sales | Rules announced (conference Thursday 17:30) | Cost per unit compared with seasonal staff for P7. No dependence on a competitor for A |
| Takeover bids and shares | Rules announced (conference Friday 9:00) | No bid. Defensive reading: R1, share price, dividend rule |
| Product C launch criteria | Published | Three conditions applied. An M2 ordered after P5 cannot pay back |
| Reconditioning of original M1 | Offered [§3.4.5 p.35] | Cost per unit of capacity recovered compared with a new M1 (351.5 K€ for 65,000 U) |
| Wage indexation banned in the game | Memo | Decision 95 becomes the only wage lever: follow the wages of competitors |
| CSR indicator [results, if displayed] | Below the median of the five firms, or falling two periods in a row | Check technical unemployment and lay-offs first. Then 87 and 88 at 50 K€ each, then social effort 0.5 % if not done (section 4.4) |
| Purpose of 87 and 88 | Stated by the animator or a memo | Effect on the CSR indicator or on demand: fund at 50 K€ each per quarter and recompute section 5.4. No effect: back to 0 |
| B-MR stock | 0 at a quarter end, B-MR closed at G4 | B-TO quality +10 points the next quarter, then each quarter up to 100 |
| CSR rules or rankings | Announced in the game | Logged in `RULE_UPDATES.md`. Section 4.4 and the CSR objectives re-based |

## 11. Open points, assumptions, change log

### 11.1 To ask the animator, and what is assumed meanwhile

| Question | Assumed until answered |
|---|---|
| Does the game restart from P0 after DE1 and DE2? | No: the prudent set is entered in both tests |
| With new and original M1 not all in service, which run first? [§3.4.2.3 p.33] | New ones first. No order before the answer |
| Price of a new M1 ordered in P1 or P2 | 336.4 and 351.5 K€ (270 K€ × price index) |
| Price bracket of an order of exactly 1,000 or 1,500 KU | Unknown. Quantities are chosen inside a bracket |
| Do forecasts 121 to 124 concern the period of the decision or the next one? | The period of the decision |
| Decisions 87, 88 and 96: purpose, cost, effect | Unknown. Entered at 0, except 87 and 88 at 50 K€ each in DE2 |
| Is the CSR indicator displayed with the results, for us and for the other firms? Does it enter the automated performance score? | Not displayed at P0. Assumed to act on image and loyalty only [§4.8.5 p.44] |
| Which decisions move the CSR indicator, and with what lag? | Human resources, energy consumption, supplier relations [§4.8.5 p.44]: lay-offs, technical unemployment, strikes, 101, 87, 88, recycled packaging, quality |
| With B-MR closed (no stock, no production), which quality is entered in 45, and does it still constrain B-TO? | Entered equal to B-TO. No constraint once no B-MR unit is left for sale |
| Quality field of B-MR when production is 0 | Entered at 50 |
| Does the 10-point quality rule apply between TO and MR? | Yes. B-TO at 60 |
| Can hiring offset retirements? | No |
| Is interest charged on the 2,000 K€ loan at 18 %? It is not visible in the financial expenses of P-1 and P0 | Not counted. If charged, about 56 K€ more in P1 |
| Base of the bank discount ceiling of 50 % | Pre-tax sales of the period |
| Dividend ceiling: meaning of "provisions" [§5.1.1.1.4 p.46] | Not needed before P3 |

### 11.2 Assumptions register

| Assumption | Value used | If it is wrong |
|---|---|---|
| Inflation | 4.5 % per quarter | Euro objectives are re-based. Volumes and ratios stay valid |
| A-TO volume | 560 KU in P1, range 500 to 620 | ±11 % of volume is about ±3 M€ on the year-1 result |
| Sales uplift from packaging and advertising | None counted | The central case is then understated |
| B-TO demand | 18 KU in its launch quarter, 86 KU in year 1 | Read in DE2, then in P2. It sets the size of the launch |
| Attendance | 93 % | Below 90.2 %, 14 lines no longer make 433 KU in P1 |
| Interest rates | 22 % and 24 % kept, quarterly rate = annual rate / 4 | Financing cost recomputed each memo |
| Share of customers paying cash at 7.5 % | 31.2 %, as in P0 | Only used to compare with the 0 % option |
| Price of the year-2 N contract | 1.05 € per unit | Trigger at 1.20 € |
| Share price | 79 % of book value per share | The share price targets are indicative only |
| Effect of the CSR levers on sales | None counted (87, 88, 101, quality of B-TO), cost counted | The central case is then understated |
| Cost of social effort | 0.5 % of salaries before social charges | 45 % more if the charges apply: 207 K€ instead of 143 K€ over P2 to P8 |

**Limits of the model.** The cost formulas reproduce the P0 screens within 1 K€ (salaries 3,365, services 1,349, 980 and 366, direct labour 3,224). Demand is entirely assumed. Competitors are not modelled. Tax is simplified to 34 % of the cumulated profit of the year.

### 11.3 Change log

| Date | Section | Change | Reason |
|---|---|---|---|
| 16 Dec. 2026 | All | Version 0.1, draft for validation | First issue, before DE1 |
| 16 Dec. 2026 | 2, 4.1, 4.3, 4.4 (new), 5.2 to 5.4, 6.1, 6.2, 6.5, 7.2, 7.3, 8 to 11 | Version 0.2: corporate social responsibility. Sixth choice, CSR levers with their costs, CSR objectives, B-TO path towards 100 % N, conditions on 87, 88 and 101, 15th line option in P1, triggers and questions. Social effort becomes an exception to condition 3 of section 6.2. Model: function `csr` | The professors stress CSR. The manual makes it a key focus [§3.1 p.27; §4.8.5 p.44] |
