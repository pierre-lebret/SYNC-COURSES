# 00 — Start here: routing, conventions, frame of the game

**Handover between sessions:** read `../ETAT_ACTUEL.md` first (in French): where the game stands, the team's choices in force, open points, outdated files.

**State on 16 December 2026, 23:19:** the game restarted from period 0 after two test rounds (U26). **The real period 1 is played and its results are complete**: decisions as entered in `../DECISION/P1/DECISION_FINAL_OFFICIAL.md` (82 lines); results in `GAME_LOG/P1.md` section 4 (export of the game, and the four result pages of `../RESULTAT/P1/RESULTAT_P1_COMPLET.pdf`); analysis in `../RESULTAT/P1/ANALYSE_P1_REEL.md`. **The documents of Quarter 2 are received** (`GAME_LOG/P2.md`, analysis `../DECISION/P2/ANALYSE_DOCUMENTS_P2.md`). **The documents of Quarter 3 are received in advance**, in French (`GAME_LOG/P3.md`, analysis `../DECISION/P3/ANALYSE_DOCUMENTS_P3.md`). **The decision set D2 is prepared, not entered yet**: `../DECISION/P2/DECISION_FINAL_OFFICIAL.md` (82 lines, version of 23:10 with B launched in traditional outlets and wages +1 %), upload on Thursday 17 December at 10:30. **The test rounds DE1 and DE2 are filed apart, in `../JOUR_1_TEST/`**, and logged in `GAME_LOG/DE1.md` and `DE2.md`: a figure of a test round is not a figure of the real game. `GAME_LOG/RULE_UPDATES.md` holds 67 rows (U01 to U67) that override or complete several statements of the sheets below: corporate tax, price of machines, second hand price, storage costs, interest rates, borrowing capacity, capital increase, share dealing, dividends, decisions 87, 88 and 96, product C, reconditioning, imports, additional rebate, recycled packaging fee, lines of the decision export and of the entry screen. The sheets carry a **Game update** mark at those places. The professor's advice and the team's choices are in `GAME_LOG/PROFESSOR_ADVICE.md` (A0 to A10, R1, N1 to N23). The 4-page strategic document is `../UNIVERS_33_FIRM_5_STRATEGIC_DOCUMENT.txt`: plain text in English, written from period 0 just before the first decision, with figures of period 0 and facts of the manual only (`GAME_LOG/PROFESSOR_ADVICE.md` N22, N23).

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
| What has happened in the game, rules announced during the game | `GAME_LOG/RULE_UPDATES.md`, then the file of the round in `GAME_LOG/` (`P1.md`, `P2.md` for the real game) | The documents of the quarter in `BLACKBOARD_CONTENT/` (`P1 EN - Mirage ….pdf`, `P2 EN - Mirage ….pdf`) |
| Decisions 87, 88, 96, CSR and R&D indicators, product C, recycled packaging in game | `GAME_LOG/RULE_UPDATES.md` U01 to U05 | `P1 EN - Mirage Info.pdf` |
| Price of new machines, reconditioning of the original M1, second hand price | `GAME_LOG/RULE_UPDATES.md` U07, U14, U15 for period 1; U39 (second hand, period 2) and U47 (no price of machines or reconditioning published for period 2) | `P1 EN - Mirage Service Machine Purchases.pdf`, `P1 EN - Mirage Service Reconditioning.pdf`, `P1 EN - Mirage Telex.pdf`, `P2 EN - Mirage Telex.pdf` |
| Interest rates, borrowing capacity, tax rate, capital increase, storage costs in game | `GAME_LOG/RULE_UPDATES.md` U06, U08, U09, U11 to U13 for period 1; U37 (rates), U38 (capacity), U40 (storage), U45 (credit warning) for period 2 | `P1 EN - Mirage NC.pdf`, `P1 EN - Mirage Telex.pdf`, `P2 EN - Mirage NC.pdf`, `P2 EN - Mirage Service - Logistic EN-FR - Copy.pdf` |
| Economic context of the current quarter (imports and quota, raw material outlook, mass retail, inflation, credit, subcontracting) | `GAME_LOG/P2.md` sections 1 and 2.1; `GAME_LOG/RULE_UPDATES.md` U41 to U48. Quarter 1: `GAME_LOG/P1.md` sections 1 and 2.2 | `P2 EN - Mirage NC.pdf`, `P2 EN - Mirage Telex.pdf` |
| **Test** round DE1 (period 1 of the test): accounts, cash, costs per product, stocks, competitors, market shares, survey G, CSR tab, raw material prices for period 2 | `GAME_LOG/DE1.md` | `../JOUR_1_TEST/RESULTAT_TEST/DE1/U33 F5 - MIRAGE.pdf` (11 pages, in French: CT = TO, GS = MR) |
| **Test** round DE2 (period 2 of the test): documents of the test quarter, then decisions and results | `GAME_LOG/DE2.md` | `../JOUR_1_TEST/RESULTAT_TEST/DE2/U33 F5 - MIRAGE - P2.pdf`. The telex of the test quarter is not in the folder |
| What the **test** round DE1 means: forecast against actual, price sensitivity observed (analysis, not a fact sheet) | `../JOUR_1_TEST/RESULTAT_TEST/DE1/ANALYSE_DE1.md` | — |
| Decisions of the **test** rounds: played in DE1 (`DECISIONS_FINAL.md`), revised after its results (`DECISIONS_POST_ANALYSE.md`), prepared for DE2 | `../JOUR_1_TEST/DECISION_TEST/DE1/`, `../JOUR_1_TEST/DECISION_TEST/DE2/` | `../STRATEGY_REVIEW/_build/p1_calc.py`, `p2_test_calc.py` |
| Decisions of the **real** game. D1: the 82 lines as entered, with their reasons, and the three differences with the prepared set | `../DECISION/P1/DECISION_FINAL_OFFICIAL.md`; figures only in `GAME_LOG/P1.md` section 3; later rounds `../DECISION/<period>/DECISION_FINAL_OFFICIAL.md` | Export of the game `../DECISION/P1/DECISION_P1_OFFICIAL.XLS`; `../STRATEGY_REVIEW/_build/p1_real_calc.py` |
| Results of the **real** period 1: accounts and cash table, costs and result per product, stocks, general information, messages (borrowing capacities, FIN007 ratios), competitors, stock market, raw materials and price list for period 2, free studies, surveys D and G, CSR tab and R&D index | `GAME_LOG/P1.md` section 4 (4.1 export, 4.2 result pages); rules they reveal: `GAME_LOG/RULE_UPDATES.md` U49 to U57 | `../RESULTAT/P1/RESULTAT_P1_COMPLET.pdf` (4 pages, in English); export `../RESULTAT/P1/RESULTAT_P1_OFFICIAL.XLS` |
| Decision set prepared for the real period 2 (D2): the 82 lines with their reasons, checks, expected results in three scenarios | `../DECISION/P2/DECISION_FINAL_OFFICIAL.md`; values only in `GAME_LOG/P2.md` section 3; choices of the team behind it: `GAME_LOG/PROFESSOR_ADVICE.md` N13 to N17 and N19 | `../STRATEGY_REVIEW/_build/p2_real_calc.py` |
| Calculation of a period (accounts, cash, stocks from a decision set and a demand); checked on the real period 1 and on the test round DE2 (not a fact sheet) | `../STRATEGY_REVIEW/_build/p2_real_calc.py`, functions `period` and `next_state` | `GAME_LOG/RULE_UPDATES.md` U51, U52, U57, U58 for the mechanics observed |
| What the results of the real period 1 mean: forecast against actual, check of the cost model, what is still unknown (analysis, not a fact sheet) | `../RESULTAT/P1/ANALYSE_P1_REEL.md` | — |
| Lines of the decision export (82, against 65 on the entry screen of period 1): product C, "Apply for EcoCert Label (Y/N)", 109, 110, 136 to 138 | `GAME_LOG/RULE_UPDATES.md` U34; `GAME_LOG/P1.md` section 3 | `../DECISION/P1/DECISION_P1_OFFICIAL.XLS` |
| Documents of the real Quarter 2: newsletter, telex TX20 to TX28, reminder on storage (full wording) | `GAME_LOG/P2.md` | `P2 EN - Mirage NC.pdf`, `P2 EN - Mirage Telex.pdf`, `P2 EN - Mirage Service - Logistic EN-FR - Copy.pdf` |
| Documents of the real Quarter 3, received in advance: note de conjoncture, télex TX31 to TX36 (full wording, in French) | `GAME_LOG/P3.md`; rules: `GAME_LOG/RULE_UPDATES.md` U60 to U67 | `P3 FR - Mirage NC.pdf`, `P3 FR - Mirage Telex.pdf` |
| What the documents of Quarter 3 mean, what can be prepared in period 2 for period 3, a rough preview of period 3 (analysis, not a fact sheet) | `../DECISION/P3/ANALYSE_DOCUMENTS_P3.md` | `../STRATEGY_REVIEW/_build/p2_real_calc.py` |
| Documents, decisions entered and results of the real periods 4, 5 and 6 (full wording of newsletters and telex, the 82 lines of each export, every table of the result pages) | `GAME_LOG/P4.md`, `GAME_LOG/P5.md`, `GAME_LOG/P6.md`; rules: `GAME_LOG/RULE_UPDATES.md` U87 to U128 | `P4 EN - …pdf`, `P5 EN - …pdf`, `P6 EN - …pdf`; `../DECISION/P4/`, `../DECISION/P5/`; `../RESULTAT/P4/`, `../RESULTAT/P5/` |
| Survey H (reorganisation of workshops M): full wording | `GAME_LOG/P4.md` section 2.2; `GAME_LOG/RULE_UPDATES.md` U94 | `P4 EN - Mirage Service.pdf` |
| Contracts of finished products between firms (subcontracting), delocalised production: rules and prices | `GAME_LOG/P5.md` section 2.2; `GAME_LOG/P6.md` section 2.1; `GAME_LOG/RULE_UPDATES.md` U106, U120 to U122 | `P5 EN - Contract Manual.pdf`, `P6 EN - Mirage Telex.pdf` |
| Take-over bids: rules, timing, financing capacity, fees, lines 109 and 110 of the export | `GAME_LOG/P6.md` section 2.3; `GAME_LOG/RULE_UPDATES.md` U123, U124 | `P6 EN - Man_OPA.pdf` |
| Mir'EcoCert label: conditions and request | `GAME_LOG/P6.md` section 2.2; `GAME_LOG/RULE_UPDATES.md` U127 | `P6 EN - Label.md` |
| Product C: authorisation, first costs, competitors' prices | `GAME_LOG/RULE_UPDATES.md` U96, U113, U117; `GAME_LOG/P5.md` section 4 | `../RESULTAT/P5/RESULTAT_P5_COMPLET.pdf` |
| R&D index (follows the net asset), saving of raw material above 50 | `GAME_LOG/RULE_UPDATES.md` U04, U97, U109, U110 | result pages of periods 4 and 5 |
| What the results of the real periods 2 to 5 mean, and the analysis before each decision (analysis, not fact sheets) | `../RESULTAT/P2/ANALYSE_P2_REEL.md` to `../RESULTAT/P5/ANALYSE_P5_REEL.md`; `../DECISION/P4/ANALYSE_DOCUMENTS_P4.md` to `../DECISION/P6/ANALYSE_DOCUMENTS_P6.md` | `../STRATEGY_REVIEW/_build/mirage_model.py` (current calculation of a period; replaces `p2_real_calc.py`) |
| What the documents of Quarter 2 change for D2: financing, storage, raw materials, imports, capacity, CSR, points to check (analysis, not a fact sheet) | `../DECISION/P2/ANALYSE_DOCUMENTS_P2.md` | `GAME_LOG/P2.md` |
| What the **test** round DE2 showed about competitors (analysis, not a fact sheet) | `../JOUR_1_TEST/RESULTAT_TEST/DE2/ANALYSE_DE2.md` | `GAME_LOG/DE2.md` |
| Where the game stands, what the team has decided, what is planned for the next round, what is outdated (choices and calculations, not a fact sheet) | `../ETAT_ACTUEL.md` | — |
| What the professor advised; any recommendation, strategy review or choice between options | `GAME_LOG/PROFESSOR_ADVICE.md` | `NOTE PERSONNEL BUSINESS GAME/NOTES - 16 Décembre.md` |
| The team's strategy document: guideline, cost model, guardrails (not a fact sheet). Written before the test results: portfolio, prices, demand assumptions and P1 set are replaced by `../ETAT_ACTUEL.md` | `../STRATEGY_REVIEW/MIRAGE_STRATEGY_U33_T05.md`, version 1.3 | `../STRATEGY_REVIEW/_build/model.py` and `model_output.json` |
| Where a term is explained in the manual | — | `10 - Analytical index…` (p.137-165). Its page and § references are usable; its decision numbers are obsolete |

Split PDFs are in `BLACKBOARD_CONTENT/MIRAGE_MANUAL_SPLIT/`, present in this folder since the evening of 16 December. The full manual is not in the folder.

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
| Universe and team | Universe 33, Team 05; 1 universe = 5 firms. The firm is firm 5 of the universe ("FIRMS RESULTS Firm 5"): decision 135 concerns its own share | `NOTE PERSONNEL BUSINESS GAME/03 - GROUPE.md`, `05 - Assemblé Général…md`; header of the exports of the game, `RESULTAT/P1/RESULTAT_P1_OFFICIAL.XLS` (`GAME_LOG/RULE_UPDATES.md` U16) |
| Strategic Audit and Planning document | `../UNIVERS_33_FIRM_5_STRATEGIC_DOCUMENT.txt` (choices behind it: `GAME_LOG/PROFESSOR_ADVICE.md` N22, N23). One per team, not more than 4 pages, handed to the professor of the universe through the game platform at the end of Day 1 (16 December). The team's to-do list notes 18:00 | `BLACKBOARD_CONTENT/2026- Strategic Audit and Planning.pdf`; `NOTE PERSONNEL BUSINESS GAME/04 - TODO LIST.md` |
| Proposed structure of that document | 1. Audit of the firm and its environment (strong and weak points in the marketing, technical and financial fields; evolution of markets and environment, opportunities and threats; what is needed to succeed, how to develop a competitive advantage). 2. Objectives, quantified (sales, market share, profitability; strategic positioning versus competition). 3. Means and strategic planning (available means in marketing, technical and financial fields; timeline of actions over the 8 quarters). It is "just a proposal" | `BLACKBOARD_CONTENT/2026- Strategic Audit and Planning.pdf` |
| Use of the document during the game | "On a regular basis, you will need to revert back to that document to audit your actual results against the initial plans and reevaluate your positions" | same |
| Advice of the brief | Understand "the interconnections between the different sections of the company": production capacity, raw materials, financing, cash flow, seasonality, selling price based on costs | same, p.2 |
| AI and originality | The document must be an original work, not a copy and paste of a generative AI prompt; any use of AI must be explicitly documented | same, p.2 |
| Thursday 9:00 | Compulsory sending of diagnostic and objective forms to the animator of the universe if they are modified, via the Mirage mail | `02 - PLANNING.md` |
| Conferences | "Forecast the sales" Thursday 10:30; "Forecast the product cost" Thursday 13:45; "Subcontract" Thursday 17:30; "Take-over bids rules" Friday 9:00 | `02 - PLANNING.md` |
| End of the game | Written and oral synthesis, presentation of 10 minutes per firm, Friday 14:30-15:30 | `02 - PLANNING.md` |
| Grading | Performance note 50 % (automated). Learning note 50 %: strategic analysis 15 %, quality of debriefing 15 %, results evolution 5 % (automated), implication and involvement 15 % | `05 - Assemblé Général…md` |
| Advice of the professor | Produce at the lowest cost and use the machines' fixed costs; calculate cost price and working capital; stay consistent on the distribution channels, at most two; buy only the surveys that improve production; cash first, working capital requirement financed by short term credit and investment by long term credit. Original wording and ambiguities: see the file | `GAME_LOG/PROFESSOR_ADVICE.md` |
| Grading, team note of 16 December | "60% de la note final est sur le résultat opérationnel. 40% de la note final sur le résultat RSE." How this fits with the grid of the row above is not recorded | `GAME_LOG/PROFESSOR_ADVICE.md`, item N3 |
| Guideline of the team | Premium positioning in the manner of Sandro, strong CSR, financial safety, steady growth | `GAME_LOG/PROFESSOR_ADVICE.md`, item N5 |
| Portfolio chosen by the team for the real game | 16 December, 17:05: specialisation on product A, made for both channels; no production of B; no B-TO; the stock of B-MR is sold off. "Le manuel prévaut". **Changed on 16 December, 23:05: B is launched in traditional outlets in P2** (B-MR still not produced) | `GAME_LOG/PROFESSOR_ADVICE.md`, items N8 to N10 and N19 |
| Filing rules given by the team (16 December, about 21:20) | The test phase is kept apart from the real game (`JOUR_1_TEST/`). An official decision file carries every line of the decision export with its exact value | `GAME_LOG/PROFESSOR_ADVICE.md`, items N11, N12 and N18; `../CLAUDE.md` |
| Objectives given by the team for the decisions (16 December, about 22:00) | Raise together the net result, the sales, the CSR indicator and the R&D indicator (authorisation to produce C as soon as possible); cash between 500 and 1 000 K€ at the end of each period; a small dividend when possible | `GAME_LOG/PROFESSOR_ADVICE.md`, item N13 |
| Nature of the products | The team's notes of the presentation record A = T-shirt, B = Pull, C = Veste. The manual states that the precise nature of the products is not specified [§1.1 p.11; §2.9.1 p.24] | `05 - Assemblé Général…md` |

What the manual itself says about assessment: it "comprises all the management criteria (the situation of the firm at the end of the game, employment plans, marketing, production tools, strategy, finance, etc.) and a comparison of those criteria to the target goals you had set for yourself"; intentions (objectives, strategy, tactics) must be communicated in writing at different moments [Introduction p.5].
