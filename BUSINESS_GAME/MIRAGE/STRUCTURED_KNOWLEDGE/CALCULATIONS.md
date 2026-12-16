---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Calculs et vérification
content_type: derived_calculations
---

# Calculs et vérification

Chaque expression utilise les noms et les unités du registre. Les coefficients écrits dans les expressions reprennent les conventions indiquées aux pages citées. Les entrées numériques des exemples sont des illustrations de calcul. Consulter les données de période pour un diagnostic. Conserver la précision intermédiaire et montrer les écarts entre agrégats arrondis.

Pour comparer des scénarios, figer le même état initial, les mêmes horizons et les mêmes hypothèses de marché. Tester séparément prix, volume et taux de présence. Calculer par couple produit-canal, consolider les besoins par atelier, contrôler matières et personnel puis échelonner les flux TTC de Q à Q+2 et les échéances restantes. Séparer chaque estimation de demande du calcul de marge. Vérifier la feuille, le résultat, le bilan et la trésorerie. La différence de deux scénarios reste conditionnelle aux hypothèses.

| ID | Nom | Origine | Expression | Unité | Pages | Exemple calculé |
| --- | --- | --- | --- | --- | --- | --- |
| F001 | KU to U | derived | quantity_KU*1000 | U | 92 | 420000.0 |
| F002 | K€ to € | derived | amount_KE*1000 | € | 92 | 200000.0 |
| F003 | GPI-linked value, P−3 base | derived | base*GPI_previous/100 | € | 15 | 10729.8 |
| F004 | Wage-linked base | derived | base*wage_index/100 | € | 40 | 1063.52466 |
| F005 | Wage evolution without purchasing-power change | derived | previous_wage_index*GPI_prev/GPI_prev2 | index | 40 | 103.0 |
| F006 | RM units by product | explicit | 5*A+7*B+10*C | U | 29 | 2940000.0 |
| F007 | Consumed N per batch | derived | raw_units*quality/100 | U | 27 | 420000.0 |
| F008 | Consumed S per batch | derived | raw_units*(100-quality)/100 | U | 27 | 420000.0 |
| F009 | Clearance trigger | explicit | abs(new_quality-old_quality)>10 | bool | 28 | False |
| F010 | Total volume for one contract | explicit | quantity*duration | KU | 28 | 4000.0 |
| F011 | Simultaneous deliveries | derived | old_contract+new_contract | KU | 29 | 1500.0 |
| F012 | Spot volume | derived | max(0,required-opening-regular) | U | 29 | 600.0 |
| F013 | Spot unit price | explicit | highest_catalogue*1.5 | €/U | 29 | 1.836 |
| F014 | Supply termination fee indication | estimated | 0.2*remaining_units | € | 29 | 20000.0 |
| F015 | Normal supply invoice ex VAT | derived | quantity_KU*price | K€ | 28 | 1414.0 |
| F016 | Permanent workers at opening | explicit | prior+hires-retirements-layoffs | workers | 36 | 540.0 |
| F017 | Na | explicit | N*(1-pvr)-200 | FTE | 36 | 242.4 |
| F018 | Nn | explicit | 20*(M1+M2) | FTE | 36 | 260.0 |
| F019 | Seasonal gap | derived | max(0,Nn-Na) | FTE | 36 | 17.6 |
| F020 | Temporary unemployment | derived | max(0,Na-Nn) | FTE | 36 | 20.0 |
| F021 | Capacity added by new equipment | derived | 65000*M1_new+60000*M2_new | U/quarter | 33 | 125000.0 |
| F022 | Homogeneous original M1 operating capacity | derived | fleet_capacity*active/fleet | U/quarter | 30 | 583015.0 |
| F023 | RCi | explicit | TCi*(1-ta) | U/quarter | 36 | 542203.95 |
| F024 | Theoretical overtime ceiling | explicit | 1.3*TCi | U/quarter | 36 | 130000.0 |
| F025 | Maximum staff including overtime | explicit | (N*(1-pvr)-200)*(1-ta)*1.3 | FTE | 36 | 411.5436 |
| F026 | Absenteeism compensation need | derived | max(0,RPi-RCi) | U | 36 | 3000.0 |
| F027 | Capacity without maintenance | explicit | 0.95*capacity | U/quarter | 34 | 95000.0 |
| F028 | Maintenance invoice | explicit | unit_cost*(active_M1+active_M2) | € | 34 | 135000.0 |
| F029 | New machine price | derived | order_base*(1+inflation) | € | 33 | 280800.0 |
| F030 | Gain or loss on transfer | derived | proceeds-end_book_value | € | 34 | -61500.0 |
| F031 | MR fixed salary | explicit | TO_fixed*1.6 | €/month | 19 | 2091.712 |
| F032 | TO sales force gross wages | derived | 3*count*monthly_fixed+TO_exVAT*commission/100 | € | 18 | 188148.1865 |
| F033 | MR sales force gross wages | derived | count*(3*monthly_fixed+bonus) | € | 19 | 86400.0 |
| F034 | Additional sales hiring outlay | derived | hires*(hiring+training) | € | 19 | 10800.0 |
| F035 | Sales severance | derived | staff*indexed_severance | € | 19 | 80000.0 |
| F036 | Travel reimbursement | derived | people*km*rate | € | 20 | 136800.0 |
| F037 | Mission expenses | derived | people*allowance | € | 20 | 91200.0 |
| F038 | Worker hiring cost | derived | hires*unit_cost | € | 31 | 2000.0 |
| F039 | Retirement or worker severance allowance | explicit | workers*prior_salary/4 | € | 31 | 15000.0 |
| F040 | Seasonal wages | explicit | FTE*normal_wage*1.5 | € | 41 | 79200.0 |
| F041 | Temporary unemployment compensation | explicit | FTE*normal_wage*0.5 | € | 41 | 15000.0 |
| F042 | Strike cost | explicit | normal_cost_affected*0.5 | € | 42 | 5000.0 |
| F043 | Overtime gross cost including premiums | derived | normal_hour_cost*(1.2*min(ot_hours,0.10*normal_hours)+1.3*max(0,ot_hours-0.10*normal_hours)) | € | 42 | 250.0 |
| F044 | Social security | explicit | gross*rate/100 | € | 41 | 450.0 |
| F045 | Social effort | derived | payroll*(prior_pct+increment)/100 | € | 41 | 3000.0 |
| F046 | Paid vacation provision | explicit | payroll_incl_social*0.0825 | K€ | 60 | 402.6 |
| F047 | Personnel expense | derived | paid+allocation-release | K€ | 60 | 5105.0 |
| F048 | Survey F payroll reduction | explicit | 12+quarters_since | % | 75 | 13.0 |
| F049 | Survey bill, ACD and E | derived | (A+C+D+E)*index/100 | € | 75 | 65582.4 |
| F050 | MR price after chosen discount | derived | catalogue*(1-discount/100) | €/U | 20 | 20.832 |
| F051 | Distributor resale floor | derived | catalogue-discounts-rebates | €/U | 21 | 20.732 |
| F052 | Promotion cost | explicit | sold*promotion | € | 22 | 341092.2 |
| F053 | Recycled packaging royalty | explicit | sales_exVAT*0.02 | € | 23 | 2000.0 |
| F054 | Sales ex VAT | derived | regular-discounts+clearance+contract | K€ | 61 | 11576.0 |
| F055 | Other direct production costs | derived | units*(energy+packing+variable) | € | 57 | 846000.0 |
| F056 | Shipping | derived | TO_units*TO_rate+MR_units*MR_rate | € | 58 | 136436.88 |
| F057 | Industrial cost per unit | derived | material+labor+direct+depr+maintenance | €/U | 132 | 13.01 |
| F058 | Weighted average stock cost | explicit | 1000*value_KE/quantity | €/U | 68 | 12.8325215436 |
| F059 | Closing units | derived | opening+production+purchases-sales-clearance-contract_sales | U | 133 | 427040.0 |
| F060 | Material closing units | derived | opening+purchases-used | U | 135 | 4559090.0 |
| F061 | Margin / Market | derived | net_sales-product_cost-commercial | €/U | 132 | 4.97 |
| F062 | Operating result | derived | avg_margin-administration-style | €/U | 132 | 1.6 |
| F063 | Unit contribution | explicit | net_price-variable_cost | €/U | 72 | 6.0 |
| F064 | Break-even quantity | explicit | fixed_cost/unit_contribution | U | 72 | 30000.0 |
| F065 | Scenario differential | derived | vol_B*unit_B-fixed_B-(vol_A*unit_A-fixed_A) | € | 72 | 15000.0 |
| F066 | LT total ceiling | explicit | 0.40*equity | K€ | 48 | 10152.8 |
| F067 | LT headroom before rounding | derived | max(0,0.40*equity-outstanding) | K€ | 48 | 5252.8 |
| F068 | ST loan ceiling | explicit | 0.5*(finished+raw) | K€ | 50 | 8920.5 |
| F069 | Termination threshold | explicit | short_term+overdraft>capital_reserves | bool | 50 | False |
| F070 | Quarterly principal | explicit | amount/duration | K€ | 49 | 250.0 |
| F071 | Quarterly interest on principal | derived | principal*annual_rate/400 | K€ | 48 | 100.0 |
| F072 | Prepayment penalty | explicit | 0.01*outstanding*remaining | K€ | 49 | 90.0 |
| F073 | Overdraft annual rate | explicit | 2*ST_basic | %/year | 48 | 48.0 |
| F074 | Bank discount annual rate | explicit | 0.9*ST_basic | %/year | 49 | 21.6 |
| F075 | Maximum bills | derived | ceiling_pct*turnover/100 | K€ | 49 | 5000.0 |
| F076 | Immediate payment discount cost | derived | eligible_debt*discount/100 | K€ | 48 | 75.0 |
| F077 | R1 | explicit | 100*net_equity/liabilities | % | 50 | 67.0116429495 |
| F078 | R2 | explicit | 100*(opening+closing)/(2*net_sales) | % | 50 | 100.3757774706 |
| F079 | R3 absolute gap as worded | explicit | abs(actual-forecast) | K€ | 50 | 100.0 |
| F080 | R4 absolute gap as worded | explicit | abs(actual-forecast) | K€ | 51 | 100.0 |
| F081 | FIN007 points | explicit | score_R1+score_R2+score_R3+score_R4 | points | 51 | 7.0 |
| F082 | Adjusted ST or LT rate | explicit | basic*coefficient | %/year | 51 | 21.0 |
| F083 | Automatic short-term receipts trigger | explicit | ending_cash-400>200 | bool | 53 | True |
| F084 | Short-term receipts rate | explicit | 0.80*resale_ST | %/year | 53 | 16.0 |
| F085 | Assistance loan income | explicit | 1480000*0.02 | € | 63 | 29600.0 |
| F086 | Maximum new share count | explicit | prior_shares*0.20 | shares | 51 | 150000.0 |
| F087 | Issuing costs | explicit | 0.06*offered*price | € | 52 | 150000.0 |
| F088 | Gross issue receipt | explicit | subscribed*price | € | 52 | 2500000.0 |
| F089 | Increase in nominal capital | explicit | subscribed*20 | € | 52 | 2000000.0 |
| F090 | Share premium | explicit | subscribed*(price-20) | € | 52 | 500000.0 |
| F091 | Dividend ceiling, conditional reading | derived | 0.10*(base+prior_result) | K€ | 46 | 1025.0 |
| F092 | Dividend per share | explicit | amount_KE*1000/shares | €/share | 46 | 0.2666666667 |
| F093 | Single-quarter traded share ceiling | derived | 0.15*target_shares | shares | 54 | 112500.0 |
| F094 | Holding ceiling | derived | 0.30*target_shares | shares | 53 | 225000.0 |
| F095 | Portfolio revaluation | derived | held*closing_price-book_value | € | 54 | 2000.0 |
| F096 | Building depreciation | explicit | gross*0.0125 | K€ | 62 | 83.9875 |
| F097 | Other depreciable equipment | explicit | gross*0.05 | K€ | 62 | 270.0 |
| F098 | Corporate tax advance | derived | max(0,taxable_gain)*rate/100 | K€ | 61 | 34.0 |
| F099 | VAT on deliveries | explicit | net_exVAT*0.20 | K€ | 65 | 2315.2 |
| F100 | VAT from tax-inclusive payment | derived | eligible_paid*20/120 | K€ | 66 | 762.8333333333 |
| F101 | Operating result | derived | sales+closing_FG-opening_FG-expenses | K€ | 129 | 733.0 |
| F102 | Period result | derived | total_revenues-total_expenses | K€ | 129 | 254.0 |
| F103 | Operating working capital proxy | derived | RM+FG+receivables-operating_payables | K€ | 130 | 22025.0 |
| F104 | Operating cash flow, printed example | explicit | net+depr-change_receivables+change_payables-change_stocks | K€ | 83 | -381.0 |
| F105 | Period cash flow | explicit | operating+investment+financing | K€ | 83 | -930.0 |
| F106 | Closing liquid assets | explicit | initial+flow | K€ | 83 | -873.0 |
| F107 | Net cash after overdraft | derived | cash-overdraft | K€ | 130 | -702.0 |
| F108 | Cash bridge before new overdraft | derived | opening+collections-disbursements-receipts_bought | K€ | 131 | -703.0 |
| F109 | Production from sales and stock movement | explicit | sold+closing-opening | U | 61 | 420000.0 |
| F110 | Bad debts, tax-inclusive reading | derived | prior_sales_HT*1.20*0.01 | K€ | 60 | 115.944 |
| F111 | Vacation provision release outside fiscal year end | explicit | payroll_incl_social*pvr/100 | K€ | 67 | 35.0 |
| F112 | Year-end paid leave release illustration | explicit | allowance-advance | K€ | 67 | 178.0 |
| F113 | Paid leave rate from displayed sums | explicit | 100*release/payroll_incl_social | % | 67 | 3.6482885837 |
| F114 | Leave-adjusted personnel cost factor | derived | 1+0.0825-leave_pct/100 | factor | 67 | 1.0465 |
| F115 | Manufactured unit cost | derived | production_KE*1000/produced | €/U | 69 | 13.0142857143 |
| F116 | Average cost of available goods | derived | 1000*(initial_KE+production_KE)/(initial_U+production_U) | €/U | 69 | 12.8327857266 |
| F117 | Administrative expense per unit sold | explicit | 1000*administrative_KE/total_sold | €/U | 69 | 3.3661629308 |
| F118 | Production equipment depreciation | derived | M+M1+M2 | K€ | 62 | 397.0 |
| F119 | Capital plus reserves bridge | derived | prior_cap_res+prior_result-dividends | K€ | 64 | 25127.0 |
| F120 | Share capital before issue | derived | count*nominal | € | 52 | 15000000.0 |
| F121 | One-quarter stock return concept | derived | (sale+dividends+rights-purchase)/purchase | fraction | 46 | 0.0481481481 |
| F122 | Realized securities result | derived | proceeds-original_cost | € | 54 | 3000.0 |
| F123 | Total contribution | explicit | unit_contribution*units | € | 72 | 180000.0 |
| F124 | TO retail price indication incl. tax | estimated | 2*net_HT | €/U | 11 | 41.2 |
| F125 | MR retail price indication incl. tax | estimated | 1.5*net_HT | €/U | 11 | 31.245 |
| F126 | Demand / own and cross-price elasticities | unknown |  |  | 21 |  |
| F127 | Exact additional MR rebate and threshold | unknown |  |  | 21 |  |
| F128 | Exact launch-period response | unknown |  |  | 23 |  |
| F129 | Actual recycled packaging uplift | unknown |  |  | 23 |  |
| F130 | Substitution between channels | unknown |  |  | 24 |  |
| F131 | CSR score | unknown |  |  | 44 |  |
| F132 | R&D score and release of C | unknown |  |  | 44 |  |
| F133 | Cash discount acceptance | unknown |  |  | 48 |  |
| F134 | R3/R4 percentage normalization | unknown |  |  | 51 |  |
| F135 | Stock price formation | unknown |  |  | 54 |  |
| F136 | Strike incidence | unknown |  |  | 42 |  |
| F137 | Clearance price | unknown |  |  | 28 |  |
| F138 | Exact simulator rounding and compounding of discretion with indexation | unknown |  |  | 40 |  |
