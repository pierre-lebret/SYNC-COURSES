# History P-3 to P0 — financial statements

Verbatim transcription of the result screens "Income Statement", "Expenses", "Incomes", "Balance Sheet", "Detail of Balance Sheet" and "Cash situation" for periods -3 to 0 (manual p.102-104, 111-113, 120-122, 129-131). Facts only, no derived figures.

Conventions used in this file
- Columns P-3, P-2, P-1, P0 are game periods -3 to 0. Period 0 runs from October 1st to December 31st and the fiscal year from January 1st to December 31st [§1.1 p.11]. The manual names periods -3, 1, 5 as first quarters, -2, 2, 6 as second quarters, 3, 7 as third quarters and 0, 4, 8 as last quarters [§4.7 p.43].
- Values are copied from the printed result screens, which are headed "Firm 1". The manual states that at period 0 all the competing firms are in a strictly identical commercial, financial and operating situation [Introduction p.4].
- Amounts are in K€ (the screens write KE) unless the Unit column says otherwise. Units (U) are product or raw material units.
- The screens print a unit only where a label carries (U), (KE), (E) or (%). The other entries of the Unit column come from the manual's description of the same figures (for example quality = % of raw material N [§3.2.2.1 p.27]), not from the screen.
- "—" means the line is not displayed on that period's screen.
- Displayed totals can differ by 1 from the sum of displayed lines: the manual explains that screens show rounded figures while the computer keeps all decimals [§6.5.1 p.67; Appendix 3 note 1 p.83].
- Generated from `history.csv` (same folder) by `_tools/gen_history_md.py`. Do not edit by hand: correct the CSV, then run `python _tools/gen_history_md.py history.csv .` from this folder. `python _tools/check_history.py history.csv` re-runs the consistency checks.

## Income Statement

Source: screen "Income Statement" of the results listing. Manual pages: P-3 p.102, P-2 p.111, P-1 p.120, P0 p.129.

### CHARGES

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Raw materials used | K€ | 1,943 | 2,804 | 1,854 | 2,321 |
| External Purchases, FP | K€ | 0 | 0 | 0 | 0 |
| Other expenses | K€ | 2,196 | 2,565 | 2,276 | 2,696 |
| Taxes | K€ | 55 | 57 | 59 | 62 |
| Personnel expenses | K€ | 4,355 | 4,602 | 4,172 | 5,104 |
| Depreciation | K€ | 561 | 561 | 561 | 534 |
| Expenses | K€ | 9,110 | 10,589 | 8,923 | 10,718 |
| Financial expenses | K€ | 157 | 90 | 194 | 411 |
| Exceptional expenses | K€ | 111 | 122 | 384 | 116 |
| Income tax or prov. | K€ | 18 | — | — | — |
| Total expenses | K€ | 9,396 | 10,802 | 9,501 | 11,244 |
| Profit period | K€ | 18 | 0 | 0 | 254 |

### REVENUES

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Sales, exclusive of tax | K€ | 10,176 | 9,476 | 9,662 | 11,576 |
| +Inventory variation | K€ | -792 | 991 | -486 | -125 |
| Closing inventory | K€ | 11,177 | 12,168 | 11,682 | 11,557 |
| -Opening inventory | K€ | 11,969 | 11,177 | 12,168 | 11,682 |
| Revenues | K€ | 9,384 | 10,467 | 9,176 | 11,451 |
| Financial revenues | K€ | 30 | 30 | 30 | 30 |
| Exceptional revenues | K€ | 0 | 0 | 128 | 0 |
| Income tax refund | K€ | — | — | — | 18 |
| Total revenues | K€ | 9,414 | 10,497 | 9,333 | 11,498 |
| Loss period | K€ | 0 | 305 | 168 | 0 |

## Expenses

Source: screen "Expenses" of the results listing. Manual pages: P-3 p.102, P-2 p.111, P-1 p.120, P0 p.129.

### Detail of expenses

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| EXPENSES | K€ | 9,110 | 10,589 | 8,923 | 10,718 |
| RAW MATERIALS USED | K€ | 1,943 | 2,804 | 1,854 | 2,321 |
| Purchases | K€ | 2,400 | 3,814 | 3,814 | 3,814 |
| -Inventory variation (CI-II) | K€ | -457 | -1,010 | -1,960 | -1,493 |
| External purchases of finished products | K€ | 0 | 0 | 0 | 0 |
| OTHER EXPENSES | K€ | 2,196 | 2,565 | 2,276 | 2,696 |
| Technical services purchases | K€ | 1,070 | 1,303 | 1,024 | 1,349 |
| Administrative services purchases | K€ | 829 | 947 | 923 | 980 |
| Transportation | K€ | 297 | 315 | 329 | 366 |
| PERSONNEL EXPENSES | K€ | 4,355 | 4,602 | 4,172 | 5,104 |
| Salaries | K€ | 2,867 | 3,045 | 3,298 | 3,365 |
| Health and pensions coverage | K€ | 1,290 | 1,370 | 1,484 | 1,514 |
| To paid vacation account | K€ | 343 | 364 | 395 | 403 |
| From paid vacation account | K€ | -146 | -177 | -1,004 | -178 |
| DEPRECIATION | K€ | 561 | 561 | 561 | 534 |
| Equipment depreciation | K€ | 397 | 397 | 397 | 370 |
| Other depreciation | K€ | 165 | 165 | 165 | 165 |
| EXCEPTIONAL EXPENSES | K€ | 111 | 122 | 384 | 116 |
| Bad debts | K€ | 111 | 122 | 114 | 116 |
| Other operating expenses | K€ | 0 | 0 | 0 | 0 |
| New issue expenses | K€ | 0 | 0 | 0 | 0 |
| Sale of assets | K€ | 0 | 0 | 270 | 0 |

## Incomes

Source: screen "Incomes" of the results listing. Manual pages: P-3 p.103, P-2 p.112, P-1 p.121, P0 p.130.

### Detail of incomes

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| REVENUES | K€ | 9,384 | 10,467 | 9,176 | 11,451 |
| SALES, EXCLUSIVE OF TAX | K€ | 10,176 | 9,476 | 9,662 | 11,576 |
| Regular sales | K€ | 10,176 | 9,500 | 9,833 | 11,723 |
| Discounts on sales | K€ | 0 | 24 | 172 | 147 |
| Clearance sales | K€ | 0 | 0 | 0 | 0 |
| Contract sales | K€ | 0 | 0 | 0 | 0 |
| FP INVENTORY VARIATION | K€ | -792 | 991 | -486 | -125 |
| FP OPENING INVENTORY | K€ | 11,969 | 11,177 | 12,168 | 11,682 |
| FP CLOSING INVENTORY | K€ | 11,177 | 12,168 | 11,682 | 11,557 |
| FINANCIAL REVENUES | K€ | 30 | 30 | 30 | 30 |
| Cashed in dividends | K€ | 0 | 0 | 0 | 0 |
| Other financial revenues | K€ | 30 | 30 | 30 | 30 |
| EXCEPTIONAL REVENUES | K€ | 0 | 0 | 128 | 0 |
| On regular operations | K€ | 0 | 0 | 0 | 0 |
| On financial operations - Operations on securities | K€ | 0 | 0 | 0 | 0 |
| On financial operations - New issue rights | K€ | 0 | 0 | 0 | 0 |
| On financial operations - Other financial operations | K€ | 0 | 0 | 128 | 0 |

## Balance Sheet

Source: screen "Balance Sheet" of the results listing. Manual pages: P-3 p.103, P-2 p.112, P-1 p.121, P0 p.130.

### ASSETS

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Tangible assets | K€ | 9,407 | 8,845 | 8,014 | 7,480 |
| Financial assets | K€ | 1,480 | 1,480 | 1,480 | 1,480 |
| Fixed assets | K€ | 10,887 | 10,325 | 9,494 | 8,960 |
| Raw materials in stock. | K€ | 1,820 | 2,830 | 4,790 | 6,284 |
| Finished goods in stock | K€ | 11,177 | 12,168 | 11,682 | 11,557 |
| Accounts receivable | K€ | 11,026 | 12,615 | 10,973 | 11,076 |
| Cash | K€ | 502 | 414 | 147 | 0 |
| Circulating assets | K€ | 24,526 | 28,027 | 27,593 | 28,917 |
| TOTAL ASSET | K€ | 35,412 | 38,353 | 37,087 | 37,877 |

### LIABILITIES

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Cap + Reserves | K€ | 26,582 | 26,200 | 25,495 | 25,128 |
| Net result | K€ | 18 | -305 | -168 | 254 |
| Net equity | K€ | 26,600 | 25,895 | 25,328 | 25,382 |
| Long term debt | K€ | 3,700 | 5,600 | 5,250 | 4,900 |
| Short term debt | K€ | 0 | 0 | 0 | 0 |
| Accounts payable, tax and social debts | K€ | 5,113 | 6,858 | 6,510 | 6,892 |
| Overdraft | K€ | 0 | 0 | 0 | 702 |
| Debts | K€ | 8,813 | 12,458 | 11,760 | 12,495 |
| TOTAL LIABILITIES | K€ | 35,412 | 38,353 | 37,087 | 37,877 |

## Detail of Balance Sheet

Source: screen "Detail of Balance Sheet" of the results listing. Manual pages: P-3 p.104, P-2 p.113, P-1 p.122, P0 p.131.

### TANGIBLE ASSETS

| Item | Column | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---|---:|---:|---:|---:|
| Land | Gross | K€ | 465 | 465 | 465 | 465 |
| Land | Net | K€ | 465 | 465 | 465 | 465 |
| Building | Gross | K€ | 6,719 | 6,719 | 6,719 | 6,719 |
| Building | Depreciation Cumulated | K€ | 3,611 | 3,695 | 3,779 | 3,863 |
| Building | Net | K€ | 3,108 | 3,024 | 2,940 | 2,856 |
| Building, Material, Tools | Gross | K€ | 9,020 | 9,020 | 8,480 | 8,480 |
| Building, Material, Tools | Depreciation Cumulated | K€ | 3,608 | 4,059 | 4,240 | 4,664 |
| Building, Material, Tools | Net | K€ | 5,412 | 4,961 | 4,240 | 3,816 |
| Other tangible assets | Gross | K€ | 528 | 528 | 528 | 528 |
| Other tangible assets | Depreciation Cumulated | K€ | 106 | 132 | 158 | 185 |
| Other tangible assets | Net | K€ | 422 | 396 | 370 | 343 |

### FINANCIAL ASSETS

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Holding securities | K€ | 0 | 0 | 0 | 0 |
| Long-term loans | K€ | 1,480 | 1,480 | 1,480 | 1,480 |

### EQUITY AND RESERVES

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Capital | K€ | 15,000 | 15,000 | 15,000 | 15,000 |
| Share issuing premium | K€ | 0 | 0 | 0 | 0 |
| Reserves | K€ | 11,582 | 11,200 | 10,495 | 10,128 |
| Portofolio value reassessment and of the financial assets | K€ | 0 | 0 | 0 | 0 |
| Stock purchased by administrations | K€ | 0 | 0 | 0 | 0 |

### RECEIVABLES

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Client receivables | K€ | 10,056 | 11,372 | 9,222 | 9,550 |
| Receivables on contract sales | K€ | 0 | 0 | 0 | 0 |
| Miscellaneous Debts (TVA) | K€ | 970 | 1,243 | 1,526 | 1,526 |
| Account on paid vacations | K€ | 0 | 0 | 225 | 0 |

### DEBTS

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Supplier debts | K€ | 2,880 | 4,577 | 4,577 | 4,577 |
| Fiscal and social debts - VAT | K€ | 2,035 | 1,895 | 1,932 | 2,315 |
| Fiscal and social debts - Provision on paid vacations | K€ | 197 | 385 | 0 | 0 |

## Cash situation

Source: screen "Cash situation" of the results listing. Manual pages: P-3 p.104, P-2 p.113, P-1 p.122, P0 p.131.

### CASH IN

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| BORROWINGS, ST (T)+ LT (T-1) | K€ | 0 | 2,000 | 0 | 0 |
| Net sales, TI, period T-1 | K€ | 9,343 | 9,934 | 11,258 | 9,106 |
| Cash payments,TI,from period T | K€ | 2,155 | 0 | 2,371 | 4,341 |
| Cont.Sales of F.P.(TI) from T | K€ | 0 | 0 | 0 | 0 |
| Cont.Sales/F.P.(TI), from T-1 | K€ | 0 | 0 | 0 | 0 |
| Invoices factored to bank,(TI),from T | K€ | 0 | 0 | 0 | 0 |
| Clearance Sales (TI) from T | K€ | 0 | 0 | 0 | 0 |
| Reimbursment of VAT/purchases | K€ | 490 | 490 | 480 | 763 |
| Financial revenues+div+rights | K€ | 30 | 30 | 30 | 30 |
| Sales of machines | K€ | 0 | 0 | 128 | 0 |
| Tax reimbursement | K€ | 0 | 0 | 0 | 18 |
| Short term receipts cashed | K€ | 0 | 0 | 0 | 0 |
| Capital increase | K€ | 0 | 0 | 0 | 0 |
| Sale of securities | K€ | 0 | 0 | 0 | 0 |
| Exceptional revenues | K€ | 0 | 0 | 0 | 0 |
| Loan repayments | K€ | 0 | 0 | 0 | 0 |
| TOTAL Cash in | K€ | 12,017 | 12,454 | 14,267 | 14,258 |
| Overdraft | K€ | 0 | 0 | 0 | 702 |
| Net cash previous period T-1 | K€ | 261 | 502 | 414 | 147 |

### CASH OUT

| Item | Unit | P-3 | P-2 | P-1 | P0 |
|---|---|---:|---:|---:|---:|
| Overdraft repayment | K€ | 0 | 0 | 0 | 0 |
| Loans repayments | K€ | 100 | 100 | 350 | 350 |
| Raw materials purchased, TI | K€ | 2,940 | 2,880 | 4,577 | 4,577 |
| Cont. purchases/F.P.(TI) from T | K€ | 0 | 0 | 0 | 0 |
| Cont.Purchases/F.P.(TI) T-1 | K€ | 0 | 0 | 0 | 0 |
| Personnel | K€ | 4,157 | 4,415 | 4,782 | 4,880 |
| Adm External + except. exp. | K€ | 829 | 947 | 923 | 980 |
| VAT on sales T-1 | K€ | 1,854 | 2,035 | 1,895 | 1,932 |
| Dividends | K€ | 300 | 400 | 400 | 200 |
| Purchase of machines | K€ | 0 | 0 | 0 | 0 |
| Taxes | K€ | 73 | 57 | 59 | 62 |
| Financial expenses | K€ | 157 | 90 | 194 | 411 |
| technical services + shipping | K€ | 1,367 | 1,618 | 1,353 | 1,716 |
| Securities purchased | K€ | 0 | 0 | 0 | 0 |
| Financial operations | K€ | 0 | 0 | 0 | 0 |
| Loans | K€ | 0 | 0 | 0 | 0 |
| TOTAL Cash out | K€ | 11,777 | 12,541 | 14,534 | 15,108 |
| Short term receipts purchased | K€ | 0 | 0 | 0 | 0 |
| Net cash this period | K€ | 502 | 414 | 147 | 0 |
