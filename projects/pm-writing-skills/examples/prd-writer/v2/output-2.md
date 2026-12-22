# PRD: Structured job completion record

| | |
|---|---|
| Status | Draft |
| Author | TBD |
| Last updated | 2026-12-20 |

## 1. Problem
- **Who:** Owners of small repair businesses, whose customers dispute invoices, and the technicians whose notes are supposed to back those invoices up.
- **What:** Customers dispute invoices, and the technician's record is too thin to settle the dispute.
  - Customers dispute the **scope** of the work: *"I didn't agree to that part"*.
  - Customers dispute the **time** spent: *"the job took 1 hour not 2"*.
  - Technicians write notes like *"fixed it"* or nothing at all.
- **Evidence:**
  - 3 owners raised invoice disputes on customer calls this week.
  - Finance says there are "a lot" of disputes. There is no count.
  - The FieldFix brief lists this as a known problem: *"Technicians' job notes are inconsistent, so invoices get disputed."*
- **Why now:** TBD. The notes don't say why this matters now. See Open questions.
- ⚠️ **Needs validating:** It isn't confirmed that poor notes are the main cause of disputes, or that a better record would settle them.

## 2. Users and use cases
- **Primary:** Owner / dispatcher (handles disputes) and technician (creates the record).
- **Secondary:** Customer (confirms the work).

Use cases:
- As an **owner**, I want before and after photos of each job, so that I can show a customer what was done when they dispute an invoice.
- As an **owner**, I want the customer to tick a box confirming the work, so that they can't later say they didn't agree to it.
- As an **owner**, I want a notes template for each job type (e.g. boiler service vs leak repair), so that technicians record the same details every time.
- As a **technician**, I want to record notes without typing on my phone with dirty hands, so that logging work doesn't slow me down.

## 3. Goals and success metrics
- **Goal:** Fewer invoice disputes, and disputes that do happen can be settled from the job record.
- **Metrics:**
  - Disputed invoices as a % of all invoices: baseline TBD → target TBD
  - Jobs closed with a complete record (notes, photos, customer confirmation): baseline TBD → target TBD
  - Disputes settled using the job record: baseline TBD → target TBD
- **Guardrail:** Time for a technician to close a job must not increase significantly. Baseline TBD → threshold TBD.

## 4. Non-goals
- Changing how invoices are generated, priced or paid (proposed)
- A dispute-handling workflow or case management for owners (proposed)
- Generating invoices automatically from job notes (proposed)
- Customer-facing editing or commenting on the job record (proposed)

## 5. Proposed solution
The notes contain ideas, not a decided solution. The candidate pieces are:
1. A technician opens a job and gets a **notes template for that job type**.
2. The technician takes a **before photo** when starting the work.
3. The technician records notes by typing, or possibly by **voice note turned into written notes by AI**. The voice option is not decided.
4. The technician takes an **after photo** when the work is finished.
5. The **customer ticks a box** confirming the work done.
6. The job can be closed. Whether notes are **mandatory before closing** is not decided.
7. The record is kept with the job and the invoice, so the owner can see it if the invoice is disputed.

## 6. Requirements
| # | Requirement | Priority (Must/Should/Could) | Source |
|---|---|---|---|
| R1 | Technician can attach before and after photos to a job | Must | Owner quote: "a photo before and after" |
| R2 | Customer can confirm the completed work by ticking a box | Must | Owner quote: "the customer to tick a box" |
| R3 | Owner can see the notes, photos and confirmation for the job behind a disputed invoice | Must | inferred |
| R4 | Notes templates for each job type (e.g. boiler service, leak repair) | Should | Second owner's request |
| R5 | Record the job's start and end time, or time on site | Should | inferred from the "1 hour not 2" dispute |
| R6 | Voice input turned into written job notes (AI) | Could | Brain dump: "voice notes?? could AI turn voice into notes?" |
| R7 | Job notes required before a job can be closed | TBD | Brain dump; author expects technicians to push back |

## 7. Risks and dependencies
- **Technician adoption:** Technicians dislike typing on their phones. Mandatory notes may lead to low-quality filler or workarounds.
- **Customer availability:** The confirmation step may not work if the customer isn't present when the job ends.
- **AI voice-to-notes:** Its accuracy and whether it fits this use are unknown. AI mistakes in a record used to settle disputes could backfire.
- **Root cause unproven:** Disputes may have causes better notes won't fix. See A1.
- **Dependency:** Finance or invoice data is needed to set the baseline for disputes.

## 8. Assumptions
- **A1:** Missing or vague notes are a main cause of disputes, and a better record would prevent or settle most of them.
- **A2:** Technicians have phones that can take photos on site.
- **A3:** Customers are usually present, or reachable, at the end of a job to confirm the work.
- **A4:** A small set of job types covers most jobs, so templates are workable.
- **A5:** Duration disputes can be settled by recording time on site (R5).

## 9. Open questions
1. How many invoices are disputed, as a share of all invoices? *(Finance)*
2. What are disputes about? How split are they between scope ("didn't agree to that part"), duration and other causes? *(Finance / owners)*
3. Should notes be mandatory before closing a job, given the expected technician pushback? *(PM, with technician input)*
4. Should the first release include photos plus customer confirmation, templates per job type, or both? The two owners asked for different things. *(PM, after more owner interviews)*
5. Is voice-to-notes in scope for this release, or a later one? *(PM / engineering)*
6. What happens when the customer isn't present to tick the box? *(Owners / technicians)*
7. Is the customer's confirmation meant to cover the agreed scope before the work starts, the completed work after it, or both? *(Owners)*
8. Why prioritise this now over the rest of the backlog? *(PM)*
9. Who is the author / owner of this PRD? *(PM)*

---

- **Open questions:** 9
- **Riskiest assumption:** A1, that vague or missing notes cause most disputes and a better record would settle them.
- **Answer first:** Q1/Q2, how many invoices are disputed and what the disputes are about (ask finance).
