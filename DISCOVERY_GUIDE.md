# Discovery Guide: Prior-Authorization Deployment

**What this is.** The question set a Deployment Strategist runs before scoping a prior-authorization deployment. It exists because the two numbers that decide whether the deployment makes money, the share of volume that can run on the assisted path and the minutes a human spends reviewing, are both discovery answers rather than product answers. A demo cannot produce them and a proof of concept discovers them too late.

> **This is a work sample.** The client in the accompanying artifacts is fictional. This guide is a reusable instrument, not a record of a real engagement.

---

## The one question that does the most work

> **"What separates the software that helps your day from the software that makes it worse?"**

Ask it of whoever actually does the work, not of whoever bought the last system. It is operational rather than strategic, it invites a specific complaint instead of a policy statement, and people answer it honestly because it does not sound like a sales question. It surfaces the failure modes a person has already lived through rather than the requirements they think they are supposed to state.

Ask it early enough that the rest of the conversation can adapt to the answer.

---

## Rules for running these

1. **Ask operational questions, not career questions.** "What does your morning look like" beats "what are your strategic priorities." The second returns the answer they give every vendor.
2. **Ask the person who does the work.** A director's description of the prior-authorization workflow and a prior-authorization specialist's description of it will differ, and the difference is where the deployment fails.
3. **Ask for the last one, not the typical one.** "Walk me through the last request you handled" produces facts. "Walk me through a typical request" produces an idealized process diagram.
4. **Count things during the conversation, and say the number back.** "So roughly forty a day, and about a quarter of those bounce back" gives them a chance to correct you, and a corrected number is worth ten estimated ones.
5. **Write down which answers were measured and which were remembered.** Half of what you hear in discovery is a good-faith guess. Mark it, and verify the load-bearing ones against a system.
6. **When somebody says a number, ask where it comes from.** Not confrontationally. "Is that out of the work queue report, or a feel for it?" Both answers are useful and only one of them can go in a model.

---

## 1. Volume and scope, which decides whether the deployment is viable at all

The model breaks even once 30,200 requests a year run on the assisted path, which is 33.5 percent of total volume at central assumptions. At the assumed 70 percent assisted share, total annual volume below roughly 43,100 makes the workflow too small to carry the platform cost. If the true volume is below that, nothing else in discovery matters.

- How many prior-authorization requests do you submit a year? Where does that number come from?
- How does it split by service line? Which three lines carry most of it?
- How does it split by payer? Which three payers carry most of it?
- How much of that goes out by phone or fax today, how much through a payer portal, and how much as an electronic 278?
- Who counts this today, and how often do they look at it?
- Is the volume growing, and because of what?
- Are there service lines where authorization is required but nobody currently submits, so the work shows up later as a denial?

## 2. The work itself, which decides whether review time can fall

The entire return in the accompanying model comes from reducing the minutes a person spends per request. If those minutes cannot fall, the case does not exist.

- Walk me through the last request you personally handled, start to finish.
- Where did each piece of information come from? Which system, which screen, which phone call?
- How long did that one take? What is a fast one and what is a slow one?
- What proportion of the time is gathering information versus entering it versus waiting?
- What do you do while you wait for a payer?
- Which part of it would you hand to someone else tomorrow if you could?
- What do you already have a workaround for? Show me the workaround.
- What is on a sticky note, in a personal spreadsheet, or in someone's head rather than in a system?
- **What separates the software that helps your day from the software that makes it worse?**

## 3. Payer reality, which sets the hard ceiling

- Which payers accept an X12 278 for which service lines? Is that written down anywhere?
- Who owns that relationship internally? Have they been asked recently, or is the answer inherited?
- Which payers require their own portal and will not take anything else?
- How often do payer policies change, and how do you find out?
- Which payer is the most painful, and what specifically makes them painful?
- Has a payer ever changed a requirement without telling you? What happened?

## 4. Denials and rework, which is the second value mechanism

- What is your prior-authorization denial rate? Where does that number come from?
- What proportion of denials do you appeal? Who decides which ones?
- How long does an appeal take, in staff time rather than calendar time?
- What are the top three denial reasons? How do you know they are the top three?
- How many denials are missing information rather than a clinical disagreement?
- What happens to a denial nobody appeals?

## 5. The people, which decides whether anything gets adopted

- Who does this work today? How many of them, and what else are they responsible for?
- Who trains a new person on it, and how long does that take?
- What happens when the person who knows the most is out?
- Has a system been introduced into this workflow before? What happened to it?
- If this works, what happens to the hours it frees? Who decides that?
- Who has to be convinced, and who can quietly stop it?
- **Ask the reviewers directly:** if a system handed you a completed draft, what would have to be true for you to trust it instead of redoing it?

That last question is the single most predictive one in this guide. A reviewer who says "I would check it every time anyway" is describing the failure mode where the deployment produces no time saving at all, and they are telling you before you have spent anything.

## 6. Technical and security reality

- What is the EHR, and what is realistically available through it? Read-only FHIR, an interface engine, a flat-file extract?
- Who owns integration, and what is their current queue?
- What has to happen for a new system to touch patient data here? Name the steps and the people.
- What is the position on PHI reaching a model provider? Has that question been answered before, and by whom?
- What is the change window, and who approves it?
- What does the security review look like, and how long does it take in practice?

## 7. Measurement, which decides whether success is provable

- If this works, how will you know? What number changes?
- What is that number today, and who reports it?
- Who would have to agree that the measurement was fair?
- What would make you say this failed?
- When does the next budget conversation happen, and what will be asked in it?

The fourth question in that list is the one to insist on. A sponsor who cannot say what failure looks like will not be able to say what success looks like either, and the deployment ends up being judged on whatever is most visible in month nine.

## 8. Questions to ask yourself after the conversation, not during it

- Which of the numbers I heard were measured, and which were remembered? Which of the remembered ones is the business case leaning on?
- What is the smallest slice of this that produces a number nobody can argue with?
- Who in that conversation was quiet, and why?
- What did they describe as normal that should not be normal?
- What would have to be true for this to be a bad idea, and did I ask about it?

---

## What this guide deliberately does not include

There are no questions about budget authority, timeline pressure or competitive alternatives. Those matter, and they belong to a sales conversation. Mixing them into an operational discovery conversation changes what the person on the other side is willing to tell you, and the operational answers are the ones the deployment actually runs on.
