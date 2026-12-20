# PRD: Structured job notes and customer sign-off

| | |
|---|---|
| Status | Draft |
| Author | TBD |
| Last updated | 2026-12-20 |

## 1. Problem
- **Who:** Owners of small repair businesses, and their customers, when an invoice is disputed.
- **What:** Customers dispute invoices because nothing records what work was agreed and how long it took. They say *"I didn't agree to that part"* or *"the job took 1 hour not 2"*.
- **Evidence:**
  - Technicians write notes like *"fixed it"*, or nothing at all.
  - 3 owners complained about invoice disputes on customer calls this week.
  - The product brief lists "technicians' job notes are inconsistent, so invoices get disputed" as a known problem.
- **Size:** Unknown. Finance said "a lot", but there is no count yet.
- **Why now:** Several owners raised it in the same week.
- **Needs validating:** The notes go straight to solutions (photos, tick box, templates, voice). The problem above is rebuilt from the complaints. It hasn't been confirmed that missing or weak notes are the main cause of disputes.

## 2. Users and use cases
- **Primary:** Technician (writes the record) and Owner/dispatcher (handles disputes).
- **Secondary:** Customer (confirms the work).

Use cases:
- As an **owner**, I want a before photo, an after photo and a customer confirmation for each job, so that I can settle a dispute.
- As an **owner**, I want a notes template for each job type (e.g. boiler service vs leak repair), so that notes cover the same things every time.
- As a **technician**, I want to record job notes without typing on my phone with dirty hands, so that notes don't slow me down.
- As a **customer**, I want to see and confirm what was done, so that the invoice matches what I agreed to.

## 3. Goals and success metrics
- **Goal:** Fewer invoice disputes caused by missing or unclear job records.
- **Metrics:**
  - Share of invoices disputed: baseline TBD → target TBD
  - Share of closed jobs with complete notes (template filled in and/or photos): baseline TBD → target TBD
  - Share of jobs with customer confirmation: baseline TBD → target TBD
- **Guardrail:** Technician time from finishing the work to closing the job must not get meaningfully worse (baseline TBD).

## 4. Non-goals
- Changing invoice pricing or how payment is collected (proposed)
- A dispute-resolution or refund workflow for owners (proposed)
- Fully automated AI-written notes with no technician review (proposed)
- Customer e-signature that holds up as a legal contract (proposed)

## 5. Proposed solution
The notes contain these ideas. They haven't been combined into a single decision yet.

- Before and after photos attached to the job.
- The customer ticks a box to confirm the work.
- Notes templates for each job type.
- Voice input, with AI turning the recording into written notes (idea, not decided).
- Job notes required before a job can be closed (idea; "techs will hate it").

Possible flow, if these are combined:
1. Technician opens the job and takes a "before" photo.
2. Technician does the work.
3. Technician fills in the template for that job type, by typing or voice.
4. Technician takes an "after" photo.
5. Customer reviews the summary and ticks to confirm.
6. Job closes, and the record is attached to the invoice.

## 6. Requirements
| # | Requirement | Priority | Source |
|---|---|---|---|
| 1 | Technician can attach before and after photos to a job | Must (proposed) | Owner quote |
| 2 | Customer can tick a box to confirm the work done | Must (proposed) | Owner quote |
| 3 | Owner can define a notes template for each job type | Should (proposed) | Second owner's request |
| 4 | Job record (notes, photos, confirmation) is visible to the owner alongside the invoice | Must (proposed) | inferred |
| 5 | Technician can dictate notes by voice | Should (proposed) | Notes ("voice notes??") |
| 6 | AI turns voice recordings into structured notes | Could (proposed) | Notes ("could AI…?") |
| 7 | Notes required before a job can be closed | TBD (see Conflict) | Notes |

## 7. Risks and dependencies
- **Technician adoption:** Making notes mandatory or adding steps may be resisted ("techs will hate it") or worked around with junk entries.
- **Usability:** Typing on a phone with dirty hands is already a stated pain, so any input that needs typing risks failing.
- **AI accuracy:** Voice-to-notes could produce wrong records, which would weaken the record in a dispute. Accuracy and evals are TBD.
- **Dependency:** Disputes need to be countable (finance data) before the work starts, or the result can't be measured.
- **Customer availability:** The customer may not be on site at the end of the job to tick the box.

## 8. Assumptions
- Missing or weak job notes are a main cause of disputes. (Check by reviewing a sample of disputed invoices.)
- A photo plus a customer tick would be enough to settle most disputes. (Check with owners.)
- Disputes delay payment or cost owners time. (Not stated in the notes; check with finance and owners.)
- Technicians would use voice input if it were available. (Check with technicians.)
- The customer is usually present when the job is completed. (Check with owners.)

## 9. Open questions
1. **How many invoice disputes are there, and what share come from unclear job records?** Finance only said "a lot". This sets the baseline and confirms the problem. (Finance)
2. **Conflict: should job notes be mandatory before closing a job?** The notes propose making them mandatory and also say "techs will hate it". (PM, with owners and technicians)
3. **Photo + tick box, templates for each job type, or both?** One owner asked for photo + tick, another for templates. They aren't necessarily exclusive, but they differ in scope for the first release. (PM, with owners)
4. **Is voice input, with or without AI, in scope for v1?** (PM, with technicians)
5. **What does a dispute usually concern: scope ("didn't agree to that part"), time ("1 hour not 2"), or something else?** This decides whether time tracking needs to be part of the solution. (Owners, finance)

**Later:**
- Does the job record need to be sent to the customer with the invoice?
- Who defines the job-type templates: FieldFix or each owner?

---

- **Open questions:** 5, plus 2 for later.
- **Riskiest assumption:** that missing or weak job notes are a main cause of disputes. Nothing has been measured yet.
- **Answer first:** how many disputes there are, and what share come from unclear job records (finance).
