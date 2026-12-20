# PRD: Owner weekly business summary

| | |
|---|---|
| Status | Draft |
| Author | TBD |
| Last updated | 2026-12-20 |

## 1. Problem
- **Who:** Owners of small repair businesses using FieldFix.
- **What:** Owners feel "blind" about how the business is doing until month end. This was the top ask from churn interviews (Priya).
- **Evidence:**
  - Owner quote (Rosa, plumbing business, 4 trucks): she doesn't care about revenue. She wants to know who hasn't paid her: unpaid invoices and how old they are. *"Revenue I can guess, the money I'm owed I can't."*
  - The product brief lists "Owners have no simple weekly view of how the business is doing" as a known problem.
- **Why now:** It came up in churn interviews. The notes don't say how big it is or how it links to churn, so this needs validating (see Assumptions).
- ⚠️ The meeting went mostly straight to solutions (email vs dashboard, charts). The problem above is pieced together from the churn-interview mention and one owner quote. It needs validating in the 5 planned owner calls.

## 2. Users and use cases
**Primary user:** Owner / dispatcher (brief). Notes say owners "live in their inbox + truck".

- As an owner, I want to see each week how my business is doing so that I'm not blind until month end.
- As an owner, I want to see which customers haven't paid and how overdue they are so that I know what money I'm owed.
- As an owner on the road, I want the summary readable on my phone so that I can check it without logging into a web app.
- As an owner, I want a way to dig deeper from the summary so that I can follow up on anything that looks off.

## 3. Goals and success metrics
- **Goal:** Owners know, every week, how their business is doing and what they're owed, without waiting for month end.
- **Metrics:**
  - Owners who open/view the weekly summary: baseline TBD → target TBD
  - Click-through from summary to in-app dashboard (if the link is included): baseline TBD → target TBD
  - Owners reporting they feel "blind" between month ends (owner calls/interviews): baseline TBD → target TBD
- **Guardrail:** Opt-out/unsubscribe rate from the summary: baseline TBD → must not exceed TBD

## 4. Non-goals
- SMS delivery (parked in meeting)
- Fixing the invoice PDF logo-stretch bug (raised, explicitly "not this mtg")
- Sending payment reminders to customers or chasing overdue invoices (proposed)
- Technician-facing or per-technician summaries (proposed)
- Owner-configurable metrics or custom reports (proposed)
- Real-time or daily alerts (proposed)

## 5. Proposed solution
Several options were discussed. The compromise floated, which Lena and Marcus each called "fine-ish":
an **email with 3 headline numbers plus a link to an in-app dashboard**, sent weekly (Marcus proposed Monday 7am).

Key flow (based on the compromise, not final):
1. Every week (proposed: Monday 7am), FieldFix sends each owner a summary email.
2. The email shows 3 headline numbers. Which 3 is undecided. Candidates: jobs completed, revenue, average job value, repeat customer %, unpaid invoices and their age.
3. The owner reads it on their phone.
4. The owner taps a link to open the dashboard tab in the app for more detail.

Behaviour for a bad week (tone, framing) is undefined.

## 6. Requirements
| # | Requirement | Priority | Source |
|---|---|---|---|
| 1 | Send owners a summary once a week | Must (proposed) | Meeting topic; Marcus (l.5) |
| 2 | Deliver Monday 7am | Should (proposed) | Marcus (l.5) |
| 3 | Show 3 headline numbers | Must (proposed) | Compromise (l.28) |
| 4 | Include unpaid invoices and how old they are | Must (proposed), pending owner calls | Rosa quote (l.17–18) |
| 5 | Candidate metrics: jobs completed, revenue, avg job value, repeat customer % | Could (proposed), pending owner calls | Metrics list (l.16) |
| 6 | Readable on a phone | Must (proposed) | Marcus (l.5, l.21) |
| 7 | Link from summary to an in-app dashboard tab | Should (proposed) | Lena (l.6); compromise (l.28) |
| 8 | Defined tone/content for a bad week | Should (proposed) | Open q (l.29) |
| 9 | Sent to owners only, not technicians | Must (proposed) | inferred |
| 10 | Owner can opt out | Should (proposed) | inferred |

## 7. Risks and dependencies
- **Data quality:** Payment dates may not be reliable, because some users mark invoices paid manually weeks late (Dev). This directly affects unpaid/overdue numbers.
- **Adoption:** Both sides said the other's channel is "where features go to die". Either channel may be ignored.
- **Unverified stat:** "62% of owners open the app weekly" may mix technicians and owners (Lena). Role split not confirmed.
- **Dependencies (action items):**
  - Dev: check the 62% figure and the role split
  - Priya: set up 5 owner calls before building
  - Lena: mock both versions (sketchy is OK)
  - **Unassigned:** pull how many accounts have overdue invoices >30 days

## 8. Assumptions
- Feeling "blind" contributes to churn (notes say it's the top churn-interview ask, not that it causes churn). Check with churn interview data.
- Rosa's priority (money owed over revenue) is shared by most owners. Check in the 5 owner calls.
- Owners read email on their phones during the workday. Check in owner calls / email client data.
- Owners and dispatchers can be told apart as recipients in FieldFix. Check with engineering.
- Invoice data in FieldFix is enough to compute "unpaid and how old", apart from the payment-date issue. Check with engineering.

## 9. Open questions
1. **What is the summary actually about:** activity metrics (jobs, revenue, avg job value, repeat %) or money owed (unpaid invoices and age)? Which 3 numbers? The notes flagged overdue $ as possibly "the actual product", but nobody picked it up. *Who: PM, via the 5 owner calls.*
2. **Is payment-date data reliable enough to show overdue amounts?** *Who: engineering (Dev raised it).*
3. **Conflict: channel.** Marcus: email digest, because owners live in their inbox and truck and won't log into a web app at 6am. Lena: in-app dashboard tab, because "email is where features go to die". Compromise (email with 3 numbers + dashboard link) is only "fine-ish" to both. *Who: PM/design, testing Lena's mocks of both versions with owners.*
4. **Is the 62% weekly app usage owners only, or owners and techs mixed?** *Who: data/engineering (Dev).*
5. **What do we send when the week is bad?** Tone and framing. *Who: PM/design.*

**Later**
- **Conflict: charts.** Lena wants week-over-week charts/sparklines. Marcus says that doesn't work on a phone in a van.
- How many accounts have overdue invoices >30 days? Needs an owner.
- Should SMS be reconsidered? (parked; "small biz owners text everything")

---

- **Open questions:** 5 blocking, plus 3 in Later (2 of the 8 are labelled Conflicts: channel and charts).
- **Riskiest assumption:** that owners mainly want to see money owed (Rosa's view) rather than activity metrics. This rests on a single owner quote.
- **Answer first:** what the summary is about (activity metrics vs unpaid invoices and age), via the 5 owner calls.
