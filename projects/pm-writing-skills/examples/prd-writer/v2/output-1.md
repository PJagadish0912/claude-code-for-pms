# PRD: Technician on the way notifications

| | |
|---|---|
| Status | Draft |
| Author | TBD |
| Last updated | 2026-12-20 |

## 1. Problem
- **Who:** Customers of small repair businesses on FieldFix. Support and dispatch carry the cost.
- **What:** After the booking confirmation, the customer hears nothing until the technician "knocks on door".
- **Evidence (from notes):**
  - Support says the #1 ticket type is "where is my technician", "maybe 30-40% of tickets". The support lead thinks it's higher.
  - Dispatch: "we already call customers when running late but only if we remember". Updates are manual and inconsistent.
- **Why now:** The notes say "need this before spring busy season".
- *The notes start from a solution (SMS with ETA). The problem above is rebuilt from support and dispatch comments and needs validating against real ticket data.*

## 2. Users and use cases
**Primary:** Customer. **Secondary:** Owner/dispatcher, Technician.

- As a **customer**, I want a message when my technician is on the way, with an ETA, so that I know when to expect them and don't have to contact support.
- As a **customer**, I want to hear if my technician is delayed after I got an ETA, so that I can plan around it.
- As an **owner**, I want to turn notifications on or off for my business, so that I control SMS costs.
- As a **technician**, I want my location shared only while I'm driving to a job, so that I'm not tracked all day.

## 3. Goals and success metrics
- **Goals:**
  - Customers know when their technician will arrive without having to ask.
  - Fewer "where is my technician" contacts.
  - Fewer no-shows where the customer isn't home.
- **Metrics:**
  - Share of support tickets that are "where is my technician": baseline TBD (support estimates 30–40%, possibly more) → target TBD
  - No-show rate (customer not home): baseline TBD → target TBD
  - Dispatcher manual "running late" calls per week: baseline TBD → target TBD
- **Guardrail:** Messaging cost per business must stay within an agreed limit (TBD).

## 4. Non-goals
- All-day or off-shift technician location tracking. The notes say tracking applies only while en route.
- A live map link like ride apps (proposed; the notes say "maybe")
- WhatsApp or other channels besides SMS in v1 (proposed)
- Two-way messaging between customer and technician (proposed)
- Automated rescheduling when a technician is delayed (proposed)

## 5. Proposed solution
The customer gets an SMS with an ETA when the technician leaves their previous job. A live map link was mentioned as a possibility. Owners can switch the feature on or off for their business.

**Key flow:**
1. Owner turns on "on the way" notifications for their business.
2. Technician finishes the previous job and heads to the next one.
3. FieldFix sends the next customer an SMS with an ETA, and possibly a live map link.
4. Location sharing stops when the technician arrives.
5. If the technician is delayed after the ETA was sent: behaviour TBD (see Open questions).

## 6. Requirements
| # | Requirement | Priority (Must/Should/Could) | Source |
|---|---|---|---|
| 1 | Send the customer an SMS with an ETA when the technician leaves the previous job | Must | Notes: "SMS when tech leaves previous job, with ETA" |
| 2 | Owner can turn notifications on or off per business | Must | Notes: owner "wants it to be optional per business" |
| 3 | Technician location is used only while en route, never all day | Must | Notes: tech privacy concern |
| 4 | Tell the customer if the ETA changes significantly after it was sent | Should | Notes: "what if tech gets delayed after ETA sent?" (behaviour inferred) |
| 5 | Live map link in the message | Could | Notes: "maybe live map link like ride apps" |
| 6 | WhatsApp as an alternative channel in some markets | Could | Notes: "someone mentioned whatsapp" |

## 7. Risks and dependencies
- **Deadline:** Must ship before spring busy season. The exact date is TBD.
- **Cost:** SMS volume adds cost per business. The owner has already raised this.
- **Technician trust:** If tracking feels intrusive, technicians may resist using the feature.
- **ETA accuracy:** A wrong ETA could create the same "where is my technician" tickets it is meant to prevent.
- **Dependencies:** An SMS provider, technician location or a "leaving job" signal from the technician app, and an ETA source. All TBD.

## 8. Assumptions
- A large share of "where is my technician" tickets come from customers who have no ETA. *Check by sampling tickets.*
- Technicians reliably mark a job complete or "en route" in the app, so the message can be triggered. *Check current app usage.*
- Customers have a mobile number on file that can receive SMS. *Check booking data.*
- Telling customers in advance reduces the "customer not home" no-shows. *Check no-show reasons.*
- SMS is the right default channel in FieldFix's main markets. *Check with owners or by market.*

## 9. Open questions
1. **Conflict:** How big is the problem? Support says "maybe 30-40%" of tickets, but the support lead thinks it's more. Pull the actual ticket breakdown. *(Support lead)*
2. What should happen when a technician is delayed after the ETA was sent? Auto-update, dispatcher alert, or both? *(Dispatch / PM)*
3. Is a live map link in scope for v1, or is an ETA in text enough? *(PM)*
4. How much SMS cost is acceptable per business, and is opt-in or opt-out the default? *(Owner)*
5. Which markets need WhatsApp instead of SMS, and is that v1? *(PM / owners in those markets)*
6. Is "en route only" tracking enough for technicians? Should they see when they are being shared? *(Technicians)*
7. What is the exact spring launch date? *(PM / leadership)*
8. Who is the PRD author and owner? *(PM)*

---

- **9 open questions** (8 numbered, plus an ETA-source dependency in Risks); 1 is a labelled conflict about how big the problem is.
- **Riskiest assumption:** Technicians reliably signal when they leave a job; without that there's no trigger and no accurate ETA.
- **Answer first:** How much of the support load is actually "where is my technician"? Pull real ticket data so you have a baseline and know the feature is worth the spring deadline.
