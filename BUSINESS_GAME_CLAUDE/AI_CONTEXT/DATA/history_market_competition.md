# History P-3 to P0 — market, competition, stock market, memos

Verbatim transcription of the result screens "Messages", "Competition", "Stock Market" and "Studies + ABC" for periods -3 to 0 (manual p.107-109, 116-118, 125-127, 134-136), plus the technical information of the memos on the economic situation (p.87-90). Facts only, no derived figures.

Conventions used in this file
- Columns P-3, P-2, P-1, P0 are game periods -3 to 0. Period 0 runs from October 1st to December 31st and the fiscal year from January 1st to December 31st [§1.1 p.11]. The manual names periods -3, 1, 5 as first quarters, -2, 2, 6 as second quarters, 3, 7 as third quarters and 0, 4, 8 as last quarters [§4.7 p.43].
- Values are copied from the printed result screens, which are headed "Firm 1". The manual states that at period 0 all the competing firms are in a strictly identical commercial, financial and operating situation [Introduction p.4].
- Amounts are in K€ (the screens write KE) unless the Unit column says otherwise. Units (U) are product or raw material units.
- The screens print a unit only where a label carries (U), (KE), (E) or (%). The other entries of the Unit column come from the manual's description of the same figures (for example quality = % of raw material N [§3.2.2.1 p.27]), not from the screen.
- "—" means the line is not displayed on that period's screen.
- Displayed totals can differ by 1 from the sum of displayed lines: the manual explains that screens show rounded figures while the computer keeps all decimals [§6.5.1 p.67; Appendix 3 note 1 p.83].
- Generated from `history.csv` (same folder) by `_tools/gen_history_md.py`. Do not edit by hand: correct the CSV, then run `python _tools/gen_history_md.py history.csv .` from this folder. `python _tools/check_history.py history.csv` re-runs the consistency checks.

- On "Competition" and "Studies + ABC" the five firm columns (1 to 5) display identical values in all four periods; they are given once. IMPOR is the imports column of the "Competition" screen.
- On "Stock Market" the five lines F1 to F5 display identical values in all four periods; they are given once.

## Messages

Source: screen "Messages" of the results listing. Manual pages: P-3 p.107, P-2 p.116, P-1 p.125, P0 p.134.

### Loan capacities

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| ST Loan Capacity in T+1 (KE) | K€ | 6,499 | 7,499 | 8,236 | 8,921 |
| Loan Capacity in T+1 to be received in T+2 | K€ | 4,940 | 4,758 | 4,881 | 5,253 |
| LT Loan requested in T to be received in T+1 | K€ | 2,000 | 0 | 0 | 0 |

### Management ratios (in percentages)

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Net equity / Total Liabilities | % | 75.11 | 67.52 | 68.29 | 67.01 |
| Stocks of finished products | % | 113.73 | 123.18 | 123.43 | 100.38 |
| Quality of cash in forecasts | % | 100.00 | 100.00 | 100.00 | 100.00 |
| Quality of cash out forecasts | % | 100.00 | 100.00 | 100.00 | 100.00 |
| Bonus / Penalty coefficient on future loans rate | coefficient | 1.05 | 1.05 | 1.05 | 1.05 |

## Competition

Source: screen "Competition" of the results listing. Manual pages: P-3 p.107, P-2 p.116, P-1 p.125, P0 p.134.

### A

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| TO Price | Firms 1-5 (identical values) | €/unit | 17.90 | 18.00 | 19.60 | 20.60 |
| TO Price | IMPOR | €/unit | 15.82 | 16.48 | 17.30 | 17.81 |
| TO Promotion | Firms 1-5 (identical values) | €/unit | 0.60 | 0.40 | 0.40 | 0.30 |
| TO Sales | Firms 1-5 (identical values) | units | 568,487 | 505,850 | 385,018 | 467,154 |
| TO Sales | IMPOR | units | 208,051 | 176,400 | 167,462 | 244,608 |
| MR Net price | Firms 1-5 (identical values) | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| MR Net price | IMPOR | €/unit | 14.39 | 14.98 | 15.73 | 16.19 |
| MR Promotion | Firms 1-5 (identical values) | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| MR Sales | Firms 1-5 (identical values) | units | 0 | 0 | 0 | 0 |
| MR Sales | IMPOR | units | 52,013 | 44,100 | 41,866 | 61,152 |

### B

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| TO Price | Firms 1-5 (identical values) | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| TO Price | IMPOR | €/unit | 17.67 | 18.40 | 19.32 | 19.89 |
| TO Promotion | Firms 1-5 (identical values) | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| TO Sales | Firms 1-5 (identical values) | units | 0 | 0 | 0 | 0 |
| TO Sales | IMPOR | units | 47,250 | 69,442 | 102,102 | 73,500 |
| MR Net price | Firms 1-5 (identical values) | €/unit | 0.00 | 18.80 | 19.80 | 20.83 |
| MR Net price | IMPOR | €/unit | 15.41 | 16.05 | 16.85 | 17.35 |
| MR Promotion | Firms 1-5 (identical values) | €/unit | 0.00 | 0.60 | 0.40 | 0.80 |
| MR Sales | Firms 1-5 (identical values) | units | 0 | 19,743 | 106,854 | 93,722 |
| MR Sales | IMPOR | units | 47,250 | 84,908 | 153,090 | 136,500 |

### C

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| TO Price | Firms 1-5 (identical values) | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| TO Price | IMPOR | €/unit | 27.74 | 28.89 | 30.33 | 31.22 |
| TO Promotion | Firms 1-5 (identical values) | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| TO Sales | Firms 1-5 (identical values) | units | 0 | 0 | 0 | 0 |
| TO Sales | IMPOR | units | 11,794 | 10,395 | 9,878 | 13,860 |
| MR Net price | Firms 1-5 (identical values) | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| MR Net price | IMPOR | €/unit | 25.69 | 26.75 | 28.08 | 28.91 |
| MR Promotion | Firms 1-5 (identical values) | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| MR Sales | Firms 1-5 (identical values) | units | 0 | 0 | 0 | 0 |
| MR Sales | IMPOR | units | 7,862 | 6,930 | 6,586 | 9,240 |

## Stock Market

Source: screen "Stock Market" of the results listing. Manual pages: P-3 p.108, P-2 p.117, P-1 p.126, P0 p.135.

### Listing (F1 to F5, identical values)

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Stock T-1 | € | 33.60 | 31.00 | 29.09 | 27.33 |
| Price T | € | 31.00 | 29.09 | 27.33 | 26.76 |
| Perf. Index | index | 0.00 | 0.00 | 0.00 | 0.00 |
| Dividend Distributed | €/share | 0.40 | 0.53 | 0.53 | 0.27 |
| Share Capital | K€ | 15,000 | 15,000 | 15,000 | 15,000 |
| Nbshares Issued | shares | 0 | 0 | 0 | 0 |
| Price proposed. | € | 0.00 | 0.00 | 0.00 | 0.00 |

### Firm Portfolio 1 (F1 to F5)

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Initial Stock, Bought, Sold, Final Stock (Units and Value in KE) | units / K€ | 0 | 0 | 0 | 0 |

## Studies + ABC

Source: screen "Studies + ABC" of the results listing. Manual pages: P-3 p.109, P-2 p.118, P-1 p.127, P0 p.136.

### FREE STUDIES (Firms 1 to 5, identical values)

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Number of workers | workers | 580 | 580 | 560 | 560 |
| Av. Wage of workers (excluding overtime) | € | 919 | 947 | 994 | 1,063 |
| Expenses + Soc. Avtges | as displayed | 45 | 45 | 45 | 45 |

### FEE PAYING STUDIES A/B/C (Firms 1 to 5, identical values)

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| TO Salesforce Nb | salespeople | 35 | 35 | 35 | 35 |
| MR Salesforce Nb | salespeople | 0 | 6 | 12 | 12 |
| TO Salesforce Wage | € | 1,792 | 1,780 | 1,773 | 1,971 |
| MR Salesforce Wage | € | 0 | 2,354 | 2,462 | 2,621 |
| Quality/Style A-TO | quality / style flag | 100 -N | 100 -N | 100 -N | 100 -N |
| Quality/Style A-MR | quality / style flag | 0 -N | 0 -N | 0 -N | 0 -N |
| Quality/Style B-TO | quality / style flag | 0 -N | 0 -N | 0 -N | 0 -N |
| Quality/Style B-MR | quality / style flag | 0 -N | 50 -N | 50 -N | 50 -N |
| Quality/Style C-TO | quality / style flag | 0 -N | 0 -N | 0 -N | 0 -N |
| Quality/Style C-MR | quality / style flag | 0 -N | 0 -N | 0 -N | 0 -N |
| Advertising TO | K€ | 200 | 400 | 400 | 400 |
| Advertising MR | K€ | 0 | 0 | 0 | 0 |

## Memo on the economic situation — technical information

Source: "Technical information on the period" paragraph of each memo. Manual pages: P-3 p.87, P-2 p.88, P-1 p.89, P0 p.90.

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Second hand M1 machine price per unit | € | 72,000 | 68,000 | 64,000 | 60,000 |
| Basic annual rate, long term loans taken out during the period | % | 18 | 19 | 21 | 22 |
| Basic annual rate, short term loans taken out during the period | % | 17 | 19 | 22 | 24 |
| Amount of bills drafted (short term outstanding debt of customers) | % | 50 | — | — | — |

Note: the P-1 memo prints the machine price as "64 000 K€ per unit"; the other memos print Euros, and §3.4.5 p.35 gives the proceeds of the two machines sold as 128 KE (2X64).
