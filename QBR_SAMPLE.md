# Quarterly Business Review: Q1, Prior-Authorization Agent

**Riverbend Health System (synthetic client)** · Quarter one, days 1 to 90 · Reviewed 2026-07-26
**Attending:** Executive sponsor (COO), Clinical Operations Director, Revenue Cycle Director, IT lead, Deployment Strategy
**Overall status: AMBER.** Three of the five day-90 expansion gates missed. The deployment is running slightly below break-even, the day-60 contractual exit was cleared, and there is a named plan to clear break-even by day 135. Section 6 explains why this is amber rather than red, and what would make it red.

> **This is a work sample.** Riverbend Health System is a fictional 300-bed health system. No real customer, engagement, deployment, review or outcome is described.

**Denominator note.** Every assisted-share figure in this document is a share of **total** prior-authorization volume, matching the model and the playbook. It is never a share of eligible volume.

---

## 1. Value delivered against what was committed

These are the five day-90 expansion gates exactly as written in [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md), not a restatement of them.

| # | Day-90 expansion gate | Actual | Status |
|---|---|---|---|
| 1 | Assisted share of total volume at or above 45% | **38%** | **MISS** |
| 2 | Median human review time at or below 7 minutes | **6.4 minutes** | MET |
| 3 | Blended cost per request at or below $6.13 | **$6.65** | **MISS** |
| 4 | Zero PHI or patient-safety incidents | **Zero** | MET |
| 5 | Reviewer override rate at or below 15% | **19%** | **MISS** |

Gate 3 is arithmetically downstream of gate 1. Blended cost cannot reach $6.13 while assisted share sits at 38%, so this is one root cause producing two misses rather than two independent problems. It is still reported as a miss, because a gate excused for being correlated with another gate stops being a gate.

**The day-60 contractual exit was cleared** on both of its conditions: assisted share was 31% against a 30% floor, and median review time was 7.1 minutes against an 8-minute ceiling. That is why the deployment is still running.

**Financial position.** The agent went live on day 34. Realized gross savings in the quarter were approximately **$10,300**, reflecting 56 days of operation and an assisted share that ramped from zero to 38% across them. The exit run rate at day 90, computed from measured assisted share, measured review time and annualized volume of 84,000 requests, is **$135,500 a year gross against an annual run cost of $143,750**. The deployment is therefore **$8,200 a year short of covering its own run cost**, which is 2.3 percentage points of assisted share away from break-even.

| | Business case, steady state | Q1 exit run rate |
|---|---|---|
| Annualized volume | 90,000 | 84,000 |
| Assisted share of total volume | 70% | 38% |
| Median review minutes | 5.0 | 6.4 |
| Gross annual savings | $299,900 | $135,500 |
| Annual run cost | $143,750 | $143,750 |
| Net per year | $156,200 | -$8,200 |
| Cash-releasable net per year at 30% | -$53,800 | -$103,100 |

**Read the second column as a mid-ramp position, not a verdict.** The day-90 commitment was 45% assisted share on the path to 70%, and we are at 38%. The measurement that matters more is that review time landed at 6.4 minutes against a 7-minute commitment, because review time is the driver carrying 89% of the return and it is the one we could not verify before the pilot. That driver is working.

**The cash-releasable line is included because the business case promised it would be.** On a cash basis the deployment is further from paying for itself than the headline suggests, at both the modeled and the actual run rate. That was disclosed at approval and nothing has changed. What the system is buying at this point in the ramp is 2.5 FTE-equivalents of returned capacity and a 24% turnaround improvement.

---

## 2. Outcome metrics

| Metric | Baseline, day 0 | Day 90 | Direction |
|---|---|---|---|
| Blended cost per prior-authorization request | $8.22 | $6.65 | Down 19% |
| Median human review minutes, assisted requests | 11 (CAQH electronic reference) | 6.4 | Down 42% against the electronic reference |
| Assisted share of total volume | 0% | 38% | Break-even is 40.3% at current review time and volume |
| Median turnaround, order to determination | 4.1 days | 3.1 days | Down 24% |
| Reviewer override rate | not applicable | 19% | Above the 15% target |
| Guardrail hold rate | not applicable | 7.2% of requests | Median hold cleared in 5.5 hours |
| Prior-authorization denial rate | 6.4% | 6.2% | **Directional only.** Not judged until day 180 as agreed at kickoff. |
| Rework hours on prior-authorization denials | baseline set | no measurable change | Expected. The model supports only a 5% reduction here, which is inside the noise at one quarter. |
| Review hours returned to the queue | 0 | 2.5 FTE-equivalents annualized | Reported for capacity planning. Not additive to the dollar figures above. |
| PHI and patient-safety incidents | 0 | 0 | Stop condition, held |
| Agent path availability | not applicable | 99.6% | Two incidents, both under 30 minutes, both failed safely to the manual path |

Three definitional reminders, agreed at kickoff and repeated because they are easy to misread. Assisted share is against **total** volume, and the break-even figure of 40.3% is on the same basis. The review-minutes row compares against the CAQH electronic reference of 11 minutes rather than against the day-0 blended figure of 16.2 minutes, because the 16.2 covers whole-transaction handling across all three submission modes and is not the same quantity as review time. The FTE-equivalent row is the same saving as the cost reduction expressed in hours, and adding the two would double-count.

---

## 3. Issues and resolutions

| # | Issue | Root cause | Status | Owner and date |
|---|---|---|---|---|
| 1 | **Assisted share stalled at 38%** against a 45% gate, which also caused the blended-cost miss | Two payers representing about 22% of pilot volume declined X12 278 for three service-line procedure groups. This is a payer position, not a product defect, and it was not visible in the week-1 acceptance matrix because those groups were added to scope in week 6. | **Open.** Payer relations has meetings scheduled with both payers. A portal-assisted path that captures most of the time saving without 278 submission is in design. | Payer relations and Deployment Strategy, day 135 |
| 2 | **Override rate at 19%** against a 15% gate | 71% of overrides are in oncology infusion requests, where the payer policy has a step-therapy sequence the agent's policy check does not represent. Outside oncology infusion the override rate is 9%. | **Open, understood.** Policy representation fix scoped. Retest at day 120. | Vendor and Clinical Operations, day 120 |
| 3 | Outbound 278 generation shipped nine days later than planned | This capability was roadmap rather than built at contract signature, and it was named as risk 10 in the business case. The estimate was optimistic by about two sprints. | **Closed.** Delivered day 43. The day-30 shadow gate caught the slip before go-live, which is what it exists for. | Vendor, closed day 43 |
| 4 | Guardrail hold queue reached 41 open items in week 7 | The named owner went on leave in week 6 and no backup had been designated. | **Closed.** Backup owner named, hold age added to the weekly note, queue cleared in week 8. Median hold clearance is now 5.5 hours. | Clinical Operations, closed day 62 |
| 5 | Two brief availability incidents on the agent path | Model provider timeouts. Both failed safely to the manual path with no lost requests. | **Closed.** Retry and timeout thresholds adjusted. No recurrence in the last four weeks. | IT and vendor, closed day 78 |
| 6 | Reviewers reported the reject reason capture was too coarse | Four categories were not enough to distinguish policy errors from extraction errors. | **Closed.** Expanded to nine categories in week 9, which is what made the oncology concentration in issue 2 visible at all. | Deployment Strategy, closed day 66 |

Issue 6 is worth pausing on. The override taxonomy was expanded because reviewers asked for it, and that change is the reason issue 2 has a root cause rather than a percentage. Instrumentation that reviewers helped design produced a diagnosis that instrumentation designed for reporting would not have.

---

## 4. What is changing in Q2

| Action | Expected effect | Owner | Date |
|---|---|---|---|
| Resolve 278 acceptance with the two holdout payers, or ship the portal-assisted path for those procedure groups | Assisted share 38% to 55%, which also clears the blended-cost gate | Payer relations and vendor | Day 135 |
| Fix step-therapy policy representation for oncology infusion | Override rate 19% to 12%, and it removes the largest source of reviewer rework | Vendor | Day 120 |
| Repeat the manual time study to validate the 6.4-minute figure against application timestamps | Confidence in the driver that carries 89% of the return | Deployment Strategy | Day 120 |
| Finance identifies which freed hours actually stopped overtime, agency or contract spend | The first evidenced answer on the cash-releasable share, which is currently an assumption | Revenue Cycle and Finance | Day 150 |

**At 45% assisted share with review time held at 6.4 minutes and volume at 84,000, the run rate becomes $16,700 net a year.** At 55% it becomes $52,400 and at 70% it becomes $105,900. The path back to the business case is arithmetic, and it depends on one thing: payer acceptance coverage.

---

## 5. Expansion opportunities, with sizing

Presented for discussion. Neither is funded, and neither is in the current business case.

**A. Denial triage on the remittance path. Estimated value $28,300 a year. Confidence: low.**
The deployed system already carries an X12 835 remittance parser with a deterministic denial-triage layer that recommends one of four actions per claim. It scores 9/9 exact-match with 1.000 precision and recall per class on its 9-claim self-authored fixture set, using an invented denial-code vocabulary on synthetic data rather than real CARC or RARC content. **Mapping to Riverbend's actual payer code sets is the bulk of the work and it is not built**, in the same way outbound 278 generation was not built at the start of this engagement. Sizing: Riverbend appeals roughly 3,226 prior-authorization denials a year at $43.84 each, which is $141,400 of rework, and a 20% handling-time reduction is worth about $28,300. The 20% is an assumption with nothing behind it, and it must not be used to inflate the 5% rework target already committed in the current phase. **Recommend a two-week scoping exercise before any number goes into a plan.**

**B. Eligibility and benefit verification. Value not sized. Confidence: not applicable.**
The CAQH 2023 Index puts the provider cost of a manual eligibility verification at $7.97 against $2.18 fully electronic, a gap of $5.79 per transaction, and 20 provider minutes against 4. The unit economics are better than prior authorization and the integration is the same shape. **The value is not sized because Riverbend's eligibility transaction volume has not been measured.** One query against the practice management system settles it, and until that query is run any number here would be invented. **Recommend running the query before the next review.**

The reason B is unsized rather than estimated is the same reason the Q1 numbers above are trustworthy. The one thing this program cannot afford is a figure that finance later discovers came from nowhere.

---

## 6. Ask of the sponsor

**1. Support the payer conversations in issue 1.** Assisted share is the only thing standing between the current position and the business case, and it is a payer relationship problem rather than a technology problem.

**2. An explicit, argued override of the day-90 expansion gate.** The playbook says plainly that missing the day-90 gates means do not expand to further service lines and fix phase one first. Three gates were missed, so the default answer is no expansion, and this is a request to overrule that default rather than a routine approval.

The argument for overruling it:

- The two misses that matter share one root cause, payer 278 acceptance on three procedure groups, and that cause does not exist on service lines three and four. Both run entirely on payers with confirmed acceptance.
- The gate exists to stop a broken deployment from spreading. The mechanism is not broken. Review time, the driver carrying 89% of the return, beat its gate.
- Expanding onto confirmed-acceptance payers raises assisted share, which is the exact metric that is short.

The argument against, stated because the sponsor should hear it before deciding: expanding while the override rate sits at 19% risks spreading a trust problem to new reviewers before the oncology fix lands.

**On balance the recommendation is to make expansion strictly conditional.** No work starts until the day-120 override retest shows 12% or better and the day-120 time study confirms the 6.4-minute figure. If either fails, expansion is deferred to the day-180 review and the playbook default stands. Approving this today with those conditions attached is a decision the sponsor is being asked to record, not one Deployment Strategy is taking on its own.

**3. Authorize the eligibility volume query** so opportunity B can be sized honestly for the Q2 review.

**4. Note the amber status and what would make it red.** The driver we could not verify before the pilot, review time, is working. The driver that is short, payer acceptance coverage, was a known risk R1 in the plan and it is being worked. **This turns red if assisted share is still below 45% at day 135, or if the day-120 override retest fails.** At that point the honest conversation is descoping to the service lines where the numbers hold, not another quarter of remediation.
