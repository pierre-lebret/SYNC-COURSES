# Chapter 5 — Finance

Scope: facts stated in chapter 5 (p.45-55). References are `[§section p.page]`. Split PDF: `05 - Chapter 5 - Finance.pdf`. Decision numbers, ceilings and timing of loans, dividends, capital increase and shares: `../01_DECISIONS.md` (97 to 108, 121 to 124, 131 to 135). FIN007 rating scale and cost of each instrument: `../03_INTERDEPENDENCIES.md`, sections 6 and 7.

## 5.1 Financial environment

### Stock market [§5.1.1 p.46]
- The shares of each firm are listed. A company can buy or sell other firms' shares in its own universe, pay dividends and proceed to capital increases, except in the case of a special regulation.
- Period 0: registered share capital 15 million euros, 750 000 shares of 20 euros face value, entirely owned by private shareholders. The company owns no stock portfolio [§5.1.1.1.1 p.46].
- The share value is determined by the stock market: real value of the company, past financial results, distributed dividends, supply and demand; interest can vary with the future prospects of the company [§5.1.1.1.2 p.46].
- At the beginning of period Q only the rates of Q-1 are known. An order placed in Q is a market order at best, executed at an unknown rate [§5.1.1.1.2 p.46].
- Stock market performance index: published "from period 1 onwards"; equal to the internal profit rate of funds that bought shares in the previous period and resold them in the period concerned (purchase price, dividends, subscription rights, resale value) [§5.1.1.1.3 p.46].
- Dividends received from a share portfolio are subject to the standard rate of corporate tax [§5.1.1.1.4 p.47].

### Rules of the financial market [§5.1.1.2 p.47]
- All operations go through specialized dealers on the Stock Exchange. Direct transactions between companies are forbidden.
- Companies cannot directly subscribe to capital increases; their subscription rights are automatically sold on the market.
- The M.C.S.E.O. is an independent administrative authority with regulatory and sanction powers; it can suspend the listing of shares and impose administrative penalties.
- Acquisitions of more than 10 % of the capital of a company are published in the M.C.S.E.O. newsletter. Acquisition of holdings of more than 30 % of the capital of a rival firm is forbidden in principle.

### Banks [§5.1.2 p.47]
Five types of products: long term loans (lasting more than a quarter), short term loans (1 quarter), mobilization of customer debts, an automatic overdraft, placement of cash surplus in short-term receipts.

## 5.2 Resources

### Working capital [§5.2.1 p.47]
- The need for working capital comes from the lags between purchases, production, sales and customer payments.
- The firm can freely define its storage policy for raw materials and finished goods. It cannot change the credit duration given by suppliers or granted to customers; it can offer a discount for immediate payment.

### Inventory [§5.2.1.1 p.47-48]
- No additional cost for physical storage; goods and materials do not become obsolete. **Game update:** storage costs from period 2 (`../GAME_LOG/RULE_UPDATES.md` U13; reminder in Quarter 2, U40). "The financing of stock can be costly."
- Shortage of raw materials: forced spot purchases at a surplus cost of 50 % of the highest catalogue price of the quarter, payable immediately.
- Shortage of finished goods: customers can turn to competitors and "do not always return"; such instances negatively affect customer loyalty.

### Suppliers [§5.2.1.2 p.48]
- Terms are imposed by suppliers. Ordered raw materials are normally payable 90 days after delivery. Spot purchases, new machines and stock purchases are payable immediately.

### Customers [§5.2.1.3 p.48]
- Customers normally pay in 90 days, with an outstanding payment rate of around 1 % of the net pre-tax turnover in period 0.
- Discount for cash payment at a rate chosen by the firm; the share of customers who accept is unknown at the beginning and may vary with the financial state of the economy.
- Cash sales appear in the treasury under "CASH SALES INCLUSIVE OF TAX QUARTER Q" for their gross amount; the discount cost is charged to financial expenses.
- Second hand machines and clearance sales are settled immediately; stock exchange transactions are made in cash.

### Bank loans and assistance [§5.2.2 p.48]
- From period 2 (introduced in period 1) a rating agency, FIN007, adjusts the basic short and long term rates. Rates built on the basic rates (bank discount, overdraft) are not affected by this modulation.
- Basic rates are communicated at the beginning of each period by the memo of the trade association; they are annual and apply to loans taken out during the period.
- Overdraft interest: twice the short term rate. Bank discount: 0.9 times the short term rate.

### Long term loans [§5.2.2.1 p.48-49]
- Rules: `../01_DECISIONS.md`, decisions 97, 98, 106.
- Existing loans in period 0: the exceptional loan of 4 million euros over 10 years (100 000 Euros of capital per quarter, 10 % per year, which the manual writes as "2.5% per quarter on the outstanding amounts owed", no early repayment) and the 2 000 K€ loan over 8 periods borrowed in period -3 at 18 % per year, six periods of reimbursement remaining.
- Treasury lines: "LOANS" when cashed, "LOAN REIMBURSEMENT" for repayments; interest goes to financial expenses [§5.2.2.1.2 p.49].
- Early repayment of the last loan borrowed was obtained from the banker "due to the variations of the interest rates and the risks linked to capital increase". Example of use given by the manual: cancelling a credit taken as an alternative to a successful capital increase [§5.2.2.1.3 p.49].

### Short term assistance [§5.2.2.2 p.49-50]
- Bank discount of bills: `../01_DECISIONS.md`, decision 103. Drafts are presented according to their maturity to limit the days of interest. Discounted bills appear in the treasury under "DISCOUNTED SALES INCLUDING TAX QUARTER Q" for their gross amount.
- Short term loan: `../01_DECISIONS.md`, decision 102.
- Overdraft: granted automatically for the amount needed to cover a treasury error; repayable the following quarter; interest twice the normal short term rate [§5.2.2.2.3 p.50].
- If total short term bank debt (short term debt and overdraft) becomes superior to equity capital (registered capital and reserve accounts) of the last published balance sheet, the overdraft is immediately terminated and the company is declared bankrupt [§5.2.2.2.3 p.50].

### Capital increase [§5.2.3 p.51-52]
- Rules: `../01_DECISIONS.md`, decisions 107, 108.
- The increase is subscribed by the public, excluding competing firms, which can buy on the secondary market [§5.2.3.1 p.51].
- Accounting: issuing costs under "COST OF CAPITAL OPERATIONS" of the disbursements and as exceptional expenses "ISSUING COSTS", entirely in the fiscal year [§5.2.3.3.1 p.52]. Proceeds under "CAPITAL INCREASE" of the collections; registered capital rises by the nominal value of subscribed shares, "share premium" by the difference between issuing price and nominal price [§5.2.3.3.2 p.52].
- Existing shareholders receive a preferential subscription right with a market value. Companies holding shares cannot subscribe; their rights are sold automatically and the amount is known only afterwards [§5.2.3.3.3 p.52].
- Stock purchased by public authorities: exceptional capital inflow for a company in significant restructuring to avoid bankruptcy; the listing is then suspended; it "is not a right" and can only be executed by the administrator of the game [§5.2.3.4 p.52].

## 5.3 Investments

### Short-term receipts [§5.3.1 p.53]
- Three-month placement of surplus cash, automatic; no decision to make. Thresholds and rate: `../03_INTERDEPENDENCIES.md`, section 7.
- Treasury lines: "PURCHASE OF Short-term receipts" (disbursement), "REIMBURSEMENT OF SHORT-TERM RECEIPTS", interest under "FINANCIAL REVENUES, DIVIDENDS, SUBSCRIPTION RIGHTS".

### Shares of competing firms [§5.3.2 p.53-55]
- Rules and limits: `../01_DECISIONS.md`, decisions 131 to 135. A holding gives no right to control management [§5.3.2 p.53].
- Sanctions: the M.C.S.E.O. can impose the transfer of over-purchased shares and inflict a penalty which can reach 400 000€ (value P-3) [§5.3.2.1 p.53]. It has two full periods for its inquiries: a sanction (obligation of shares resale) and a penalty can be inflicted until Q+3 for an offence committed during Q [§5.3.2.1 p.54]. If more than 15 % of the shares of another firm were ordered in one period, the transactions would be frozen at 15 % [§5.3.2.2 p.54].
- Shares held are treated as investment securities (financial fixed capital). Gains on resale are short term gains, taxed at the standard corporate rate [§5.3.2.3 p.54].
- Purchase: entered at purchase value under "INVESTMENT SECURITIES"; purchases take place at the end of the period, so the buyer does not receive the dividends paid during the period [§5.3.2.3.1 p.54].
- Each period the securities are revalued at the stock value; the change is neutralized by "REASSESSMENT RESERVE OF FINANCIAL ASSETS" and does not go to the income statement [§5.3.2.3.2 p.54].
- Resale: at the end of the period, so the seller receives dividends paid during the period. The accounting value goes to exceptional expenses on financial operations, the proceeds to exceptional revenue [§5.3.2.3.3 p.54-55].

## 5.4 Suspension of payment, bankruptcy [§5.4 p.55]
- Trigger: total short term banking debt (short term debt and overdraft) superior to equity capital (registered share capital and reserves) of the last published balance sheet. The banker can then terminate the overdraft and the company can be declared bankrupt.
- The commercial court can suspend the legal actions of unpaid creditors to allow credible restructuring decisions.
- A company in suspension of payment can ask for exceptional loans (additional quarterly overdrafts, not renewable) and, as a last resort, a capital inflow from the public authorities. Its listing is then suspended and the management is placed under supervision.
- The manual states that such an operation "can only be truly exceptional".
