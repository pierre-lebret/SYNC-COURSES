# History P-3 to P0 — costs, stocks, production, raw materials

Verbatim transcription of the result screens "Operating/Product", "Profit/Product", "Stocks", "General Infos" and "Raw Materials" for periods -3 to 0 (manual p.105-106, 108, 114-115, 117, 123-124, 126, 132-133, 135). Facts only, no derived figures.

Conventions used in this file
- Columns P-3, P-2, P-1, P0 are game periods -3 to 0. Period 0 runs from October 1st to December 31st and the fiscal year from January 1st to December 31st [§1.1 p.11]. The manual names periods -3, 1, 5 as first quarters, -2, 2, 6 as second quarters, 3, 7 as third quarters and 0, 4, 8 as last quarters [§4.7 p.43].
- Values are copied from the printed result screens, which are headed "Firm 1". The manual states that at period 0 all the competing firms are in a strictly identical commercial, financial and operating situation [Introduction p.4].
- Amounts are in K€ (the screens write KE) unless the Unit column says otherwise. Units (U) are product or raw material units.
- The screens print a unit only where a label carries (U), (KE), (E) or (%). The other entries of the Unit column come from the manual's description of the same figures (for example quality = % of raw material N [§3.2.2.1 p.27]), not from the screen.
- "—" means the line is not displayed on that period's screen.
- Displayed totals can differ by 1 from the sum of displayed lines: the manual explains that screens show rounded figures while the computer keeps all decimals [§6.5.1 p.67; Appendix 3 note 1 p.83].
- Generated from `history.csv` (same folder) by `_tools/gen_history_md.py`. Do not edit by hand: correct the CSV, then run `python _tools/gen_history_md.py history.csv .` from this folder. `python _tools/check_history.py history.csv` re-runs the consistency checks.

- Product-channel screens have seven columns: A-TO, B-TO, C-TO, A-MR, B-MR, C-MR, TOTAL. Columns B-TO, C-TO, A-MR and C-MR display 0 or 0.00 on every line in all four periods and are not repeated here.
- On "Operating/Product" and "Profit/Product", product-channel columns are in € per unit and the TOTAL column is in K€.

## Operating/Product

Source: screen "Operating/Product" of the results listing. Manual pages: P-3 p.105, P-2 p.114, P-1 p.123, P0 p.132.

### Production costs

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Raw materials | A-TO | €/unit | 4.13 | 4.06 | 4.03 | 4.02 |
| Raw materials | B-MR | €/unit | 0.00 | 5.31 | 5.29 | 5.29 |
| Raw materials | TOTAL | K€ | 1,943 | 2,804 | 1,854 | 2,321 |
| Direct labor | A-TO | €/unit | 6.03 | 5.20 | 6.61 | 5.97 |
| Direct labor | B-MR | €/unit | 0.00 | 5.20 | 6.61 | 5.97 |
| Direct labor | TOTAL | K€ | 2,832 | 2,988 | 2,711 | 3,224 |
| Other direct costs | A-TO | €/unit | 1.80 | 1.85 | 1.93 | 2.02 |
| Other direct costs | B-MR | €/unit | 0.00 | 1.85 | 1.93 | 2.02 |
| Other direct costs | TOTAL | K€ | 846 | 1,066 | 791 | 1,093 |
| Equipment depreciation | A-TO | €/unit | 0.84 | 0.69 | 0.97 | 0.68 |
| Equipment depreciation | B-MR | €/unit | 0.00 | 0.69 | 0.97 | 0.68 |
| Equipment depreciation | TOTAL | K€ | 397 | 397 | 397 | 370 |
| Maintenance | A-TO | €/unit | 0.29 | 0.29 | 0.31 | 0.32 |
| Maintenance | B-MR | €/unit | 0.00 | 0.29 | 0.31 | 0.32 |
| Maintenance | TOTAL | K€ | 135 | 167 | 125 | 172 |
| Production costs | A-TO | €/unit | 13.09 | 12.09 | 13.84 | 13.01 |
| Production costs | B-MR | €/unit | 0.00 | 13.35 | 15.11 | 14.28 |
| Production costs | TOTAL | K€ | 6,153 | 7,422 | 5,877 | 7,180 |

### Marketing and selling

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Sales Promotion | A-TO | €/unit | 0.60 | 0.40 | 0.40 | 0.30 |
| Sales Promotion | B-MR | €/unit | 0.00 | 0.60 | 0.40 | 0.80 |
| Sales Promotion | TOTAL | K€ | 341 | 214 | 197 | 215 |
| Sales Dept. salaries | A-TO | €/unit | 0.67 | 0.72 | 0.78 | 0.84 |
| Sales Dept. salaries | B-MR | €/unit | 0.00 | 3.93 | 1.24 | 1.81 |
| Sales Dept. salaries | TOTAL | K€ | 381 | 444 | 433 | 561 |
| Other commercial expenses | A-TO | €/unit | 0.64 | 0.71 | 0.88 | 0.81 |
| Other commercial expenses | B-MR | €/unit | 0.00 | 2.12 | 0.87 | 1.03 |
| Other commercial expenses | TOTAL | K€ | 364 | 399 | 432 | 474 |
| Advertising | A-TO | €/unit | 0.35 | 0.79 | 1.04 | 0.86 |
| Advertising | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Advertising | TOTAL | K€ | 200 | 400 | 400 | 400 |
| Marketing and selling | A-TO | €/unit | 2.26 | 2.62 | 3.10 | 2.80 |
| Marketing and selling | B-MR | €/unit | 0.00 | 6.65 | 2.52 | 3.64 |
| Marketing and selling | TOTAL | K€ | 1,286 | 1,457 | 1,462 | 1,650 |

### Administrative costs

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Administrative salaries | TOTAL | K€ | 1,142 | 1,171 | 1,029 | 1,320 |
| Taxes | TOTAL | K€ | 55 | 57 | 59 | 62 |
| Style agency | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Storage costs | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Other administrative overhead expenses | TOTAL | K€ | 474 | 483 | 496 | 506 |
| Administrative costs | TOTAL | K€ | 1,671 | 1,711 | 1,584 | 1,888 |
| Expenses | TOTAL | K€ | 9,110 | 10,589 | 8,923 | 10,718 |

## Profit/Product

Source: screen "Profit/Product" of the results listing. Manual pages: P-3 p.105, P-2 p.114, P-1 p.123, P0 p.132.

### Market sales

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Sales / Market | A-TO | €/unit | 17.90 | 18.00 | 19.60 | 20.60 |
| Sales / Market | B-MR | €/unit | 0.00 | 18.80 | 19.80 | 20.83 |
| Sales / Market | TOTAL | K€ | 10,176 | 9,476 | 9,662 | 11,576 |
| -Product costs | A-TO | €/unit | 12.21 | 12.19 | 12.67 | 12.83 |
| -Product costs | B-MR | €/unit | 0.00 | 13.35 | 13.89 | 13.98 |
| -Product costs | TOTAL | K€ | 6,944 | 6,431 | 6,363 | 7,305 |
| -Marketing and selling | A-TO | €/unit | 2.26 | 2.62 | 3.10 | 2.80 |
| -Marketing and selling | B-MR | €/unit | 0.00 | 6.65 | 2.52 | 3.64 |
| -Marketing and selling | TOTAL | K€ | 1,286 | 1,457 | 1,462 | 1,650 |
| Margin / Market | A-TO | €/unit | 3.42 | 3.19 | 3.83 | 4.97 |
| Margin / Market | B-MR | €/unit | 0.00 | -1.19 | 3.39 | 3.21 |
| Margin / Market | TOTAL | K€ | 1,946 | 1,589 | 1,837 | 2,621 |

### Contract sales

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Sales / Contracts | A-TO | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Sales / Contracts | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Sales / Contracts | TOTAL | K€ | 0 | 0 | 0 | 0 |
| -Product costs | A-TO | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| -Product costs | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| -Product costs | TOTAL | K€ | 0 | 0 | 0 | 0 |
| -Shipping cost | A-TO | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| -Shipping cost | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| -Shipping cost | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Margin / Contracts | A-TO | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Margin / Contracts | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Margin / Contracts | TOTAL | K€ | 0 | 0 | 0 | 0 |

### Clearance sales

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Clearance sales | A-TO | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Clearance sales | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Clearance sales | TOTAL | K€ | 0 | 0 | 0 | 0 |
| -Product costs | A-TO | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| -Product costs | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| -Product costs | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Margin / Clearance Sales | A-TO | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Margin / Clearance Sales | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| Margin / Clearance Sales | TOTAL | K€ | 0 | 0 | 0 | 0 |

### Operating result

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Average Margin | A-TO | €/unit | 3.42 | 3.19 | 3.83 | 4.97 |
| Average Margin | B-MR | €/unit | 0.00 | -1.19 | 3.39 | 3.21 |
| Average Margin | TOTAL | K€ | 1,946 | 1,589 | 1,837 | 2,621 |
| -Administ. Expenses | A-TO | €/unit | 2.94 | 3.25 | 3.22 | 3.37 |
| -Administ. Expenses | B-MR | €/unit | 0.00 | 3.25 | 3.22 | 3.37 |
| -Administ. Expenses | TOTAL | K€ | 1,671 | 1,711 | 1,584 | 1,888 |
| -Style | A-TO | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| -Style | B-MR | €/unit | 0.00 | 0.00 | 0.00 | 0.00 |
| -Style | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Operating Result | A-TO | €/unit | 0.48 | -0.07 | 0.61 | 1.60 |
| Operating Result | B-MR | €/unit | 0.00 | -4.45 | 0.17 | -0.16 |
| Operating Result | TOTAL | K€ | 275 | -122 | 253 | 733 |
| Operating Res.(KE) | A-TO | K€ | 275 | -34 | 235 | 748 |
| Operating Res.(KE) | B-MR | K€ | 0 | -88 | 18 | -15 |
| Operating Res.(KE) | TOTAL | K€ | 275 | -122 | 253 | 733 |

## Stocks

Source: screen "Stocks" of the results listing. Manual pages: P-3 p.106, P-2 p.115, P-1 p.124, P0 p.133.

### Finished goods

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Initial Stock (U) | A-TO | units | 1,013,549 | 915,062 | 609,212 | 474,194 |
| Initial Stock (U) | B-MR | units | 0 | 0 | 355,257 | 408,403 |
| Initial Stock (U) | TOTAL | units | 1,013,549 | 915,062 | 964,469 | 882,597 |
| Initial Stock (KE) | A-TO | K€ | 11,969 | 11,177 | 7,428 | 6,009 |
| Initial Stock (KE) | B-MR | K€ | 0 | 0 | 4,741 | 5,674 |
| Initial Stock (KE) | TOTAL | K€ | 11,969 | 11,177 | 12,168 | 11,682 |
| Production (U) | A-TO | units | 470,000 | 200,000 | 250,000 | 420,000 |
| Production (U) | B-MR | units | 0 | 375,000 | 160,000 | 120,000 |
| Production (U) | TOTAL | units | 470,000 | 575,000 | 410,000 | 540,000 |
| Production (KE) | A-TO | K€ | 6,153 | 2,417 | 3,460 | 5,466 |
| Production (KE) | B-MR | K€ | 0 | 5,004 | 2,417 | 1,714 |
| Production (KE) | TOTAL | K€ | 6,153 | 7,422 | 5,877 | 7,180 |
| Production Quality | A-TO | % of raw material N | 100 | 100 | 100 | 100 |
| Production Quality | B-MR | % of raw material N | 0 | 50 | 50 | 50 |
| Contract Purch. (U) | A-TO | units | 0 | 0 | 0 | 0 |
| Contract Purch. (U) | B-MR | units | 0 | 0 | 0 | 0 |
| Contract Purch. (U) | TOTAL | units | 0 | 0 | 0 | 0 |
| Contract Purch. (KE) | A-TO | K€ | 0 | 0 | 0 | 0 |
| Contract Purch. (KE) | B-MR | K€ | 0 | 0 | 0 | 0 |
| Contract Purch. (KE) | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Contract Purch. Quality | A-TO | % of raw material N | 0 | 0 | 0 | 0 |
| Contract Purch. Quality | B-MR | % of raw material N | 0 | 0 | 0 | 0 |
| Spot Purchases (U) | A-TO | units | 0 | 0 | 0 | 0 |
| Spot Purchases (U) | B-MR | units | 0 | 0 | 0 | 0 |
| Spot Purchases (U) | TOTAL | units | 0 | 0 | 0 | 0 |
| Spot Purchases (KE) | A-TO | K€ | 0 | 0 | 0 | 0 |
| Spot Purchases (KE) | B-MR | K€ | 0 | 0 | 0 | 0 |
| Spot Purchases (KE) | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Clearance sales (U) | A-TO | units | 0 | 0 | 0 | 0 |
| Clearance sales (U) | B-MR | units | 0 | 0 | 0 | 0 |
| Clearance sales (U) | TOTAL | units | 0 | 0 | 0 | 0 |
| Clearance sales (KE) | A-TO | K€ | 0 | 0 | 0 | 0 |
| Clearance sales (KE) | B-MR | K€ | 0 | 0 | 0 | 0 |
| Clearance sales (KE) | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Contracts/Sales (U) | A-TO | units | 0 | 0 | 0 | 0 |
| Contracts/Sales (U) | B-MR | units | 0 | 0 | 0 | 0 |
| Contracts/Sales (U) | TOTAL | units | 0 | 0 | 0 | 0 |
| Contracts/Sales (KE) | A-TO | K€ | 0 | 0 | 0 | 0 |
| Contracts/Sales (KE) | B-MR | K€ | 0 | 0 | 0 | 0 |
| Contracts/Sales (KE) | TOTAL | K€ | 0 | 0 | 0 | 0 |
| Sales (U) | A-TO | units | 568,487 | 505,850 | 385,018 | 467,154 |
| Sales (U) | B-MR | units | 0 | 19,743 | 106,854 | 93,722 |
| Sales (U) | TOTAL | units | 568,487 | 525,593 | 491,872 | 560,876 |
| Sales (KE) | A-TO | K€ | 6,944 | 6,167 | 4,879 | 5,995 |
| Sales (KE) | B-MR | K€ | 0 | 263 | 1,484 | 1,310 |
| Sales (KE) | TOTAL | K€ | 6,944 | 6,431 | 6,363 | 7,305 |
| Final Stock (U) | A-TO | units | 915,062 | 609,212 | 474,194 | 427,040 |
| Final Stock (U) | B-MR | units | 0 | 355,257 | 408,403 | 434,681 |
| Final Stock (U) | TOTAL | units | 915,062 | 964,469 | 882,597 | 861,721 |
| Final Stock (KE) | A-TO | K€ | 11,177 | 7,428 | 6,009 | 5,480 |
| Final Stock (KE) | B-MR | K€ | 0 | 4,741 | 5,674 | 6,077 |
| Final Stock (KE) | TOTAL | K€ | 11,177 | 12,168 | 11,682 | 11,557 |
| Stock Quality (%) | A-TO | % of raw material N | 100 | 100 | 100 | 100 |
| Stock Quality (%) | B-MR | % of raw material N | 0 | 50 | 50 | 50 |
| Style agency | A-TO | flag | -N- | -N- | -N- | -N- |
| Style agency | B-MR | flag | -N- | -N- | -N- | -N- |

## General Infos

Source: screen "General Infos" of the results listing. Manual pages: P-3 p.106, P-2 p.115, P-1 p.124, P0 p.133.

### Indexes

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Price General Index end of period | index | 103.00 | 107.12 | 112.48 | 119.22 |
| Wage index of the cpy end of period | index | 100.00 | 103.00 | 108.15 | 115.72 |

### Workers and capacity

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Number of workers end of period | workers | 580 | 580 | 560 | 560 |
| Max. Theoretical Cap./for M1 - Chains (per period) | chains | 20 | 20 | 20 | 18 |
| Max. Theoretical Cap./for M1 - capacity of chains (per period) | units | 685,900 | 685,900 | 685,900 | 617,310 |
| M1 - With N Chains operating | chains | 15 | 18 | 13 | 17 |
| M1 - capacity of chains operating | units | 514,425 | 617,310 | 445,835 | 583,015 |
| Max. Theoretical Cap./for M2 - Chains (per period) | chains | 0 | 0 | 0 | 0 |
| Max. Theoretical Cap./for M2 - capacity of chains (per period) | units | 0 | 0 | 0 | 0 |
| M2 - With N Chains operating | chains | 0 | 0 | 0 | 0 |
| M2 - capacity of chains operating | units | 0 | 0 | 0 | 0 |

### Social indexes

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Overtime rate | % | 0.0 | 0.7 | 0.8 | 0.0 |
| Strike Rate | % | 0.0 | 0.0 | 0.0 | 0.0 |
| Disponibility of personnel (excluding strike) | % | 91.7 | 92.5 | 91.3 | 93.0 |
| Rate of paid vacations | % | 3.5 | 4.0 | 21.0 | 3.6 |
| Rate of Technical Unemployment | % | 10.3 | 0.0 | 0.0 | 0.0 |
| Rate of seasonal staff | % | 0.0 | 0.6 | 3.1 | 0.0 |
| Aver. wage of TO salesforce (E) | € | 1,792 | 1,780 | 1,773 | 1,971 |
| Aver. wage of MR salesforce (E) | € | 0 | 2,354 | 2,462 | 2,621 |
| Invoices factored to Bank (KE) | K€ | 0 | 0 | 0 | 0 |

### Finance

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| ST Loan Capacity (T+1) (KE) | K€ | 6,499 | 7,499 | 8,236 | 8,921 |
| LT Loan Capacity (T+2) (KE) | K€ | 4,940 | 4,758 | 4,881 | 5,253 |
| LT Loan to be received on T+1 | K€ | 2,000 | 0 | 0 | 0 |
| Share price (E) | € | 31.00 | 29.09 | 27.33 | 26.76 |
| Stock Market Perf. Index | index | 0.00 | 0.00 | 0.00 | 0.00 |
| Dividend per share (E) | € | 0.40 | 0.53 | 0.53 | 0.27 |
| S.F.C. (KE) | K€ | 579 | 257 | 536 | 789 |
| S.F.C. / Net Assets | as displayed | 6.16 | 2.90 | 6.69 | 10.54 |
| S.F.C. / Sales (without VAT) | as displayed | 5.69 | 2.71 | 5.55 | 6.81 |

## Raw Materials

Source: screen "Raw Materials" of the results listing. Manual pages: P-3 p.108, P-2 p.117, P-1 p.126, P0 p.135.

### Inventory

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Initial inventory | N UNITS | units | 1,551,590 | 2,201,590 | 2,889,090 | 4,079,090 |
| Initial inventory | S UNITS | units | 0 | 0 | 687,500 | 2,127,500 |
| Initial inventory | N VALUE | K€ | 1,363 | 1,820 | 2,344 | 3,286 |
| Initial inventory | S VALUE | K€ | 0 | 0 | 486 | 1,505 |
| Purchases | N UNITS | units | 3,000,000 | 3,000,000 | 3,000,000 | 3,000,000 |
| Purchases | S UNITS | units | 0 | 2,000,000 | 2,000,000 | 2,000,000 |
| Purchases | N VALUE | K€ | 2,400 | 2,400 | 2,400 | 2,400 |
| Purchases | S VALUE | K€ | 0 | 1,414 | 1,414 | 1,414 |
| RM Used | N UNITS | units | 2,350,000 | 2,312,500 | 1,810,000 | 2,520,000 |
| RM Used | S UNITS | units | 0 | 1,312,500 | 560,000 | 420,000 |
| RM Used | N VALUE | K€ | 1,943 | 1,876 | 1,458 | 2,024 |
| RM Used | S VALUE | K€ | 0 | 928 | 396 | 297 |
| Final Inventory | N UNITS | units | 2,201,590 | 2,889,090 | 4,079,090 | 4,559,090 |
| Final Inventory | S UNITS | units | 0 | 687,500 | 2,127,500 | 3,707,500 |
| Final Inventory | N VALUE | K€ | 1,820 | 2,344 | 3,286 | 3,662 |
| Final Inventory | S VALUE | K€ | 0 | 486 | 1,505 | 2,622 |

### Price (ex VAT) at end of period for raw materials/ applicable next period

One grid per period, as displayed. Rows: raw material (N or S) and contract duration in periods. Columns: order size in KU per period. Values in € per unit, ex VAT.

Grid displayed at end of P-3 (p.108):

| Orders in KU/Per. | Less than 1000 | 1000 to 1500 | 1500 to 2000 | 2000 to 2500 | 2500 to 3000 | morethan 3000 |
|---|---:|---:|---:|---:|---:|---:|
| N: 1 Period(s) | 1.280 | 1.248 | 1.216 | 1.184 | 1.152 | 1.120 |
| N: 2 Period(s) | 1.248 | 1.216 | 1.184 | 1.152 | 1.120 | 1.088 |
| N: 3 Period(s) | 1.216 | 1.184 | 1.152 | 1.120 | 1.088 | 1.056 |
| N: 4 Period(s) | 1.184 | 1.152 | 1.120 | 1.088 | 1.056 | 1.024 |
| S: 1 Period(s) | 0.832 | 0.811 | 0.790 | 0.770 | 0.749 | 0.728 |
| S: 2 Period(s) | 0.811 | 0.790 | 0.770 | 0.749 | 0.728 | 0.707 |
| S: 3 Period(s) | 0.790 | 0.770 | 0.749 | 0.728 | 0.707 | 0.686 |
| S: 4 Period(s) | 0.770 | 0.749 | 0.728 | 0.707 | 0.686 | 0.666 |

Grid displayed at end of P-2 (p.117):

| Orders in KU/Per. | Less than 1000 | 1000 to 1500 | 1500 to 2000 | 2000 to 2500 | 2500 to 3000 | morethan 3000 |
|---|---:|---:|---:|---:|---:|---:|
| N: 1 Period(s) | 1.235 | 1.204 | 1.173 | 1.143 | 1.112 | 1.081 |
| N: 2 Period(s) | 1.204 | 1.173 | 1.143 | 1.112 | 1.081 | 1.050 |
| N: 3 Period(s) | 1.173 | 1.143 | 1.112 | 1.081 | 1.050 | 1.019 |
| N: 4 Period(s) | 1.143 | 1.112 | 1.081 | 1.050 | 1.019 | 0.988 |
| S: 1 Period(s) | 0.874 | 0.852 | 0.830 | 0.808 | 0.786 | 0.764 |
| S: 2 Period(s) | 0.852 | 0.830 | 0.808 | 0.786 | 0.764 | 0.743 |
| S: 3 Period(s) | 0.830 | 0.808 | 0.786 | 0.764 | 0.743 | 0.721 |
| S: 4 Period(s) | 0.808 | 0.786 | 0.764 | 0.743 | 0.721 | 0.699 |

Grid displayed at end of P-1 (p.126):

| Orders in KU/Per. | Less than 1000 | 1000 to 1500 | 1500 to 2000 | 2000 to 2500 | 2500 to 3000 | morethan 3000 |
|---|---:|---:|---:|---:|---:|---:|
| N: 1 Period(s) | 1.093 | 1.066 | 1.038 | 1.011 | 0.984 | 0.957 |
| N: 2 Period(s) | 1.066 | 1.038 | 1.011 | 0.984 | 0.957 | 0.929 |
| N: 3 Period(s) | 1.038 | 1.011 | 0.984 | 0.957 | 0.929 | 0.902 |
| N: 4 Period(s) | 1.011 | 0.984 | 0.957 | 0.929 | 0.902 | 0.875 |
| S: 1 Period(s) | 0.926 | 0.903 | 0.880 | 0.857 | 0.833 | 0.810 |
| S: 2 Period(s) | 0.903 | 0.880 | 0.857 | 0.833 | 0.810 | 0.787 |
| S: 3 Period(s) | 0.880 | 0.857 | 0.833 | 0.810 | 0.787 | 0.764 |
| S: 4 Period(s) | 0.857 | 0.833 | 0.810 | 0.787 | 0.764 | 0.741 |

Grid displayed at end of P0 (p.135):

| Orders in KU/Per. | Less than 1000 | 1000 to 1500 | 1500 to 2000 | 2000 to 2500 | 2500 to 3000 | morethan 3000 |
|---|---:|---:|---:|---:|---:|---:|
| N: 1 Period(s) | 1.224 | 1.194 | 1.163 | 1.133 | 1.102 | 1.071 |
| N: 2 Period(s) | 1.194 | 1.163 | 1.133 | 1.102 | 1.071 | 1.041 |
| N: 3 Period(s) | 1.163 | 1.133 | 1.102 | 1.071 | 1.041 | 1.010 |
| N: 4 Period(s) | 1.133 | 1.102 | 1.071 | 1.041 | 1.010 | 0.979 |
| S: 1 Period(s) | 1.019 | 0.993 | 0.968 | 0.942 | 0.917 | 0.891 |
| S: 2 Period(s) | 0.993 | 0.968 | 0.942 | 0.917 | 0.891 | 0.866 |
| S: 3 Period(s) | 0.968 | 0.942 | 0.917 | 0.891 | 0.866 | 0.840 |
| S: 4 Period(s) | 0.942 | 0.917 | 0.891 | 0.866 | 0.840 | 0.815 |
