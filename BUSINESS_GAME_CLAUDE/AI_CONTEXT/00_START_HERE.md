# 00 — Start here: routing, conventions, frame of the game

All sheets of this folder are extracts of `BLACKBOARD_CONTENT/Mirage Manual EN 2026-2027.pdf` (165 pages). They contain facts only, each with its reference: `[§section p.page]` for the manual text, `[screen X, P0, p.N]` for a result screen. Page numbers are those printed on the manual pages; they equal the PDF page index of the full manual.

## 1. Which file answers which question

| Question about | Read | If not enough, open this split PDF |
|---|---|---|
| A decision: its number, unit, effect, limits, when it takes effect | `01_DECISIONS.md` | `09 - Historical record…` (decision sheet p.91-96), `08 - Appendix` (time lags p.81-82) |
| Where the firm stands at the end of period 0 | `02_STARTING_POSITION.md` | `DATA/` tables |
| A figure of periods -3 to 0: income statement, balance sheet, cash | `DATA/history_financial_statements.md` | `09 - Historical record…` (p.102-104, 111-113, 120-122, 129-131) |
| Unit costs and margins per product, stocks, capacity, workers, indexes, raw material stock, raw material price grid | `DATA/history_costs_stocks_production.md` | `09` (p.105-106, 108 and the same screens of later periods) |
| Competitors, imports, share price, borrowing capacities, management ratios, surveys, memo rates | `DATA/history_market_competition.md` | `09` (p.87-90, 107-109 and the same screens of later periods) |
| A cost parameter of period -3 and the index it follows (GPI or wage index) | `DATA/appendix1_period-3_parameters.md` | `08 - Appendix` (p.78-80) |
| How one function affects another; formulas; timing of payments and VAT; FIN007 rating; calendar | `03_INTERDEPENDENCIES.md` | chapter concerned |
| Company mission, country, products, channels, market sizes, seasonality, imports, economic environment | `04_RULES/ch1_company_products_markets.md` | `00 - Front matter` (p.1-9), `01 - Chapter 1` (p.10-16) |
| Sales force, pricing, rebates, advertising, promotion, recycled packaging, image | `04_RULES/ch2_marketing.md` | `02 - Chapter 2` (p.17-25) |
| Raw materials, machines, capacity, maintenance, production target | `04_RULES/ch3_purchasing_production.md` | `03 - Chapter 3` (p.26-37) |
| Staff, wages, social charges, overtime, absenteeism, strikes, paid vacation, CSR and R&D indicators | `04_RULES/ch4_human_resources.md` | `04 - Chapter 4` (p.38-44) |
| Loans, overdraft, rating agency, dividends, capital increase, shares, bankruptcy | `04_RULES/ch5_finance.md` | `05 - Chapter 5` (p.45-55) |
| Reading a result screen, accounting treatment, VAT, cost accounting, break-even | `04_RULES/ch6_accounting_reading_results.md` | `06 - Chapter 6` (p.56-72) |
| Information on competitors, surveys A to G | `04_RULES/ch7_information_competition.md` | `07 - Chapter 7` (p.73-76) |
| A contradiction in the manual, a rule that is missing, an odd word | `05_KNOWN_ISSUES.md` | — |
| What to ask the animator | `06_QUESTIONS_FOR_ANIMATOR.md` | — |
| What has happened in the game, rules announced during the game | `GAME_LOG/RULE_UPDATES.md`, then the file of the round in `GAME_LOG/` | — |
| Where a term is explained in the manual | — | `10 - Analytical index…` (p.137-165). Its page and § references are usable; its decision numbers are obsolete |

Split PDFs are in `BLACKBOARD_CONTENT/MIRAGE_MANUAL_SPLIT/`:

| File | Manual pages |
|---|---|
| `00 - Front matter - Cover, Introduction, Table of content.pdf` | 1-9 |
| `01 - Chapter 1 - The company, its products, its markets.pdf` | 10-16 |
| `02 - Chapter 2 - Marketing.pdf` | 17-25 |
| `03 - Chapter 3 - Purchases, manufacturing.pdf` | 26-37 |
| `04 - Chapter 4 - Personnel and human resources management.pdf` | 38-44 |
| `05 - Chapter 5 - Finance.pdf` | 45-55 |
| `06 - Chapter 6 - Accounting.pdf` | 56-72 |
| `07 - Chapter 7 - Information on the competition.pdf` | 73-76 |
| `08 - Appendix.pdf` | 77-84 |
| `09 - Historical record of the firm - periods -3 to 0.pdf` | 85-136 (p.102-109, 111-118, 120-127, 129-136 are images without text) |
| `10 - Analytical index and referenced accounts.pdf` | 137-165 |

Each chapter starts one page before the page given in the manual's table of content (title page with a summary).

## 2. Conventions

### Periods
- One period is one quarter [Introduction p.4]. The manual gives the history of periods -3 to 0 [§1.1 p.11].
- Period 0 runs from October 1st to December 31st. The fiscal year runs from January 1st to December 31st; period 1 starts a new fiscal year [§1.1 p.11].
- Quarters named by the manual: first quarter = periods -3, 1, 5; second = -2, 2, 6; third = 3, 7; last = 0, 4, 8 [§4.7 p.43]. End of fiscal year: periods 0, 4 and 8 [§6.1.1.5.3 p.61].
- In formulas, Q is the current period, Q-1 the previous one, Q+1 the next one. The screens write T, T-1, T+1.
- Notation in these sheets: P-3, P-2, P-1, P0 for the history; P1 to P8 for the game.

### Units and abbreviations
| Term | Meaning | Ref |
|---|---|---|
| €, U, KU, K€ | Euros, units, thousand of units, thousand of euros | [legend p.92] |
| KE | K€ as written on the screens | [screens p.102-136] |
| TO | Traditional outlets, the network of specialized individual retailers | [§1.1 p.11; §1.2.2 p.12] |
| MR | Mass retailers, supermarkets | [§1.1 p.11; §1.3 p.12] |
| A, B, C | The three product types; six product-channels with TO and MR | [§1.1 p.11] |
| N, S | Raw material N (natural) and S (synthetic) | [§3.2.1 p.27] |
| M, M1, M2 | Workshop M (first stage, all products), machines M1 (A and B), machines M2 (C) | [§3.3.1 p.29] |
| GPI | General price index, base 100 at the end of period -4 | [§1.6.1 p.15; note p.80] |
| GCI, wage index | Wage index of the company, base 100 in period -3 | [§1.6.3 p.16; note p.80] |
| FIN007 | Rating agency whose rating adjusts short and long term loan rates | [§5.2.2 p.48] |
| M.C.S.E.O. | Monitoring Commission of Stock Exchange Operations | [§5.1.1.2 p.47] |
| T.I.C. | Textile Industry Committee, the trade association that issues the memo | [§1.6 p.15] |
| R.A.P.T. | Research-Action in Productivity Techniques, provider of survey F | [§7.2.6 p.75] |
| S.F.C. | Self-financing capacity: Net Res.+Depr. excluding sales of assets | [screen General Infos, p.106] |
| FP, F.P. | Finished products, on the screens | [screens p.102-104] |
| TI | Tax included, on the "Cash situation" screen | [screen Cash situation, p.104; §6.2.1.4.1 p.63] |
| VAT, TVA | Value added tax, uniformly 20 % of pre-tax prices | [§1.1 p.11; §6.4.1 p.65] |

### Screens
The manual refers to screens by number (screen 1 "Results", screen 6 "Treasury", screen 11 "Messages"…). The printed listing in the manual has 8 pages per period with other names. The correspondence is in `04_RULES/ch6_accounting_reading_results.md`.

## 3. Frame of the game

Sources for this section are not the manual but the files named in each line.

| Item | Content | Source file |
|---|---|---|
| Dates | 16, 17 and 18 December 2026 | `ALL_PROFESSOR_ANNOUNCEMENTS.md` |
| Structure | 3 days, 8 periods simulating 2 years; 10 decisions: 2 test decisions and 8 formal decisions; more than 70 decisions per period | `NOTE PERSONNEL BUSINESS GAME/05 - Assemblé Général - Présentation Mirage Business Game.md` |
| Rounds in the schedule | DE1 and DE2 on Wednesday (the schedule then says "Analyse yours tests results"), D1 on Wednesday 17:30, D2 to D5 on Thursday, D6 to D8 on Friday | `NOTE PERSONNEL BUSINESS GAME/02 - PLANNING.md` |
| Universe and team | Universe 33, Team 05; 1 universe = 5 firms. The firm's number inside the universe (needed to know which of decisions 131 to 135 is its own share) is not recorded in the team notes: write it in `GAME_LOG/RULE_UPDATES.md` when known | `NOTE PERSONNEL BUSINESS GAME/03 - GROUPE.md`, `05 - Assemblé Général…md` |
| Strategic Audit and Planning document | One per team, not more than 4 pages, handed to the professor of the universe through the game platform at the end of Day 1 (16 December). The team's to-do list notes 18:00 | `BLACKBOARD_CONTENT/2026- Strategic Audit and Planning.pdf`; `NOTE PERSONNEL BUSINESS GAME/04 - TODO LIST.md` |
| Proposed structure of that document | 1. Audit of the firm and its environment (strong and weak points in the marketing, technical and financial fields; evolution of markets and environment, opportunities and threats; what is needed to succeed, how to develop a competitive advantage). 2. Objectives, quantified (sales, market share, profitability; strategic positioning versus competition). 3. Means and strategic planning (available means in marketing, technical and financial fields; timeline of actions over the 8 quarters). It is "just a proposal" | `BLACKBOARD_CONTENT/2026- Strategic Audit and Planning.pdf` |
| Use of the document during the game | "On a regular basis, you will need to revert back to that document to audit your actual results against the initial plans and reevaluate your positions" | same |
| Advice of the brief | Understand "the interconnections between the different sections of the company": production capacity, raw materials, financing, cash flow, seasonality, selling price based on costs | same, p.2 |
| AI and originality | The document must be an original work, not a copy and paste of a generative AI prompt; any use of AI must be explicitly documented | same, p.2 |
| Thursday 9:00 | Compulsory sending of diagnostic and objective forms to the animator of the universe if they are modified, via the Mirage mail | `02 - PLANNING.md` |
| Conferences | "Forecast the sales" Thursday 10:30; "Forecast the product cost" Thursday 13:45; "Subcontract" Thursday 17:30; "Take-over bids rules" Friday 9:00 | `02 - PLANNING.md` |
| End of the game | Written and oral synthesis, presentation of 10 minutes per firm, Friday 14:30-15:30 | `02 - PLANNING.md` |
| Grading | Performance note 50 % (automated). Learning note 50 %: strategic analysis 15 %, quality of debriefing 15 %, results evolution 5 % (automated), implication and involvement 15 % | `05 - Assemblé Général…md` |
| Nature of the products | The team's notes of the presentation record A = T-shirt, B = Pull, C = Veste. The manual states that the precise nature of the products is not specified [§1.1 p.11; §2.9.1 p.24] | `05 - Assemblé Général…md` |

What the manual itself says about assessment: it "comprises all the management criteria (the situation of the firm at the end of the game, employment plans, marketing, production tools, strategy, finance, etc.) and a comparison of those criteria to the target goals you had set for yourself"; intentions (objectives, strategy, tactics) must be communicated in writing at different moments [Introduction p.5].
