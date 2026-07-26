# Business Case: Prior-Authorization Agent Deployment

**To:** Executive Sponsor, Riverbend Health System (synthetic client)
**From:** Deployment Strategy
**Date:** 2026-07-26
**Decision requested:** Approve a 90-day paid pilot on outpatient prior authorization, with a contractual exit at day 60 if two named metrics miss their gates.

> **This is a work sample.** Riverbend Health System is a fictional 300-bed health system. No real customer, engagement or outcome is described. External economics are real and cited in [SOURCES.md](SOURCES.md). Unsourced figures are labeled ASSUMPTION in [roi_model.xlsx](roi_model.xlsx) and listed with their reasoning.

**A note on denominators before any number appears.** Every share of volume in this memo, including the break-even solve, is a share of **total** annual prior-authorization volume. It is never a share of eligible volume. The two produce very different numbers and the second one flatters, so the model, the playbook and the quarterly review all use total volume and label it every time.

---

## 1. The problem, in Riverbend's numbers

Riverbend processes an estimated 90,000 outpatient prior-authorization requests a year. That volume figure is an assumption, and section 5 explains why it is the first thing verified.

The cost of that work is not an assumption. The CAQH 2023 Index measures what a prior authorization costs a provider organization by submission mode:

| Submission mode | Provider cost per request | Provider minutes per request |
|---|---|---|
| Fully manual (phone, fax, mail) | $10.97 | 22 |
| Payer web portal or IVR | $8.04 | 16 |
| Fully electronic (X12 278) | $5.79 | 11 |

CAQH describes fully electronic adoption for prior authorization as **one of the lowest** among the medical administrative transactions it tracks, growing three percentage points in 2023. At Riverbend's assumed mix of 33% manual, 32% portal and 35% electronic, the blended cost is **$8.22 per request** and the blended handling time is 16.2 minutes. That is **$739,700 a year in transaction handling** and 24,300 hours of staff time.

The mode mix is an assumption rather than a citation, and it is a deliberately conservative one. CAQH's volume-by-mode chart could not be resolved per mode from the published PDF, so rather than cite a number the report does not clearly state, the model assumes electronic sits **above** manual. That lowers the baseline and therefore lowers the savings. An earlier draft of this model had the reverse, which flattered the case by roughly 7 percent.

Denials add a second layer. KFF's analysis of CMS data found that 6.4% of the 49.8 million prior-authorization requests sent to Medicare Advantage insurers in 2023 were denied. Premier's survey of 516 hospitals put the average cost of reworking or appealing one denied claim at $43.84. Applying those to Riverbend's volume, and assuming the system appeals 60% of its denials, gives **$151,500 a year in rework**.

**Total addressable annual cost: $891,300.**

Two further findings shape what a deployment can and cannot attack. The Optum 2024 Revenue Cycle Denials Index found that 84% of denials are potentially avoidable, and it breaks denial causes down: registration and eligibility 24.33%, missing or invalid claim data 15.89%, authorization and precertification 12.80%. Only the last two are inside a prior-authorization agent's reach. Registration is a different workflow with different owners, and the model does not claim credit for it.

## 2. What is being proposed

Deploy an agent that sits between the ordering clinician and the payer. For each request in scope, it assembles the authorization packet from the chart, checks the assembled packet against the payer's published policy, and produces a completed draft with a recommended decision. A human reviews the draft and approves or rejects it. Where the payer accepts an X12 278 transaction, the approved request is submitted electronically instead of by phone or portal.

**What is built today and what is roadmap, stated plainly.** The system's decision engine, its FHIR fact resolution, its policy check, its approval gate and its missing-field guardrail are built and public. Its X12 278 layer is built **in the utilization-review direction**: it parses inbound 278 health-care-services-review requests and generates 278 responses, which is the payer side of that conversation. **The provider-side capability this business case prices, meaning outbound 278 request generation and automated packet assembly, is roadmap rather than built.** The parser, the segment-level error handling and the schema boundary are reusable, and the direction of travel is a build rather than a research problem, but nobody should read this memo as pricing shipped functionality end to end. The implementation cost in section 3 carries that work, and risk 10 in section 5 carries the schedule exposure.

Three properties of the system matter to this business case:

1. **A human approves every decision.** The agent has a human-in-the-loop approval gate. Nothing goes to a payer unattended. The savings therefore come from reducing the minutes a reviewer spends per request, not from removing reviewers from the loop.
2. **A deterministic guardrail blocks incomplete submissions.** Requests missing required fields are held rather than sent. This is the mechanism behind the denial reduction in section 3, and it is a deterministic rule rather than a model judgment.
3. **The system's published eval score is not a forecast.** The agent reports 93.7% macro-F1 on a locked held-out split of 16 synthetic cases. That number measures decision agreement on a small synthetic set. It is not the share of Riverbend's volume the agent can carry, and this business case does not use it as one. The share of volume the agent carries is a separate assumption, it is unmeasured, and section 5 treats it as the central risk.

## 3. The quantified return

The model is in [roi_model.xlsx](roi_model.xlsx). Its two savings mechanisms are:

**Mechanism one, review time.** Requests on the assisted path cost less because a reviewer checks an assembled packet rather than assembling it. The model assumes 5 minutes of human review against the CAQH electronic baseline of 11 minutes, and it scales only the labor portion of the CAQH electronic unit cost. Thirty percent of that unit cost is held as fixed overhead that does not fall when review time falls.

**Mechanism two, avoidable denials.** The missing-field guardrail is assumed to cut denials by 25% within the 28.69% of denial causes that Optum attributes to authorization, precertification, and missing or invalid claim data, and only on assisted-path volume. This is the smaller of the two mechanisms by a factor of about forty, and the sensitivity notes below show the case still clears if it delivers nothing at all.

Two things a reader might expect to see are deliberately absent. The model does not monetize revenue recovered from denials that would otherwise be written off, because that value is real but is not cleanly attributable to this deployment. It also does not add the freed staff hours to the dollar savings, for the reason given in the reconciliation note below.

### Central case

| Line | Amount |
|---|---|
| Baseline addressable annual cost | $891,300 |
| Transaction handling savings | $292,300 |
| Rework and appeal savings | $7,600 |
| **Gross annual savings, steady state** | **$299,900** |
| Platform annual cost | $120,000 |
| Internal effort, 0.25 FTE ongoing | $23,800 |
| **Net per year, steady state** | **$156,200** |
| Year 1 net, after $100,000 implementation and a half-year ramp | -$117,500 |
| **Three-year net** | **$194,800** |
| **Three-year NPV at an 8% discount rate** | **$149,100** |
| Three-year return on total cost | 35.1% |
| **Payback** | **month 21** |

The discount rate is an assumption. A mid-size non-profit health system's cost of capital is not public, 8% is a common planning rate, and the model varies it from 5% to 12% with only the NPV row moving.

### The soft-dollar question, which is the first thing a CFO will ask

**Every dollar above is a labor dollar.** It is staff minutes valued at what CAQH says a prior authorization costs a provider organization. Labor savings split into two categories that behave very differently on a budget:

- **Cash-releasable savings** map to spend the system can actually stop, meaning overtime, agency staffing, contract labor, or a vacancy left unfilled. These reduce next year's expense line.
- **Capacity-released savings** are freed minutes inside salaried time. They are real, they are the reason turnaround time falls and backlog clears, and they do not reduce any expense line at all.

The model assumes **30% of the savings are cash-releasable**. That figure has nothing measured behind it and it is the single assumption most likely to be wrong in the unfavourable direction. At 30%:

| | Amount |
|---|---|
| Cash-releasable savings | $90,000 |
| Capacity-released savings | $210,000 |
| Annual run cost | $143,750 |
| **Cash-releasable net** | **-$53,800** |

**On a cash-releasable basis the deployment does not pay for itself, and the sponsor should not be asked to book a cost reduction.** It covers its run cost in cash only if at least **47.9%** of the freed labor converts to stopped overtime, agency or contract spend, which is well above the planning assumption.

What the sponsor is actually being asked to approve is therefore this: **$143,750 a year of new cash expense buying roughly 11,800 hours of returned prior-authorization capacity, a roughly 40% reduction in blended cost per request at the modeled 70% steady state (the section 4 trajectory, $8.22 down to $4.97), and a reduction in turnaround time.** That is a capacity and service-level investment with a partial cash offset. It is not a cost-reduction program, and calling it one would fall apart in the first budget review.

This also keeps the case internally consistent with risk 7 in section 5. Committing that freed hours go to backlog and turnaround time, and simultaneously booking those hours as a cost reduction, cannot both be true. The commitment is the real one, and the model is built to match it.

### Reconciliation of hours to dollars

The deployment frees roughly 11,800 review hours a year, which is 5.7 full-time equivalents. Valued at the CAQH-implied prior-authorization staff rate of $29.92 per hour, those hours come to about $352,800. The model's transaction saving on the same volume is $292,300. **The $60,500 gap is not an inconsistency and it is not a second saving.** It is the non-labor floor held inside the assisted unit cost plus the labor-share haircut in assumption A6. The dollar figure is the smaller of the two on purpose. The hours figure exists for capacity planning and must never be added to the dollars.

### Pessimistic bound

The downside case varies only what field performance can move. The platform price is contracted, so it is held constant, and internal effort rises rather than falls because a deployment that underperforms consumes more analyst time. Volume comes in 20% under plan at 72,000. The assisted path carries 45% of total volume instead of 70%. Human review takes 8 minutes instead of 5. The denial mechanism delivers 10% instead of 25%.

| Line | Amount |
|---|---|
| Gross annual savings, steady state | $111,000 |
| Annual run cost | $153,300 |
| **Net per year, steady state** | **-$42,300** |
| Three-year net | -$296,600 |
| Three-year NPV at 8% | -$266,100 |
| Payback | never |

**The pessimistic bound is negative, and that is the honest answer.** This deployment does not survive every plausible world. It survives the ones where the assisted path carries meaningful volume and review time actually falls. Section 5 turns that sentence into two contractual gates.

### What the case is actually sensitive to

The break-even solve is more useful than any single scenario. At central assumptions the deployment covers its annual run cost once **30,200 requests a year run on the assisted path**, which is **33.5% of total annual volume**. Everything above that line is return and everything below it is loss.

A separate and easily confused figure: at the assumed 70% assisted share, **total** annual volume would have to fall below **43,100 requests** before the workflow is too small to carry the platform cost. The first number is a count of assisted transactions, the second is a count of all transactions. They are not interchangeable. The full grid over volume and assisted share is on the Sensitivity sheet, with every losing cell shaded.

Three sensitivities are worth stating in prose because they change how the pilot should be run:

- **The denial mechanism is not load-bearing.** Set the denial reduction to zero and the central case still nets $148,600 a year. The business case does not depend on the guardrail delivering anything.
- **Review time is load-bearing.** Hold everything else central and let human review sit at 11 minutes, which is the CAQH electronic baseline and therefore means the agent saved no time beyond moving the request onto the electronic path. The central case falls from $156,200 to $16,900 a year. Eighty-nine percent of the return is the review-time reduction, and the remaining 11% is the mode shift on its own.
- **A more manual baseline would make this look better, not worse.** At a 50% manual mix the central case nets $211,700 and break-even falls to 28.3%. At a 20% manual mix it nets $113,800 and break-even rises to 39.1%. This is why the mode-mix assumption was moved to the conservative side rather than left where a favourable reading would have put it.

## 4. Success metrics

Leading indicators are read weekly from day one. Lagging indicators are read at 90 days and at each quarterly review. Instrumentation for all of them is specified in [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md).

**Leading**

| Metric | Target | Why it is leading |
|---|---|---|
| Share of **total** volume on the assisted path | 45% by day 90, 70% by day 270 | This is the break-even driver, and break-even is 33.5% on the same denominator. It moves before any dollar does. |
| Median human review minutes per assisted request | 7 by day 90, 5 by day 180 | The other break-even driver, carrying 89% of the return. |
| Reviewer override rate on agent recommendations | at or below 15% | A high override rate means reviewers are redoing the work, so the minutes will not fall. |
| Guardrail hold rate and hold resolution time | tracked, no target in quarter one | Holds that nobody clears become a new queue rather than a saving. |
| Payer 278 acceptance by payer and service line | tracked weekly | The hard ceiling on assisted share. It is a payer fact, not a product fact. |

**Lagging**

| Metric | Target | Measured how |
|---|---|---|
| Blended cost per prior-authorization request | $8.22 down to $6.13 by day 90 and $4.97 by day 270 | Time study repeated at day 0, 90 and 270 against the CAQH method. Both targets are the model's own output at 45% and 70% assisted share of total volume. |
| Prior-authorization denial rate | 6.4% down to 6.1% | Payer determination data |
| Rework hours on prior-authorization denials | down 5% | Revenue cycle work queue reporting. **5% is what the model supports** through the missing-field guardrail alone, at $7,600 against a $151,500 baseline. A larger reduction needs the denial-triage workflow in section 6, which is not funded here and whose effect must not be borrowed to inflate this target. |
| Median turnaround from order to payer determination | down 20% | Timestamps already captured in the EHR |
| Cash-releasable share of realized savings | measured, no target set | Finance identifies which freed hours actually stopped overtime, agency or contract spend. Without this the soft-dollar question never gets an evidenced answer. |
| Serious safety or PHI incidents | zero, non-negotiable | Compliance incident log |

The last one is not a performance metric. It is a stop condition.

## 5. Risks and mitigations

| # | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| 1 | Payers do not accept X12 278 for the highest-volume service lines, capping assisted share below break-even | Medium | Fatal to the case | Confirm 278 acceptance with the top five payers by volume before contract signature. This is a discovery item, not a pilot finding. |
| 2 | True prior-authorization volume is materially below 90,000 | Medium | Fatal below about 43,100 requests at the assumed assisted share | Volume is verified from the practice management system in the first two weeks. Contract sizing is held until it is. |
| 3 | Human review does not fall below roughly 8 minutes, so the transaction saving does not materialize | Medium | Fatal to the case | Time study at day 0, day 30 and day 60. Day-60 gate. |
| 4 | Reviewers do not trust the agent and rebuild each packet by hand | Medium | Fatal to the case, and invisible in system logs | Override rate is instrumented from day one and reviewed weekly with the clinical operations lead. Two reviewers are shadowed in person at day 45. |
| 5 | The guardrail creates a hold queue nobody owns | Medium | Moderate, and it makes patients wait | Named owner and a service-level target for hold resolution before go-live. |
| 6 | PHI exposure through the model path or the trace path | Low | Severe | The system carries PHI redaction and a prompt-injection guard, and its observability layer has a test asserting no PHI appears in traces. Security review is a day-30 gate, not a day-90 formality. |
| 7 | Clinical operations reads the deployment as a headcount reduction plan and withholds cooperation | Medium | High | Say plainly and early that the approval gate means every decision is still human. Frame freed hours as backlog and turnaround time, put that framing in writing before the kickoff, and hold the business case to the same story by reporting cash and capacity savings separately. |
| 8 | Payer policy changes and the policy checks silently go stale | Medium | Moderate | Policy version pinning with a monthly review, plus an alert on decision-mix drift. |
| 9 | The pilot succeeds on one service line and is assumed to generalize | High | Moderate | Pilot two service lines with different payer mixes, and report them separately. |
| 10 | Outbound 278 generation and packet assembly take longer to build than planned, because they are roadmap rather than shipped | Medium | High to the timeline, moderate to the case | Named as scope in the implementation estimate rather than assumed away. The day-30 shadow gate cannot pass without both working, so schedule slip surfaces at day 30 rather than at go-live. |

Risks 1 through 4 are the four that decide the outcome. Three of them are measurable inside 60 days, which is why the pilot has a day-60 exit rather than a 90-day report card.

## 6. Expansion path

The sequence is deliberate. Each step reuses the integration and the trust built by the previous one, and none of them is funded in this request.

**Step one, now: outpatient prior authorization, two service lines.** The subject of this memo.

**Step two, quarter two: remaining service lines and payers.** No new integration work. The only gating question is 278 acceptance by payer, which is already tracked weekly.

**Step three, quarter three: denial triage on the remittance path.** The same system already carries an X12 835 remittance parser with a deterministic denial-triage layer that recommends one of four actions per claim. It scores 9/9 exact-match with 1.000 precision and recall per class on its 9-claim self-authored fixture set, using an invented denial-code vocabulary on synthetic data rather than real CARC or RARC content. **Mapping to the payers' actual code sets is the bulk of the real work and it is not built.** Sizing: Riverbend appeals roughly 3,456 prior-authorization denials a year at $43.84 each, which is $151,500 of rework. A triage layer that cuts handling time on those appeals by 20% is worth roughly $30,300 a year on prior-authorization denials alone, before any claim-level denials are counted. That figure is an assumption, it is not in the model, and the 20% must not be borrowed to inflate the step-one rework target in section 4.

**Step four, quarter four: eligibility and benefit verification.** CAQH puts the provider cost of a manual eligibility verification at $7.97 against $2.18 fully electronic, a gap of $5.79 per transaction, and manual eligibility takes 20 provider minutes against 4 electronic. Eligibility volume at a system this size is materially larger than prior-authorization volume. **The value is not sized here because Riverbend's eligibility volume has not been measured.** One query against the practice management system would settle it, and that query belongs in discovery for step four rather than in this memo.

The pattern across all four steps is the same. The integration is a FHIR read plus an EDI write, the control is a human approval gate, and the unit economics come from the same CAQH table. That is why the second workflow is cheaper than the first, and it is the real argument for starting.

## 7. The recommendation

Approve the 90-day pilot on two service lines at $100,000 implementation and $120,000 annualized platform cost, with the day-60 exit intact. Verify volume and payer 278 acceptance before signature, because both can kill the case and neither requires a pilot to answer.

The honest summary for the board is this. At the central case the deployment returns $156,200 a year, pays back in month 21 and has a three-year NPV of $149,100 at an 8% discount rate. At the pessimistic case it loses $42,300 a year and never pays back. On a cash-releasable basis it does not pay for itself at all under the planning assumption, so what is being bought is returned capacity and turnaround time with a partial cash offset. Two measurements taken by day 60 tell us which performance world we are in, and the contract lets us leave if the answer is the wrong one.
