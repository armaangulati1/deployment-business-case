"""ROI model for the prior-authorization agent deployment at Riverbend Health System (synthetic).

This module is the single source of truth for the arithmetic. build_xlsx.py writes the
same equations into roi_model.xlsx as live Excel formulas, and verify.py recalculates the
workbook with LibreOffice and asserts the two agree.

No claim in this file describes a real customer, a real deployment, or a real outcome.
Riverbend Health System is a fictional composite built for a work sample.
"""

from dataclasses import dataclass, asdict, replace

# ---------------------------------------------------------------------------
# Sourced constants. Every figure here is traceable to SOURCES.md.
# ---------------------------------------------------------------------------

# CAQH 2023 Index, Table "Average Cost and Savings Opportunity per Transaction by
# Mode, Medical", Prior Authorization row. Provider cost per transaction.
COST_MANUAL = 10.97
COST_PORTAL = 8.04
COST_ELECTRONIC = 5.79

# CAQH 2023 Index, Table "Average, Minimum and Maximum Provider Time Spent Conducting
# Transactions, Medical", Prior Authorization row. Provider minutes per transaction.
MIN_MANUAL = 22
MIN_PORTAL = 16
MIN_ELECTRONIC = 11

# KFF analysis of CMS data: 6.4 percent of the 49.8 million prior authorization
# requests sent to Medicare Advantage insurers in 2023 were denied.
PA_DENIAL_RATE = 0.064

# Premier Inc. survey of 516 hospitals, 2022 claims data, published March 2024.
# Average cost to rework or appeal one denied claim.
REWORK_COST_PER_APPEAL = 43.84

# Optum 2024 Revenue Cycle Denials Index, 2023 data. Share of denials by cause:
# authorization and precertification 12.80 percent, missing or invalid claim data
# 15.89 percent. Their sum is the share of denial causes this deployment can plausibly
# influence. Registration and eligibility (24.33 percent) is deliberately excluded
# because a prior-authorization agent does not touch patient registration.
ADDRESSABLE_DENIAL_CAUSE_SHARE = 0.1280 + 0.1589  # 0.2869

# KFF's January 2026 brief reports 7.7 percent of 52.8 million Medicare Advantage prior
# authorization determinations denied in 2024, up from 6.4 percent in 2023. The model uses
# the 2023 figure deliberately, because the whole model is built on the 2023 CAQH cost year
# and mixing data years inside one baseline is how a model quietly stops reconciling. The
# 2024 rate is higher, so this choice makes the denial component conservative.
PA_DENIAL_RATE_2024 = 0.077

HOURS_PER_FTE_YEAR = 2080

# Discount rate for the three-year NPV. ASSUMPTION. A mid-size non-profit health system's
# cost of capital is not public; 8 percent is a common planning rate and is varied on the
# Sensitivity sheet.
DISCOUNT_RATE = 0.08


@dataclass(frozen=True)
class Inputs:
    """Every field is an input. Fields marked ASSUMPTION in SOURCES.md are not sourced."""

    # Baseline volume and mode mix
    annual_pa_volume: float = 90_000          # ASSUMPTION
    # ASSUMPTION. NOT anchored to a citable CAQH mode mix: the 2023 Index's volume-by-mode
    # chart could not be resolved per mode from the published PDF (see SOURCES.md A2). This
    # mix places electronic ABOVE manual, which lowers the baseline blended cost and
    # therefore lowers the modeled savings. An earlier version of this model had manual
    # above electronic, which flattered the case by roughly 7 percent.
    mix_manual: float = 0.33
    mix_portal: float = 0.32
    mix_electronic: float = 0.35

    # Baseline denial and rework behaviour
    pa_denial_rate: float = PA_DENIAL_RATE    # sourced (KFF)
    appeal_rate: float = 0.60                 # ASSUMPTION
    rework_cost_per_appeal: float = REWORK_COST_PER_APPEAL  # sourced (Premier)
    addressable_denial_cause_share: float = ADDRESSABLE_DENIAL_CAUSE_SHARE  # sourced (Optum)

    # Intervention performance
    in_scope_share: float = 0.70              # ASSUMPTION
    assisted_review_minutes: float = 5.0      # ASSUMPTION
    labor_share_of_electronic_cost: float = 0.70  # ASSUMPTION
    denial_reduction_within_addressable: float = 0.25  # ASSUMPTION

    # Cost of the deployment
    platform_annual_cost: float = 120_000     # ASSUMPTION (contracted price)
    implementation_one_time_cost: float = 100_000  # ASSUMPTION
    internal_fte_year_1: float = 0.50         # ASSUMPTION
    internal_fte_ongoing: float = 0.25        # ASSUMPTION
    fully_loaded_analyst_cost: float = 95_000  # ASSUMPTION
    year_1_realization: float = 0.50          # ASSUMPTION (ramp)
    discount_rate: float = DISCOUNT_RATE      # ASSUMPTION

    # Share of the modeled savings that is CASH-RELEASABLE, meaning it maps to overtime,
    # agency or contract labor the system can actually stop paying, rather than to freed
    # minutes inside salaried staff time. ASSUMPTION. This is the number a CFO will attack
    # first and it is the reason the business case reports two bottom lines.
    cash_releasable_share: float = 0.30       # ASSUMPTION


def compute(i: Inputs) -> dict:
    """Return every derived quantity. Keys match the named cells in roi_model.xlsx."""

    # --- Baseline -----------------------------------------------------------
    blended_baseline_cost = (
        i.mix_manual * COST_MANUAL
        + i.mix_portal * COST_PORTAL
        + i.mix_electronic * COST_ELECTRONIC
    )
    blended_baseline_minutes = (
        i.mix_manual * MIN_MANUAL
        + i.mix_portal * MIN_PORTAL
        + i.mix_electronic * MIN_ELECTRONIC
    )
    baseline_transaction_cost = i.annual_pa_volume * blended_baseline_cost
    baseline_denials = i.annual_pa_volume * i.pa_denial_rate
    baseline_appeals = baseline_denials * i.appeal_rate
    baseline_rework_cost = baseline_appeals * i.rework_cost_per_appeal
    baseline_total_cost = baseline_transaction_cost + baseline_rework_cost

    # --- Intervention -------------------------------------------------------
    # An assisted transaction keeps the non-labor portion of the CAQH electronic
    # per-transaction cost intact and scales only the labor portion by the ratio of
    # assisted review minutes to CAQH electronic minutes. The model therefore does not
    # credit the full minute reduction as dollars.
    non_labor = COST_ELECTRONIC * (1 - i.labor_share_of_electronic_cost)
    labor = COST_ELECTRONIC * i.labor_share_of_electronic_cost
    assisted_cost_per_txn = non_labor + labor * (i.assisted_review_minutes / MIN_ELECTRONIC)

    in_scope_txns = i.annual_pa_volume * i.in_scope_share
    out_of_scope_txns = i.annual_pa_volume - in_scope_txns

    intervention_transaction_cost = (
        in_scope_txns * assisted_cost_per_txn + out_of_scope_txns * blended_baseline_cost
    )
    transaction_savings = baseline_transaction_cost - intervention_transaction_cost

    denials_avoided = (
        in_scope_txns
        * i.pa_denial_rate
        * i.addressable_denial_cause_share
        * i.denial_reduction_within_addressable
    )
    rework_savings = denials_avoided * i.appeal_rate * i.rework_cost_per_appeal

    gross_annual_savings = transaction_savings + rework_savings

    # --- Cost of the deployment --------------------------------------------
    annual_run_cost = i.platform_annual_cost + i.internal_fte_ongoing * i.fully_loaded_analyst_cost
    year_1_cost = (
        i.implementation_one_time_cost
        + i.platform_annual_cost
        + i.internal_fte_year_1 * i.fully_loaded_analyst_cost
    )
    year_1_gross_savings = gross_annual_savings * i.year_1_realization
    year_1_net = year_1_gross_savings - year_1_cost
    steady_state_net = gross_annual_savings - annual_run_cost

    three_year_net = year_1_net + 2 * steady_state_net
    three_year_cost = year_1_cost + 2 * annual_run_cost
    three_year_return_on_cost = three_year_net / three_year_cost if three_year_cost else 0.0

    # Three-year NPV of the net cash flows, discounted at end of each year.
    d = 1 + i.discount_rate
    three_year_npv = year_1_net / d + steady_state_net / d**2 + steady_state_net / d**3

    # --- Cash-releasable versus capacity-released ---------------------------
    # The savings above are labor savings. Only the portion that maps to stoppable
    # overtime, agency or contract spend releases cash in the year it is earned. The rest
    # is released capacity, which is real but which a CFO cannot book as a cost reduction.
    cash_releasable_savings = gross_annual_savings * i.cash_releasable_share
    capacity_released_savings = gross_annual_savings - cash_releasable_savings
    cash_releasable_net = cash_releasable_savings - annual_run_cost
    breakeven_cash_releasable_share = (
        annual_run_cost / gross_annual_savings if gross_annual_savings > 0 else None
    )

    # Payback month, measured from the start of year 1. Returns None when the steady
    # state does not recover the year-1 deficit.
    if steady_state_net > 0 and year_1_net < 0:
        payback_month = 12 + (-year_1_net) / (steady_state_net / 12)
    elif year_1_net >= 0:
        payback_month = 12.0
    else:
        payback_month = None

    # --- Operational view (NOT additive to the dollar savings above) --------
    minutes_saved = in_scope_txns * (blended_baseline_minutes - i.assisted_review_minutes)
    hours_saved = minutes_saved / 60
    fte_equivalents_freed = hours_saved / HOURS_PER_FTE_YEAR
    caqh_implied_hourly_rate = COST_MANUAL / (MIN_MANUAL / 60)

    # --- Break-even solves --------------------------------------------------
    savings_per_in_scope_txn = (blended_baseline_cost - assisted_cost_per_txn) + (
        i.pa_denial_rate
        * i.addressable_denial_cause_share
        * i.denial_reduction_within_addressable
        * i.appeal_rate
        * i.rework_cost_per_appeal
    )
    breakeven_in_scope_txns = (
        annual_run_cost / savings_per_in_scope_txn if savings_per_in_scope_txn > 0 else None
    )
    breakeven_in_scope_share = (
        breakeven_in_scope_txns / i.annual_pa_volume if breakeven_in_scope_txns else None
    )
    breakeven_volume_at_current_scope = (
        annual_run_cost / (i.in_scope_share * savings_per_in_scope_txn)
        if savings_per_in_scope_txn > 0 and i.in_scope_share > 0
        else None
    )

    return {
        "blended_baseline_cost": blended_baseline_cost,
        "blended_baseline_minutes": blended_baseline_minutes,
        "baseline_transaction_cost": baseline_transaction_cost,
        "baseline_denials": baseline_denials,
        "baseline_appeals": baseline_appeals,
        "baseline_rework_cost": baseline_rework_cost,
        "baseline_total_cost": baseline_total_cost,
        "assisted_cost_per_txn": assisted_cost_per_txn,
        "in_scope_txns": in_scope_txns,
        "out_of_scope_txns": out_of_scope_txns,
        "intervention_transaction_cost": intervention_transaction_cost,
        "transaction_savings": transaction_savings,
        "denials_avoided": denials_avoided,
        "rework_savings": rework_savings,
        "gross_annual_savings": gross_annual_savings,
        "annual_run_cost": annual_run_cost,
        "year_1_cost": year_1_cost,
        "year_1_gross_savings": year_1_gross_savings,
        "year_1_net": year_1_net,
        "steady_state_net": steady_state_net,
        "three_year_net": three_year_net,
        "three_year_cost": three_year_cost,
        "three_year_return_on_cost": three_year_return_on_cost,
        "three_year_npv": three_year_npv,
        "cash_releasable_savings": cash_releasable_savings,
        "capacity_released_savings": capacity_released_savings,
        "cash_releasable_net": cash_releasable_net,
        "breakeven_cash_releasable_share": breakeven_cash_releasable_share,
        "payback_month": payback_month,
        "minutes_saved": minutes_saved,
        "hours_saved": hours_saved,
        "fte_equivalents_freed": fte_equivalents_freed,
        "caqh_implied_hourly_rate": caqh_implied_hourly_rate,
        "savings_per_in_scope_txn": savings_per_in_scope_txn,
        # NOTE: these two are DIFFERENT quantities and were conflated in an earlier draft.
        # breakeven_in_scope_txns = assisted transactions needed to cover the run cost.
        # breakeven_volume_at_current_scope = TOTAL annual volume needed at the assumed
        # assisted share. The second is the first divided by in_scope_share.
        "breakeven_in_scope_txns": breakeven_in_scope_txns,
        "breakeven_in_scope_share": breakeven_in_scope_share,
        "breakeven_volume_at_current_scope": breakeven_volume_at_current_scope,
    }


def with_manual_share(base: Inputs, manual: float) -> Inputs:
    """Dial the manual share while holding the portal share fixed.

    Electronic absorbs the remainder. Used for the mode-mix sensitivity table, because a
    mix is three numbers that must sum to one and therefore needs a single dial.
    """
    return replace(base, mix_manual=manual, mix_electronic=1.0 - manual - base.mix_portal)


CENTRAL = Inputs()

# The downside case varies only the drivers that field performance can move. The
# platform price is contracted, so it is held constant. Internal effort rises because a
# deployment that underperforms consumes more analyst time, not less.
DOWNSIDE = replace(
    CENTRAL,
    annual_pa_volume=72_000,
    in_scope_share=0.45,
    assisted_review_minutes=8.0,
    labor_share_of_electronic_cost=0.60,
    denial_reduction_within_addressable=0.10,
    internal_fte_ongoing=0.35,
)

UPSIDE = replace(
    CENTRAL,
    annual_pa_volume=110_000,
    in_scope_share=0.85,
    assisted_review_minutes=4.0,
    labor_share_of_electronic_cost=0.75,
    denial_reduction_within_addressable=0.35,
)

SCENARIOS = {"Downside": DOWNSIDE, "Central": CENTRAL, "Upside": UPSIDE}


if __name__ == "__main__":
    for name, inp in SCENARIOS.items():
        r = compute(inp)
        pb = r["payback_month"]
        print(f"--- {name} ---")
        print(f"  baseline addressable cost   ${r['baseline_total_cost']:>12,.0f}")
        print(f"  assisted cost per txn       ${r['assisted_cost_per_txn']:>12,.2f}")
        print(f"  gross annual savings        ${r['gross_annual_savings']:>12,.0f}")
        print(f"  annual run cost             ${r['annual_run_cost']:>12,.0f}")
        print(f"  steady-state net per year   ${r['steady_state_net']:>12,.0f}")
        print(f"  year 1 net                  ${r['year_1_net']:>12,.0f}")
        print(f"  three-year net              ${r['three_year_net']:>12,.0f}")
        print(f"  three-year return on cost    {r['three_year_return_on_cost']:>12.1%}")
        print(f"  three-year NPV at 8%        ${r['three_year_npv']:>12,.0f}")
        print(f"  payback month               {('never' if pb is None else f'{pb:.1f}'):>13}")
        print(f"  break-even assisted share    {r['breakeven_in_scope_share']:>12.1%}")
        print(f"  break-even assisted txns    {r['annual_run_cost']/r['savings_per_in_scope_txn']:>13,.0f}")
        print(f"  break-even TOTAL volume     {r['breakeven_volume_at_current_scope']:>13,.0f}")
        print(f"  cash-releasable savings     ${r['cash_releasable_savings']:>12,.0f}")
        print(f"  cash-releasable net         ${r['cash_releasable_net']:>12,.0f}")
        print(f"  break-even cash-rel. share   {r['breakeven_cash_releasable_share']:>12.1%}")
        print(f"  FTE-equivalents freed        {r['fte_equivalents_freed']:>12.1f}  (not additive)")
    c = compute(CENTRAL)
    print()
    print(f"CAQH-implied prior-auth staff rate: ${c['caqh_implied_hourly_rate']:.2f}/hour")
    print(f"Time-valued saving  {c['hours_saved']:,.0f} h x ${c['caqh_implied_hourly_rate']:.2f} "
          f"= ${c['hours_saved'] * c['caqh_implied_hourly_rate']:,.0f}")
    print(f"Modeled dollar saving on the same volume     = ${c['transaction_savings']:,.0f}")
    print("Gap is the non-labor floor plus the A6 haircut, not an inconsistency.")
