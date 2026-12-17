# 05 — Known issues in the manual: contradictions, unknowns, legacy wording

Scope: places where the manual contradicts itself, is silent, or uses outdated wording. Facts only: both versions are quoted with their page. References are `[§section p.page]` of the manual; `[screen X, P0, p.N]` means a result screen.

## Rule used when two sources disagree

Order of precedence, highest first:

1. Information received during the game (memos, messages, result listings, the animator, conferences). It is recorded in `GAME_LOG/RULE_UPDATES.md`.
2. The decision sheet (p.92-96), Appendix 2 (p.81-82) and the result screens (p.102-136).
3. The chapter text (chapters 1 to 7) and Appendix 3.
4. Appendix 1.
5. The analytical index (p.138-165).

When answering, give the retained value and mention that the manual also prints the other one.

This order is a working convention of these sheets, not a rule printed in the manual. The manual itself supports the first level only: changes during the game are communicated through economic notes or messages [Introduction p.6], and decisions actually entered in the computer prevail over the paper statement [p.91]. Where a row below departs from the order, it says so.

## A. Decision numbers

The chapter text, Appendix 1 and the index print decision numbers that differ from the decision sheet for many decisions (loans, capital increase, shares, machines, raw materials, forecasts). Retained: the decision sheet. Full conversion table: `01_DECISIONS.md`, section 11.

## B. Appendix 3 (cash flow example for period 0) versus the result screens

| Item | Appendix 3 [p.83] | Result screens | Retained |
|---|---:|---:|---|
| Net result of the period | + 175 | Profit period 254 [screen Income Statement, P0, p.129] | 254 |
| Liquid assets of period Q-1 | + 57 | Cash 147 [screen Balance Sheet, P-1, p.121]; Net cash previous period T-1 147 [screen Cash situation, P0, p.131] | 147 |
| Liquid assets in period Q | - 873 (note 1: - 871 displayed in the balance sheet) | Cash 0 and Overdraft 702 [screen Balance Sheet, P0, p.130; screen Cash situation, P0, p.131] | Overdraft 702 |
| Cash flow of operating activities | - 380 | not displayed on a screen | not used |
| Cash flow of period (A+B+C) | - 930 | not displayed on a screen | not used |

Items of Appendix 3 that do match the screens: depreciation 534; receivables 11 076 and 10 973; supplier, fiscal and social debts 6 892 and 6 510; inventories 6 284, 11 557, 4 790, 11 682; long term loan refunds 350; dividends paid 200 [p.83; p.121, p.129-131].

## C. Appendix 1 (figures of period -3) versus the rest of the manual

| Item | Appendix 1 | Elsewhere | Retained |
|---|---|---|---|
| Residual book value of a M1 machine | 81 000.00 € [p.79] | M1 machines bought for 5 400 000 € for 20 machines and amortized at 5 % per quarter [§6.2.1.1 p.62]; "depreciated to 55% of its initial value" at the end of period -2, 50 % (135 KE) when two machines were sold at the end of period -1 [§3.4.5 p.35]; residual value 121 500 € in period 0 [§3.4.4 p.34; §6.2.1.1 p.62]; cumulated depreciation of "Building, Material, Tools" 3,608 on a gross 9,020 [screen Detail of Balance Sheet, P-3, p.104] | Chapter text and screens. The Appendix 1 value is not used |
| Number of salespeople hired in period -3 | 0, and "Total hiring expenses salespeople 0.00 €" [p.78-79] | "6 sales representatives were hired in period -3" [§2.1.3.1 p.19]; "6 sales representatives have been hired during period –3" [§6.1.1.1.2 p.58]; hiring expenses "(1 x 6 + 0 x 0.4) 6" inside a total of 829 [§6.5.2.4 p.70]; Administrative services purchases 829 [screen Expenses, P-3, p.102] | 6 hired |
| Pre-tax sales of the firm in period -3 | 10 179 917.00 € [p.78] | Sales, exclusive of tax 10,176 [screen Income Statement, P-3, p.102]; 568 487 units at 17.90 € [p.78; screen Competition, P-3, p.107] | 10,176 K€ |
| Quarterly wages of production supervisors | 292 555.02 € [p.79] | 292 553.03 € [§4.2.2.2 p.40]; 292 555.04 € [§6.1.1.3.1 p.59] | Not resolved; three different values are printed |
| Decision number for social advantages | 95 [p.78] | 101 on the decision sheet [p.95] | 101 |
| Decision number for bills drafted | 97 [p.80] | 103 on the decision sheet [p.95] | 103 |
| Additional cost of overtime | no value printed [p.78] | 20 % up to 10 % of overtime, 30 % between 10 % and 30 % [§4.4.2 p.42] | Chapter text |
| Loan granted by the firm | "1 48 0000 € loan", 8.00 % annual [p.80] | 1 480 000 € at 2 % per quarter [§6.2.1.2 p.63; §6.1.2.2 p.61] | 1 480 000 €. Appendix 1 gives the rate as an annual value, the chapter text per quarter |
| § reference for the spot market markup | 3.2.3.3 [p.79]; the index prints the same reference [p.154, p.158] | The rule is in §3.2.3.4 [p.29] | §3.2.3.4 |
| Base of the bill discount ceiling | "Maximum amount of bills which can be drafted (% of the turnover) 50.00%" [p.80]; "50% of its turnover" [§5.2.2.2.1 p.49] | Memo of period -3: "The amount of bills drafted is 50 % for the short term outstanding debt of customers" [p.87] | Same percentage, two bases printed; wording to confirm |

## D. Slips inside the chapter text

| Where | What is printed | What the other sources show | Retained |
|---|---|---|---|
| §3.3.2.1 p.31 | The example starts "during period -1" (560 workers, 13 machines, 21 % paid vacation) then says 17.6 seasonal workers "have been used for period 0" and "see ... the results of period 0" | P-1: 13 chains operating, rate of paid vacations 21.0, rate of seasonal staff 3.1. P0: 17 chains, 3.6, 0.0 [screen General Infos, p.124 and p.133] | Read as period -1 in these sheets, on the basis of the screen values |
| §3.3.2.1 p.31 | "paragraph 4412", "paragraph 4411" | §4.4.1.2 and §4.4.1.1 [p.41] | §4.4.1.2, §4.4.1.1 |
| §6.1.1.3.1 p.59 | "specified in paragraph 44" | §4.4 [p.41-42] | §4.4 |
| §2.2.4 p.21 | "see above 11 General situation of the company" | §1.1 [p.11] | §1.1 |
| §6.5.1 p.67 | "cancelled the advance that existed at the end of the period -3" | The advance of 225 exists at the end of period -1 [§6.5.1 p.67, same page; screen Detail of Balance Sheet, P-1, p.122] | End of period -1 |
| §6.5.2.3 p.69 | "11425 000 / 894 194 = 12.83 €" | The same paragraph gives the stock value as 6 009 + 5 466 = 11 475 K€ | 11 475 K€; unit value 12.83 as printed and as on the screen [p.132] |
| §6.5.2.3 p.69 | Administrative costs of period 0 "1 887 K€" | Administrative costs 1,888 [screen Operating/Product, P0, p.132] | 1,888 |
| Memo of period -1 p.89 | Second hand M1 machines "64 000 K€ per unit" | Other memos are in Euros; proceeds of two machines 128 KE (2X64) [§3.4.5 p.35]; Sales of machines 128 [screen Cash situation, P-1, p.122] | 64 000 Euros |
| §7.4 p.76 versus §5.1.1.1.3 p.46 | Stock market performance index "displayed from period 0" versus published "from period 1 onwards" | Perf. Index 0.00 in periods -3 to 0 [screen Stock Market, p.108, 117, 126, 135] | Not resolved |
| §6.5.3 p.71 | Referenced accounts "on pages C-36 and C-37" | They are on p.164-165 | p.164-165 |
| Index p.139, p.145 | "pages A-1 and following", "Appendix A1 page A-3" | Appendix 1 is on p.78-80 | p.78-80 |
| Index p.144, p.145, p.159 | "Erreur ! Signet non défini" for the entries on imports | Broken cross-references. The content on imports is in §1.3.1 p.12, §1.4 p.14 (Foreign Competition) and §7.1 p.74 | Use those sections |
| Title pages of chapters | Chapter 3 lists 3.1 Raw materials to 3.4 Determination of the production target [p.26]; chapter 2 lists "2.6 Product differentiation. Styling agency" [p.17] | Real headings: 3.1 Current challenges, 3.2 Raw materials, 3.3 Production, 3.4 Production capacity, 3.5 Determination of the production target [p.27-35]; 2.6 Product differentiations. Quality. Recycling Packaging [p.23] | Real headings |
| §3.3.1 p.30 | "Diagram 3.2.1: Manufacturing process" | It sits in §3.3.1 | §3.3.1 |
| §6.5.2.3 p.69 | Commercialization costs of the unit sold in period 0 "amounting to 2.66 €", a cost "repeated on the screen « Result / revenues »" | -Marketing and selling: A-TO 2.80, B-MR 3.64, total 1,650 [screen Profit/Product, P0, p.132] | 2.80 and 3.64 |
| §6.2.1.4.3 p.63 | VAT of 490 000 € on purchases paid in period -3 "recovered in Period -1", in a paragraph that starts with what the firm must recover in period -2 | Recovery one quarter after actual payment [§6.4.3 p.66]; Reimbursment of VAT/purchases 490 in period -2 [screen Cash situation, P-2, p.113] | Period -2 |
| §5.2.1.3 p.48 versus §6.1.1.5.1 p.60 | Outstanding payment rate "around 1% of the net pre-tax turnover in period 0" versus losses "evaluated for each period at 1% of the turnover taxes attained during the previous quarter" | Bad debts 111, 122, 114, 116 in periods -3 to 0 [screens Expenses, p.102, 111, 120, 129] | §6.1.1.5.1, the accounting rule |
| §5.1.1.2 p.47 and §5.3.2.1 p.53-54 versus §7.4 p.76 | Acquisitions of "more than 10 %" are published, and stay published "as long as a firm controls 10% or more" | "The strict equality of 10% is not considered as crossing a threshold" [§7.4 p.76] | Not resolved for a holding of exactly 10 % |
| Appendix 2 p.82 | Reference value of the capital increase: "2) Rate Q-1 (results Q-1)" for the issue step | The increase fails if the issuing price fixed in Q is too high compared with the stock exchange value of Q+1 [§5.2.3.2 p.52]; footnote 2 of Appendix 2 itself says "see result listing of Q +1" [p.82] | Stock exchange value of Q+1. Exception to the order of precedence: the chapter text is retained over Appendix 2 |
| §5.2.2.3.2 p.50 | Opening and closing finished goods stocks "appear on screen 3 under «Detailed Expenses»" | Screen 2 is "Expenses" and screen 3 "Revenues" [§6.5.2.1 p.68]; lines FP OPENING INVENTORY and FP CLOSING INVENTORY are on the screen "Incomes" [p.103] | Third screen, "Incomes" |
| Cross-references | New M1 machines "(cf. infra § 3.3.2.2)" [§3.3.1 p.30]; dividends received "(cf. § 5.1.1.1.3)" [§6.1.2.2 p.61]; three accounts "detailed § 6.1.1.1, 6.1.1.2 and 6.1.1.3" [§6.5.2.4 p.70] | Purchase of machines is §3.4.2.2 [p.33]; dividends are §5.1.1.1.4 [p.46]; the three accounts are §6.1.1.1.1 to §6.1.1.1.3 [p.57-58] | The sections of the right-hand column |
| Loan granted by the firm | Index: "Loan granted in period 0" [p.146]; "a company from another sector" [§6.1.2.2 p.61] | "In period -5, the firm has granted a 1 480 000 € loan to a company from abroad" [§6.2.1.2 p.63] | Period -5 |
| Decision sheet and past decisions | Decision 74 (E to G): "Refer to the participant manual, § 7.2.1 to 7.2.7" [p.94]. Decision 95 carries the line 'Type in "no" if you do not want any of those surveys' [p.95]. Past decisions: decision 24 unit "(%)", decisions 51 to 55 labelled "C CI" [p.98]; durations "1 to 4" and "(1 to 8)", maintenance values "OUI" [p.99] | Decision sheet: surveys E to G are §7.2.5 to §7.2.7 [p.75]; decision 24 in KU, decisions 51 to 55 for product CTO [p.92-93]; durations "(0 to 4)" and "(0 to 8)", maintenance "yes or no" [p.94-95] | Decision sheet |

## E. Rules announced as changing, or announced outside the manual

| Topic | What the manual says | What points to a change | Status |
|---|---|---|---|
| Purchase and sale of shares | Not authorized in period 1; "should be starting from period 3 onwards" [§5.3.2 p.53]; forbidden in periods 1 and 2 [§5.3.2.1 p.54]; sheet warning that transactions on company shares are forbidden [p.96] | Telex Quarter 1, TX18: forbidden during periods 1 and 2 (`GAME_LOG/RULE_UPDATES.md` U11). Telex Quarter 3, TX31: authorised for the shares of competing firms, 15 % of a firm's capital per period (U65) | Forbidden in P1 and P2, open from P3 |
| Capital increase | Allowed, not more than 20 % of the shares previously issued [§5.2.3.1 p.51] | Telex Quarter 1: TX18 says only capital increases and dividends are authorized in periods 1 and 2; TX19 "Erratum" says capital increases are forbidden during periods 1, 2 and 3 (U11, U12) | Retained: the erratum, forbidden in P1 to P3 |
| Takeovers | Forbidden; acquisitions above 30 % of a rival's capital forbidden [§5.1.1.2 p.47; §5.3.2.1 p.54] | Presentation of the game lists "Launch a takeover bid"; schedule has a conference "Take-over bids rules" on Friday 18 December, 9:00 [team notes `02 - PLANNING.md`, `05 - Assemblé Général - Présentation Mirage Business Game.md`] | Unknown until announced |
| Subcontracting and contract sales | Forbidden between competitors unless the authorities decree a crisis; "not the situation in period 0" [§1.5.2 p.15] | Presentation lists "Outsource production"; conference "Subcontract" on Thursday 17 December, 17:30 [team notes]; screens already carry lines "External Purchases, FP", "Contract Purch.", "Contract sales", all at 0 [p.102-106]. Telex of Quarter 2, TX26: the government "was considering" authorising subcontracting between rival firms (U46) | Intention announced, no rule yet |
| Imports by the firm | Not described. Imports appear only as competitors [§1.3.1 p.12; §1.4 p.14; §7.1 p.74] | Presentation lists "Import products" [team notes] | Unknown until announced |
| Product C | Cannot be manufactured; R&D criteria "will be detailed in a future notice" [§3.3.1 p.29; §1.3.2.2 p.13] | MirageInfo Quarter 1: launch possible "in the longer term" if the Research and Development Index is above 50 (U05) | Criterion known. First period possible not given |
| Reconditioning of original M1 machines | A process "could enable" them to recover a significant portion of lost capacity; details in the quarterly documentation if it becomes available [§3.4.5 p.35] | MirageService Quarter 1: offered, €80,000 per original M1, +15,000 units per quarter per machine, whole fleet, once (U15) | Known for period 1. The decision has no number (U17). No price is published for period 2 (U47) |
| Price of new machines | "High risk that prices will rise substantially more than the general price index"; revisions announced in the quarterly documentation [§3.4.2.2 p.33] | MirageService Quarter 1: M1 €550,000, M2 €330,000 for orders of the quarter (U14). The notice says the price is fixed when the order is placed; the manual says price at signing plus the inflation of that period [§3.4.2.2 p.33] | Known for period 1. No price is published for period 2 (U47) |
| Interest rates | FIN007 rating applies from period 2, introduced in period 1 [§5.2.2 p.48] | Newsletter of Quarter 1: rates of period 1 not published. Telex TX17 of the same quarter: 23 % long term, 25 % short term (U06, U08). Newsletter of Quarter 2: 21 % long term, 23 % short term (U37) | Period 1: 23 % and 25 %, applied (U22). Period 2: 21 % and 23 %. Period 3: 19 % and 21 % (U60) |
| Borrowing capacity | Short term loan up to 50 % of stocks [§5.2.2.2.2 p.50]; long term loans up to 40 % of equity capital [§5.2.2.1.1 p.48] | Newsletter of Quarter 1: increase "by 60% of the value of inventories" and "by 40% of the shareholders' equity" (U06). Newsletter of Quarter 2: "by 80%" for both (U38). Test game: 60 % of stocks and 50 % of equity less debt printed at the end of period 1, 80 % and 80 % at the end of period 2 (U18, U29). Telex of Quarter 2, TX25: credit regulation considered (U45) | The percentage replaces the one of the manual. Real period 1: 8 778 and 5 784 K€ printed for period 2, that is 60 % of stocks and 50 % of equity less debt (U49) |
| Storage costs | No additional cost for physical storage [§5.2.1.1 p.47] | Telex TX19bis: "Inventory management" service from period 2, 70 K€ fixed plus 1 %, 2 %, 4 % by slice of stock value (U13). Reminder in Quarter 2 (U40); charged in the period in the test game (U28) | Retained: the telex, from period 2 |
| Second hand price of original M1 machines | 60 000 Euros per unit in the period 0 memo [p.90] | Telex TX14bis: 5 k€ per machine (U07). Telex of Quarter 2, TX23: 10 k€ (U39). Telex of Quarter 3, TX35: 20 K€ (U66) | Retained: 5 k€ in period 1, 10 k€ in period 2, 20 K€ in period 3 |
| Corporate tax | 50 % at the beginning of the game; 34 % in period 1 [§6.1.1.5.3 p.61] | Telex TX17: "the rate will fall from 50% to 42%" (U09). Result of the real period 1: 148 of tax on 435, that is 34 % (U51) | Period 1: 34 %, the rate of the manual. Later periods: not known |
| Recycled packaging | Decisions 15, 26, 35, 46, 55, 66 on the sheet [p.92-93]; fee on quantities offered for sale [§2.6 p.23] | MirageInfo Quarter 1 names "Decision 026/046" for products A and B and an expense "for all products manufactured with this option" (U03) | Resolved: 15 and 35 are on the entry screen (U17); the fee is 2 % of the catalogue price on the units sold (U52) |
| Names of decisions 87 and 88 | "Water and Solvent Recycling Budget", "Budget for Suitable Adjustments" [p.94] | MirageInfo Quarter 1: "Recycling Budget", "Adapted Arrangements" (U01, U02) | Same decision numbers, two names |
| Price increases | No limit in the manual | Telex TX17: warning of the Prime Minister, possible "control measures of industrial prices" (U10) | No rule yet. Check each memo |
| Wage indexation | Without a decision, wages rise automatically in proportion to the general price index of the end of the previous period [§4.2.1 p.40] | Memo of period 0: "The automatic terms of indexation of wages on the inflationary expectations, traditionally included in many professional agreements, will henceforth be banned" [p.90] | No rule change stated for the game; unknown until announced |
| Bank discount ceiling | 50 % of turnover, valid until the memo says otherwise [§5.2.2.2.1 p.49] | — | Check each memo |
| Other providers of special surveys | "It is possible for other providers of special surveys to appear during the game" [§2.7 p.24] | — | Unknown until announced |
| Import quota and customs duties | Quota agreements at the start of the game; tariff measures protect local businesses [§1.4 p.14] | Telex of Quarter 2, TX24: quota doubled, to double again "over the next period, and so forth" until one third of the market; newsletter: customs duties lifted within 6 months (U44) | Announced. No figure for the quota |
| Raw material prices | Price list printed with each result; history in §1.6.2 p.15-16 | Telex of Quarter 2: "sharp rise in cotton-based raw material prices" expected (TX22); prices of material S on "a downtrend" (TX27) (U42, U43) | Tendencies only. Read the list on each result |
| Lines of the decision export | Decision sheet p.92-96 | Export of the real period 1: 82 lines, with "Apply for EcoCert Label (Y/N)", 109 "No Firm to buy", 110 "Offered Price (E)", 136 to 138 (U34) | Rules of these lines unknown |
| Certification of the national textile industry | Not in the manual | Telex of Quarter 2, TX20: certification "granted for a period of 2 years" (U41) | No effect stated |

## F. Not documented in the manual (status: unknown)

- Decision 87 "Water and Solvent Recycling Budget" and decision 88 "Budget for Suitable Adjustments": no rule, cost or effect anywhere [sheet p.94; history p.99]. **Documented in game** (`GAME_LOG/RULE_UPDATES.md` U01, U02). Still unknown: the amounts that move their indicators and their weight in the CSR indicator.
- Decision 96 "Research and Development": no rule for the budget; only the R&D indicator is described [§4.8.6 p.44]. **Documented in game** (U04, U05). Still unknown: the amount needed to bring the index above 50. **Observed in game**: 8,37 for 100 K€ and 12,41 for 100 + 100 K€ in the test rounds, 11,83 for 200 K€ in the real period 1 (U20, U31, U53).
- How the CSR indicator is computed: the manual says only that decisions affecting human resources, energy consumption and supplier relations influence it [§4.8.5 p.44]. **Partly documented in game**: three components named (decisions 87 and 88, recycled packaging), weights "not provided" (U01 to U03).
- Decisions 121 "Pre-tax sales planned" and 122 "Result planned": no stated use. Only collection and disbursement forecasts enter the FIN007 rating [§5.2.2.3.3 p.50-51].
- Exact threshold and scale of the additional quantity rebate to supermarkets: "around 1 percent per hundred thousand units sold ... with probably a threshold" [§2.2.2 p.21]. **Observed in game**: nothing added at 91 764 units, one point at 161 413 units (U36).
- Share of customers who accept the discount for immediate payment: unknown at the beginning [§5.2.1.3 p.48].
- Elasticities (price, advertising, promotion, quality) and persistence (price, advertising, quality): stated to exist, no values. For promotion, persistence is "unclear" [§2.2.6 p.21; §2.3.1 p.22; §2.4.3 p.22; §2.6.1 p.23].
- Amplitude of the seasonal effect of product B: "not really well known" [§1.3.2.1 p.13].
- Size of the markets: uncertainty "around 25%" on the overall assessment [§1.3.3 p.14].
- Dividend ceiling: the text says "10 % of the provisions which appear in the last balance sheet" [§5.1.1.1.4 p.46]. The balance sheet has no line called provisions apart from the provision on paid vacations; the index files this rule under RESERVES [p.154]. Wording to confirm. Whether the 10 % applies to that line plus the result, or to that line only with the result added afterwards, is not stated either.
- FIN007 rating: R3 and R4 are defined as absolute values of a difference, with thresholds 10 and 33 and no unit [§5.2.2.3.3 p.50-51; §5.2.2.3.4 p.51]. The screen prints "Quality of cash in forecasts" and "Quality of cash out forecasts" in percentages, 100.00 % in each of periods -3 to 0 [screens Messages, p.107, 116, 125, 134]. The manual does not say which period's ratios set the coefficient of a given loan; a coefficient of 1.05 is printed for periods -3 to 0, while the rating takes effect from period 2 [§5.2.2 p.48].
- Forecasts: the sheet labels decisions 121 to 124 "planned for the following period" [p.96]; the rating compares the forecasts with collections and disbursements "of the period" [§5.2.2.3.3 p.50-51]. Whether a forecast entered with the decisions of Q concerns Q or Q+1 is not stated.
- Retirements: "You cannot replace workers who retire" [§3.3.2.2.2 p.31], while decision 94 hires workers [p.95]. Whether hiring can offset retirements is not stated.
- Quality on two channels: whether the ban on two products of identical nature differing by more than 10 percentage points [§3.2.2.2 p.27-28] applies between the TO and MR versions of a product, which have separate quality decisions [p.92-93], is not stated. **Observed in game**: the software accepted A TO at 100 with A MR at 0 (test round DE2, U32) and with A MR at 20 (real period 1, U35).
- Raw material price grid: the column that applies to an order equal to a column boundary (1000, 1500, 2000, 2500, 3000 KU) is not stated [screen Raw Materials, p.135].
- Breakdown of "Financial expenses": the printed screens give one total per period; the manual places the detail in hyper accounting [§6.5.2.8 p.71].

## G. Legacy vocabulary: same thing, two names

| Printed | Means | Evidence |
|---|---|---|
| "Styling agency", "Style agency", "-Style", "Royalties of styling agencies" | The recycled packaging supplier of §2.6 | §2.6 is about recycled packaging and ends with "no company has yet resorted to a styling agency" [p.23]; §6.5.2.3 lists "royalties to the recycled packaging" where the screen prints "Style agency" [p.69; screen Operating/Product, p.105]; index entries STYLING AGENCY and RECYCLED PACKAGING both point to 23, 2.6 [p.154, p.159] |
| "Blue collars" | Permanent production workers | Decision 94 label [p.95] and §3.3.2.2 [p.31] |
| "GCI — General company index" | The company wage index | Note of Appendix 1 [p.80]; §4.2.1 p.40 |
| "MP", "MP software" | The game software | §2.7 p.24; §6.5.4 p.71 |
| "C.S.I.T.", "T.I.C." | Textile Industry Committee, the trade association that issues the memo | §1.6 p.15; index p.145 |
| DGSE, CIA, KGB, BND, IS, RATP, RER | Surveys A, B, C, D, E, F, G | Appendix 1 [p.78] |
| "ACT", "BGS" | Product A on the TO channel, product B on the MR channel | §6.5.2.3 p.69, read with the screens p.132-133 |
| "KE" | K€, thousand of euros | Screens; §3.4.5 p.35 |
| "DdP", "DdS" | Abbreviations used in Appendix 2 that are not in its legend, which lists BoP, EoP and SR (subscription rights) | Appendix 2 [p.81-82] |

The index also contains three joke entries with no game content: GAMBINI [p.144], TIXIER [p.160], ZYTHUM [p.162].
