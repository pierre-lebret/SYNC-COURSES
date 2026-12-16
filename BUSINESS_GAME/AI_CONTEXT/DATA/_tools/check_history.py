"""Arithmetic and cross-screen consistency checks on history.csv (QA only, nothing is written).

Usage: python check_history.py <history.csv>
"""
import csv
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8")
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
D = {}
for r in rows:
    key = (int(r["period"]), r["screen"], r["section"], r["item"], r["column"])
    assert key not in D, f"duplicate key {key}"
    D[key] = r["value"]
P = [-3, -2, -1, 0]
fails = []
n_checks = 0


def g(p, screen, section, item, column=""):
    v = D.get((p, screen, section, item, column))
    if v is None:
        return None
    try:
        return float(v)
    except ValueError:
        return v


def eq(label, a, b, tol=0.0):
    global n_checks
    n_checks += 1
    if a is None or b is None or abs(a - b) > tol + 1e-9:
        fails.append(f"{label}: {a} vs {b} (tol {tol})")


IS, EX, IN, BS, DB, CS = "Income Statement", "Expenses", "Incomes", "Balance Sheet", "Detail of Balance Sheet", "Cash situation"
OP, PP, ST, GI, MS, CO, SM, RM, SA, PD = ("Operating/Product", "Profit/Product", "Stocks", "General Infos", "Messages",
                                          "Competition", "Stock Market", "Raw Materials", "Studies + ABC", "Past decisions")
FIRMS = "Firms 1-5 (identical values)"

for p in P:
    t = f"P{p}"
    ch = lambda i: g(p, IS, "CHARGES", i)
    rv = lambda i: g(p, IS, "REVENUES", i)
    ex = lambda i: g(p, EX, "Detail of expenses", i)
    inc = lambda i: g(p, IN, "Detail of incomes", i)
    a = lambda i: g(p, BS, "ASSETS", i)
    li = lambda i: g(p, BS, "LIABILITIES", i)
    # income statement
    eq(f"{t} IS operating expenses sum", sum(ch(i) for i in ["Raw materials used", "External Purchases, FP", "Other expenses", "Taxes", "Personnel expenses", "Depreciation"]), ch("Expenses"), 2)
    eq(f"{t} IS total expenses", ch("Expenses") + ch("Financial expenses") + ch("Exceptional expenses") + (ch("Income tax or prov.") or 0), ch("Total expenses"), 2)
    eq(f"{t} IS inventory variation", rv("Closing inventory") - rv("-Opening inventory"), rv("+Inventory variation"), 1)
    eq(f"{t} IS revenues", rv("Sales, exclusive of tax") + rv("+Inventory variation"), rv("Revenues"), 2)
    eq(f"{t} IS total revenues", rv("Revenues") + rv("Financial revenues") + rv("Exceptional revenues") + (rv("Income tax refund") or 0), rv("Total revenues"), 2)
    eq(f"{t} IS result", rv("Total revenues") - ch("Total expenses"), ch("Profit period") - rv("Loss period"), 2)
    # expenses detail
    eq(f"{t} EX raw materials", ex("Purchases") + ex("-Inventory variation (CI-II)"), ex("RAW MATERIALS USED"), 1)
    eq(f"{t} EX other expenses", ex("Technical services purchases") + ex("Administrative services purchases") + ex("Transportation"), ex("OTHER EXPENSES"), 2)
    eq(f"{t} EX personnel", ex("Salaries") + ex("Health and pensions coverage") + ex("To paid vacation account") + ex("From paid vacation account"), ex("PERSONNEL EXPENSES"), 2)
    eq(f"{t} EX depreciation", ex("Equipment depreciation") + ex("Other depreciation"), ex("DEPRECIATION"), 2)
    eq(f"{t} EX exceptional", ex("Bad debts") + ex("Other operating expenses") + ex("New issue expenses") + ex("Sale of assets"), ex("EXCEPTIONAL EXPENSES"), 1)
    for d_item, is_item in [("EXPENSES", "Expenses"), ("RAW MATERIALS USED", "Raw materials used"), ("OTHER EXPENSES", "Other expenses"),
                            ("PERSONNEL EXPENSES", "Personnel expenses"), ("DEPRECIATION", "Depreciation"), ("EXCEPTIONAL EXPENSES", "Exceptional expenses")]:
        eq(f"{t} EX={IS} {d_item}", ex(d_item), ch(is_item))
    # incomes detail
    eq(f"{t} IN sales", inc("Regular sales") - inc("Discounts on sales") + inc("Clearance sales") + inc("Contract sales"), inc("SALES, EXCLUSIVE OF TAX"), 2)
    for d_item, is_item in [("REVENUES", "Revenues"), ("SALES, EXCLUSIVE OF TAX", "Sales, exclusive of tax"), ("FP INVENTORY VARIATION", "+Inventory variation"),
                            ("FP OPENING INVENTORY", "-Opening inventory"), ("FP CLOSING INVENTORY", "Closing inventory"),
                            ("FINANCIAL REVENUES", "Financial revenues"), ("EXCEPTIONAL REVENUES", "Exceptional revenues")]:
        eq(f"{t} IN=IS {d_item}", inc(d_item), rv(is_item))
    eq(f"{t} IN exceptional detail", inc("On regular operations") + inc("On financial operations - Operations on securities") + inc("On financial operations - New issue rights") + inc("On financial operations - Other financial operations"), inc("EXCEPTIONAL REVENUES"))
    # balance sheet
    eq(f"{t} BS fixed", a("Tangible assets") + a("Financial assets"), a("Fixed assets"), 1)
    eq(f"{t} BS circulating", a("Raw materials in stock.") + a("Finished goods in stock") + a("Accounts receivable") + a("Cash"), a("Circulating assets"), 2)
    eq(f"{t} BS total asset", a("Fixed assets") + a("Circulating assets"), a("TOTAL ASSET"), 2)
    eq(f"{t} BS equity", li("Cap + Reserves") + li("Net result"), li("Net equity"), 1)
    eq(f"{t} BS debts", li("Long term debt") + li("Short term debt") + li("Accounts payable, tax and social debts") + li("Overdraft"), li("Debts"), 2)
    eq(f"{t} BS total liabilities", li("Net equity") + li("Debts"), li("TOTAL LIABILITIES"), 2)
    eq(f"{t} BS balance", a("TOTAL ASSET"), li("TOTAL LIABILITIES"))
    eq(f"{t} BS net result = IS", li("Net result"), ch("Profit period") - rv("Loss period"))
    eq(f"{t} BS FG = IS closing inventory", a("Finished goods in stock"), rv("Closing inventory"))
    # detail of balance sheet
    nets = 0
    for it in ["Land", "Building", "Building, Material, Tools", "Other tangible assets"]:
        gross = g(p, DB, "TANGIBLE ASSETS", it, "Gross")
        dep = g(p, DB, "TANGIBLE ASSETS", it, "Depreciation Cumulated") or 0
        net = g(p, DB, "TANGIBLE ASSETS", it, "Net")
        eq(f"{t} DB {it} gross-dep=net", gross - dep, net)
        nets += net
    eq(f"{t} DB tangible nets = BS", nets, a("Tangible assets"), 2)
    eq(f"{t} DB financial", g(p, DB, "FINANCIAL ASSETS", "Holding securities") + g(p, DB, "FINANCIAL ASSETS", "Long-term loans"), a("Financial assets"))
    e = lambda i: g(p, DB, "EQUITY AND RESERVES", i)
    eq(f"{t} DB cap+reserves", e("Capital") + e("Share issuing premium") + e("Reserves"), li("Cap + Reserves"), 1)
    r_ = lambda i: g(p, DB, "RECEIVABLES", i)
    eq(f"{t} DB receivables", r_("Client receivables") + r_("Receivables on contract sales") + r_("Miscellaneous Debts (TVA)") + r_("Account on paid vacations"), a("Accounts receivable"), 1)
    d_ = lambda i: g(p, DB, "DEBTS", i)
    eq(f"{t} DB payables", d_("Supplier debts") + d_("Fiscal and social debts - VAT") + d_("Fiscal and social debts - Provision on paid vacations"), li("Accounts payable, tax and social debts"), 2)
    # cash
    cin = [float(v) for (pp, s, sec, it, c), v in D.items() if pp == p and s == CS and sec == "CASH IN" and it not in ("TOTAL Cash in", "Overdraft", "Net cash previous period T-1")]
    cout = [float(v) for (pp, s, sec, it, c), v in D.items() if pp == p and s == CS and sec == "CASH OUT" and it not in ("TOTAL Cash out", "Short term receipts purchased", "Net cash this period")]
    ci = lambda i: g(p, CS, "CASH IN", i)
    co = lambda i: g(p, CS, "CASH OUT", i)
    eq(f"{t} CS total in", sum(cin), ci("TOTAL Cash in"), 2)
    eq(f"{t} CS total out", sum(cout), co("TOTAL Cash out"), 2)
    eq(f"{t} CS roll", ci("Net cash previous period T-1") + ci("TOTAL Cash in") - co("TOTAL Cash out"), co("Net cash this period") - ci("Overdraft"), 2)
    eq(f"{t} CS cash = BS", co("Net cash this period"), a("Cash"))
    eq(f"{t} CS overdraft = BS", ci("Overdraft"), li("Overdraft"))
    eq(f"{t} CS personnel = salaries+health", co("Personnel"), ex("Salaries") + ex("Health and pensions coverage"), 2)
    eq(f"{t} CS tech+shipping", co("technical services + shipping"), ex("Technical services purchases") + ex("Transportation"), 2)
    eq(f"{t} CS adm external", co("Adm External + except. exp."), ex("Administrative services purchases"), 0)
    eq(f"{t} CS financial expenses = IS", co("Financial expenses"), ch("Financial expenses"))
    # operating / product
    o = lambda sec, i, c="TOTAL": g(p, OP, sec, i, c)
    eq(f"{t} OP production total", sum(o("Production costs", i) for i in ["Raw materials", "Direct labor", "Other direct costs", "Equipment depreciation", "Maintenance"]), o("Production costs", "Production costs"), 2)
    eq(f"{t} OP marketing total", sum(o("Marketing and selling", i) for i in ["Sales Promotion", "Sales Dept. salaries", "Other commercial expenses", "Advertising"]), o("Marketing and selling", "Marketing and selling"), 2)
    eq(f"{t} OP admin total", sum(o("Administrative costs", i) for i in ["Administrative salaries", "Taxes", "Style agency", "Storage costs", "Other administrative overhead expenses"]), o("Administrative costs", "Administrative costs"), 2)
    eq(f"{t} OP expenses", o("Production costs", "Production costs") + o("Marketing and selling", "Marketing and selling") + o("Administrative costs", "Administrative costs"), o("Administrative costs", "Expenses"), 2)
    eq(f"{t} OP expenses = IS", o("Administrative costs", "Expenses"), ch("Expenses"))
    eq(f"{t} OP RM = IS", o("Production costs", "Raw materials"), ch("Raw materials used"))
    eq(f"{t} OP taxes = IS", o("Administrative costs", "Taxes"), ch("Taxes"))
    eq(f"{t} OP equipment depreciation = EX", o("Production costs", "Equipment depreciation"), ex("Equipment depreciation"))
    for col in ("A-TO", "B-MR"):
        eq(f"{t} OP unit production {col}", sum(o("Production costs", i, col) for i in ["Raw materials", "Direct labor", "Other direct costs", "Equipment depreciation", "Maintenance"]), o("Production costs", "Production costs", col), 0.021)
        eq(f"{t} OP unit marketing {col}", sum(o("Marketing and selling", i, col) for i in ["Sales Promotion", "Sales Dept. salaries", "Other commercial expenses", "Advertising"]), o("Marketing and selling", "Marketing and selling", col), 0.021)
    # profit / product
    q = lambda sec, i, c="TOTAL": g(p, PP, sec, i, c)
    eq(f"{t} PP margin total", q("Market sales", "Sales / Market") - q("Market sales", "-Product costs") - q("Market sales", "-Marketing and selling"), q("Market sales", "Margin / Market"), 2)
    eq(f"{t} PP operating result total", q("Operating result", "Average Margin") - q("Operating result", "-Administ. Expenses") - q("Operating result", "-Style"), q("Operating result", "Operating Result"), 2)
    eq(f"{t} PP KE split", q("Operating result", "Operating Res.(KE)", "A-TO") + q("Operating result", "Operating Res.(KE)", "B-MR"), q("Operating result", "Operating Res.(KE)"), 1)
    eq(f"{t} PP sales = IS", q("Market sales", "Sales / Market"), rv("Sales, exclusive of tax"))
    eq(f"{t} PP marketing = OP", q("Market sales", "-Marketing and selling"), o("Marketing and selling", "Marketing and selling"))
    eq(f"{t} PP admin = OP", q("Operating result", "-Administ. Expenses"), o("Administrative costs", "Administrative costs"))
    for col in ("A-TO", "B-MR"):
        eq(f"{t} PP unit margin {col}", q("Market sales", "Sales / Market", col) - q("Market sales", "-Product costs", col) - q("Market sales", "-Marketing and selling", col), q("Market sales", "Margin / Market", col), 0.021)
        eq(f"{t} PP unit operating result {col}", q("Operating result", "Average Margin", col) - q("Operating result", "-Administ. Expenses", col), q("Operating result", "Operating Result", col), 0.021)
        eq(f"{t} PP unit marketing = OP {col}", q("Market sales", "-Marketing and selling", col), o("Marketing and selling", "Marketing and selling", col))
    # stocks
    s_ = lambda i, c: g(p, ST, "Finished goods", i, c)
    for col in ("A-TO", "B-MR", "TOTAL"):
        eq(f"{t} ST units roll {col}", s_("Initial Stock (U)", col) + s_("Production (U)", col) - s_("Sales (U)", col), s_("Final Stock (U)", col))
        eq(f"{t} ST value roll {col}", s_("Initial Stock (KE)", col) + s_("Production (KE)", col) - s_("Sales (KE)", col), s_("Final Stock (KE)", col), 2)
    for it in ["Initial Stock (U)", "Production (U)", "Sales (U)", "Final Stock (U)"]:
        eq(f"{t} ST total {it}", s_(it, "A-TO") + s_(it, "B-MR"), s_(it, "TOTAL"))
    for it in ["Initial Stock (KE)", "Production (KE)", "Sales (KE)", "Final Stock (KE)"]:
        eq(f"{t} ST total {it}", s_(it, "A-TO") + s_(it, "B-MR"), s_(it, "TOTAL"), 2)
    eq(f"{t} ST final value = BS FG", s_("Final Stock (KE)", "TOTAL"), a("Finished goods in stock"))
    eq(f"{t} ST production value = OP", s_("Production (KE)", "TOTAL"), o("Production costs", "Production costs"))
    eq(f"{t} ST sales value = PP product costs", s_("Sales (KE)", "TOTAL"), q("Market sales", "-Product costs"))
    eq(f"{t} ST A sales = Competition", s_("Sales (U)", "A-TO"), g(p, CO, "A", "TO Sales", FIRMS))
    eq(f"{t} ST B sales = Competition", s_("Sales (U)", "B-MR"), g(p, CO, "B", "MR Sales", FIRMS))
    sales_value = s_("Sales (U)", "A-TO") * g(p, CO, "A", "TO Price", FIRMS) + s_("Sales (U)", "B-MR") * g(p, CO, "B", "MR Net price", FIRMS)
    eq(f"{t} units x price = IS sales", sales_value / 1000, rv("Sales, exclusive of tax"), 2)
    eq(f"{t} PP unit price A = Competition", q("Market sales", "Sales / Market", "A-TO"), g(p, CO, "A", "TO Price", FIRMS))
    eq(f"{t} PP unit price B = Competition", q("Market sales", "Sales / Market", "B-MR"), g(p, CO, "B", "MR Net price", FIRMS))
    # raw materials
    m = lambda i, c: g(p, RM, "Inventory", i, c)
    for col, tol in (("N UNITS", 0), ("S UNITS", 0), ("N VALUE", 2), ("S VALUE", 2)):
        eq(f"{t} RM roll {col}", m("Initial inventory", col) + m("Purchases", col) - m("RM Used", col), m("Final Inventory", col), tol)
    eq(f"{t} RM used value = IS", m("RM Used", "N VALUE") + m("RM Used", "S VALUE"), ch("Raw materials used"), 2)
    eq(f"{t} RM stock value = BS", m("Final Inventory", "N VALUE") + m("Final Inventory", "S VALUE"), a("Raw materials in stock."), 2)
    eq(f"{t} RM purchases value = EX", m("Purchases", "N VALUE") + m("Purchases", "S VALUE"), ex("Purchases"), 1)
    eq(f"{t} RM units used = 5A+7B produced", m("RM Used", "N UNITS") + m("RM Used", "S UNITS"), 5 * s_("Production (U)", "A-TO") + 7 * s_("Production (U)", "B-MR"))
    # price grid: row k+1 is row k shifted by one column
    cols = ["Less than 1000", "1000 to 1500", "1500 to 2000", "2000 to 2500", "2500 to 3000", "morethan 3000"]
    sec = "Price (ex VAT) at end of period for raw materials/ applicable next period"
    for mat in "NS":
        for k in (1, 2, 3):
            for j in range(5):
                eq(f"{t} grid {mat} row{k+1} col{j} = row{k} col{j+1}", g(p, RM, sec, f"{mat}: {k+1} Period(s)", cols[j] + " (KU/Per.)"), g(p, RM, sec, f"{mat}: {k} Period(s)", cols[j + 1] + " (KU/Per.)"))
        for k in (1, 2, 3, 4):
            vals = [g(p, RM, sec, f"{mat}: {k} Period(s)", c + " (KU/Per.)") for c in cols]
            n_checks += 1
            if vals != sorted(vals, reverse=True):
                fails.append(f"{t} grid {mat} row{k} not decreasing: {vals}")
            if k == 1:   # constant step of 2.5 % of the first cell
                for j, v in enumerate(vals):
                    eq(f"{t} grid {mat} row1 col{j} = base x (1-0.025j)", v, vals[0] * (1 - 0.025 * j), 0.0011)
    # general infos, messages, studies
    gi = lambda sec, i: g(p, GI, sec, i)
    eq(f"{t} GI capacity per chain", gi("Workers and capacity", "M1 - capacity of chains operating") / gi("Workers and capacity", "M1 - With N Chains operating"), gi("Workers and capacity", "Max. Theoretical Cap./for M1 - capacity of chains (per period)") / gi("Workers and capacity", "Max. Theoretical Cap./for M1 - Chains (per period)"), 0.5)
    eq(f"{t} GI share price = SM", gi("Finance", "Share price (E)"), g(p, SM, "Listing (F1 to F5, identical values)", "Price T"))
    eq(f"{t} GI dividend/share = SM", gi("Finance", "Dividend per share (E)"), g(p, SM, "Listing (F1 to F5, identical values)", "Dividend Distributed"))
    eq(f"{t} GI dividend/share = dividends/750000", gi("Finance", "Dividend per share (E)"), co("Dividends") * 1000 / 750000, 0.006)
    eq(f"{t} GI ST capacity = MS", gi("Finance", "ST Loan Capacity (T+1) (KE)"), g(p, MS, "Loan capacities", "ST Loan Capacity in T+1 (KE)"))
    eq(f"{t} GI LT capacity = MS", gi("Finance", "LT Loan Capacity (T+2) (KE)"), g(p, MS, "Loan capacities", "Loan Capacity in T+1 to be received in T+2"))
    eq(f"{t} GI ST capacity = 50% stocks", gi("Finance", "ST Loan Capacity (T+1) (KE)"), (a("Raw materials in stock.") + a("Finished goods in stock")) / 2, 1)
    eq(f"{t} GI LT capacity = 40% equity - LT debt", gi("Finance", "LT Loan Capacity (T+2) (KE)"), 0.4 * li("Net equity") - li("Long term debt") - gi("Finance", "LT Loan to be received on T+1"), 2)
    eq(f"{t} GI workers = Studies", gi("Workers and capacity", "Number of workers end of period"), g(p, SA, "FREE STUDIES (Firms 1 to 5, identical values)", "Number of workers"))
    eq(f"{t} GI TO wage = Studies", gi("Social indexes", "Aver. wage of TO salesforce (E)"), g(p, SA, "FEE PAYING STUDIES A/B/C (Firms 1 to 5, identical values)", "TO Salesforce Wage"))
    eq(f"{t} GI MR wage = Studies", gi("Social indexes", "Aver. wage of MR salesforce (E)"), g(p, SA, "FEE PAYING STUDIES A/B/C (Firms 1 to 5, identical values)", "MR Salesforce Wage"))
    eq(f"{t} GI worker wage = 919.05 x wage index", g(p, SA, "FREE STUDIES (Firms 1 to 5, identical values)", "Av. Wage of workers (excluding overtime)"), 919.05 * gi("Indexes", "Wage index of the cpy end of period") / 100, 1)
    eq(f"{t} MS ratio equity/liabilities", g(p, MS, "Management ratios (in percentages)", "Net equity / Total Liabilities"), 100 * li("Net equity") / li("TOTAL LIABILITIES"), 0.02)
    eq(f"{t} MS ratio FG stocks", g(p, MS, "Management ratios (in percentages)", "Stocks of finished products"), 100 * (rv("-Opening inventory") + rv("Closing inventory")) / 2 / rv("Sales, exclusive of tax"), 0.02)
    eq(f"{t} SFC = result + depreciation (+net loss on asset sale)", gi("Finance", "S.F.C. (KE)"), li("Net result") + ch("Depreciation") + ex("Sale of assets") - inc("On financial operations - Other financial operations"), 2)
    # past decisions vs screens
    pd = lambda label: g(p, PD, "ENTERING DECISIONS OF FIRM X", label)
    eq(f"{t} PD price A = Competition", pd("11 Selling price A TO"), g(p, CO, "A", "TO Price", FIRMS))
    eq(f"{t} PD promo A = Competition", pd("12 Promotion A TO"), g(p, CO, "A", "TO Promotion", FIRMS))
    eq(f"{t} PD production A = Stocks", pd("13 Production A TO") * 1000, s_("Production (U)", "A-TO"))
    eq(f"{t} PD production B = Stocks", pd("44 Production B MR") * 1000, s_("Production (U)", "B-MR"))
    eq(f"{t} PD B list price x (1-rebate) = net price", pd("41 Price list B MR") * (1 - pd("42 Rebate B MR") / 100 - 0.01 * (s_("Sales (U)", "B-MR") // 100000)), g(p, CO, "B", "MR Net price", FIRMS), 0.006)
    eq(f"{t} discounts on sales = B units x list price x total rebate", inc("Discounts on sales"), s_("Sales (U)", "B-MR") * pd("41 Price list B MR") * (pd("42 Rebate B MR") / 100 + 0.01 * (s_("Sales (U)", "B-MR") // 100000)) / 1000, 1)
    eq(f"{t} PD promo B = Competition", pd("43 Promotion B MR"), g(p, CO, "B", "MR Promotion", FIRMS))
    eq(f"{t} PD M1 operational = GI", pd("89 Machines M1 Operational"), gi("Workers and capacity", "M1 - With N Chains operating"))
    eq(f"{t} PD dividends = cash out", pd("105 Dividends"), co("Dividends"))
    eq(f"{t} PD advertising TO = Studies = OP", pd("78 Advertising TO"), g(p, SA, "FEE PAYING STUDIES A/B/C (Firms 1 to 5, identical values)", "Advertising TO"))
    eq(f"{t} PD advertising = OP total", pd("78 Advertising TO") + pd("79 Advertising MR"), o("Marketing and selling", "Advertising"))
    eq(f"{t} PD MR reps = Studies", pd("75 Number of Sales representatives MR"), g(p, SA, "FEE PAYING STUDIES A/B/C (Firms 1 to 5, identical values)", "MR Salesforce Nb"))
    eq(f"{t} PD TO reps = Studies", pd("71 Number of Sales representatives TO"), g(p, SA, "FEE PAYING STUDIES A/B/C (Firms 1 to 5, identical values)", "TO Salesforce Nb"))
    eq(f"{t} PD quality B = Stocks", pd("45 Quality B MR"), s_("Production Quality", "B-MR"))
    eq(f"{t} PD LT loan = Messages requested", pd("97 Long term Loan"), g(p, MS, "Loan capacities", "LT Loan requested in T to be received in T+1"))
    eq(f"{t} PD N order x1000 (contract in force) vs RM purchases", 3000000, m("Purchases", "N UNITS"))

# continuity between periods
for p in (-3, -2, -1):
    n, t = p + 1, f"P{p}->P{p + 1}"
    eq(f"{t} FG closing/opening", g(p, IS, "REVENUES", "Closing inventory"), g(n, IS, "REVENUES", "-Opening inventory"))
    eq(f"{t} cash", g(p, CS, "CASH OUT", "Net cash this period"), g(n, CS, "CASH IN", "Net cash previous period T-1"))
    eq(f"{t} VAT debt -> VAT paid", g(p, DB, "DEBTS", "Fiscal and social debts - VAT"), g(n, CS, "CASH OUT", "VAT on sales T-1"))
    eq(f"{t} supplier debts -> RM paid", g(p, DB, "DEBTS", "Supplier debts"), g(n, CS, "CASH OUT", "Raw materials purchased, TI"))
    eq(f"{t} share price", g(p, SM, "Listing (F1 to F5, identical values)", "Price T"), g(n, SM, "Listing (F1 to F5, identical values)", "Stock T-1"))
    eq(f"{t} reserves", g(p, DB, "EQUITY AND RESERVES", "Reserves") + g(p, BS, "LIABILITIES", "Net result") - g(n, CS, "CASH OUT", "Dividends"), g(n, DB, "EQUITY AND RESERVES", "Reserves"), 2)
    eq(f"{t} LT debt", g(p, BS, "LIABILITIES", "Long term debt") + g(n, CS, "CASH IN", "BORROWINGS, ST (T)+ LT (T-1)") - g(n, CS, "CASH OUT", "Loans repayments"), g(n, BS, "LIABILITIES", "Long term debt"), 1)
    eq(f"{t} cumulated building depreciation +84", g(p, DB, "TANGIBLE ASSETS", "Building", "Depreciation Cumulated") + 84, g(n, DB, "TANGIBLE ASSETS", "Building", "Depreciation Cumulated"), 1)
    for col in ("A-TO", "B-MR", "TOTAL"):
        eq(f"{t} FG units {col}", g(p, ST, "Finished goods", "Final Stock (U)", col), g(n, ST, "Finished goods", "Initial Stock (U)", col))
        eq(f"{t} FG value {col}", g(p, ST, "Finished goods", "Final Stock (KE)", col), g(n, ST, "Finished goods", "Initial Stock (KE)", col))
    for col in ("N UNITS", "S UNITS", "N VALUE", "S VALUE"):
        eq(f"{t} RM {col}", g(p, RM, "Inventory", "Final Inventory", col), g(n, RM, "Inventory", "Initial inventory", col))

# figures quoted in the manual text
txt = [
    ("§6.5.1 direct labour P0 3224", g(0, OP, "Production costs", "Direct labor", "TOTAL"), 3224),
    ("§6.5.1 sales dept salaries P0 561", g(0, OP, "Marketing and selling", "Sales Dept. salaries", "TOTAL"), 561),
    ("§6.5.1 admin salaries P0 1320", g(0, OP, "Administrative costs", "Administrative salaries", "TOTAL"), 1320),
    ("§6.5.1 personnel P0 5104", g(0, IS, "CHARGES", "Personnel expenses"), 5104),
    ("§6.5.1 wages P0 3365", g(0, EX, "Detail of expenses", "Salaries"), 3365),
    ("§6.5.1 welfare P0 1514", g(0, EX, "Detail of expenses", "Health and pensions coverage"), 1514),
    ("§6.5.1 allocation PV P0 403", g(0, EX, "Detail of expenses", "To paid vacation account"), 403),
    ("§6.5.1 recovery PV P0 -178", g(0, EX, "Detail of expenses", "From paid vacation account"), -178),
    ("§6.5.1 advance PV end P-1 225", g(-1, DB, "RECEIVABLES", "Account on paid vacations"), 225),
    ("§6.5.2.3 unit production cost A P0 13.01", g(0, OP, "Production costs", "Production costs", "A-TO"), 13.01),
    ("§6.5.2.3 unit production cost B P0 14.28", g(0, OP, "Production costs", "Production costs", "B-MR"), 14.28),
    ("§6.5.2.3 production A P0 5466", g(0, ST, "Finished goods", "Production (KE)", "A-TO"), 5466),
    ("§6.5.2.3 production B P0 1714", g(0, ST, "Finished goods", "Production (KE)", "B-MR"), 1714),
    ("§6.5.2.3 production P0 7180", g(0, ST, "Finished goods", "Production (KE)", "TOTAL"), 7180),
    ("§6.5.2.3 opening stock A P0 474194", g(0, ST, "Finished goods", "Initial Stock (U)", "A-TO"), 474194),
    ("§6.5.2.3 opening value A P0 6009", g(0, ST, "Finished goods", "Initial Stock (KE)", "A-TO"), 6009),
    ("§6.5.2.3 unit cost sold A P0 12.83", g(0, PP, "Market sales", "-Product costs", "A-TO"), 12.83),
    ("§6.5.2.3 commercial costs P0 1650", g(0, OP, "Marketing and selling", "Marketing and selling", "TOTAL"), 1650),
    ("§6.5.2.3 units sold A P0 467154", g(0, ST, "Finished goods", "Sales (U)", "A-TO"), 467154),
    ("§6.5.2.3 units sold B P0 93722", g(0, ST, "Finished goods", "Sales (U)", "B-MR"), 93722),
    ("§6.5.2.3 admin per unit P0 3.37", g(0, PP, "Operating result", "-Administ. Expenses", "A-TO"), 3.37),
    ("§2.5 B sales P-2 19743", g(-2, ST, "Finished goods", "Sales (U)", "B-MR"), 19743),
    ("§2.5 B sales P-1 106854", g(-1, ST, "Finished goods", "Sales (U)", "B-MR"), 106854),
    ("§1.2.2.1 A sales P-3 ~568K", round(g(-3, ST, "Finished goods", "Sales (U)", "A-TO") / 1000), 568),
    ("§1.2.2.1 A sales P-2 ~506K", round(g(-2, ST, "Finished goods", "Sales (U)", "A-TO") / 1000), 506),
    ("§1.2.2.1 A sales P-1 ~385K", round(g(-1, ST, "Finished goods", "Sales (U)", "A-TO") / 1000), 385),
    ("§1.2.2.1 A sales P0 ~467K", round(g(0, ST, "Finished goods", "Sales (U)", "A-TO") / 1000), 467),
    ("§3.3.1 capacity P0 617310", g(0, GI, "Workers and capacity", "Max. Theoretical Cap./for M1 - capacity of chains (per period)"), 617310),
    ("§6.5.2.4 technical services P-3 1070", g(-3, EX, "Detail of expenses", "Technical services purchases"), 1070),
    ("§6.5.2.4 admin services P-3 829", g(-3, EX, "Detail of expenses", "Administrative services purchases"), 829),
    ("§6.5.2.4 transport P-3 297", g(-3, EX, "Detail of expenses", "Transportation"), 297),
    ("§6.5.2.4 other expenses P-3 2196", g(-3, IS, "CHARGES", "Other expenses"), 2196),
    ("§6.5.2.5 other commercial P-3 364", g(-3, OP, "Marketing and selling", "Other commercial expenses", "TOTAL"), 364),
    ("§6.5.2.6 other direct costs P-3 846", g(-3, OP, "Production costs", "Other direct costs", "TOTAL"), 846),
    ("§6.2.1.4.3 supplier debts P-3 2880", g(-3, DB, "DEBTS", "Supplier debts"), 2880),
    ("§6.2.1.4.3 RM paid P-3 2940", g(-3, CS, "CASH OUT", "Raw materials purchased, TI"), 2940),
    ("§6.1.2.3.3 tax refund P0 18", g(0, IS, "REVENUES", "Income tax refund"), 18),
    ("§1.6.2 N price P0 1.22 (grid 1.224)", round(g(0, RM, "Price (ex VAT) at end of period for raw materials/ applicable next period", "N: 1 Period(s)", "Less than 1000 (KU/Per.)"), 2), 1.22),
    ("§1.6.2 N price P-1 1.09", round(g(-1, RM, "Price (ex VAT) at end of period for raw materials/ applicable next period", "N: 1 Period(s)", "Less than 1000 (KU/Per.)"), 2), 1.09),
    ("§1.6.2 N price P-2 1.24", round(g(-2, RM, "Price (ex VAT) at end of period for raw materials/ applicable next period", "N: 1 Period(s)", "Less than 1000 (KU/Per.)") + 1e-9, 2), 1.24),
    ("§1.6.2 N price P-3 1.28", round(g(-3, RM, "Price (ex VAT) at end of period for raw materials/ applicable next period", "N: 1 Period(s)", "Less than 1000 (KU/Per.)"), 2), 1.28),
    ("§1.6.2 S price P0 1.02", round(g(0, RM, "Price (ex VAT) at end of period for raw materials/ applicable next period", "S: 1 Period(s)", "Less than 1000 (KU/Per.)"), 2), 1.02),
    ("§1.6.2 S price P-1 0.93", round(g(-1, RM, "Price (ex VAT) at end of period for raw materials/ applicable next period", "S: 1 Period(s)", "Less than 1000 (KU/Per.)"), 2), 0.93),
    ("§1.6.2 S price P-2 0.87", round(g(-2, RM, "Price (ex VAT) at end of period for raw materials/ applicable next period", "S: 1 Period(s)", "Less than 1000 (KU/Per.)"), 2), 0.87),
    ("§1.6.2 S price P-3 0.83", round(g(-3, RM, "Price (ex VAT) at end of period for raw materials/ applicable next period", "S: 1 Period(s)", "Less than 1000 (KU/Per.)"), 2), 0.83),
    ("Appendix 3 debts 11076", g(0, BS, "ASSETS", "Accounts receivable"), 11076),
    ("Appendix 3 debts P-1 10973", g(-1, BS, "ASSETS", "Accounts receivable"), 10973),
    ("Appendix 3 payables 6892", g(0, BS, "LIABILITIES", "Accounts payable, tax and social debts"), 6892),
    ("Appendix 3 payables P-1 6510", g(-1, BS, "LIABILITIES", "Accounts payable, tax and social debts"), 6510),
    ("Appendix 3 depreciation 534", g(0, IS, "CHARGES", "Depreciation"), 534),
    ("Appendix 1 units sold 568487", g(-3, "Appendix 1", "Marketing (in period -3, A TO only)", "Number of units sold, product A TO"), g(-3, ST, "Finished goods", "Sales (U)", "A-TO")),
    ("Appendix 1 maintenance 135000", g(-3, "Appendix 1", "External technical services", "Maintenance expenses, made by the firm") / 1000, g(-3, OP, "Production costs", "Maintenance", "TOTAL")),
    ("Appendix 1 capacity 685900", g(-3, "Appendix 1", "Production - Machines", "Production capacity M1 beginning period -3"), g(-3, GI, "Workers and capacity", "Max. Theoretical Cap./for M1 - capacity of chains (per period)")),
    ("Appendix 1 production 470000", g(-3, "Appendix 1", "Production - Machines", "Production (product A TO)"), g(-3, ST, "Finished goods", "Production (U)", "A-TO")),
    ("Appendix 1 promotion costs 341", round(g(-3, "Appendix 1", "External administrative services", "Promotion costs") / 1000), g(-3, OP, "Marketing and selling", "Sales Promotion", "TOTAL")),
]
for label, a_, b_ in txt:
    eq("text: " + label, a_, b_, 1e-6)

by_screen = defaultdict(int)
for r in rows:
    by_screen[r["screen"]] += 1
print("rows:", len(rows), dict(by_screen))
print(f"checks run: {n_checks} | failed: {len(fails)}")
for f in fails:
    print("  FAIL", f)
sys.exit(1 if fails else 0)
