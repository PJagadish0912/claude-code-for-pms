# PRD: Technician on the way notification

| | |
|---|---|
| Status | Draft |
| Author | TBD |
| Last updated | 2026-12-20 |

## 1. Problem
- **Who:** Customers of small repair businesses who use FieldFix, plus the support and dispatch staff who answer their questions.
- **What:** After the booking confirmation, customers hear nothing until the technician arrives. In the notes: "customers get booking confirmation then nothing until tech knocks on door."
- **Evidence:**
  - Support says the #1 ticket type is "where is my technician", "maybe 30-40% of tickets". The support lead "thinks it's more". This is an estimate and needs checking against ticket data.
  - Dispatch: "we already call customers when running late but only if we remember."
- **Why now:** The notes say this is needed "before spring busy season". The exact date is TBD.
- ⚠️ The notes mostly describe the solution (an SMS with an ETA). The problem above is pieced together from the support and dispatch comments and needs validating.

## 2. Users and use cases
**Primary:** Customer. **Secondary:** Owner/dispatcher, Technician.

- As a **customer**, I want to know when my technician has set off and roughly when they'll arrive, so that I don't have to contact support to ask.
- As a **customer**, I want to hear if the technician is delayed after I've been given an ETA, so that I can plan around it.
- As an **owner**, I want to choose whether my business sends these notifications, so that I can control messaging costs.
- As a **technician**, I want my location shared only while I'm on my way to a job, so that I'm not tracked all day.

## 3. Goals and success metrics
- **Goals:**
  - Fewer customers contacting support to ask when their technician will arrive.
  - Possibly fewer no-shows where the customer isn't home. The notes say it "could" help, so this is a hypothesis.
- **Metrics:**
  - Share of support tickets that are "where is my technician": baseline TBD (estimated at 30-40%+) → target TBD
  - Customer-not-home no-show rate: baseline TBD → target TBD
- **Guardrail:** Messaging cost per business must not go above TBD.

## 4. Non-goals
- Tracking technicians' location outside the en-route window (proposed; based on the technician privacy concern)
- Two-way messaging between customer and technician (proposed)
- Rescheduling or cancelling from the notification (proposed)
- Making notifications mandatory for every business (proposed; based on the owner wanting it optional)

## 5. Proposed solution
The notes describe this: when a technician leaves their previous job, the customer gets an SMS with an ETA, possibly with a live map link like ride-hailing apps.

Key flow:
1. The owner turns on "technician on the way" notifications for their business.
2. The technician finishes their previous job and sets off to the next one.
3. The customer receives a message saying the technician is on the way, with an ETA (and maybe a live map link).
4. If the technician is delayed after the ETA was sent, the customer is updated. The exact behaviour is TBD (see Open question 1).
5. On arrival, location sharing for that trip stops.

## 6. Requirements
| # | Requirement | Priority | Source |
|---|---|---|---|
| 1 | Send the customer a message with an ETA when the technician leaves their previous job | Must (proposed) | Notes: "SMS when tech leaves previous job, with ETA" |
| 2 | Owner can switch notifications on or off for their business | Must (proposed) | Notes: owner "wants it to be optional per business" |
| 3 | Technician location is shared only while en route | Must (proposed) | Notes: "techs don't want to be tracked all day, only when en route??" |
| 4 | Notify the customer if the technician is delayed after the ETA was sent | Should (proposed) | Notes: "Q: what if tech gets delayed after ETA sent?"; dispatch late calls "only if we remember" |
| 5 | Include a live map link in the message | Could (proposed) | Notes: "maybe live map link like ride apps" |
| 6 | Support WhatsApp as a channel in some markets | Could (proposed) | Notes: "someone mentioned whatsapp instead of sms in some markets" |

## 7. Risks and dependencies
- **SMS cost:** The owner is worried about it. Each extra message, such as delay updates, adds to the cost.
- **Technician trust and privacy:** If location sharing feels like all-day tracking, technicians may resist it.
- **Wrong ETAs:** A missed ETA with no update could create more "where is my technician" tickets, not fewer.
- **Deadline:** It has to ship before spring busy season. The date is TBD.
- **Dependencies:** An SMS (and maybe WhatsApp) messaging provider, and location access from the technician app.

## 8. Assumptions
- Customer mobile numbers are captured for most bookings (check booking data).
- FieldFix can tell when a technician leaves a job, either automatically or because the technician marks it (check the technician app flow).
- An ETA accurate enough to be useful can be worked out from the technician's location (check with a prototype).
- Proactive updates will reduce "where is my technician" contacts (check with a pilot).
- Customers read and trust SMS from their repair business (check with customer feedback).

## 9. Open questions
1. What should happen when a technician is delayed after the ETA was sent? Should the update be automatic, sent by dispatch, or happen at a set threshold? (Dispatch / PM)
2. Is the live map link in scope for the first release, given the technician privacy concern? Or is an ETA-only message enough? (Technicians / Owner / PM)
3. What do businesses accept on SMS cost? Should notifications be on or off by default, and who pays? (Owner)
4. Which markets need WhatsApp instead of SMS, and is WhatsApp needed for the first release? (PM / Owner)
5. What is the real share of "where is my technician" tickets, and when does spring busy season start? (Support lead / Owner)

**Later:**
- How should the first job of the day be handled, when there's no previous job to leave from?
- Can customers opt out of these messages?
- How will "customer not home" no-shows be measured today?

---

**Summary**
- **Open questions:** 5 open questions, plus 3 more for later.
- **Riskiest assumption:** that proactive ETA messages will actually reduce "where is my technician" tickets, when a wrong ETA could make them go up.
- **Answer first:** what happens when a technician is delayed after the ETA has been sent.
