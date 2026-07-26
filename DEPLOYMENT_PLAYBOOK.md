# Deployment Playbook: Prior-Authorization Agent at Riverbend Health System

**30 / 60 / 90 day rollout.** Owner: Deployment Strategy. Version 1.0, 2026-07-26.

> **This is a work sample.** Riverbend Health System is a fictional 300-bed health system. No real customer, engagement, deployment or outcome is described. The economics referenced here come from [roi_model.xlsx](roi_model.xlsx) and [SOURCES.md](SOURCES.md).

---

## 0. The one thing this plan is organized around

Two measurements decide whether this deployment makes money: the **share of total volume that runs on the assisted path** and the **median human review minutes per assisted request**. At central assumptions the break-even assisted share is **33.5% of total annual volume**, which is 30,200 assisted requests a year. If the assisted path carries less than that, or if review time does not fall below roughly 8 minutes, the deployment loses money every year and never pays back.

**Denominator rule, and it is not a technicality.** Every share of volume in this playbook is a share of **total** annual prior-authorization volume, never of eligible volume. Eligible volume is the smaller denominator, so the same performance quoted against it produces a larger and more flattering number. A deployment can clear a 30-percent-of-eligible gate while losing money every year. Any report that does not name its denominator is not reportable.

Both are measurable by day 60. The plan therefore front-loads the work that produces those two numbers and puts a real exit at day 60 rather than a report card at day 90. Everything else in this document exists to make those two measurements trustworthy and to keep the deployment safe while they are taken.

---

## 1. Stakeholder map

| Stakeholder | What they actually care about | What kills the deployment with them | What they need from us, and when |
|---|---|---|---|
| **Executive sponsor** (COO) | A defensible number at the next board meeting, and not being surprised. | Discovering a miss from someone else. Any variance they hear about secondhand. | The two gate metrics in a five-line weekly note from week one. Bad news within 24 hours of us knowing it. |
| **Clinical operations director** | Turnaround time, backlog, and whether their staff are being managed out. | A rollout that reads as a headcount plan. Any suggestion that the agent decides without a person. | Written confirmation in the kickoff deck that the approval gate means every decision stays human, and that freed hours go to backlog and turnaround. Say it before anyone asks. |
| **Prior-authorization staff** (the actual reviewers) | Whether this makes their day better or gives them a second queue to babysit. | A hold queue with no owner. An agent draft that is wrong often enough that rebuilding by hand is faster. | Two of them in the design sessions, not a demo. A named path to say "this draft was bad" that takes one click. |
| **IT and integration** | Interface load, credential management, on-call surface, and who they call at 2am. | Being handed an integration two weeks before go-live. Anything touching the production EHR without a change window. | Integration design review in week one. Read-only FHIR scope confirmed in writing. A named vendor escalation contact. |
| **Information security** | PHI in transit, PHI at rest, PHI in model prompts, PHI in logs and traces, and the vendor's posture. | Finding out that traces contain patient identifiers. Discovering a subprocessor nobody reviewed. | The security packet in week one, not week eight. A named answer on PHI in traces with a test that proves it. |
| **Compliance and HIM** | Whether an automated recommendation creates a documentation or attestation problem, and payer contract terms. | An agent that appears to make a medical-necessity determination. | A written statement of what the agent does and does not decide, reviewed before the pilot starts. |
| **Revenue cycle and finance** | The denial rate, the rework queue, and whether the savings are real or are a slide. | Savings claimed on a model rather than measured. Double-counting freed hours as both dollars and FTE. | The measurement method agreed in week two, before any number is produced. The explicit note that FTE-equivalents are not additive to dollars. |
| **Payer relations** | Which payers accept X12 278 for which service lines, and not being bypassed. | Us contacting payers directly without them. | The 278 acceptance matrix as a joint work product. Their name on it. |
| **Ordering clinicians** | Whether their patient gets authorized faster. Nothing else. | Extra clicks. Any new screen. | No new workflow in phase one. Turnaround time reported back to them at day 90. |

**The two stakeholders most often underweighted here are the prior-authorization staff and payer relations.** The staff can defeat the deployment invisibly by rebuilding every packet by hand, which shows up in the override rate and nowhere else. Payer relations owns the fact that caps the entire case, because 278 acceptance is a payer decision and no amount of product quality changes it.

---

## 2. Readiness checklist, before day 1

Nothing starts until every line is answered. Items marked **GATE** block contract signature, not go-live.

**Volume and scope**

- [ ] **GATE.** Prior-authorization request volume for the last 12 months pulled from the practice management system, split by service line and payer. The business case assumes 90,000 total annual requests. At the assumed 70% assisted share, total volume below roughly 43,100 makes the workflow too small to carry the platform cost.
- [ ] Two pilot service lines selected with deliberately different payer mixes, so a phase-one result is not mistaken for a general one.
- [ ] Current submission mode mix measured, not estimated: how many requests go by phone or fax, by portal, and by 278 today.
- [ ] Baseline time study completed on at least 40 requests across both service lines, using the CAQH method so the number is comparable to the published benchmark.
- [ ] Current denial rate and appeal rate for prior authorization pulled from payer determination data.

**Payer**

- [ ] **GATE.** X12 278 acceptance confirmed in writing with the top five payers by volume, per service line. Payer relations owns this. It is the ceiling on assisted share.
- [ ] Payer policy documents for the pilot service lines collected, with version and effective date recorded.
- [ ] Clearinghouse or direct-connect path decided, with the trading partner agreement in place.

**Technical**

- [ ] FHIR read scope confirmed, read-only, with the exact resource types listed.
- [ ] Non-production environment available with de-identified or synthetic data for the first two weeks of configuration.
- [ ] Single sign-on and role-based access configured for reviewers.
- [ ] Change window agreed with IT for the production integration.
- [ ] **Outbound 278 request generation and automated packet assembly scoped as BUILD work, not configuration.** The vendor's shipped 278 layer runs in the utilization-review direction, meaning it parses inbound requests and generates responses. The provider-side direction this deployment needs is roadmap. Confirm the delivery date in the statement of work and hold it against the day-30 shadow gate.
- [ ] Rollback plan written and tested: how the workflow returns to manual within one hour if the agent is withdrawn.

**Security and compliance**

- [ ] **GATE.** Business associate agreement executed.
- [ ] Security review completed, covering data in transit, data at rest, model provider terms, subprocessors and retention.
- [ ] PHI handling in prompts, logs and traces reviewed. The system carries PHI redaction, a prompt-injection guard, and a test asserting that patient identifiers do not appear in traces. Security must see the test, not the claim.
- [ ] Compliance sign-off on the written statement of what the agent does and does not decide.
- [ ] Incident response path agreed, including who is called and within how long.

**People**

- [ ] Executive sponsor named and available for a 30-minute review at day 30, day 60 and day 90.
- [ ] Deployment lead named on the client side, with time formally allocated.
- [ ] Two prior-authorization reviewers named as design partners, with time formally allocated.
- [ ] The headcount question answered in writing before kickoff, not in the room when it is asked.

---

## 3. The 30 / 60 / 90

### Days 1 to 30: instrument the baseline and get one service line running

| Week | Work | Owner | Output |
|---|---|---|---|
| 1 | Kickoff. Integration design review. Security packet handed to information security. Baseline time study begins. | Deployment lead | Signed scope, integration design, study protocol |
| 1 | 278 acceptance matrix built with payer relations. | Payer relations | Matrix by payer and service line |
| 2 | FHIR read connection established in non-production. Payer policies loaded and version-pinned. | Vendor plus IT | Working non-production read path |
| 2 | Baseline time study completed and the current-state cost per request published. | Deployment lead | Baseline number everyone has agreed to |
| 3 | Reviewer design sessions. Draft review screen tested with the two named reviewers. Feedback path built. | Deployment lead | Reviewer-approved workflow |
| 3 | Guardrail hold queue designed, with a named owner and a resolution service-level target. | Clinical operations | Owner named in writing |
| 4 | Shadow mode on service line one. The agent produces drafts, reviewers do not use them, and every draft is scored against what the reviewer actually did. | Vendor plus reviewers | Shadow agreement rate on at least 200 real requests |

**Day-30 gate.** Proceed only if all four hold:

1. Security review passed with no open high findings.
2. Shadow agreement rate at or above 80% on at least 200 real requests. This is the first time the system is measured on real data rather than on its 16-case synthetic eval, and it is the number that matters.
3. 278 acceptance confirmed for at least two payers covering at least 40% of pilot service-line volume.
4. Baseline time study published and accepted by finance.

If shadow agreement is below 80%, do not go live. Spend days 31 to 45 on the error classes instead and re-gate.

### Days 31 to 60: go live on service line one and measure the two drivers

| Week | Work | Owner | Output |
|---|---|---|---|
| 5 | Production go-live on service line one, human approval gate on every request. Daily standup for the first five days. | Deployment lead | Live workflow |
| 5 | Weekly metric note to the executive sponsor starts. Five lines, two of which are the gate metrics. | Deployment lead | Standing note |
| 6 | Time study repeated on assisted requests. First real read on review minutes. | Deployment lead | Assisted review time, measured |
| 6 | Override rate reviewed with clinical operations. Override reasons categorized. | Clinical operations | Override taxonomy |
| 7 | In-person shadowing of two reviewers for a half day each. Watch for hand-rebuilding that the logs cannot see. | Deployment lead | Written observation notes |
| 7 | Hold queue reviewed. Age of oldest hold reported. | Clinical operations | Hold queue health |
| 8 | Service line two configured and shadowed. | Vendor | Second shadow result |

**Day-60 gate. This is the contractual exit.** Proceed only if both hold:

1. **Assisted share of TOTAL volume on service line one is at or above 30%**, and the trajectory to 45% by day 90 is credible with a named reason. Thirty percent of total volume is deliberately just below the 33.5% break-even, so this gate says the deployment is on track to pay for itself rather than that it already does. Quoting this against eligible volume instead would let a money-losing deployment pass.
2. **Median human review time on assisted requests is at or below 8 minutes**, measured, not reported.

Either miss triggers a documented decision by the executive sponsor: extend at the vendor's cost, descope to the workflow where the numbers do hold, or exit. Do not let a miss become a 90-day conversation. The pessimistic case in the business case is exactly the world where both of these numbers sit just under their gates, and that world loses $42,300 a year forever.

### Days 61 to 90: expand, harden, and prove the number

| Week | Work | Owner | Output |
|---|---|---|---|
| 9 | Service line two go-live. | Deployment lead | Both lines live |
| 10 | Denial impact first read. Too early to be conclusive, and it is reported as directional. | Revenue cycle | Directional denial read |
| 10 | Payer policy version review process handed to a named owner. | Clinical operations | Standing monthly review |
| 11 | Failure-mode review. Every override reason and every guardrail hold class walked through with reviewers. | Deployment lead | Prioritized fix list |
| 11 | Runbook, escalation path and on-call handoff completed with IT. | IT | Signed runbook |
| 12 | Day-90 measurement: assisted share of total volume, review time, blended cost per request, turnaround time, override rate, denial rate, and finance's first read on the cash-releasable share. | Deployment lead | Measured results |
| 12 | Quarterly business review. See [QBR_SAMPLE.md](QBR_SAMPLE.md). | Deployment Strategy | QBR delivered |

**Day-90 gate, for expansion rather than continuation:**

1. Assisted share of total volume at or above 45% on service line one.
2. Median review time at or below 7 minutes.
3. Blended cost per request at or below $6.13, which is the model's own output at 45% assisted share of total volume.
4. Zero PHI or safety incidents.
5. Override rate at or below 15%.

Items 1 through 3 are the business case. Item 4 is a stop condition and is not tradeable. Item 5 is the early warning for items 1 and 2.

---

## 4. KPI instrumentation plan

Instrumentation is built before go-live, not after the first question about results. Each metric below has a source, an owner, a cadence and a definition agreed in writing during week two. A metric without an agreed definition produces an argument instead of a decision.

| KPI | Definition | Source of truth | Cadence | Owner | Live from |
|---|---|---|---|---|---|
| Assisted share (REPORTED FIGURE) | Requests completed through the assisted path divided by **TOTAL** prior-authorization requests. This is the denominator every gate, every break-even solve and every model output uses. | Agent application logs joined to the practice management request log | Weekly | Deployment lead | Day 1 of go-live |
| Assisted share of eligible volume (DIAGNOSTIC ONLY) | The same numerator divided by requests eligible under the 278 acceptance matrix. Useful for diagnosing whether a shortfall is a coverage problem or an adoption problem. **Never used for a gate and never reported without the total-volume figure beside it.** | Same, plus the acceptance matrix | Weekly | Deployment lead | Day 1 of go-live |
| Median human review minutes | Time from draft presented to approve or reject, median, per reviewer and overall. | Agent application timestamps, validated against a manual time study at day 30, 60 and 90 | Weekly, validated monthly | Deployment lead | Day 1 of go-live |
| Override rate | Reviewer rejects or materially edits the agent recommendation, divided by drafts presented. Material edit is defined in week two. | Agent application logs | Weekly | Clinical operations | Day 1 of go-live |
| Override reason mix | Categorized reason per override. | Reviewer one-click reason capture | Weekly | Clinical operations | Day 1 of go-live |
| Guardrail hold rate and hold age | Requests held for missing fields, and the age of the oldest open hold. | Agent application logs | Weekly | Clinical operations | Day 1 of go-live |
| 278 acceptance coverage | Share of pilot volume whose payer and service line accept a 278. | Payer relations matrix | Monthly | Payer relations | Week 1 |
| Blended cost per request | Modeled from measured mode mix and measured review minutes, using the CAQH unit costs. | roi_model.xlsx, refreshed with measured inputs | Monthly | Finance with Deployment lead | Day 30 |
| Turnaround time | Order placed to payer determination received, median and 90th percentile. | EHR timestamps, already captured | Monthly | Clinical operations | Day 1 of go-live, with a baseline from the prior 12 months |
| Prior-auth denial rate | Denied determinations divided by determinations received. | Payer determination data | Monthly, judged quarterly | Revenue cycle | Day 1, judged at day 180 |
| Rework hours on prior-auth denials | Work queue time on prior-authorization denial follow-up. | Revenue cycle work queue reporting | Monthly | Revenue cycle | Day 1 |
| PHI and safety incidents | Any incident, including near misses. | Compliance incident log | Immediate, reviewed weekly | Compliance | Day 1 |
| System availability and error rate | Uptime and failed request rate on the agent path. | Vendor observability | Weekly | IT | Day 1 |

Three instrumentation notes that are easy to get wrong:

1. **Review minutes measured from application timestamps drift from reality.** A reviewer who opens a draft, walks away and returns produces a false long tail, and a reviewer who works two screens produces a false short one. The timestamps are the weekly signal, and a manual time study at day 30, 60 and 90 is the ground truth. When they disagree, the study wins.
2. **The denominator is settled, not negotiable.** Every gate and every model output uses TOTAL prior-authorization volume, and break-even is 33.5% on that basis. The eligible-volume figure is a diagnostic and is always reported beside the total-volume figure, never instead of it. This is the single easiest way for a deployment to look like it is working while losing money, so it is fixed in writing before go-live rather than agreed after the first surprising number.
3. **The denial metric will not be readable at day 90.** Determination lag and appeal cycles mean a quarter is not enough signal. Report it as directional at day 90 and judge it at day 180. Saying this at kickoff prevents a real success from being scored as a miss later.

---

## 5. Risk register

Severity is the impact if the risk lands. Owner is a role at Riverbend unless stated.

| # | Risk | Likelihood | Severity | Early warning signal | Mitigation | Owner |
|---|---|---|---|---|---|---|
| R1 | Payers do not accept 278 on the highest-volume service lines, capping assisted share below break-even | Medium | Critical | 278 acceptance matrix covers under 40% of pilot volume at week 1 | Confirm before contract signature. Descope to the service lines where acceptance exists. | Payer relations |
| R2 | True volume is well below 90,000 | Medium | Critical | Practice management pull in week 1 | Verify before signature. At the assumed 70% assisted share, total volume below roughly 43,100 makes the workflow too small for this platform cost. | Finance |
| R3 | Review time does not fall below 8 minutes | Medium | Critical | Day-30 shadow timing already above 9 minutes | Day-60 gate with a contractual exit. Investigate whether the cause is draft quality or screen design before assuming the former. | Deployment lead |
| R4 | Reviewers rebuild packets by hand and the logs do not show it | Medium | Critical | Override rate above 20%, or review time flat while assisted share rises | In-person shadowing at day 45. One-click reject reason from day 1. Two reviewers as design partners, not recipients. | Clinical operations |
| R5 | The guardrail hold queue becomes an unowned backlog and patients wait | Medium | High | Oldest open hold above 48 hours | Named owner and a resolution target agreed before go-live. Hold age on the weekly note. | Clinical operations |
| R6 | PHI appears in prompts, logs or traces | Low | Critical | Any finding in the week-1 security review | Redaction and the no-PHI-in-traces test reviewed by security before go-live. Immediate stop on any incident. | Information security |
| R7 | Clinical operations reads the deployment as a headcount plan and cooperation quietly drops | Medium | High | Design sessions rescheduled twice. Reviewers not released for shadowing. | Answer the headcount question in writing before kickoff. Report freed hours as backlog and turnaround, never as positions. | Executive sponsor |
| R8 | Payer policy changes and checks go stale | Medium | Medium | Decision mix drifts without a workflow change | Version-pinned policies, monthly review with a named owner, alert on decision-mix drift. | Clinical operations |
| R9 | A phase-one result on one service line is assumed to generalize | High | Medium | Any deck reporting a single blended number | Two service lines with different payer mixes, always reported separately. | Deployment lead |
| R10 | An agent recommendation is read as a medical-necessity determination | Low | Critical | Compliance raises it, or a clinician says it | Written statement of what the agent does and does not decide, signed off by compliance before the pilot. The approval gate is the control. | Compliance |
| R11 | The vendor's model provider changes terms, pricing or model behavior mid-pilot | Medium | Medium | Vendor release note, or an unexplained shift in agreement rate | Contractual notice period. Agreement rate tracked weekly so behavior change surfaces as a metric rather than as a surprise. | IT |
| R12 | Savings are claimed from the model rather than measured, and finance stops trusting the whole program | Medium | High | Any report where the measurement method is not stated | Measurement method agreed with finance in week 2, before the first number. FTE-equivalents always labeled as not additive to dollars. | Finance |
| R13 | Outbound 278 generation and packet assembly slip, because they are roadmap rather than shipped at signature | Medium | High to the timeline | Vendor sprint reports, or a day-30 shadow gate the vendor asks to defer | Named as build scope in the statement of work with a delivery date. The day-30 shadow gate cannot pass without them, so slip surfaces before go-live rather than after. | IT and vendor |
| R14 | The savings are booked as a cash cost reduction when most of them are released capacity | Medium | High | Any budget document showing a headcount or expense reduction against this program | The business case reports cash-releasable and capacity-released separately. Finance measures the realized cash-releasable share from day 90. The commitment that freed hours go to backlog and turnaround is incompatible with booking them as savings, and only one of the two can be true. | Finance and Executive sponsor |

R1 through R4 are the four that decide the outcome. R1 and R2 are answered before signature. R3 and R4 are answered by day 60. Nothing about this deployment should be a surprise after day 60.

---

## 6. Go/no-go gates, collected

| Gate | When | Condition | Consequence of a miss |
|---|---|---|---|
| Contract | Before signature | 278 acceptance covers at least 40% of pilot volume, verified TOTAL annual volume is at or above 60,000, and outbound 278 generation plus packet assembly carry a dated delivery commitment | Do not sign. Descope or decline. |
| Security | Day 30 | Security review passed, no open high findings, no-PHI-in-traces test seen | Do not go live |
| Shadow accuracy | Day 30 | Agreement at or above 80% on at least 200 real requests | Do not go live. Work the error classes and re-gate at day 45. |
| **Contractual exit** | **Day 60** | **Assisted share of TOTAL volume at or above 30% and median review time at or below 8 minutes** | **Sponsor decision: extend at vendor cost, descope, or exit** |
| Expansion | Day 90 | Assisted share of TOTAL volume at or above 45%, review time at or below 7 minutes, blended cost at or below $6.13, zero PHI or safety incidents, override rate at or below 15% | Do not expand to further service lines. Fix phase one first. Overruling this default requires an explicit argued decision recorded by the sponsor, as in QBR_SAMPLE.md section 6. |
| Safety | Continuous | Zero PHI and zero patient-safety incidents | Immediate stop, not a gate discussion |
