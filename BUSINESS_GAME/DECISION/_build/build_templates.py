"""Create blank decision templates from the two P1 screenshots.

Requires openpyxl. Refuses to overwrite any existing deliverable.
Run from any directory: python DECISION/_build/build_templates.py

Note of 16 December 2026, evening: the deliverables were completed by hand after generation.
- The export of the game holds 82 lines, 17 more than the 65 of the entry screen of P1 transcribed below
  (PRODUCT C 051-066, "Apply for EcoCert Label (Y/N)", 109, 110, 136-138; AI_CONTEXT/GAME_LOG/RULE_UPDATES.md U34).
  They were added to TEMPLATE_DECISION.md and to P2..P8/DECISIONS.md in a section of their own.
- README.md was rewritten, P1/DECISIONS.md moved to JOUR_1_TEST/DECISION_TEST/DE1/, and the P1 tab of the workbook
  holds the values entered in the game.
Do not run this script again without porting these changes: it would recreate the 65-line version.
"""

from collections import Counter
from pathlib import Path
import csv
import io

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.pagebreak import Break


ROOT = Path(__file__).resolve().parents[1]

# Verbatim screen labels and history. No future decision is prefilled.
# kind: i = integer display; d = two decimals; t = text; b = YES/NO input.
DATA = """section|code|label|kind|P-3|P-2|P-1|P0
PRODUCT A|011|A TO Cat. Price (€/Unity)|d|17.90|18.00|19.60|20.60
PRODUCT A|012|Promotion (€/Unity)|d|0.60|0.40|0.40|0.30
PRODUCT A|013|Production (KU)|i|470|200|250|420
PRODUCT A|014|Produced Quality (%)|i|100|100|100|100
PRODUCT A|015|Recycled Packaging (Y/N)|b|-N-|-N-|-N-|-N-
PRODUCT A|021|A MR Cat. Price (€/Unity)|d|0.00|0.00|0.00|0.00
PRODUCT A|022|Rebate MR (%)|d|0.00|0.00|0.00|0.00
PRODUCT A|023|Promotion (€/Unity)|d|0.00|0.00|0.00|0.00
PRODUCT A|024|Production (KU)|i|0|0|0|0
PRODUCT A|025|Produced Quality (%)|i|0|0|0|0
PRODUCT A|026|Recycled Packaging (Y/N)|b|-N-|-N-|-N-|-N-
PRODUCT B|031|B TO Cat. Price (€/Unity)|d|0.00|0.00|0.00|0.00
PRODUCT B|032|Promotion (€/Unity)|d|0.00|0.00|0.00|0.00
PRODUCT B|033|Production (KU)|i|0|0|0|0
PRODUCT B|034|Produced Quality (%)|i|0|0|0|0
PRODUCT B|035|Recycled Packaging (Y/N)|b|-N-|-N-|-N-|-N-
PRODUCT B|041|B MR Cat. Price (€/Unity)|d|0.00|20.00|21.40|22.40
PRODUCT B|042|Rebate MR (%)|d|0.00|6.00|6.50|7.00
PRODUCT B|043|Promotion (€/Unity)|d|0.00|0.60|0.40|0.80
PRODUCT B|044|Production (KU)|i|0|375|160|120
PRODUCT B|045|Produced Quality (%)|i|0|50|50|50
PRODUCT B|046|Recycled Packaging (Y/N)|b|-N-|-N-|-N-|-N-
MARKETING|071|Nb. of Salesmen T.O.|i|35|35|35|35
MARKETING|072|Commission (% Sales)|d|0.50|0.50|0.50|0.50
MARKETING|073|Coded Studies (A..D) or N|t|ABC|ABC|ABC|ABC
MARKETING|074|Coded Studies (E..H) or N|t|N|N|N|N
MARKETING|075|Nb. of Salesmen M.R.|i|0|6|12|12
MARKETING|076|Quarterly bonus (€/Salesm.)|i|0|600|600|600
MARKETING|078|Advertising TO (K€)|i|200|400|400|400
MARKETING|079|Advertising MR (K€)|i|0|0|0|0
SUPPLY & MAINTENANCE|080|Raw Mat. N order (KU/per)|i|3000|0|0|0
SUPPLY & MAINTENANCE|081|Contract Duration 1 to 4|i|4|0|0|0
SUPPLY & MAINTENANCE|082|Raw Mat. S order (KU/per)|i|0|2000|0|0
SUPPLY & MAINTENANCE|083|Contract Duration 1 to 4|i|0|4|0|0
SUPPLY & MAINTENANCE|086|Maintenance (Y/N)|b|YES|YES|YES|YES
PRODUCTION|089|Nb of active Mach. M1 (U)|i|15|18|13|17
PRODUCTION|090|Nb of active Mach. M2 (U)|i|0|0|0|0
PRODUCTION|091|Old Machines M1 sold (U)|i|0|0|2|0
PRODUCTION|092|Machines M1 to buy (U)|i|0|0|0|0
PRODUCTION|093|Machines M2 to buy (U)|i|0|0|0|0
PRODUCTION||Recondition original M1|b|-N-|-N-|-N-|-N-
PRODUCTION|094|Hiring/Dism. workers (U)|i|0|0|0|0
PRODUCTION|095|Variat. Purch. Power (%)|d|0.00|0.00|1.00|2.00
CSR|087|Recycling Budget (K€)|i|0|0|0|0
CSR|088|Adapted facilities (K€)|i|0|0|0|0
CSR|096|Research and Develop. (K€)|i|0|0|0|0
FINANCES & STK MKT|097|Long Term Loan (K€)|i|2000|0|0|0
FINANCES & STK MKT|098|Nb of quarters 2 to 8|i|8|0|0|0
FINANCES & STK MKT|101|Social Effort (%)|d|0.00|0.00|0.00|0.00
FINANCES & STK MKT|102|Short Term Loan (K€)|i|0|0|0|0
FINANCES & STK MKT|103|Invoic.Fact.To BanK (K€)|i|0|0|0|0
FINANCES & STK MKT|104|Commercial Discount (%)|d|3.00|0.00|4.50|7.50
FINANCES & STK MKT|105|Dividends (K€)|i|300|400|400|200
FINANCES & STK MKT|106|Early repay./LT Loan(Y/N)|b|-N-|-N-|-N-|-N-
FINANCES & STK MKT|107|Nb new shares issued (KU)|i|0|0|0|0
FINANCES & STK MKT|108|Offered Price N.S. (€)|d|0.00|0.00|0.00|0.00
FORECASTS|121|Sales Forecast (WT) (K€)|i|0|0|0|0
FORECASTS|122|Result Forecast (K€)|i|0|0|0|0
FORECASTS|123|Cash In Forecast (K€)|i|0|0|0|0
FORECASTS|124|Cash Out Forecast (K€)|i|0|0|0|0
PURCHASE OR SALE OF STOCKS|131|Purch/Sale Shares F1 (Nb)|i|0|0|0|0
PURCHASE OR SALE OF STOCKS|132|Purch/Sale Shares F2 (Nb)|i|0|0|0|0
PURCHASE OR SALE OF STOCKS|133|Purch/Sale Shares F3 (Nb)|i|0|0|0|0
PURCHASE OR SALE OF STOCKS|134|Purch/Sale Shares F4 (Nb)|i|0|0|0|0
PURCHASE OR SALE OF STOCKS|135|Purch/Sale Shares F5 (Nb)|i|0|0|0|0
"""

FIELDS = list(csv.DictReader(io.StringIO(DATA), delimiter="|"))
PERIODS = [f"P{i}" for i in range(1, 9)]
HISTORY = ["P-3", "P-2", "P-1", "P0"]
assert len(FIELDS) == 65
assert len({f["code"] for f in FIELDS}) == 65
assert list(Counter(f["section"] for f in FIELDS).values()) == [11, 11, 8, 5, 8, 3, 10, 4, 5]

NAVY, TEAL, LIGHT, INPUT, INK = "17324D", "087E8B", "EEF2F6", "FFF2CC", "203449"
LINE = Side(style="hair", color="CBD5DF")


def numeric(value, kind):
    return int(value) if kind == "i" else float(value) if kind == "d" else value


def number_format(kind):
    return "#,##0.00" if kind == "d" else "#,##0" if kind == "i" else "@"


def merged(ws, row, end, value, fill=None, size=11, color=INK):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=end)
    cell = ws.cell(row, 1, value)
    cell.font = Font(name="Calibri", size=size, bold=bool(fill), color=color)
    cell.alignment = Alignment(vertical="center", wrap_text=True)
    if fill:
        for col in range(1, end + 1):
            ws.cell(row, col).fill = PatternFill("solid", fgColor=fill)


def style_table(ws, columns):
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = "C8"
    ws.column_dimensions["A"].width = 9
    ws.column_dimensions["B"].width = 43
    for col in range(3, columns + 1):
        ws.column_dimensions[chr(64 + col)].width = 12
    ws.print_title_rows = "1:7"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 2
    ws.page_margins.left = ws.page_margins.right = 0.25
    ws.page_margins.top = ws.page_margins.bottom = 0.35
    ws.oddFooter.left.text = "MIRAGE • Firm 5"
    ws.oddFooter.right.text = "Page &P / &N"
    ws.sheet_properties.outlinePr.summaryRight = False


def header(ws, labels):
    for col, label in enumerate(labels, 1):
        c = ws.cell(7, col, label)
        c.fill = PatternFill("solid", fgColor=TEAL)
        c.font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
        c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[7].height = 25


def base_row(ws, row, field, columns):
    for col in range(1, columns + 1):
        c = ws.cell(row, col)
        c.font = Font(name="Calibri", size=10, color=INK)
        c.border = Border(bottom=LINE)
        c.alignment = Alignment(vertical="center", horizontal="left" if col == 2 else "center")
        c.fill = PatternFill("solid", fgColor="FFFFFF" if row % 2 else "F6F8FA")
    ws.cell(row, 1, field["code"] or "—").number_format = "@"
    ws.cell(row, 2, field["label"])
    ws.row_dimensions[row].height = 20


def add_period(wb, period):
    ws = wb.create_sheet(period)
    style_table(ws, 8)
    ws.column_dimensions["G"].width = 15
    ws.column_dimensions["H"].width = 28
    ws.sheet_properties.tabColor = TEAL
    merged(ws, 1, 8, f"DECISIONS FIRM 5  /  {period}", NAVY, 20, "FFFFFF")
    ws.row_dimensions[1].height = 36
    merged(ws, 2, 8, "Saisir les décisions dans la colonne jaune. Une cellule vide signifie « à renseigner ».")
    merged(ws, 3, 8, "Historique fixe P-3 à P0 • % en points : 0,50 = 0,50 % • K€ / KU = milliers.")
    merged(ws, 4, 8, "Source : DECISION/P1/image.png et image copy.png (écran P1). Adapter les champs si l’écran évolue.")
    ws.cell(5, 1, "Statut")
    ws.cell(5, 2, "À préparer")
    ws.cell(5, 3, "Saisi par")
    ws.merge_cells("D5:F5")
    ws.cell(5, 7, "Date / heure")
    for address in ["B5", "D5", "H5"]:
        ws[address].fill = PatternFill("solid", fgColor=INPUT)
    ws["H5"].number_format = "dd/mm/yyyy hh:mm"
    header(ws, ["N°", "Libellé à l’écran", *HISTORY, f"{period} — décision", "Notes"])
    yes_no = DataValidation(type="list", formula1='"YES,NO"', allow_blank=True)
    yes_no.errorTitle = "Valeur attendue"
    yes_no.error = "Choisir YES ou NO, ou laisser vide."
    yes_no.showErrorMessage = True
    yes_no.promptTitle = "Décision YES / NO"
    yes_no.prompt = "L’historique -N- est conservé tel qu’affiché."
    yes_no.showInputMessage = True
    ws.add_data_validation(yes_no)
    row, previous, positions = 8, None, {}
    for field in FIELDS:
        if field["section"] != previous:
            if field["section"] == "PRODUCTION":
                ws.row_breaks.append(Break(id=row - 1))
            merged(ws, row, 8, field["section"], NAVY, 11, "FFFFFF")
            ws.row_dimensions[row].height = 24
            previous = field["section"]
            row += 1
        base_row(ws, row, field, 8)
        positions[field["code"]] = row
        for col, hist in enumerate(HISTORY, 3):
            cell = ws.cell(row, col, numeric(field[hist], field["kind"]))
            cell.number_format = number_format(field["kind"])
            cell.fill = PatternFill("solid", fgColor=LIGHT)
        decision = ws.cell(row, 7)
        decision.fill = PatternFill("solid", fgColor=INPUT)
        decision.font = Font(name="Calibri", size=11, bold=True, color=TEAL)
        decision.number_format = number_format(field["kind"])
        if field["kind"] == "b":
            yes_no.add(decision)
        if not field["code"]:
            ws.cell(row, 1).comment = Comment("Aucun numéro sur la capture P1.", "Source P1")
        ws.cell(row, 8).alignment = Alignment(wrap_text=True, vertical="center")
        row += 1
    merged(ws, 6, 8, f'=COUNTA(G8:G{row - 1})&" / 65 décisions renseignées"')
    ws.print_area = f"A1:H{row - 1}"
    return positions


def build_workbook(path):
    wb = Workbook()
    home = wb.active
    home.title = "ACCUEIL"
    summary = wb.create_sheet("SYNTHESE")
    positions = {p: add_period(wb, p) for p in PERIODS}
    home.sheet_view.showGridLines = False
    home.column_dimensions["A"].width = 23
    home.column_dimensions["B"].width = 23
    home.column_dimensions["C"].width = 23
    home.column_dimensions["D"].width = 23
    merged(home, 1, 4, "MIRAGE / DÉCISIONS P1 À P8", NAVY, 22, "FFFFFF")
    home.row_dimensions[1].height = 42
    instructions = [
        "Firm 5 • Univers 33 • Huit formulaires de 65 champs issus des captures de P1.",
        "1. Ouvrir l’onglet de la période. Saisir les décisions dans la colonne G, en jaune.",
        "2. Les colonnes P-3 à P0 reproduisent l’historique des captures, sans report automatique.",
        "3. SYNTHESE reprend les huit colonnes de décisions par formule. La saisie se fait dans P1 à P8.",
        "4. Vide = à renseigner ; zéro = décision explicite. Pour les choix binaires : YES / NO.",
        "5. Les pourcentages sont en points : saisir 7 pour 7 %. K€ = milliers d’euros ; KU = milliers d’unités.",
        "6. Les fichiers Markdown sont un autre support ; ils ne sont pas synchronisés avec ce classeur.",
        "7. Les 65 champs suivent l’écran P1. Adapter le formulaire si de nouveaux champs apparaissent.",
        "Sources : DECISION/P1/image.png et DECISION/P1/image copy.png. Libellés anglais conservés.",
        "Recondition original M1 n’a pas de numéro. Le produit C n’est pas présent sur ces captures.",
    ]
    for row, text in enumerate(instructions, 3):
        merged(home, row, 4, text)
        home.row_dimensions[row].height = 31
    for col, value in enumerate(["Période", "Renseignées", "Total", "Avancement"], 1):
        c = home.cell(15, col, value)
        c.fill = PatternFill("solid", fgColor=TEAL)
        c.font = Font(bold=True, color="FFFFFF")
    for row, period in enumerate(PERIODS, 16):
        home.cell(row, 1, period).hyperlink = f"#'{period}'!A1"
        home.cell(row, 1).style = "Hyperlink"
        home.cell(row, 2, f"=COUNTA('{period}'!G8:G81)")
        home.cell(row, 3, len(FIELDS))
        home.cell(row, 4, f"=B{row}/C{row}").number_format = "0%"
        home.row_dimensions[row].height = 24
    home.cell(25, 1, "Voir la synthèse").hyperlink = "#'SYNTHESE'!A1"
    home.cell(25, 1).style = "Hyperlink"

    style_table(summary, 10)
    summary.sheet_properties.tabColor = NAVY
    merged(summary, 1, 10, "DÉCISIONS / SYNTHÈSE P1 À P8", NAVY, 20, "FFFFFF")
    summary.row_dimensions[1].height = 36
    merged(summary, 2, 10, "Lecture automatique des onglets P1 à P8. Modifier les décisions dans l’onglet de leur période.")
    merged(summary, 3, 10, "Les cellules sans décision restent visuellement vides ; une décision égale à zéro reste visible.")
    merged(summary, 4, 10, "Source des champs : captures DECISION/P1/image.png et image copy.png.")
    header(summary, ["N°", "Libellé à l’écran", *PERIODS])
    row, previous = 8, None
    for field in FIELDS:
        if field["section"] != previous:
            merged(summary, row, 10, field["section"], NAVY, 11, "FFFFFF")
            summary.row_dimensions[row].height = 24
            previous = field["section"]
            row += 1
        base_row(summary, row, field, 10)
        for col, period in enumerate(PERIODS, 3):
            source = f"'{period}'!G{positions[period][field['code']]}"
            summary.cell(row, col, f'=IF({source}="","",{source})').number_format = number_format(field["kind"])
        row += 1
    summary.print_area = f"A1:J{row - 1}"
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.calculation.calcMode = "auto"
    wb.active = 0
    wb.save(path)


def markdown(period, template=False):
    prefix = "P1/" if template else "../P1/"
    lines = [
        f"# Decisions Firm 5 — {period}", "",
        f"Sources : [capture 1]({prefix}image.png) et [capture 2]({prefix}image%20copy.png), écran P1.", "",
        "- Statut : à préparer",
        "- Saisi par :",
        "- Date et heure de saisie :", "",
        f"Remplir la colonne **{period} — décision**. Vide = à renseigner ; 0 = décision explicite.",
        "Libellés anglais, numéros, ordre et historique P-3 à P0 conservés depuis les captures.",
        "K€ = milliers d’euros ; KU = milliers d’unités ; U / Nb = unités. Les pourcentages sont en points.",
        "Pour les choix Y/N : YES ou NO. Les valeurs historiques `-N-` restent telles qu’affichées.",
        "L’historique P-3 à P0 est fixe ; il ne représente pas les quatre périodes précédant ce formulaire.", "",
    ]
    previous = None
    for field in FIELDS:
        if field["section"] != previous:
            lines += [f"## {field['section']}", "",
                      f"| N° | Libellé à l’écran | P-3 | P-2 | P-1 | P0 | {period} — décision | Notes |",
                      "|---|---|---:|---:|---:|---:|---|---|"]
            previous = field["section"]
        values = [field["code"] or "—", field["label"], *(field[h] for h in HISTORY), "", ""]
        lines.append("| " + " | ".join(values) + " |")
        next_index = FIELDS.index(field) + 1
        if next_index == len(FIELDS) or FIELDS[next_index]["section"] != previous:
            lines.append("")
    lines += ["## Évolutions du formulaire", "",
              "`Recondition original M1` n’a pas de numéro sur la capture. Aucun champ PRODUCT C n’y figure.",
              "Ajouter ici les nouveaux champs réellement affichés lors de cette période, avec leur source.", "",
              "| N° à l’écran | Nouveau libellé et unité | Décision | Source / note |",
              "|---|---|---|---|", "| | | | |", "",
              "## Notes de la période", "", ""]
    return "\n".join(lines)


def readme():
    rows = "\n".join(f"| {p} | [{p}/DECISIONS.md]({p}/DECISIONS.md) |" for p in PERIODS)
    return f"""# Modèles de décisions — P1 à P8

Transcription des deux captures de `P1`, avec les **65 champs**, leurs libellés anglais, leur ordre et l’historique **P-3 à P0**. Les huit périodes retenues sont **P1 à P8**, conformément au calendrier du jeu décrit dans [le contexte](../AI_CONTEXT/00_START_HERE.md).

## Classeur Excel

Ouvrir [DECISIONS_P1_P8.xlsx](DECISIONS_P1_P8.xlsx). Chaque période a son onglet : saisir les décisions dans la **colonne G jaune**, puis utiliser l’onglet **SYNTHESE** pour les comparer. L’accueil indique le nombre de champs renseignés et donne accès aux onglets.

Les listes YES/NO facilitent les choix binaires. Une cellule vide reste une décision à renseigner ; un zéro saisi reste visible dans la synthèse. Les formules se recalculent à l’ouverture dans Excel ou un tableur compatible. Aucun choix de stratégie n’est prérempli.

## Fichiers Markdown

| Période | Formulaire |
|---|---|
{rows}

Un [modèle vierge réutilisable](TEMPLATE_DECISION.md) est également disponible. Dans chaque formulaire, renseigner la colonne de décision et, si nécessaire, les notes. **Excel et Markdown sont deux supports indépendants, sans synchronisation automatique** : choisir celui que l’équipe utilisera pour consigner ses décisions.

## Conventions de transcription

- Les valeurs historiques sont celles des [capture 1](P1/image.png) et [capture 2](P1/image%20copy.png). Elles restent fixes dans chaque formulaire.
- Les numéros à trois chiffres sont conservés. `Recondition original M1` n’a pas de numéro sur l’écran ; un tiret occupe sa colonne N°.
- `-N-`, `YES`, `N` et `ABC` sont conservés tels qu’affichés dans l’historique. Pour les futures décisions binaires, le classeur propose YES/NO.
- Les libellés `Coded Studies (E..H) or N`, `Contract Duration 1 to 4` et `Nb of quarters 2 to 8` reprennent exactement l’écran. Aucun champ PRODUCT C n’est visible dans ces captures. Voir aussi [RULE_UPDATES, U17](../AI_CONTEXT/GAME_LOG/RULE_UPDATES.md).
- K€ = milliers d’euros ; KU = milliers d’unités ; U / Nb = unités. Les pourcentages sont saisis en points : 7 signifie 7 %, 0,50 signifie 0,50 %. Référence : [conventions du jeu](../AI_CONTEXT/00_START_HERE.md).
- Ces modèles reproduisent l’écran de P1. Si le formulaire évolue au cours du jeu, ajouter les nouveaux champs à la période concernée. Ils ne valident pas les règles économiques ou la disponibilité des options.

## Source de génération

La transcription se trouve dans [_build/build_templates.py](_build/build_templates.py). Le script nécessite `openpyxl` et refuse de remplacer un livrable existant pour préserver toute saisie de l’équipe. Les captures originales restent dans `P1`.
"""


def main():
    contents = {ROOT / "README.md": readme(), ROOT / "TEMPLATE_DECISION.md": markdown("P__", True)}
    contents.update({ROOT / p / "DECISIONS.md": markdown(p) for p in PERIODS})
    workbook = ROOT / "DECISIONS_P1_P8.xlsx"
    existing = [str(p.relative_to(ROOT)) for p in [*contents, workbook] if p.exists()]
    if existing:
        raise SystemExit("Refus d’écraser des fichiers existants : " + ", ".join(existing))
    for path, content in contents.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    build_workbook(workbook)
    print(f"Créés : {len(contents)} fichiers Markdown et 1 classeur ; 8 périodes, 65 champs par période.")


if __name__ == "__main__":
    main()
