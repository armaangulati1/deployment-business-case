# Deployment Business Case: Prior-Authorization Agent

**A Deployment Strategist work sample by Armaan Gulati.**

---

## Honesty header, read this first

- **The client is synthetic.** Riverbend Health System is a fictional 300-bed community health system invented for this exercise. It is a composite, not a disguised real organization. Any resemblance to an existing organization with a similar name is coincidental and unintended.
- **No real customer engagement is claimed anywhere in this repository.** There was no discovery call, no contract, no pilot, no quarterly business review and no revenue. Everything here is a work sample.
- **The external economics are real and cited.** Per-transaction costs, provider minutes, denial rates, denial cause breakdowns and rework costs come from the CAQH 2023 Index, KFF's analysis of CMS Medicare Advantage data, the Optum 2024 Revenue Cycle Denials Index and Premier's 2024 denials report. Every figure carries a publisher, a year and a URL in [SOURCES.md](SOURCES.md) and on the Sources sheet of the model.
- **Everything not sourced is labeled ASSUMPTION** in the workbook, in orange, with its reasoning and the range it is tested across. There are twelve of them and they are listed in one table.
- **The deployed product is real.** [clinical-ops-copilot](https://github.com/armaangulati1/clinical-ops-copilot) is a public repository built by the author. Its capabilities are described in [What the deployed system actually is](#what-the-deployed-system-actually-is) with the same fences the repository uses. It runs on synthetic data and it has never processed a real patient record.
- **Built 2026-07-26.**

---

## The one-paragraph story

Riverbend Health System (synthetic) spends roughly $891,000 a year handling outpatient prior authorization and reworking the denials that come out of it. Most of that spend is people on the phone and in payer web portals, because fully electronic prior authorization has **one of the lowest** adoption rates of any medical administrative transaction and the manual path costs providers $10.97 and 22 minutes per request against $5.79 and 11 minutes for the electronic path. The proposal is to deploy an agent that assembles the authorization packet from the chart, checks it against payer policy, submits it as an X12 278 transaction where the payer accepts one, and hands a completed draft to a human who approves or rejects it. At central assumptions the deployment returns $156,200 a year once it reaches steady state, pays back in month 21 and has a three-year NPV of $149,100 at an 8% discount rate. At the downside case it loses $42,300 a year and never pays back. On a cash-releasable basis it does not pay for itself at all under the planning assumption, so what is actually being bought is returned capacity with a partial cash offset. The difference between the good and bad outcomes is decided by two numbers that can be measured in the first 60 days, so those two numbers are go/no-go gates rather than year-end reporting metrics.

---

## The artifacts

| File | What it is | Who reads it |
|---|---|---|
| [BUSINESS_CASE.md](BUSINESS_CASE.md) | The two-page memo. Problem baseline, proposed deployment, central and pessimistic ROI, success metrics, risks, expansion path. | Executive sponsor, CFO |
| [roi_model.xlsx](roi_model.xlsx) | The working model. Eight sheets, live formulas, twelve labeled assumptions, ten one-way sensitivity tables and a two-way grid. | Finance, whoever wants to argue with the number |
| [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md) | The 30/60/90 rollout. Stakeholder map, readiness checklist, risk register, KPI instrumentation plan, go/no-go gates. | Deployment lead, clinical operations, IT |
| [QBR_SAMPLE.md](QBR_SAMPLE.md) | A one-page quarterly business review at the end of quarter one. Value delivered against what was committed, three of five day-90 gates missed and named plainly, expansion sizing. | Executive sponsor, account team |
| [DISCOVERY_GUIDE.md](DISCOVERY_GUIDE.md) | The question set a Deployment Strategist runs before scoping anything. Operational questions, not career questions. | The Deployment Strategist |
| [SOURCES.md](SOURCES.md) | Every external figure with publisher, year, URL and caveat. Every assumption with its reasoning. Every figure that could not be sourced. | Anyone checking the work |
| [model/](model/) | `roi_model.py` holds the equations, `build_xlsx.py` writes the workbook, `verify.py` recalculates it with LibreOffice and asserts the spreadsheet agrees with the Python. | Anyone who wants to rerun it |

---

## The headline numbers

All figures are annual and in US dollars unless stated otherwise. Full derivation is on the Savings and Scenarios sheets of the model.

| | Downside | **Central** | Upside |
|---|---|---|---|
| Baseline addressable annual cost | $713,000 | **$891,300** | $1,089,300 |
| Gross annual savings, steady state | $111,000 | **$299,900** | $501,300 |
| Annual run cost | $153,300 | **$143,750** | $143,750 |
| **Net per year, steady state** | **-$42,300** | **$156,200** | **$357,600** |
| Year 1 net | -$212,000 | -$117,500 | -$16,800 |
| Three-year net | -$296,600 | **$194,800** | $698,300 |
| Three-year NPV at 8% | -$266,100 | **$149,100** | $574,800 |
| Payback month | never | **21.0** | 12.6 |
| **Cash-releasable net per year at 30%** | **-$120,000** | **-$53,800** | **$6,650** |
| Break-even share of **total** volume on the assisted path | 62.1% | **33.5%** | 24.4% |

Two lines in that table do the most work.

The last one is the operating gate. At central assumptions the deployment covers its annual run cost once about a third of **total** prior-authorization volume runs through the assisted path, which is 30,200 assisted requests a year. That is the number to instrument on day one, and it is the number the playbook gates on at day 60. Every share in this repository uses total volume as the denominator, never eligible volume, because the second one flatters and lets a money-losing deployment pass a gate.

The cash-releasable line is the one a CFO will go to first. All of these savings are labor savings, and only the portion that maps to stoppable overtime, agency or contract spend releases cash. At the 30% planning assumption the central case is **cash-negative**, and it needs 47.9% to break even on cash. The business case states this plainly rather than blending it away, because the same memo also commits that freed hours go to backlog and turnaround time, and those two claims cannot both be booked.

---

## What the deployed system actually is

The product in this business case is [clinical-ops-copilot](https://github.com/armaangulati1/clinical-ops-copilot), a public project built by the author. Its real capabilities, stated with the same fences the repository uses:

- An LLM agent that reads structured clinical facts from a live FHIR server (HAPI with Synthea data), fuses them with free-text note extraction, checks payer policy, and returns one of three decisions: submit, request more information, or deny risk.
- Two Model Context Protocol servers, one read and one action, authored for this system.
- A **human-in-the-loop approval gate** and a deterministic missing-field guardrail. A person reviews every decision. Nothing is submitted unattended.
- An X12 278 layer **in the utilization-review direction**: it parses inbound payer prior-authorization requests and emits 278 responses. It is a demo-scope 005010X217 subset on synthetic data, and it is not HIPAA-certified EDI tooling.
- PHI redaction and a prompt-injection guard.
- An eval harness reporting **93.7% macro-F1 on a locked held-out split of 16 synthetic cases**, with per-class precision, recall and F1, a trajectory eval, and an LLM judge that was validated, failed its agreement checks, and was excluded from scoring.
- Deployed as an MCP-powered agentic system on Docker and Fly.io over StreamableHTTP with bearer auth. 319 offline tests pass.

**Direction matters, and the business case says so rather than glossing it.** The 278 layer above runs on the payer or utilization-review side. The provider-side capability the business case prices, meaning outbound 278 request generation and automated packet assembly, is **roadmap rather than built**. The parser, the error handling and the schema boundary are reusable and the gap is a build rather than a research problem, but the memo carries that work in its implementation cost and in risk 10, and nobody should read this repository as pricing shipped functionality end to end.

**The eval number is not an automation rate, and the model does not treat it as one.** 93.7% macro-F1 measures decision agreement against author-written labels on 16 synthetic cases. It says nothing about the share of live volume an agent can carry at a real health system, and any business case that converts an eval score into an automation percentage is making a claim its evidence does not support. The model's automation-related input is a separate, explicitly unsourced assumption that is stress-tested from 30% to 90%.

**The system has never processed real patient data, has never been used in production, and has no real customers.** The word production is never used in this repository to describe the state of the system itself. Where it appears in the playbook, it refers to the fictional client's own environment inside a hypothetical rollout plan.

---

## Reproducing the model

```
cd model
python3 -m pip install openpyxl
python3 roi_model.py     # prints all three scenarios
python3 build_xlsx.py    # regenerates ../roi_model.xlsx
python3 verify.py        # recalculates the workbook with LibreOffice and diffs it against the Python
```

`verify.py` is the part worth noticing. A spreadsheet whose formulas have quietly drifted from the model behind it is a common and expensive failure. This one runs 38 checks across the Inputs, Baseline, Intervention and Savings sheets and fails if any live formula disagrees with `roi_model.py` by more than a cent.

**What it does not cover, stated so the PASS line is not over-read.** It checks the live formulas at the **central scenario only**. The Scenarios and Sensitivity sheets are static values generated by `build_xlsx.py` directly from `roi_model.compute`, so they cannot disagree with the Python and are not checked; their correctness rests on `roi_model.py` being right, not on this script. What the script rules out is formula drift on the live sheets, which is the failure where somebody edits a cell and the model behind it silently stops matching.

---

## What this artifact set is for

Armaan's portfolio is engineering repositories. This is the commercial layer around one of them: the business case that gets a deployment funded, the plan that gets it live, the review that keeps it funded, and the questions asked before any of it is scoped. It exists because a Deployment Strategist is measured on whether the deployment produced value someone will pay for again, not on whether the code was good.
