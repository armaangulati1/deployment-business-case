# Sources and Assumptions

Every external figure used in [roi_model.xlsx](roi_model.xlsx), [BUSINESS_CASE.md](BUSINESS_CASE.md), [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md) and [QBR_SAMPLE.md](QBR_SAMPLE.md) is listed here with its publisher, year, URL and caveat. Every figure that is not sourced is listed underneath as an assumption with its reasoning and the range it is tested across. Figures that could not be sourced at all are listed last.

All URLs were retrieved on **2026-07-26**.

---

## 1. Sourced figures

### CAQH-2023

**2023 CAQH Index Report**, CAQH Explorations, published January 2024, reporting 2023 data.
https://www.caqh.org/hubfs/43908627/drupal/2024-01/2023_CAQH_Index_Report.pdf

Read directly from the report's own tables rather than from secondary coverage.

From "Average Cost and Savings Opportunity per Transaction by Mode, Medical", Prior Authorization row, **provider cost per transaction**:

| Mode | Plan cost | Provider cost | Industry cost | Provider savings opportunity |
|---|---|---|---|---|
| Manual | $3.52 | **$10.97** | $14.49 | $5.18 |
| Partial (web portal, IVR) | $0.05 | **$8.04** | $8.09 | $2.25 |
| Electronic (ASC X12N 278) | $0.05 | **$5.79** | $5.84 | n/a |

From "Average, Minimum and Maximum Provider Time Spent Conducting Transactions, Medical", Prior Authorization row, **provider minutes per transaction**:

| Mode | Average | Min | Max | Average time savings opportunity |
|---|---|---|---|---|
| Manual | **22** | 2 | 48 | 11 |
| Partial | **16** | 1 | 45 | 5 |
| Electronic | **11** | under 1 | 27 | n/a |

Also used for context, from the same report: fully electronic adoption of prior authorization "remains one of the lowest among the medical transactions"; medical prior-authorization volume grew 23 percent year over year with electronic volume growing 61 percent; the medical industry's prior-authorization cost savings opportunity is $494 million annually.

Eligibility and benefit verification figures used in the expansion sizing come from the same table: provider cost $7.97 manual against $2.18 electronic; provider minutes 20 manual against 4 electronic.

**VOLUME-BY-MODE LIMITATION, which is why the model's mode mix is an assumption rather than a citation.** The report contains a chart titled "Estimated National Volume of Prior Authorization by Mode" for 2021 to 2023. It could **not** be resolved per mode from the published PDF. Text extraction returns the bar labels ordered by height rather than by mode, and the two candidate readings each fail a different internal consistency check in the report's own narrative: one implies a mode decreased in a year the report says all modes increased, and another produces a total inconsistent with the stated 23 percent growth. Totals in the range of roughly 280 to 300 million transactions across all modes are consistent with the growth statement, but **the per-mode split is not citable at the precision this model would need**. Assumption A2 is therefore a labeled assumption and is deliberately set on the conservative side. An earlier draft of this model cited a mode mix as CAQH-anchored when it was not, and that error flattered the case by roughly 7 percent.

**Adoption wording.** The report's own phrasing is that fully electronic adoption for prior authorization "remains **one of the lowest** among the medical transactions". It is not the lowest; attachments adoption is lower. Any document in this repository that drops the hedge is misquoting the source.

**Caveat.** These are national averages across all provider types. CAQH notes that specialists and behavioral health providers report spending more time than generalists. A single health system's true unit cost is unknown until a time study is run, which is why the playbook makes a baseline time study a pre-go-live item.

---

### KFF-2023

**KFF analysis of CMS Medicare Advantage prior authorization data**, 2023 data year.
https://www.kff.org/medicare/issue-brief/nearly-50-million-prior-authorization-requests-were-sent-to-medicare-advantage-insurers-in-2023/

- 49.8 million prior authorization requests were submitted to Medicare Advantage insurers in 2023.
- **6.4 percent were denied**, which is approximately 3.19 million determinations.
- 11.7 percent of denied requests were appealed.
- More than eight in ten appeals overturned the initial denial.

**CURRENCY NOTE.** The KFF URL above now serves the **January 2026 brief covering 2024**, which reports 52.8 million determinations, 4.1 million denied (**7.7 percent**), 11.5 percent of denials appealed and 80.7 percent of appeals overturned. The model continues to use the **2023** rate of 6.4 percent, deliberately, so that the entire baseline sits on the same data year as the 2023 CAQH cost and time figures. Mixing data years inside one baseline is how a model quietly stops reconciling with itself. The choice is also conservative in the only direction that matters here: the 2024 denial rate is **higher**, so using 2023 understates both the baseline rework cost and the savings available from the denial mechanism.

**Caveat, and it is material.** This is Medicare Advantage only. Commercial and Medicaid managed care prior-authorization denial rates differ and are not covered by this figure. The model applies 6.4 percent to the synthetic client's whole book as an approximation, and the Sensitivity sheet does not vary it, so a reader who believes the true rate is materially different should treat the denial component of the savings as correspondingly uncertain. That component is small: setting the denial mechanism to zero still leaves the central case at $148,600 net a year.

The 11.7 percent appeal rate is **not** used in the model. See assumption A3.

---

### PREMIER-2024

**Premier Inc., "Trend Alert: Private Payers Retain Profits by Refusing or Delaying Legitimate Medical Claims"**, published March 2024, covering 2022 claims data. Survey of 516 hospitals across 36 states representing 52,123 acute care beds, fielded October to December 2023.
https://premierinc.com/newsroom/blog/trend-alert-private-payers-retain-profits-by-refusing-or-delaying-legitimate-medical-claims

- **Average cost to rework or appeal one denied claim: $43.84.**
- Nearly 15 percent of claims submitted to private payers were initially denied.
- 54.3 percent of private-payer denials were ultimately overturned and paid.
- US providers spend an estimated $19.7 billion a year fighting denials, of which $10.6 billion is spent on claims that should have been paid initially.

**Caveat.** $43.84 is a **claim** appeal cost. The model applies it to **prior-authorization denial** rework, which is a related but not identical process. Prior-authorization appeals may be cheaper because they occur earlier and involve less assembled documentation, or more expensive because they are more likely to require clinical peer review. The direction of the error is unknown. It is used as the best available proxy and labeled as one.

---

### OPTUM-2024

**Optum 2024 Revenue Cycle Denials Index**, reporting 2023 data.
https://marketplace.optum.com/content/dam/change-healthcare/marketplace-assets/outcomes-and-insights/2024-denials-index.pdf

- Average denial rate 12 percent in 2023, up from 10 percent in 2020 and 9 percent in 2016.
- 44 percent of denials were front-end denials.
- 84 percent of denials are potentially avoidable, of which 22 percent are not recoverable.

Denial cause breakdown, 2023 average:

| Cause | Share of denials | Used in the model? |
|---|---|---|
| Registration and eligibility | 24.33% | **No.** Deliberately excluded. A prior-authorization agent does not touch patient registration. |
| Missing or invalid claim data | 15.89% | Yes |
| Authorization and precertification | 12.80% | Yes |

The model's **addressable denial-cause share of 28.69 percent** is the sum of the last two rows. Excluding registration and eligibility costs the business case roughly its largest available denial category, and it is excluded because claiming it would be claiming credit for a workflow this deployment does not run.

---

### AMA-2024

**American Medical Association prior authorization physician survey**, results published 18 June 2024.
https://www.ama-assn.org/press-center/ama-press-releases/ama-survey-indicates-prior-authorization-wreaks-havoc-patient-care

- Physicians reported completing an average of 43 prior authorizations per week.
- Prior-authorization requirements consume the equivalent of 12 hours of physician and staff time per physician per week.
- 94 percent reported that prior authorization delays access to necessary care.
- 24 percent reported that prior authorization has led to a serious adverse event for a patient in their care, including hospitalization, permanent impairment or death.
- 35 percent employ staff who work exclusively on prior-authorization tasks.

**USED FOR CONTEXT ONLY. This figure is deliberately not multiplied into the volume assumption.** Multiplying 43 per physician per week by a physician count is the obvious way to size volume, and it is wrong. Multiplying 43 per physician per week by roughly one million active US physicians implies about **2.2 billion** prior authorizations a year, against CAQH's national estimate in the range of **280 to 300 million** medical prior-authorization transactions across all modes. That is a discrepancy of roughly **seven to eight times**. The two do not reconcile, most likely because the AMA figure is self-reported by a survey population weighted toward high-burden specialties and may count practice-level rather than physician-level volume. Using it to build a volume estimate would produce a number many times too large while looking well sourced. It is cited for the burden narrative and for nothing else.

---

### AHA-2026

**American Hospital Association, Fast Facts on U.S. Hospitals, 2026 edition**, reporting the 2024 AHA Annual Survey.
https://www.aha.org/statistics/fast-facts-us-hospitals

- 6,100 hospitals in the United States.
- **907,216 staffed beds** across all US hospitals.

Used only in the cross-check behind assumption A1. It is not an input to the model.

---

## 2. Assumptions, which are not sourced

Every one of these appears in orange on the Inputs sheet of the workbook.

| Key | Assumption | Reasoning | How it is tested |
|---|---|---|---|
| **A1** | Annual prior-auth transactions = 90,000 | No public per-hospital prior-authorization volume figure was found. One directional cross-check exists: CAQH's 2023 national medical prior-authorization volume totals roughly 280 to 300 million across all modes, and the AHA counts 907,216 staffed US hospital beds, which is about 309 to 331 transactions per bed per year, or about 93,000 to 99,000 for 300 beds. That cross-check over-attributes national volume to hospitals and ignores physician-office volume, so it is directional only, and 90,000 is used as the round planning figure deliberately below the range. | Sensitivity table 2 varies 45,000 to 135,000. Two-way grid 11 crosses it with assisted share. Volume verification is a pre-contract gate in the playbook. |
| **A2** | Submission mode mix = 33% manual, 32% portal, 35% electronic | **NOT anchored to a citable CAQH mode mix**, despite an earlier draft of this file claiming it was. CAQH reports that fully electronic adoption for prior authorization is one of the lowest among the medical transactions and grew three percentage points, but its volume-by-mode chart could not be resolved per mode from the published PDF. This mix is a labeled assumption chosen on the **conservative** side: it places electronic **above** manual, which lowers the blended baseline to $8.22 and therefore lowers the modeled savings. The earlier 37/31/32 reversal flattered the case by roughly 7 percent. | **Sensitivity table 8** varies the manual share from 20 to 50 percent with portal held at 32 percent. At 20 percent manual the central case nets $113,800 and break-even rises to 39.1 percent. At 50 percent manual it nets $211,700 and break-even falls to 28.3 percent. |
| **A3** | Share of prior-auth denials the system appeals = 60% | KFF reports 11.7 percent of Medicare Advantage prior-auth denials were appealed in 2023 and 11.5 percent in 2024, but that is patient and provider initiated across all settings. A hospital revenue-cycle function with dedicated denial staff appeals materially more. 60 percent is a planning figure with nothing measured behind it. | Sensitivity table 7 varies 30 to 90 percent. The case clears at every value tested. |
| **A4** | Share of **total** volume on the assisted path = 70% | The binding constraint is payer acceptance of X12 278 and service-line fit, not the agent. 100 percent is not assumed and is not achievable. **This is the single most important assumption in the model.** Note the denominator: this and the break-even solve are shares of TOTAL annual volume, never of eligible volume. | Sensitivity table 1 varies 30 to 90 percent. It is the day-60 contractual gate, and the break-even solve of 33.5 percent is the headline number in the business case. |
| **A5** | Human review minutes per assisted transaction = 5 | Against the CAQH electronic baseline of 11 provider minutes. The claim is that a reviewer checks an assembled packet rather than assembling it. Nothing measures this. | Sensitivity table 3 varies 3 to 11 minutes. At 11 minutes, meaning the agent saves no time beyond the mode shift, the central case falls from $156,200 to $16,900. It is the second day-60 gate. |
| **A6** | Labor share of the CAQH electronic unit cost = 70% | CAQH publishes a total per-transaction cost and does not decompose it into labor and non-labor. Holding 30 percent as fixed overhead that does not scale with review minutes makes the dollar case more conservative than a pure time-based case, and it is the reason the freed-hours figure valued at the CAQH-implied rate ($352,800) exceeds the modeled dollar saving ($292,300). | Sensitivity table 6 varies 50 to 90 percent. |
| **A7** | Relative denial reduction within addressable causes = 25% | Applied only to the 28.69 percent of denial causes Optum attributes to authorization, precertification, and missing or invalid claim data, and only to assisted-path volume. The mechanism is the deterministic missing-field guardrail. Nothing measures this. | Sensitivity table 5 varies 0 to 60 percent. **The case clears at 0 percent** ($148,600 net), so the business case does not depend on this mechanism at all. |
| **A8** | Platform $120,000 a year, implementation $100,000 one-time | A planning price for a single-workflow deployment at a 300-bed system. Not a quote from any vendor and not benchmarked against one. The implementation figure carries the outbound 278 generation and packet-assembly build, which is roadmap rather than shipped. | Sensitivity table 4 varies the annual figure 60,000 to 240,000. Held constant in the downside scenario, because a contracted price does not move when field performance does. |
| **A9** | Internal effort 0.50 FTE year 1, 0.25 FTE ongoing at $95,000 fully loaded | An implementation analyst, not prior-auth staff. Priced above the CAQH-implied prior-auth staff rate of $29.92 per hour on purpose, and the difference is disclosed on the Baseline sheet so the two rates are not read as a contradiction. | Rises to 0.35 FTE ongoing in the downside scenario, because a deployment that underperforms consumes more analyst time rather than less. |
| **A10** | Year 1 realization of steady-state savings = 50% | The agent is not live for the whole first year and the assisted share ramps. A 90-day rollout followed by a ramp puts roughly half a year of partial benefit into year 1. | Affects the year-1 net and therefore the payback month and the NPV. It does not affect the steady-state case. |
| **A11** | Discount rate for the three-year NPV = 8% | A mid-size non-profit health system's cost of capital is not public. 8 percent is a common planning rate. | Sensitivity table 10 varies it 5 to 12 percent. Only the NPV row moves; steady-state net is undiscounted by construction. |
| **A12** | Cash-releasable share of the modeled savings = 30% | Every dollar in this model is a labor dollar. Only the portion mapping to stoppable overtime, agency or contract spend releases cash in the year it is earned; the rest is released capacity inside salaried time. 30 percent is a planning figure with nothing behind it, and it is the assumption a CFO attacks first. **At 30 percent the cash-releasable net is negative $53,800**, and the break-even cash-releasable share is 47.9 percent. The model reports both bottom lines rather than blending them. | Sensitivity table 9 varies it 20 to 80 percent, and the Savings sheet carries the cash-releasable net and its break-even solve as live formulas. |

Two figures in the QBR are synthetic operating results rather than assumptions in the model: the day-90 assisted share of 38 percent and the measured review time of 6.4 minutes. They are invented to illustrate a realistic mid-ramp position and they are labeled as a work sample throughout.

---

## 3. Could not be sourced

Recorded here so that nobody has to repeat the search.

1. **Annual prior-authorization transaction volume for a single hospital or health system of a given bed size.** No published figure was found. Two targeted searches for a per-bed or per-hospital anchor returned nothing usable. National volume (CAQH) and national staffed beds (AHA) are both published, so a per-bed cross-check is possible, but the ratio between them is not a measured per-hospital figure and it over-attributes physician-office volume to hospitals. Assumption A1 is the workaround and the model is run across a three-fold volume range because of it.
2. **The CAQH 2023 national prior-authorization volume split by mode.** The chart exists in the report but could not be resolved per mode from the published PDF, and the two candidate readings each fail a different internal consistency check in the report's own narrative. This is why assumption A2 is a labeled assumption rather than a citation, and it is why A1's cross-check uses a 280 to 300 million range rather than a point estimate.
3. **A labor and non-labor decomposition of the CAQH per-transaction cost.** CAQH publishes the total only. Assumption A6 is the workaround.
4. **Prior-authorization denial rates for commercial and Medicaid managed care.** The KFF figure used here is Medicare Advantage only, and it is applied to the synthetic client's whole book as an approximation.
5. **Any measured effect of an LLM agent on prior-authorization review time or denial rate.** None was found in any published source. Assumptions A5 and A7 are unvalidated. They are therefore instrumented as day-one pilot metrics with a contractual gate rather than asserted as benefits, which is the only honest way to carry an unvalidated assumption into a business case.
6. **The share of health-system prior-authorization labor savings that is cash-releasable rather than capacity-released.** No published benchmark was found for how much freed revenue-cycle labor converts to stopped overtime, agency or contract spend. Assumption A12 sets it at 30 percent as a planning figure, the model reports the cash bottom line separately at that rate, and the playbook makes finance measure the realized share from day 90 rather than leaving it as an assumption forever.

---

## 4. A note on the product's own numbers

The deployed product in this business case is [clinical-ops-copilot](https://github.com/armaangulati1/clinical-ops-copilot), a public repository built by the author. Two of its published figures appear in these documents and both carry mandatory framing.

**The X12 278 layer runs in the utilization-review direction.** It parses inbound 278 health-care-services-review requests and generates 278 responses, which is the payer side. The provider-side capability the business case prices, outbound 278 request generation plus automated packet assembly, is **roadmap rather than built**. The business case says so in section 2, carries the work in its implementation cost, and tracks the schedule exposure as risk 10.

**93.7% macro-F1** is decision agreement on a **locked held-out split of 16 synthetic cases**. It is not an accuracy claim about real clinical decisions, it is not a measure of real-world performance, and **it is not an automation rate**. The model does not convert it into one. Any business case that turns an eval score into a percentage of live volume is asserting something its evidence does not support, and section 1 of the README says so explicitly.

**9/9 exact-match with 1.000 precision and recall per class** for the X12 835 denial-triage layer referenced in the expansion path is agreement with the author's own labels on a **9-claim self-authored fixture set**, using an **invented denial-code vocabulary** on synthetic data rather than real CARC or RARC content. It measures rule correctness against self-written goldens and it measures nothing about real-world denial-management accuracy.

The system runs on synthetic data. It has never processed a real patient record, it has never been used in production, and it has no customers.

