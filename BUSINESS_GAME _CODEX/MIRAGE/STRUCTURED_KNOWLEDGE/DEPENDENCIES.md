---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Dépendances et délais
content_type: derived_navigation
---

# Dépendances et délais

Une flèche signale un effet à vérifier dans le contexte indiqué. Les relations qualitatives ne déterminent aucun coefficient de demande.

~~~mermaid
flowchart LR
  n54["Price"] -->|E001 · p. 21| n32["Demand"]
  n32["Demand"] -->|E007 · p. 24| n64["Sales"]
  n59["Quality"] -->|E009 · p. 27| n48["N and S"]
  n59["Quality"] -->|E010 · p. 28| n6["Clearance"]
  n6["Clearance"] -->|E011 · p. 48| n5["Cash"]
  n49["Orders"] -->|E012 · p. 28| n48["N and S"]
  n56["Production"] -->|E013 · p. 29| n48["N and S"]
  n48["N and S"] -->|E014 · p. 29| n68["Spot purchases"]
  n68["Spot purchases"] -->|E015 · p. 29| n5["Cash"]
  n43["Investment"] -->|E019 · p. 33| n41["Installed lines"]
  n43["Investment"] -->|E020 · p. 33| n5["Cash"]
  n43["Investment"] -->|E021 · p. 62| n33["Depreciation"]
  n46["Maintenance"] -->|E022 · p. 34| n40["Installed capacity"]
  n41["Installed lines"] -->|E023 · p. 35| n1["Active lines"]
  n1["Active lines"] -->|E024 · p. 36| n70["Staff required"]
  n69["Staff available"] -->|E028 · p. 41| n66["Seasonal staff"]
  n0["Absenteeism"] -->|E031 · p. 36| n61["Real capacity"]
  n40["Installed capacity"] -->|E032 · p. 36| n61["Real capacity"]
  n61["Real capacity"] -->|E033 · p. 36| n56["Production"]
  n51["Overtime"] -->|E034 · p. 36| n56["Production"]
  n51["Overtime"] -->|E035 · p. 42| n53["Payroll"]
  n56["Production"] -->|E039 · p. 68| n37["Finished goods"]
  n64["Sales"] -->|E040 · p. 68| n37["Finished goods"]
  n37["Finished goods"] -->|E041 · p. 50| n3["Borrowing limit"]
  n64["Sales"] -->|E042 · p. 48| n5["Cash"]
  n64["Sales"] -->|E043 · p. 65| n76["VAT"]
  n76["VAT"] -->|E044 · p. 65| n5["Cash"]
  n64["Sales"] -->|E045 · p. 132| n47["Margin"]
  n54["Price"] -->|E046 · p. 132| n47["Margin"]
  n67["Short term loan"] -->|E054 · p. 50| n5["Cash"]
  n44["Long term loan"] -->|E055 · p. 49| n5["Cash"]
  n5["Cash"] -->|E056 · p. 50| n50["Overdraft"]
~~~

| ID | De | Vers | Condition | Délai | Statut | Page |
| --- | --- | --- | --- | --- | --- | --- |
| E001 | Price | Demand | product and channel elasticity | Q / persistence | qualitative | 21 |
| E002 | Promotion | Demand | local campaign | Q, persistence uncertain | qualitative | 22 |
| E003 | Advertising | Demand | institutional | persistence | qualitative | 22 |
| E004 | Sales force | Demand | retailer visits | quarter | qualitative | 12 |
| E005 | Quality | Demand | perception and persistence | multi-period | qualitative | 23 |
| E006 | Recycled packaging | Demand | supplier estimate | partial at launch | uncertain | 23 |
| E007 | Demand | Sales | availability, substitutes | Q | qualitative | 24 |
| E008 | Stock depletion | Demand | loss of loyalty | future uncertain | qualitative | 48 |
| E009 | Quality | N and S | percentage of N | Q | documented | 27 |
| E010 | Quality | Clearance | change >10 points with inventory | Q | documented | 28 |
| E011 | Clearance | Cash | immediate | Q | documented | 48 |
| E012 | Orders | N and S | contracts accumulate | Q to Q+3 | documented | 28 |
| E013 | Production | N and S | A/B/C per unit | Q | documented | 29 |
| E014 | N and S | Spot purchases | insufficient supply | Q | documented | 29 |
| E015 | Spot purchases | Cash | immediate plus tax | Q, refund Q+1 | documented | 29 |
| E016 | Orders | Cash | regular deliveries | D+1, refund D+2 | documented | 28 |
| E017 | R&D | Product C | additional notice required | unknown | conditional | 13 |
| E018 | M2 | Product C | R&D eligibility also needed | after delivery | documented | 29 |
| E019 | Investment | Installed lines | new M1/M2 | Q+1 | documented | 33 |
| E020 | Investment | Cash | including VAT | Q+1, refund Q+2 | documented | 33 |
| E021 | Investment | Depreciation | depreciable equipment | per quarter | documented | 62 |
| E022 | Maintenance | Installed capacity | inactive lines included | Q+1 | documented | 34 |
| E023 | Installed lines | Active lines | choose available subset | Q | documented | 35 |
| E024 | Active lines | Staff required | 20 each after M | Q | documented | 36 |
| E025 | Active lines | Installed capacity | active subset, normal hours | Q | documented | 36 |
| E026 | Paid vacation | Staff available | permanent staff | Q | documented | 36 |
| E027 | Hiring | Staff available | workers | Q | documented | 31 |
| E028 | Staff available | Seasonal staff | deficit vs need, M first | Q | documented | 41 |
| E029 | Staff available | Temporary unemployment | surplus | Q | documented | 41 |
| E030 | Temporary unemployment | Overtime | scheduling restrictions by shop | Q | documented | 33 |
| E031 | Absenteeism | Real capacity | normal and scheduled overtime | Q | documented | 36 |
| E032 | Installed capacity | Real capacity | attendance | Q | documented | 36 |
| E033 | Real capacity | Production | RP versus TC and RC | Q | documented | 36 |
| E034 | Overtime | Production | automatic, conditional ceiling | Q | documented | 36 |
| E035 | Overtime | Payroll | two brackets | Q | documented | 42 |
| E036 | Seasonal staff | Payroll | premium | Q | documented | 41 |
| E037 | Wage policy | Payroll | company wage index | Q and following | documented | 40 |
| E038 | Wage policy | Strikes | large pay gaps | unknown | risk | 42 |
| E039 | Production | Finished goods | by product and channel | Q | documented | 68 |
| E040 | Sales | Finished goods | outflows | Q | documented | 68 |
| E041 | Finished goods | Borrowing limit | with RM inventory | Q+1 | documented | 50 |
| E042 | Sales | Cash | normally 90 days | Q+1 or Q | documented | 48 |
| E043 | Sales | VAT | net of rebates even on unpaid sales | Q+1 | documented | 65 |
| E044 | VAT | Cash | sale VAT remittance | Q+1 | documented | 65 |
| E045 | Sales | Margin | units, price and costs | Q | documented | 132 |
| E046 | Price | Margin | net selling price | Q | documented | 132 |
| E047 | Recycled packaging | Royalties | all units sold while active | Q | documented | 23 |
| E048 | Payroll | Production costs | manufacturing labor | Q | documented | 66 |
| E049 | Depreciation | Production costs | equipment | Q | documented | 132 |
| E050 | Production costs | Margin | weighted cost and sales | Q | documented | 68 |
| E051 | Forecasts | FIN007 | cash in and out | P2 onward | check definition | 50 |
| E052 | FIN007 | Interest | ST and LT loans only | P2 onward | documented | 48 |
| E053 | Interest | Financial expenses | outstanding debt | periodic | documented | 49 |
| E054 | Short term loan | Cash | 50% stocks limit | Q, repay Q+1 | documented | 50 |
| E055 | Long term loan | Cash | equity, four plus legacy | Q+1, repay from Q+2 | documented | 49 |
| E056 | Cash | Overdraft | deficit, check threshold | Q | documented | 50 |
| E057 | Overdraft | Interest | double basic ST | Q+1 | documented | 50 |
| E058 | Overdraft | Suspension of payment | ST plus overdraft above capital and reserves | Q | documented | 55 |
| E059 | Dividends | Cash | check previous accounts | Q | documented | 46 |
| E060 | Capital increase | Cash | approval, subscription and issue expenses | Q+1 | conditional | 52 |
| E061 | Survey F | Payroll | supervisors and administration only | Q and later | documented | 75 |
| E062 | D92 | Cash | PURCHASE MACHINES M1 AND M2 | out Q+1 | conditional | 81 |
| E063 | D93 | Cash | PURCHASE MACHINES M1 AND M2 | out Q+1 | conditional | 81 |
| E064 | D91 | Cash | SALES MACHINES M1SECOND HAND | in Q | conditional | 81 |
| E065 | D80 | Cash | PURCHASE MATERIALS CONTRACT | out Q+1 | conditional | 81 |
| E066 | D81 | Cash | PURCHASE MATERIALS CONTRACT | out Q+1 | conditional | 81 |
| E067 | D82 | Cash | PURCHASE MATERIALS CONTRACT | out Q+1 | conditional | 81 |
| E068 | D83 | Cash | PURCHASE MATERIALS CONTRACT | out Q+1 | conditional | 81 |
| E069 | D94 | Cash | HIRING WORKERS | out Q | conditional | 81 |
| E070 | D71 | Cash | HIRING SALESPEOPLES | out Q | conditional | 81 |
| E071 | D75 | Cash | HIRING SALESPEOPLES | out Q | conditional | 81 |
| E072 | D71 | Cash | LAY OFFS SALESPEOPLES AND WORKERS | out Q | conditional | 81 |
| E073 | D75 | Cash | LAY OFFS SALESPEOPLES AND WORKERS | out Q | conditional | 81 |
| E074 | D94 | Cash | LAY OFFS SALESPEOPLES AND WORKERS | out Q | conditional | 81 |
| E075 | D103 | Cash | SALES FG AND BANK DISCOUNT | in Q | conditional | 81 |
| E076 | D104 | Cash | SALES FG AND CUSTOMER REBATE FOR IMMEDIATE PAYMENT | in Q | conditional | 82 |
| E077 | D97 | Cash | LOAN LONG TERM | out Q+2 first principal and interest, in Q+1 | conditional | 82 |
| E078 | D98 | Cash | LOAN LONG TERM | out Q+2 first principal and interest, in Q+1 | conditional | 82 |
| E079 | D102 | Cash | LOAN SHORT TERM | out Q+1, in Q | conditional | 82 |
| E080 | D107 | Cash | CAPITAL INCREASE | out Q+1 expenses, in Q+1 if subscribed | conditional | 82 |
| E081 | D108 | Cash | CAPITAL INCREASE | out Q+1 expenses, in Q+1 if subscribed | conditional | 82 |
| E082 | D131 | Cash | PURCHASE OF INVESTMENT SECURITIES | out Q | conditional | 82 |
| E083 | D132 | Cash | PURCHASE OF INVESTMENT SECURITIES | out Q | conditional | 82 |
| E084 | D133 | Cash | PURCHASE OF INVESTMENT SECURITIES | out Q | conditional | 82 |
| E085 | D134 | Cash | PURCHASE OF INVESTMENT SECURITIES | out Q | conditional | 82 |
| E086 | D135 | Cash | PURCHASE OF INVESTMENT SECURITIES | out Q | conditional | 82 |
| E087 | D131 | Cash | SALE OF INVESTMENT SECURITIES | in Q | conditional | 82 |
| E088 | D132 | Cash | SALE OF INVESTMENT SECURITIES | in Q | conditional | 82 |
| E089 | D133 | Cash | SALE OF INVESTMENT SECURITIES | in Q | conditional | 82 |
| E090 | D134 | Cash | SALE OF INVESTMENT SECURITIES | in Q | conditional | 82 |
| E091 | D135 | Cash | SALE OF INVESTMENT SECURITIES | in Q | conditional | 82 |
| E092 | D105 | Cash | PAYMENT DIVIDENDS | out Q | conditional | 82 |
| E093 | D73 | Cash | CODED SURVEYS AGAINST PAYMENT | out Q | conditional | 82 |
| E094 | D74 | Cash | CODED SURVEYS AGAINST PAYMENT | out Q | conditional | 82 |
