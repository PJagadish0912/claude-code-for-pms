# PRD: Structured job completion notes

| | |
|---|---|
| Status | Draft |
| Author | TBD |
| Last updated | 2026-12-20 |

## 1. Problem
Customers of small repair businesses dispute invoices because nothing clearly records what work was done, how long it took, or what the customer agreed to.

- **Who:** owners and dispatchers, who deal with the disputes, and customers, who challenge the invoices.
- **Evidence from the notes:**
  - 3 owners on calls this week complained about invoice disputes.
  - Customers say: *"I didn't agree to that part"* and *"the job took 1 hour not 2"*.
  - Techs write notes like *"fixed it"* or nothing at all.
  - Finance says there are "a lot" of disputes. The real number is unknown.
  - The product brief lists this as a known problem: "Technicians' job notes are inconsistent, so invoices get disputed".
- **Why it matters now:** disputes slow down payment and take up owners' time. The scale has not been measured, and the problem needs validating with data (see Open questions).
- **Note:** the notes mostly describe solutions (photos, templates, voice, mandatory notes). The problem above is pieced together from the customer quotes and still needs validating.

## 2. Users and use cases
- **Primary:** Technician, who records the work. Owner / dispatcher, who handles disputes.
- **Secondary:** Customer, who confirms the work.

Use cases:
1. As an **owner**, I want before and after photos and a customer sign-off on each job, so that I can settle an invoice dispute with evidence.
2. As a **technician** with dirty hands, I want to record job notes without typing much on my phone, so that logging work doesn't slow me down.
3. As a **customer**, I want to confirm the work done and the time taken before I'm invoiced, so that I'm not surprised by the bill.
4. As an **owner**, I want notes to follow a structure for each job type (e.g. boiler service vs leak repair), so that records are consistent across techs.

## 3. Goals and success metrics
- **Goal:** fewer invoice disputes, and disputes that do happen get resolved faster because the job record is clear.
- **Metrics:**
  - Invoice disputes per 100 completed jobs: baseline TBD → target TBD
  - Share of completed jobs with usable notes (not empty or "fixed it"): baseline TBD → target TBD
  - Share of jobs with customer confirmation captured: baseline TBD → target TBD
- **Guardrail:** time a technician takes to close a job must not grow beyond TBD. The notes say techs dislike typing and would dislike mandatory notes.

## 4. Non-goals
- Changing invoice pricing or how payments are collected.
- A full dispute-management or refund workflow for owners.
- Fully automatic AI-written notes with no review by the technician.
- Changes to booking, dispatch or the "technician on the way" notification.

## 5. Proposed solution
The notes include several candidate ideas. The scope still needs deciding (see Open questions).

Candidate flow:
1. The technician opens a job and takes a **"before" photo**.
2. The technician does the work.
3. The technician records notes, using a **template for the job type** and/or **voice input** (possibly turned into written notes by AI).
4. The technician takes an **"after" photo**.
5. The customer reviews a summary of the work and time taken, then **ticks a box to confirm**.
6. The job closes. Whether notes are **required before closing** is undecided.
7. The invoice includes the job record, so the owner can refer to it if there's a dispute.

## 6. Requirements
| # | Requirement | Priority | Source |
|---|---|---|---|
| 1 | Technician can attach before and after photos to a job | Must | Owner quote: "photo before and after" |
| 2 | Customer can confirm the completed work with a tick box | Must | Owner quote: "customer to tick a box" |
| 3 | Job record shows the work done and the time taken | Must | Inferred from customer quotes ("didn't agree to that part", "1 hour not 2") |
| 4 | Note templates for each job type (e.g. boiler service, leak repair) | Should | Second owner's request |
| 5 | Technician can record notes by voice | Should | Notes: "voice notes??" |
| 6 | AI turns voice recordings into structured written notes | Could | Notes: "could AI turn voice into notes?" |
| 7 | Job cannot be closed without notes | Could (undecided) | Notes: "mandatory before closing? (techs will hate it)" |
| 8 | Owner can see the job record when handling a disputed invoice | Should | Inferred |

## 7. Risks and dependencies
- **Technician adoption:** techs dislike typing, and mandatory notes are expected to meet resistance. Low adoption would defeat the feature.
- **Customer availability:** the customer may not be on site to tick the box at the end of the job.
- **AI voice-to-notes quality:** inaccurate notes could create new disputes rather than prevent them.
- **Photo storage and privacy:** photos taken in customers' homes. Requirements TBD.
- **Dependency:** the existing technician job-logging flow (brief, core flow 3) and invoice generation (core flow 4).

## 8. Assumptions
1. Disputes are mainly caused by missing or weak job records, not by pricing or service quality. *Check: review a sample of disputed invoices.*
2. A customer tick box counts as enough agreement to settle a dispute. *Check: ask the owners who raised disputes.*
3. Techs will use voice input more readily than typing. *Check: short test with a few techs.*
4. The time worked can be captured reliably (e.g. start/stop on the job). *Check: what FieldFix records today.*
5. Templates for each job type are practical for a 2–20 tech business to set up. *Check: owner interviews.*

## 9. Open questions
1. How many invoice disputes are there, as a share of jobs, and what do they cost? (Finance)
2. What are disputes actually about (scope of work, time, price, quality)? (Finance / owners)
3. **Conflict:** one owner wants just photos plus a tick box, another wants templates for each job type. Which is the minimum for the first release, or are both needed? (PM with owners)
4. **Conflict:** should notes be required before closing a job, given that techs are expected to dislike it? (PM with owners and technicians)
5. Is voice input (and AI transcription) in scope for the first release, or a later phase? (PM / engineering)
6. What happens if the customer isn't present at job completion: remote confirmation, or skip? (Owners / design)
7. Who sets up the job-type templates: FieldFix defaults or each owner? (Owners)
8. Is there a time limit on closing a job that the guardrail metric should use? (Technicians / PM)
9. Who is the PRD owner and is there a target date? (PM)

---

- **Open questions:** 9, including 2 stakeholder conflicts (photos plus tick box vs templates; notes required or not).
- **Riskiest assumption:** that missing or weak job notes are the main cause of disputes, rather than pricing or quality.
- **Answer first:** how many disputes are there, and what are they actually about? Finance has only said "a lot".
