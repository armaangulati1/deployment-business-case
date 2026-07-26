"""Build roi_model.xlsx from the equations in roi_model.py.

The Inputs, Baseline, Intervention and Savings sheets carry LIVE Excel formulas so a
reader can change an assumption and watch the case move. The Scenarios and Sensitivity
sheets are computed in Python by roi_model.compute and written as values, because they
are grids over many parameter settings rather than one live case.

verify.py recalculates the workbook with LibreOffice and asserts the formula results
match roi_model.compute to the cent. Run build then verify.
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

import roi_model as M

OUT = Path(__file__).resolve().parent.parent / "roi_model.xlsx"

NAVY = "1F3864"
LIGHT = "D9E2F3"
WARN = "FCE4D6"
GREY = "F2F2F2"

H1 = Font(bold=True, size=14, color="FFFFFF")
H2 = Font(bold=True, size=11, color=NAVY)
BOLD = Font(bold=True)
SMALL = Font(size=9, italic=True, color="595959")

TITLE_FILL = PatternFill("solid", fgColor=NAVY)
SECTION_FILL = PatternFill("solid", fgColor=LIGHT)
ASSUM_FILL = PatternFill("solid", fgColor=WARN)
HEAD_FILL = PatternFill("solid", fgColor=GREY)

THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

USD = '"$"#,##0'
USD2 = '"$"#,##0.00'
PCT = "0.0%"
NUM = "#,##0"
NUM1 = "#,##0.0"

HONESTY = (
    "SYNTHETIC WORK SAMPLE. Riverbend Health System is a fictional 300-bed client built "
    "for this exercise. No real customer, engagement, deployment or outcome is described. "
    "External figures are real and cited on the Sources sheet. Everything labeled "
    "ASSUMPTION is unsourced and is stress-tested on the Sensitivity sheet."
)


def title_row(ws, text, width=8):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=width)
    c = ws.cell(row=1, column=1, value=text)
    c.font = H1
    c.fill = TITLE_FILL
    c.alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 24


def section(ws, row, text, width=5):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=width)
    c = ws.cell(row=row, column=1, value=text)
    c.font = H2
    c.fill = SECTION_FILL


def label(ws, row, text, value=None, fmt=None, basis=None, source=None, bold=False):
    ws.cell(row=row, column=1, value=text).font = BOLD if bold else Font()
    if value is not None:
        c = ws.cell(row=row, column=2, value=value)
        if fmt:
            c.number_format = fmt
        c.font = BOLD if bold else Font()
        c.border = BOX
        if basis == "ASSUMPTION":
            c.fill = ASSUM_FILL
    if basis:
        ws.cell(row=row, column=3, value=basis).font = SMALL
    if source:
        ws.cell(row=row, column=4, value=source).font = SMALL


def widths(ws, spec):
    for col, w in spec.items():
        ws.column_dimensions[col].width = w


# ---------------------------------------------------------------------------


def sheet_readme(wb):
    ws = wb.create_sheet("README")
    title_row(ws, "PRIOR-AUTHORIZATION AGENT DEPLOYMENT: ROI MODEL", width=6)
    widths(ws, {"A": 110})
    rows = [
        "",
        HONESTY,
        "",
        "WHAT THIS MODEL DOES",
        "It prices one workflow: outpatient prior authorization at a synthetic 300-bed health system.",
        "The savings mechanism is a reduction in provider minutes per transaction plus a reduction in",
        "avoidable denials. It is not a headcount-elimination model. The human approval gate in the",
        "deployed system means a person reviews every decision, so the model buys review time, not",
        "unattended automation.",
        "",
        "WHAT THIS MODEL DELIBERATELY DOES NOT DO",
        "1. It does not use the agent's 93.7% macro-F1 as an automation rate. That figure is a locked",
        "   held-out eval on 16 synthetic cases. It measures decision agreement on a small synthetic",
        "   set and says nothing about the share of live volume the agent can carry.",
        "2. It does not monetize recovered revenue from denials that would otherwise be written off.",
        "3. It does not credit the full minute reduction as dollars. Thirty percent of the CAQH",
        "   electronic per-transaction cost is held as non-labor overhead that does not scale with",
        "   review minutes, which makes the dollar case roughly 17% more conservative than a pure",
        "   time-based case at central assumptions.",
        "4. It does not add the FTE-equivalent figure to the dollar savings. That figure is the same",
        "   saving expressed in hours and is shown for operational planning only.",
        "",
        "HOW TO USE IT",
        "Change any orange cell on the Inputs sheet. Baseline, Intervention and Savings recalculate.",
        "The Scenarios and Sensitivity sheets are written by model/build_xlsx.py and do not recalculate;",
        "re-run the build script after changing a default.",
        "",
        "SHEET GUIDE",
        "Inputs        every parameter, flagged SOURCED or ASSUMPTION",
        "Baseline      what the workflow costs today",
        "Intervention  what it costs with the agent deployed",
        "Savings       gross savings, deployment cost, net, payback, break-even solves",
        "Scenarios     downside, central and upside cases side by side",
        "Sensitivity   one-way tables and a two-way grid over the two drivers that decide the case",
        "Sources       full citation for every sourced figure, with the retrieval date",
    ]
    for idx, text in enumerate(rows, start=2):
        c = ws.cell(row=idx, column=1, value=text)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if text.isupper() and text:
            c.font = H2
        if idx == 3:
            c.font = Font(bold=True, color="C00000")
            ws.row_dimensions[idx].height = 60
    return ws


def sheet_inputs(wb):
    ws = wb.create_sheet("Inputs")
    title_row(ws, "INPUTS", width=5)
    widths(ws, {"A": 58, "B": 14, "C": 14, "D": 16, "E": 40})
    ws.cell(row=2, column=1, value=HONESTY).font = SMALL

    ws.cell(row=3, column=1, value="Parameter").font = BOLD
    ws.cell(row=3, column=2, value="Value").font = BOLD
    ws.cell(row=3, column=3, value="Basis").font = BOLD
    ws.cell(row=3, column=4, value="Source key").font = BOLD
    for col in "ABCD":
        ws[f"{col}3"].fill = HEAD_FILL

    section(ws, 5, "SOURCED CONSTANTS")
    label(ws, 6, "Provider cost per manual prior auth (USD)", M.COST_MANUAL, USD2, "SOURCED", "CAQH-2023")
    label(ws, 7, "Provider cost per portal prior auth (USD)", M.COST_PORTAL, USD2, "SOURCED", "CAQH-2023")
    label(ws, 8, "Provider cost per electronic X12 278 prior auth (USD)", M.COST_ELECTRONIC, USD2, "SOURCED", "CAQH-2023")
    label(ws, 9, "Provider minutes per manual prior auth", M.MIN_MANUAL, NUM, "SOURCED", "CAQH-2023")
    label(ws, 10, "Provider minutes per portal prior auth", M.MIN_PORTAL, NUM, "SOURCED", "CAQH-2023")
    label(ws, 11, "Provider minutes per electronic prior auth", M.MIN_ELECTRONIC, NUM, "SOURCED", "CAQH-2023")
    label(ws, 12, "Prior-auth request denial rate", M.PA_DENIAL_RATE, PCT, "SOURCED", "KFF-2023")
    label(ws, 13, "Cost to rework or appeal one denied claim (USD)", M.REWORK_COST_PER_APPEAL, USD2, "SOURCED", "PREMIER-2024")
    label(ws, 14, "Share of denials caused by authorization and precertification", 0.1280, PCT, "SOURCED", "OPTUM-2024")
    label(ws, 15, "Share of denials caused by missing or invalid claim data", 0.1589, PCT, "SOURCED", "OPTUM-2024")
    label(ws, 16, "Addressable denial-cause share", "=B14+B15", PCT, "DERIVED", "OPTUM-2024")
    ws.cell(row=17, column=1, value="Registration and eligibility (24.33%) is excluded on purpose: a prior-auth agent does not touch patient registration.").font = SMALL

    section(ws, 19, "CLIENT BASELINE (synthetic)")
    label(ws, 20, "Annual prior-auth transactions", M.CENTRAL.annual_pa_volume, NUM, "ASSUMPTION", "See SOURCES.md A1")
    label(ws, 21, "Share submitted fully manual (phone, fax, mail)", M.CENTRAL.mix_manual, PCT, "ASSUMPTION", "See SOURCES.md A2")
    label(ws, 22, "Share submitted via payer web portal or IVR", M.CENTRAL.mix_portal, PCT, "ASSUMPTION", "See SOURCES.md A2")
    label(ws, 23, "Share submitted fully electronic (X12 278)", M.CENTRAL.mix_electronic, PCT, "ASSUMPTION", "See SOURCES.md A2")
    ws.cell(row=18, column=1, value=(
        "The mode mix is NOT anchored to a citable CAQH figure. The 2023 Index's volume-by-mode chart "
        "could not be resolved per mode from the published PDF. This mix puts electronic above manual, "
        "which lowers the baseline and therefore lowers the modeled savings. See SOURCES.md A2.")).font = SMALL
    label(ws, 24, "Mix check (must equal 100%)", "=B21+B22+B23", PCT, "CHECK")
    label(ws, 25, "Share of prior-auth denials the system appeals", M.CENTRAL.appeal_rate, PCT, "ASSUMPTION", "See SOURCES.md A3")

    section(ws, 27, "INTERVENTION PERFORMANCE (synthetic)")
    label(ws, 28, "Share of volume that runs on the assisted path", M.CENTRAL.in_scope_share, PCT, "ASSUMPTION", "See SOURCES.md A4")
    label(ws, 29, "Human review minutes per assisted transaction", M.CENTRAL.assisted_review_minutes, NUM1, "ASSUMPTION", "See SOURCES.md A5")
    label(ws, 30, "Labor share of the CAQH electronic per-transaction cost", M.CENTRAL.labor_share_of_electronic_cost, PCT, "ASSUMPTION", "See SOURCES.md A6")
    label(ws, 31, "Relative denial reduction within addressable causes", M.CENTRAL.denial_reduction_within_addressable, PCT, "ASSUMPTION", "See SOURCES.md A7")

    section(ws, 33, "DEPLOYMENT COST (synthetic)")
    label(ws, 34, "Platform annual cost (USD)", M.CENTRAL.platform_annual_cost, USD, "ASSUMPTION", "See SOURCES.md A8")
    label(ws, 35, "Implementation one-time cost (USD)", M.CENTRAL.implementation_one_time_cost, USD, "ASSUMPTION", "See SOURCES.md A8")
    label(ws, 36, "Internal FTE, year 1", M.CENTRAL.internal_fte_year_1, NUM1, "ASSUMPTION", "See SOURCES.md A9")
    label(ws, 37, "Internal FTE, ongoing", M.CENTRAL.internal_fte_ongoing, NUM1, "ASSUMPTION", "See SOURCES.md A9")
    label(ws, 38, "Fully loaded internal analyst cost (USD)", M.CENTRAL.fully_loaded_analyst_cost, USD, "ASSUMPTION", "See SOURCES.md A9")
    label(ws, 39, "Year 1 realization of steady-state savings", M.CENTRAL.year_1_realization, PCT, "ASSUMPTION", "See SOURCES.md A10")
    label(ws, 40, "Hours per FTE year", M.HOURS_PER_FTE_YEAR, NUM, "CONVENTION")
    label(ws, 41, "Discount rate for the three-year NPV", M.CENTRAL.discount_rate, PCT, "ASSUMPTION", "See SOURCES.md A11")
    label(ws, 42, "Cash-releasable share of the modeled savings", M.CENTRAL.cash_releasable_share, PCT, "ASSUMPTION", "See SOURCES.md A12")

    ws.cell(row=44, column=1, value="Orange cells are unsourced assumptions. Every one of them is varied on the Sensitivity sheet.").font = SMALL
    return ws


def sheet_baseline(wb):
    ws = wb.create_sheet("Baseline")
    title_row(ws, "BASELINE: WHAT THE WORKFLOW COSTS TODAY", width=5)
    widths(ws, {"A": 58, "B": 16, "C": 60})
    ws.cell(row=2, column=1, value="Synthetic client. Unit costs and minutes are CAQH 2023 Index figures for medical prior authorization.").font = SMALL

    rows = [
        (4, "Blended provider cost per transaction (USD)",
         "=Inputs!B21*Inputs!B6+Inputs!B22*Inputs!B7+Inputs!B23*Inputs!B8", USD2,
         "Weighted by the current submission mode mix."),
        (5, "Blended provider minutes per transaction",
         "=Inputs!B21*Inputs!B9+Inputs!B22*Inputs!B10+Inputs!B23*Inputs!B11", NUM1,
         "Same weighting, CAQH provider minutes."),
        (6, "Transactions submitted manually", "=Inputs!B20*Inputs!B21", NUM, ""),
        (7, "Transactions submitted via portal or IVR", "=Inputs!B20*Inputs!B22", NUM, ""),
        (8, "Transactions submitted electronically", "=Inputs!B20*Inputs!B23", NUM, ""),
        (9, "Annual transaction handling cost (USD)", "=Inputs!B20*B4", USD,
         "Volume times blended unit cost."),
        (10, "Prior-auth denials per year", "=Inputs!B20*Inputs!B12", NUM,
         "At the KFF Medicare Advantage denial rate."),
        (11, "Denials the system appeals", "=B10*Inputs!B25", NUM, ""),
        (12, "Annual rework and appeal cost (USD)", "=B11*Inputs!B13", USD,
         "At the Premier per-appeal cost."),
        (13, "TOTAL ADDRESSABLE ANNUAL COST (USD)", "=B9+B12", USD,
         "The number the deployment is measured against."),
        (14, "Annual provider hours consumed", "=Inputs!B20*B5/60", NUM, ""),
        (15, "FTE-equivalents consumed", "=B14/Inputs!B40", NUM1, ""),
    ]
    for r, name, formula, fmt, note in rows:
        bold = r == 13
        ws.cell(row=r, column=1, value=name).font = BOLD if bold else Font()
        c = ws.cell(row=r, column=2, value=formula)
        c.number_format = fmt
        c.border = BOX
        if bold:
            c.font = BOLD
            c.fill = SECTION_FILL
        ws.cell(row=r, column=3, value=note).font = SMALL

    ws.cell(row=17, column=1, value=(
        "Consistency note. The CAQH manual figures imply a fully loaded prior-auth staff rate of "
        "$10.97 divided by 22 minutes, which is $29.92 per hour. The internal analyst line on the "
        "Inputs sheet is priced higher because that role is an implementation analyst, not "
        "prior-auth staff.")).font = SMALL
    return ws


def sheet_intervention(wb):
    ws = wb.create_sheet("Intervention")
    title_row(ws, "INTERVENTION: WHAT IT COSTS WITH THE AGENT DEPLOYED", width=5)
    widths(ws, {"A": 58, "B": 16, "C": 62})
    ws.cell(row=2, column=1, value=(
        "The assisted path keeps the non-labor portion of the CAQH electronic unit cost intact and "
        "scales only the labor portion by review minutes. Automation is not assumed to be total.")).font = SMALL

    rows = [
        (4, "Non-labor portion of the electronic unit cost (USD)",
         "=Inputs!B8*(1-Inputs!B30)", USD2, "Held constant. Does not scale with review minutes."),
        (5, "Labor portion of the electronic unit cost (USD)",
         "=Inputs!B8*Inputs!B30", USD2, ""),
        (6, "Assisted cost per transaction (USD)",
         "=B4+B5*(Inputs!B29/Inputs!B11)", USD2,
         "Labor scaled by assisted minutes over CAQH electronic minutes."),
        (7, "Transactions on the assisted path", "=Inputs!B20*Inputs!B28", NUM,
         "The remainder stays on today's mixed workflow."),
        (8, "Transactions still on the current workflow", "=Inputs!B20-B7", NUM,
         "Payers without 278 acceptance, exotic service lines, edge cases."),
        (9, "Assisted-path handling cost (USD)", "=B7*B6", USD, ""),
        (10, "Remaining current-workflow cost (USD)", "=B8*Baseline!B4", USD, ""),
        (11, "TOTAL TRANSACTION HANDLING COST (USD)", "=B9+B10", USD, ""),
        (13, "Denials avoided per year", "=B7*Inputs!B12*Inputs!B16*Inputs!B31", NUM1,
         "Only within the addressable denial causes, only on the assisted path."),
        (14, "Appeals avoided per year", "=B13*Inputs!B25", NUM1, ""),
        (15, "Rework cost avoided (USD)", "=B14*Inputs!B13", USD, ""),
        (17, "Review minutes saved per year", "=B7*(Baseline!B5-Inputs!B29)", NUM, ""),
        (18, "Review hours saved per year", "=B17/60", NUM, ""),
        (19, "FTE-equivalents freed (NOT additive to dollars)",
         "=B18/Inputs!B40", NUM1,
         "The same saving in hours. Never add this to the dollar savings."),
    ]
    for r, name, formula, fmt, note in rows:
        bold = r == 11
        ws.cell(row=r, column=1, value=name).font = BOLD if bold else Font()
        c = ws.cell(row=r, column=2, value=formula)
        c.number_format = fmt
        c.border = BOX
        if bold:
            c.font = BOLD
            c.fill = SECTION_FILL
        ws.cell(row=r, column=3, value=note).font = SMALL
    return ws


def sheet_savings(wb):
    ws = wb.create_sheet("Savings")
    title_row(ws, "SAVINGS, DEPLOYMENT COST, NET AND BREAK-EVEN", width=5)
    widths(ws, {"A": 58, "B": 16, "C": 62})

    rows = [
        (4, "Transaction handling savings (USD/yr)", "=Baseline!B9-Intervention!B11", USD, "", False),
        (5, "Rework and appeal savings (USD/yr)", "=Intervention!B15", USD, "", False),
        (6, "GROSS ANNUAL SAVINGS, steady state (USD)", "=B4+B5", USD, "", True),
        (8, "Platform annual cost (USD)", "=Inputs!B34", USD, "", False),
        (9, "Internal effort, ongoing (USD/yr)", "=Inputs!B37*Inputs!B38", USD, "", False),
        (10, "ANNUAL RUN COST (USD)", "=B8+B9", USD, "", True),
        (11, "NET, steady state (USD/yr)", "=B6-B10", USD,
         "Gross savings minus annual run cost.", True),
        (13, "Year 1 cost (USD)", "=Inputs!B34+Inputs!B35+Inputs!B36*Inputs!B38", USD,
         "Implementation plus platform plus year-1 internal effort.", False),
        (14, "Year 1 gross savings (USD)", "=B6*Inputs!B39", USD,
         "Ramped. The agent is not live for the whole year.", False),
        (15, "Year 1 net (USD)", "=B14-B13", USD, "", True),
        (16, "Year 2 net (USD)", "=B11", USD, "", False),
        (17, "Year 3 net (USD)", "=B11", USD, "", False),
        (18, "THREE-YEAR NET (USD)", "=B15+B16+B17", USD, "", True),
        (19, "Three-year total cost (USD)", "=B13+2*B10", USD, "", False),
        (20, "Three-year return on cost", "=B18/B19", PCT, "", True),
        (21, "Payback month from go-live year start",
         '=IF(AND(B11>0,B15<0),12+(-B15)/(B11/12),IF(B15>=0,12,"never"))', NUM1,
         "Blank or never means the case does not recover its year-1 deficit.", True),
        (22, "Three-year NPV at the assumed discount rate (USD)",
         "=B15/(1+Inputs!B41)+B11/(1+Inputs!B41)^2+B11/(1+Inputs!B41)^3", USD,
         "Net cash flows discounted at the end of each year.", True),
        (24, "Savings per assisted transaction (USD)",
         "=(Baseline!B4-Intervention!B6)+Inputs!B12*Inputs!B16*Inputs!B31*Inputs!B25*Inputs!B13",
         USD2, "Unit economics of moving one transaction onto the assisted path.", False),
        (25, "Break-even ASSISTED TRANSACTIONS per year", "=B10/B24", NUM,
         "Transactions that must run on the assisted path to cover the annual run cost.", False),
        (26, "Break-even share of TOTAL annual volume", "=B25/Inputs!B20", PCT,
         "THE HEADLINE GATE. Below this share of total volume the deployment loses money every year.", True),
        (27, "Break-even TOTAL annual volume at the assumed assisted share",
         "=B10/(Inputs!B28*B24)", NUM,
         "A different quantity from row 25. If true TOTAL volume is below this, the workflow is too small.", False),
        (30, "Cash-releasable savings (USD/yr)", "=B6*Inputs!B42", USD,
         "The portion mapping to stoppable overtime, agency or contract spend.", False),
        (31, "Capacity-released savings (USD/yr)", "=B6-B30", USD,
         "Real, but it is freed minutes inside salaried time. A CFO cannot book it as a cost reduction.", False),
        (32, "CASH-RELEASABLE NET (USD/yr)", "=B30-B10", USD,
         "The second bottom line. This is what the sponsor is asked to book.", True),
        (33, "Cash-releasable share needed to break even", "=B10/B6", PCT,
         "Below this share the deployment is a capacity investment, not a cost reduction.", True),
    ]
    for r, name, formula, fmt, note, bold in rows:
        ws.cell(row=r, column=1, value=name).font = BOLD if bold else Font()
        c = ws.cell(row=r, column=2, value=formula)
        c.number_format = fmt
        c.border = BOX
        if bold:
            c.font = BOLD
            c.fill = SECTION_FILL
        ws.cell(row=r, column=3, value=note).font = SMALL

    section(ws, 29, "TWO BOTTOM LINES: CASH RELEASED VERSUS CAPACITY RELEASED")

    ws.cell(row=35, column=1, value=(
        "Revenue recovery from denials that would otherwise be written off is deliberately excluded. "
        "It is real but it is not reliably attributable to this deployment, and a business case that "
        "needs it is a business case that has stopped being honest.")).font = SMALL
    ws.cell(row=36, column=1, value=(
        "Reconciliation of the hours figure to the dollar figure. The freed hours on the Intervention "
        "sheet valued at the CAQH-implied rate of $29.92 per hour come to more than the modeled dollar "
        "saving. The difference is the non-labor floor held in the assisted unit cost plus the "
        "assumption A6 haircut. The dollar number is the smaller of the two on purpose, and the hours "
        "figure is therefore not an additional saving.")).font = SMALL
    return ws


def sheet_scenarios(wb):
    ws = wb.create_sheet("Scenarios")
    title_row(ws, "SCENARIOS", width=5)
    widths(ws, {"A": 52, "B": 18, "C": 18, "D": 18, "E": 4})
    ws.cell(row=2, column=1, value=(
        "Values computed by model/roi_model.py. The downside case varies only the drivers that field "
        "performance can move. Platform price is contracted, so it is held constant across cases.")).font = SMALL

    names = ["Downside", "Central", "Upside"]
    results = {n: M.compute(M.SCENARIOS[n]) for n in names}
    inputs = {n: M.SCENARIOS[n] for n in names}

    r = 4
    for col, n in enumerate(names, start=2):
        c = ws.cell(row=r, column=col, value=n)
        c.font = BOLD
        c.fill = HEAD_FILL
        c.alignment = Alignment(horizontal="center")
    ws.cell(row=r, column=1, value="Driver").font = BOLD
    ws.cell(row=r, column=1).fill = HEAD_FILL

    driver_rows = [
        ("Annual prior-auth transactions", "annual_pa_volume", NUM),
        ("Share of volume on the assisted path", "in_scope_share", PCT),
        ("Human review minutes per assisted transaction", "assisted_review_minutes", NUM1),
        ("Labor share of the electronic unit cost", "labor_share_of_electronic_cost", PCT),
        ("Relative denial reduction within addressable causes", "denial_reduction_within_addressable", PCT),
        ("Internal FTE, ongoing", "internal_fte_ongoing", NUM1),
        ("Platform annual cost (USD)", "platform_annual_cost", USD),
    ]
    r += 1
    for name, field, fmt in driver_rows:
        ws.cell(row=r, column=1, value=name)
        for col, n in enumerate(names, start=2):
            c = ws.cell(row=r, column=col, value=getattr(inputs[n], field))
            c.number_format = fmt
            c.border = BOX
            c.alignment = Alignment(horizontal="center")
        r += 1

    r += 1
    section(ws, r, "RESULT")
    r += 1
    out_rows = [
        ("Baseline addressable annual cost (USD)", "baseline_total_cost", USD, False),
        ("Assisted cost per transaction (USD)", "assisted_cost_per_txn", USD2, False),
        ("Gross annual savings, steady state (USD)", "gross_annual_savings", USD, False),
        ("Annual run cost (USD)", "annual_run_cost", USD, False),
        ("NET, steady state (USD/yr)", "steady_state_net", USD, True),
        ("Year 1 net (USD)", "year_1_net", USD, False),
        ("THREE-YEAR NET (USD)", "three_year_net", USD, True),
        ("Three-year NPV at 8% (USD)", "three_year_npv", USD, True),
        ("Three-year return on cost", "three_year_return_on_cost", PCT, True),
        ("Cash-releasable savings at 30% (USD/yr)", "cash_releasable_savings", USD, False),
        ("CASH-RELEASABLE NET (USD/yr)", "cash_releasable_net", USD, True),
        ("Cash-releasable share needed to break even", "breakeven_cash_releasable_share", PCT, False),
        ("Break-even share of TOTAL volume", "breakeven_in_scope_share", PCT, False),
        ("FTE-equivalents freed (not additive)", "fte_equivalents_freed", NUM1, False),
    ]
    for name, key, fmt, bold in out_rows:
        ws.cell(row=r, column=1, value=name).font = BOLD if bold else Font()
        for col, n in enumerate(names, start=2):
            c = ws.cell(row=r, column=col, value=results[n][key])
            c.number_format = fmt
            c.border = BOX
            c.alignment = Alignment(horizontal="center")
            if bold:
                c.font = BOLD
                c.fill = SECTION_FILL
        r += 1

    ws.cell(row=r, column=1, value="Payback month from go-live year start").font = BOLD
    for col, n in enumerate(names, start=2):
        pb = results[n]["payback_month"]
        c = ws.cell(row=r, column=col, value=("never" if pb is None else round(pb, 1)))
        c.border = BOX
        c.font = BOLD
        c.fill = SECTION_FILL
        c.alignment = Alignment(horizontal="center")
    r += 2

    ws.cell(row=r, column=1, value=(
        "Read the downside column first. It is negative. The deployment loses money every year if the "
        "assisted path carries under a third of volume or if human review does not fall below about "
        "eight minutes per transaction. That is why those two numbers are the day-60 go/no-go gates in "
        "DEPLOYMENT_PLAYBOOK.md rather than year-end reporting metrics.")).font = SMALL
    ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=r, start_column=1, end_row=r + 2, end_column=4)
    return ws


def sheet_sensitivity(wb):
    ws = wb.create_sheet("Sensitivity")
    title_row(ws, "SENSITIVITY", width=10)
    widths(ws, {"A": 44, **{get_column_letter(i): 13 for i in range(2, 11)}})
    ws.cell(row=2, column=1, value=(
        "Each table varies one driver and holds the rest at central values. Values computed by "
        "model/roi_model.py. The metric is steady-state net per year in USD unless stated otherwise.")).font = SMALL

    def one_way(row, title, values, fmt, make_inputs, note=None):
        section(ws, row, title, width=10)
        ws.cell(row=row + 1, column=1, value="Driver value").font = BOLD
        ws.cell(row=row + 2, column=1, value="Steady-state net (USD/yr)").font = BOLD
        ws.cell(row=row + 3, column=1, value="Three-year NPV at 8% (USD)").font = BOLD
        for col, v in enumerate(values, start=2):
            c = ws.cell(row=row + 1, column=col, value=v)
            c.number_format = fmt
            c.font = BOLD
            c.fill = HEAD_FILL
            c.alignment = Alignment(horizontal="center")
            res = M.compute(make_inputs(v))
            for offset, key in ((2, "steady_state_net"), (3, "three_year_npv")):
                d = ws.cell(row=row + offset, column=col, value=res[key])
                d.number_format = USD
                d.border = BOX
                d.alignment = Alignment(horizontal="center")
                if res[key] < 0:
                    d.fill = ASSUM_FILL
        if note:
            ws.cell(row=row + 4, column=1, value=note).font = SMALL
            return row + 6
        return row + 5

    def field(name):
        return lambda v: M.replace(M.CENTRAL, **{name: v})

    r = 4
    r = one_way(r, "1. Share of TOTAL volume on the assisted path",
                [0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90], PCT, field("in_scope_share"),
                "Denominator is TOTAL annual volume, not eligible volume. Break-even is 33.5%.")
    r = one_way(r, "2. Annual prior-auth volume",
                [45_000, 60_000, 75_000, 90_000, 105_000, 120_000, 135_000], NUM,
                field("annual_pa_volume"))
    r = one_way(r, "3. Human review minutes per assisted transaction",
                [3, 4, 5, 6, 7, 8, 9, 10, 11], NUM1, field("assisted_review_minutes"))
    r = one_way(r, "4. Platform annual cost (USD)",
                [60_000, 90_000, 120_000, 150_000, 180_000, 240_000], USD,
                field("platform_annual_cost"))
    r = one_way(r, "5. Relative denial reduction within addressable causes",
                [0.0, 0.10, 0.25, 0.40, 0.60], PCT,
                field("denial_reduction_within_addressable"),
                "The case clears at 0%. The business case does not depend on this mechanism.")
    r = one_way(r, "6. Labor share of the electronic unit cost",
                [0.50, 0.60, 0.70, 0.80, 0.90], PCT, field("labor_share_of_electronic_cost"))
    r = one_way(r, "7. Share of prior-auth denials the system appeals",
                [0.30, 0.45, 0.60, 0.75, 0.90], PCT, field("appeal_rate"))
    r = one_way(r, "8. SUBMISSION MODE MIX: share submitted fully manual today",
                [0.20, 0.25, 0.30, 0.33, 0.40, 0.45, 0.50], PCT,
                lambda v: M.with_manual_share(M.CENTRAL, v),
                "Portal held at 32%; electronic absorbs the remainder. A mix is three numbers that "
                "sum to one, so it needs a single dial. Assumption A2 sits at 33% manual. A more "
                "manual baseline makes the case LOOK better, which is why A2 was moved to the "
                "conservative side after review.")
    r = one_way(r, "9. Cash-releasable share of the modeled savings",
                [0.20, 0.30, 0.40, 0.479, 0.60, 0.80], PCT, field("cash_releasable_share"),
                "This table's metric is still total steady-state net. The cash-releasable NET is on "
                "the Savings sheet and it turns positive only above 47.9%.")
    r = one_way(r, "10. Discount rate used for the NPV",
                [0.05, 0.06, 0.08, 0.10, 0.12], PCT, field("discount_rate"),
                "Only the NPV row moves. Steady-state net is undiscounted by construction.")

    section(ws, r, "11. TWO-WAY GRID: steady-state net per year (USD)", width=10)
    ws.cell(row=r + 1, column=1, value="Rows are annual volume. Columns are the share of TOTAL volume on the assisted path.").font = SMALL
    shares = [0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90]
    volumes = [45_000, 60_000, 75_000, 90_000, 105_000, 120_000, 135_000]
    hr = r + 2
    ws.cell(row=hr, column=1, value="Volume \\ Assisted share").font = BOLD
    ws.cell(row=hr, column=1).fill = HEAD_FILL
    for col, s in enumerate(shares, start=2):
        c = ws.cell(row=hr, column=col, value=s)
        c.number_format = PCT
        c.font = BOLD
        c.fill = HEAD_FILL
        c.alignment = Alignment(horizontal="center")
    for ri, v in enumerate(volumes, start=1):
        c = ws.cell(row=hr + ri, column=1, value=v)
        c.number_format = NUM
        c.font = BOLD
        c.fill = HEAD_FILL
        for col, s in enumerate(shares, start=2):
            res = M.compute(M.replace(M.CENTRAL, annual_pa_volume=v, in_scope_share=s))
            d = ws.cell(row=hr + ri, column=col, value=res["steady_state_net"])
            d.number_format = USD
            d.border = BOX
            d.alignment = Alignment(horizontal="center")
            if res["steady_state_net"] < 0:
                d.fill = ASSUM_FILL

    end = hr + len(volumes) + 2
    ws.cell(row=end, column=1, value=(
        "Shaded cells lose money. The model is not robust to a small workflow. Volume verification is "
        "therefore a pre-contract gate, not a discovery nicety. Note that every share in this grid is "
        "a share of TOTAL annual volume. Quoting the same performance against ELIGIBLE volume produces "
        "a larger and flattering number, and a deployment can clear a 30 percent eligible-volume gate "
        "while losing money.")).font = SMALL
    ws.cell(row=end, column=1).alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=end, start_column=1, end_row=end + 2, end_column=8)
    return ws


SOURCES = [
    ("CAQH-2023",
     "2023 CAQH Index Report (published January 2024), CAQH Explorations. Medical prior "
     "authorization, provider cost per transaction: manual $10.97, partially electronic "
     "$8.04, fully electronic $5.79. Provider minutes per transaction: manual 22, partial "
     "16, electronic 11. Tables: 'Average Cost and Savings Opportunity per Transaction by "
     "Mode, Medical' and 'Average, Minimum and Maximum Provider Time Spent Conducting "
     "Transactions, Medical'. The report also states that fully electronic adoption for "
     "prior authorization is 'one of the lowest among the medical transactions', that volume "
     "grew 23 percent year over year with electronic growing 61 percent, and that the medical "
     "cost savings opportunity is $494 million annually. VOLUME-BY-MODE LIMITATION: the "
     "report's 'Estimated National Volume of Prior Authorization by Mode' chart could NOT be "
     "resolved per mode from the published PDF. Text extraction returns the bar labels ordered "
     "by height rather than by mode, and the two candidate readings each fail a different "
     "internal check in the report's own narrative. Totals of roughly 280 to 300 million "
     "across all modes are consistent with the stated 23 percent growth, but the per-mode "
     "split is not citable at the precision this model needs. See assumptions A1 and A2.",
     "https://www.caqh.org/hubfs/43908627/drupal/2024-01/2023_CAQH_Index_Report.pdf",
     "2026-07-26, PDF retrieved and figures read directly from the report tables"),
    ("KFF-2023",
     "KFF analysis of CMS Medicare Advantage prior authorization data. 2023 data year: 49.8 "
     "million prior authorization requests, 6.4 percent denied, 11.7 percent of denials "
     "appealed, more than eight in ten appeals overturned. CURRENCY NOTE: the KFF page now "
     "serves the January 2026 brief covering 2024, which reports 52.8 million determinations, "
     "4.1 million denied (7.7 percent), 11.5 percent appealed and 80.7 percent of appeals "
     "overturned. The model uses the 2023 rate DELIBERATELY, to keep the whole baseline on "
     "the same data year as the 2023 CAQH cost figures. The 2024 rate is higher, so this "
     "choice makes the denial component conservative. CAVEAT: Medicare Advantage only.",
     "https://www.kff.org/medicare/medicare-advantage-insurers-made-nearly-53-million-prior-authorization-determinations-in-2024/",
     "2026-07-26"),
    ("PREMIER-2024",
     "Premier Inc., 'Trend Alert: Private Payers Retain Profits by Refusing or Delaying "
     "Legitimate Medical Claims' (published March 2024; 2022 claims data; survey of 516 "
     "hospitals across 36 states representing 52,123 acute care beds). Average cost to "
     "rework or appeal one denied claim: $43.84. Nearly 15 percent of claims submitted to "
     "private payers were initially denied. 54.3 percent of private-payer denials were "
     "ultimately overturned and paid. CAVEAT: this is a CLAIM appeal cost used here as a "
     "proxy for prior-authorization denial rework, which is a related but not identical "
     "process.",
     "https://premierinc.com/newsroom/blog/trend-alert-private-payers-retain-profits-by-refusing-or-delaying-legitimate-medical-claims",
     "2026-07-26"),
    ("OPTUM-2024",
     "Optum 2024 Revenue Cycle Denials Index (2023 data). Average denial rate 12 percent in "
     "2023, up from 10 percent in 2020 and 9 percent in 2016. 44 percent of denials were "
     "front-end denials. 84 percent of denials are potentially avoidable, of which 22 "
     "percent are not recoverable. Denial cause breakdown, 2023 average: registration and "
     "eligibility 24.33 percent, missing or invalid claim data 15.89 percent, authorization "
     "and precertification 12.80 percent.",
     "https://marketplace.optum.com/content/dam/change-healthcare/marketplace-assets/outcomes-and-insights/2024-denials-index.pdf",
     "2026-07-26"),
    ("AHA-2026",
     "American Hospital Association, Fast Facts on U.S. Hospitals, 2026 edition, reporting "
     "the 2024 AHA Annual Survey. 6,100 hospitals in the United States and 907,216 staffed "
     "beds. USED ONLY in the cross-check behind assumption A1. Not an input to the model.",
     "https://www.aha.org/statistics/fast-facts-us-hospitals",
     "2026-07-26"),
    ("AMA-2024",
     "American Medical Association prior authorization physician survey, results published "
     "18 June 2024. Physicians reported completing an average of 43 prior authorizations per "
     "week, consuming the equivalent of 12 hours of physician and staff time. 94 percent "
     "reported that prior authorization delays access to necessary care. 24 percent reported "
     "that prior authorization has led to a serious adverse event for a patient in their "
     "care. 35 percent employ staff who work exclusively on prior authorization tasks. USED "
     "FOR CONTEXT ONLY. This figure is NOT multiplied into the volume assumption: 43 per "
     "week times roughly one million active US physicians implies about 2.2 billion prior "
     "authorizations a year, which is roughly seven to eight times CAQH's national estimate. "
     "Using it to size volume would produce a number many times too large while looking well "
     "sourced.",
     "https://www.ama-assn.org/press-center/ama-press-releases/ama-survey-indicates-prior-authorization-wreaks-havoc-patient-care",
     "2026-07-26"),
]

ASSUMPTIONS = [
    ("A1", "Annual prior-auth transactions = 90,000",
     "No public per-hospital prior-authorization volume figure was found. One directional "
     "cross-check exists: CAQH's 2023 national medical prior-authorization volume totals "
     "roughly 280 to 300 million across all modes, and the AHA counts 907,216 staffed US "
     "hospital beds, which is about 309 to 331 transactions per bed per year, or about "
     "93,000 to 99,000 for 300 beds. That cross-check over-attributes national volume to "
     "hospitals and ignores physician-office volume, so it is directional only. 90,000 is "
     "used as the round planning figure, deliberately below the cross-check range. Tested "
     "45,000 to 135,000 on the Sensitivity sheet, and volume verification is a pre-contract "
     "gate in the playbook."),
    ("A2", "Submission mode mix = 33% manual, 32% portal, 35% electronic",
     "NOT anchored to a citable CAQH mode mix. CAQH reports that fully electronic adoption "
     "for prior authorization is one of the lowest among the medical transactions and that "
     "it grew three percentage points, but its volume-by-mode chart could not be resolved "
     "per mode from the published PDF. This mix is therefore a labeled assumption chosen on "
     "the CONSERVATIVE side: it places electronic ABOVE manual, which lowers the blended "
     "baseline cost to $8.22 and therefore lowers the modeled savings. An earlier version of "
     "this model had manual above electronic at 37/31/32, which flattered the case by roughly "
     "7 percent and was corrected in review. Sensitivity table 8 varies the manual share from "
     "20 to 50 percent."),
    ("A3", "Share of prior-auth denials the system appeals = 60%",
     "KFF reports 11.7 percent of Medicare Advantage prior-auth denials were appealed in "
     "2023 and 11.5 percent in 2024, but that is patient and provider initiated across all "
     "settings. A hospital revenue-cycle function with dedicated denial staff appeals far "
     "more. 60 percent is a planning figure. Varied 30 to 90 percent on the Sensitivity "
     "sheet."),
    ("A4", "Share of TOTAL volume on the assisted path = 70%",
     "The binding constraint is payer acceptance of X12 278 and service-line fit, not the "
     "agent. 100 percent is not assumed and is not achievable. This is the single most "
     "important assumption in the model and it is the day-60 go/no-go gate. NOTE THE "
     "DENOMINATOR: this and the break-even solve are both shares of TOTAL annual volume, "
     "never of eligible volume."),
    ("A5", "Human review minutes per assisted transaction = 5",
     "Against the CAQH electronic baseline of 11 provider minutes. The claim is that a "
     "reviewer checks an assembled packet rather than assembling it. Unmeasured. "
     "Instrumented from day 1 of the pilot per the playbook."),
    ("A6", "Labor share of the CAQH electronic unit cost = 70%",
     "CAQH does not decompose its per-transaction cost into labor and non-labor. Holding 30 "
     "percent as fixed overhead that does not scale with review minutes makes the dollar "
     "case materially more conservative than a pure time-based case, and it is the reason "
     "the freed-hours figure valued at the CAQH-implied rate exceeds the modeled dollar "
     "saving."),
    ("A7", "Relative denial reduction within addressable causes = 25%",
     "Applied only to the 28.69 percent of denials that Optum attributes to authorization "
     "and precertification plus missing or invalid claim data, and only on assisted-path "
     "volume. The mechanism is the deterministic missing-field guardrail in the deployed "
     "system. Unmeasured. Varied 0 to 60 percent on the Sensitivity sheet, and the case "
     "still clears at 0 percent."),
    ("A8", "Platform $120,000 per year, implementation $100,000 one-time",
     "A planning price for a single-workflow deployment at a 300-bed system. Not a quote "
     "from any vendor. Varied 60,000 to 240,000 on the Sensitivity sheet. Held constant in "
     "the downside scenario because a contracted price does not move when field performance "
     "does."),
    ("A9", "Internal effort 0.50 FTE in year 1, 0.25 FTE ongoing at $95,000 fully loaded",
     "An implementation analyst, not prior-auth staff. Priced above the CAQH-implied "
     "prior-auth staff rate of $29.92 per hour on purpose; the difference is disclosed on "
     "the Baseline sheet so the two rates are not read as a contradiction."),
    ("A10", "Year 1 realization of steady-state savings = 50%",
     "The agent is not live for the whole first year and the assisted share ramps. A 90-day "
     "rollout followed by a ramp puts roughly half a year of partial benefit into year 1."),
    ("A11", "Discount rate for the three-year NPV = 8%",
     "A mid-size non-profit health system's cost of capital is not public. 8 percent is a "
     "common planning rate. Sensitivity table 10 varies it 5 to 12 percent, and only the NPV "
     "row moves."),
    ("A12", "Cash-releasable share of the modeled savings = 30%",
     "The savings are labor savings. Only the portion that maps to stoppable overtime, "
     "agency or contract spend releases cash in the year it is earned; the rest is released "
     "capacity inside salaried time. 30 percent is a planning figure with nothing measured "
     "behind it, and it is the assumption a CFO will attack first. At 30 percent the "
     "CASH-RELEASABLE net is NEGATIVE, and the model reports that plainly rather than "
     "blending the two figures into one number. Sensitivity table 9 varies it 20 to 80 "
     "percent."),
]


def sheet_sources(wb):
    ws = wb.create_sheet("Sources")
    title_row(ws, "SOURCES AND ASSUMPTIONS", width=4)
    widths(ws, {"A": 14, "B": 78, "C": 62, "D": 20})
    ws.cell(row=2, column=1, value=(
        "Every external figure in this model is listed below with its publisher, year and URL. "
        "Every unsourced figure is listed underneath as an assumption with its reasoning.")).font = SMALL

    r = 4
    section(ws, r, "SOURCED FIGURES", width=4)
    r += 1
    for col, h in enumerate(["Key", "Figure and citation", "URL", "Retrieved"], start=1):
        c = ws.cell(row=r, column=col, value=h)
        c.font = BOLD
        c.fill = HEAD_FILL
    r += 1
    for key, text, url, retrieved in SOURCES:
        ws.cell(row=r, column=1, value=key).font = BOLD
        for col, val in ((2, text), (3, url), (4, retrieved)):
            c = ws.cell(row=r, column=col, value=val)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = BOX
        ws.row_dimensions[r].height = 110
        r += 1

    r += 1
    section(ws, r, "ASSUMPTIONS (NOT SOURCED)", width=4)
    r += 1
    for col, h in enumerate(["Key", "Assumption", "Reasoning and how it is tested"], start=1):
        c = ws.cell(row=r, column=col, value=h)
        c.font = BOLD
        c.fill = HEAD_FILL
    r += 1
    for key, assumption, reasoning in ASSUMPTIONS:
        ws.cell(row=r, column=1, value=key).font = BOLD
        ws.cell(row=r, column=1).fill = ASSUM_FILL
        for col, val in ((2, assumption), (3, reasoning)):
            c = ws.cell(row=r, column=col, value=val)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = BOX
        ws.row_dimensions[r].height = 90
        r += 1

    r += 1
    section(ws, r, "COULD NOT BE SOURCED", width=4)
    r += 1
    for line in [
        "Annual prior-authorization transaction volume for a single hospital or health system of a "
        "given bed size. No published figure was found. See assumption A1.",
        "The CAQH 2023 national prior-authorization volume SPLIT BY MODE. The chart exists in the "
        "report but could not be resolved per mode from the published PDF, and the two candidate "
        "readings each fail a different internal consistency check in the report's own narrative. "
        "This is why assumption A2 is a labeled assumption rather than a citation.",
        "A labor and non-labor decomposition of the CAQH per-transaction cost. CAQH publishes the "
        "total only. See assumption A6.",
        "Prior-authorization denial rates for commercial and Medicaid managed care. The KFF figure "
        "used here is Medicare Advantage only and is applied to the whole book as an approximation.",
        "Any measured effect of an LLM agent on prior-authorization review time or denial rate. "
        "None was found. Assumptions A5 and A7 are unvalidated and are instrumented as day-1 pilot "
        "metrics rather than asserted.",
    ]:
        c = ws.cell(row=r, column=2, value=line)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        c.border = BOX
        ws.row_dimensions[r].height = 45
        r += 1
    return ws


def main():
    wb = Workbook()
    wb.remove(wb.active)
    sheet_readme(wb)
    sheet_inputs(wb)
    sheet_baseline(wb)
    sheet_intervention(wb)
    sheet_savings(wb)
    sheet_scenarios(wb)
    sheet_sensitivity(wb)
    sheet_sources(wb)
    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False
    wb.save(OUT)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
