# Chapter 3 — Purchases, manufacturing

Scope: facts stated in chapter 3 (p.26-37). References are `[§section p.page]`. Split PDF: `03 - Chapter 3 - Purchases, manufacturing.pdf`. Decision numbers and limits: `../01_DECISIONS.md`. Formulas for capacity and staffing: `../03_INTERDEPENDENCIES.md`, section 1.

## 3.1 Sustainable and responsible production [§3.1 p.27]
- The manual describes Corporate Social Responsibility (CSR) as a key focus: reducing carbon footprints, managing natural resources, recyclable or organic materials, ethical standards on working conditions.
- "In the context of the Mirage simulation, these CSR issues can be considered strategic elements influencing the sustainability and image of the simulated companies."
- CSR practices "can also serve as a competitive advantage by strengthening brand reputation and increasing customer loyalty".
- No rule, cost or formula is attached to this section. The CSR indicator is described in [§4.8.5 p.44]. Decisions 87 and 88 of the decision sheet are undocumented, and the manual does not link them to this section (`../05_KNOWN_ISSUES.md`, section F). **Game update:** both documented in Quarter 1 (`../GAME_LOG/RULE_UPDATES.md` U01, U02).

## 3.2 Raw materials

### N and S [§3.2.1 p.27]
- N: natural raw material, yielding good quality finished products.
- S: synthetic, made from petrol derivatives, less costly, yielding products significantly inferior in quality, with repercussions on final market demand in the short to long run.
- Both are technically combinable and interchangeable: same production equipment, same quantities of raw material units.

### Quality [§3.2.2 p.27-28]
- The firm sets the percentage of N per product unit; the rest is S [§3.2.2.1 p.27].
- A variation of 10 percentage points per period is the most the public accepts without considering the product changed. It is forbidden to sell under the same brand two products of identical nature whose quality differs by more than 10 percentage points [§3.2.2.2 p.27-28]. **Game update:** the software accepted A TO at quality 100 with A MR at quality 0 in the test round DE2 and at quality 20 in the real period 1 (`../GAME_LOG/RULE_UPDATES.md` U32, U35). Whether the rule applies between the TO and MR versions is not stated (`../05_KNOWN_ISSUES.md` F).
- Example of the manual: quality 0 percent and quality 10 percent are reputed identical; quality 11 percent is not [§3.2.2.2 p.28].
- Beyond 10 points, the existing stock is sold off by a discounter, at a price likely far below manufacturing cost. A change of precisely 10 points does not trigger clearance sales [§3.2.2.3 p.28].
- Period 0: A is entirely N; B is half N and half S [§3.2.2.3 p.28].

### Orders [§3.2.3 p.28-29]
Rules for quarterly orders, multi-quarter contracts, breach and spot purchases: `../01_DECISIONS.md`, decisions 80 to 83.

Example of contract signing given by the manual [§3.2.3.2 p.29]:

| Period | Q | Q+1 | Q+2 | Q+3 |
|---|---:|---:|---:|---:|
| Quantity ordered | 1000 | 0 | 500 | 200 |
| Length (periods) | 3 | 0 | 2 | 1 |
| Quantity delivered | 1000 | 1000 | 1500 | 700 |

### Quantities per unit produced [§3.2.4 p.29]
A: 5 units. B: 7 units. C: 10 units.

## 3.3 Technical process and production staff

### Process [§3.3.1 p.29-30]
- Two stages; intermediate products cannot be stocked.
- Stage 1, workshops M: common to A, B and C. Needs 200 people. Unlimited processing capacity, no replacement needed, capacity cannot be increased.
- Stage 2: workshops M1 for A and B, workshops M2 for C. Each M1 or M2 machine is an integrated line needing 20 people.
- Period 0: 18 identical M1 machines, total capacity 617 310 units in normal hours. Two machines were sold during period -1. No M2 workshop.
- The factory has room for all M1 and M2 machines the firm may buy, at no additional cost.
- Product C cannot currently be manufactured (R&D criteria to come).

### Production staff [§3.3.2.1 p.30-31]
- Permanent production staff = employees under a direct employment contract, including supervisory staff, whose number does not vary in the game.
- Wages of permanent workers and management are fixed and follow the wage index.
- There must always be 20 workers per machine in service, and only 20. The number of machines put in service triggers seasonal staff or temporary unemployment. No box on the decision sheet.
- Workers on paid leave cannot be assigned to a machine during the period.
- Seasonal staff behave like permanent staff: same absenteeism and participation in strikes.
- Workers are versatile and can change assignment during the quarter; fine adjustment is made with temporary workers whose contract may be shorter than a quarter.
- Example of the manual (period -1, see `../05_KNOWN_ISSUES.md` section D): 560 permanent workers; 117.6 on paid vacation (21 % of 560); 200 in workshops M; 242.4 in workshops M1; 13 machines need 260 workers; the equivalent of 17.6 seasonal and temporary workers was used, i.e. 3.14 % of the number of permanent workers.

### Management of permanent workers [§3.3.2.2 p.31]
- The labor market is fluid in period 0.
- Hiring, retirement and lay-off rules: `../01_DECISIONS.md`, decision 94.
- Lay-offs: the Work Inspection Committee, represented by the administrator of the universe, can ask for justifications but normally cannot oppose them. The fired employee can appeal; specialized tribunals can impose full or partial re-employment. "Always keep a justification file of lay offs."
- Other reasons for strikes: a significant difference in salaries with national competitors, or excessive use of temporary unemployment.

## 3.4 Production capacity

### Definitions [§3.4.1 p.32]
- Capacity of a period is determined by the number of M1 and M2 machines operating. All machines in activity actually operate during the quarter.
- Maximum theoretical capacity excluding overtime: production of the operating machines at full capacity if the assigned staff were never absent. It is indicated in the results of the period for each machine type [§3.4.1.1 p.32].
- Maximum real capacity excluding overtime: theoretical capacity minus the production lost through absenteeism and strikes. The theoretical capacity "can never be reached" [§3.4.1.2 p.32].

### Increasing capacity [§3.4.2 p.32-33]
- By overtime: the factory cannot operate the workshops beyond 30 % of normal use, so the maximum theoretical capacity including overtime is 30 % above that excluding overtime [§3.4.2.1 p.32].
- By buying new M1 and M2 lines: `../01_DECISIONS.md`, decisions 92 and 93 [§3.4.2.2 p.33].
- If machines of the same type have different productivity and are not all put into service, "the service order launch would decrease productivity" [§3.4.2.3 p.33].

### Wear and maintenance [§3.4.3 p.33-34]
- An operational M1 or M2 machine loses 5 % of production per quarter, applied to its capacity at the outset of the quarter [§3.4.3.1.1 p.34].
- An inactive machine is not written off in accounting terms and does not suffer wear, but its sensitive pieces deteriorate: it also loses 5 % of its initial production capacity [§3.4.3.1.2 p.34].
- M machines undergo no loss and need no maintenance [§3.4.3.1.1 p.34; §3.4.3.2 p.34].
- Maintenance contract: `../01_DECISIONS.md`, decision 86.

### Sale of original M1 machines [§3.4.4 p.34-35]
- Rules: `../01_DECISIONS.md`, decision 91.
- Accounting: revenue under "Exceptional revenues on financial operations", shown on screen 3 (Revenues) under "Other financial operations"; expense under "Exceptional expenses in financial operations", shown on screen 2 (Expenses) under "Transfer of immobilizations". The difference is the gain or loss, added to the pre-tax result.

### Status of the M1 machines in period 0 [§3.4.5 p.35]
- M1 machines were put into service in period -10, together with the M machines and office equipment. Initial investment: 2536 (M machine) + 5400 (M1 machine) + 1084 (others) = 9020 KE.
- Equipment was depreciated to 55 % of its initial value when the decision to sell two machines was made, at the end of period -2, for execution at the end of period -1.
- The two machines sold were depreciated to 50 % of their initial value: residual book value 135 KE each, 270 KE in exceptional expenses of period -1. Proceeds: 128 KE (2 x 64).
- The 18 remaining machines are all old machines. At the beginning of period 0 they stood at 50 % of their initial value, with an average capacity of 34,295 units per machine (617310 / 18), against an initial capacity of 65,000 units.
- The manual explains the low capacity: the machines "have not been properly maintained until the period -3", and floods caused extensive damage to the M1 machines.
- A laboratory has developed a "reconditioning" process that could let the original M1 machines recover a significant portion of lost capacity; details would come in the quarterly documentation. **Game update:** offered in Quarter 1 (`../GAME_LOG/RULE_UPDATES.md` U15).

## 3.5 Determination of the production target [§3.5 p.35-36]
- Three aspects: the production capacity reached during the period, the level of production required, and staff availability (paid vacation, absenteeism, strikes).
- Formulas and cases: `../03_INTERDEPENDENCIES.md`, section 1.
- The automatic use of seasonal workers or temporary unemployment means the firm "will always have the manpower necessary" for the machines it decides to put into operation [§3.5.1 p.36].
