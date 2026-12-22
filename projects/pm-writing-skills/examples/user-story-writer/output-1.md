# User stories: Technician on the way notification

Source: projects/pm-writing-skills/examples/prd-writer/output-1.md · Last updated: 2026-12-20

## Release slice
A business that has switched the feature on sends its customers a message with an ETA when the technician sets off and an update if they're delayed. The technician's location is shared only for that trip.

## Stories

### US-1: Customer gets an "on the way" message with an ETA
**As a** customer **I want** a message when my technician sets off with roughly when they'll arrive **so that** I don't have to contact support to ask.
Source: PRD R1 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given a business with notifications switched on and a booked job with a customer mobile number, when the technician leaves their previous job to go to this job, then the customer receives a message that says the technician is on the way and includes an ETA.
- **AC2** Given the message has been sent, when the customer reads it, then it names the business and contains the wording `TBD` (message content to be agreed).
- **AC3 (unhappy path)** Given a booked job with no customer mobile number, when the technician sets off, then no message is sent and `TBD` (who, if anyone, is told it wasn't sent).
- **AC4 (unhappy path)** Given an ETA can't be worked out for the trip, when the technician sets off, then `TBD` (send without ETA, or send nothing).

**INVEST:** I ✅ N ✅ V ✅ E ⚠️ depends on how "left previous job" is detected (OQ1) S ✅ T ⚠️ AC2–AC4 have TBDs

### US-2: Owner switches notifications on or off for the business
**As an** owner **I want** to choose whether my business sends "technician on the way" notifications **so that** I can control messaging costs.
Source: PRD R2 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given an owner in their business settings, when they switch notifications on, then customers of later en-route trips receive the US-1 message.
- **AC2** Given notifications are switched off, when a technician sets off to a job, then the customer receives no message.
- **AC3** Given a business that has never changed the setting, when a technician sets off, then notifications behave as `TBD` (default on or off).
- **AC4 (unhappy path / permission)** Given a user who isn't the owner, when they try to change the setting, then `TBD` (whether dispatchers or technicians can change it).

**INVEST:** I ✅ N ✅ V ✅ E ✅ S ✅ T ⚠️ default and permissions are TBD

### US-3: Technician location shared only while en route
**As a** technician **I want** my location shared only while I'm on my way to a job **so that** I'm not tracked all day.
Source: PRD R3 · Priority: Must (proposed)
_Split:_ by workflow step. Starting a trip is covered in US-1. This story covers the boundaries of the trip.

**Acceptance criteria**
- **AC1** Given a technician who has not set off to a job, when anyone checks the technician's location in FieldFix, then no location is available.
- **AC2** Given a technician en route, when they arrive at the job, then location sharing for that trip stops.
- **AC3 (unhappy path)** Given a technician en route who never marks or triggers arrival, when `TBD` (time or condition) passes, then `TBD` (sharing stops or continues).
- **AC4 (unhappy path)** Given a technician who has denied location access in the app, when they set off, then `TBD` (whether the customer still gets a message, and what it says).

**INVEST:** I ✅ N ✅ V ✅ E ⚠️ arrival detection unknown (OQ1) S ✅ T ⚠️ AC3–AC4 TBD

### US-4: Customer is told when the technician is delayed
**As a** customer **I want** to hear if my technician is delayed after I've been given an ETA **so that** I can plan around it.
Source: PRD R4 · Priority: Should (proposed)

**Acceptance criteria**
- **AC1** Given a customer has received an ETA, when the technician's expected arrival moves later by more than `TBD` min, then the customer receives an update with the new ETA.
- **AC2** Given a customer has received an ETA, when the expected arrival moves later by less than `TBD` min, then no update is sent.
- **AC3** Given a trip with repeated delays, when each one passes the threshold, then the customer receives at most `TBD` updates for that trip.
- **AC4 (unhappy path)** Given notifications are switched off for the business, when the technician is delayed, then no update is sent.

**INVEST:** I ⚠️ needs US-1 S ✅ N ✅ V ✅ E ⚠️ automatic vs dispatch-sent is undecided (OQ2) T ⚠️ threshold and cap TBD

## Inferred stories

### US-5: Customer gets a message for the first job of the day
**As a** customer whose job is the technician's first of the day **I want** the same "on the way" message **so that** I'm not left out because there's no previous job.
Source: inferred (PRD Open questions, "Later": first job of the day) · Priority: Should (proposed)

**Acceptance criteria**
- **AC1** Given a technician's first job of the day, when `TBD` (what counts as setting off), then the customer receives the US-1 message.
- **AC2 (unhappy path)** Given a first job where the trigger never happens, when the technician arrives, then no message was sent and `TBD` (whether this is acceptable).

**INVEST:** I ⚠️ needs US-1 N ✅ V ✅ E ⚠️ trigger TBD S ✅ T ⚠️ trigger TBD

### US-6: Customer opts out of these messages
**As a** customer **I want** to stop receiving "on the way" messages **so that** I only get messages I want.
Source: inferred (PRD Open questions, "Later": customer opt-out) · Priority: Could (proposed)

**Acceptance criteria**
- **AC1** Given a customer who has received a message, when they opt out using `TBD` (method), then they receive no further on-the-way or delay messages from that business.
- **AC2 (unhappy path)** Given a customer who has opted out, when they book a new job, then `TBD` (whether the opt-out still applies).

**INVEST:** I ✅ N ✅ V ✅ E ⚠️ method TBD S ✅ T ⚠️ AC1–AC2 TBD

## Not in this slice
- Live map link in the message (PRD R5, Could; Open question 2)
- WhatsApp as a channel in some markets (PRD R6, Could; Open question 4)
- Two-way messaging, rescheduling or cancelling from the message (PRD Non-goals)

## Dependencies
- Can the technician app reliably detect leaving and arriving at a job, or must the technician mark it? (Engineering)
- Can a usable ETA be worked out from the technician's location? What happens when there's no location fix? (Engineering)
- Which SMS provider will we use, and what is the cost per message? This feeds the cost guardrail. (Engineering / Owner)
- Are customer mobile numbers stored on bookings today, in a form that can receive SMS? (Engineering / data)

## Open questions
1. How does FieldFix know a technician has set off and arrived: detected automatically, or marked by the technician? Blocks US-1, US-3, US-4, US-5. (PM / Engineering)
2. When the technician is delayed, is the update automatic or sent by dispatch? What is the threshold, and is there a cap on updates? Blocks US-4. (Dispatch / PM)
3. Are notifications on or off by default, and who besides the owner can change the setting? Blocks US-2, US-1. (Owner)
4. What should the message say, and what happens when there's no mobile number or no ETA? Blocks US-1, US-3. (PM)
5. How does a customer opt out, and does the opt-out carry over to future bookings? Blocks US-6. (PM / Owner)

**Later:**
- Is the live map link in scope, given the technician privacy concern?
- Which markets need WhatsApp?
- What share of tickets are really "where is my technician", and when does spring busy season start?
- How will "customer not home" no-shows be measured?

---

**Summary**
- 6 stories (2 inferred).
- All 6 have a TBD in their acceptance criteria.
- Most unblocking question: how FieldFix knows the technician has set off and arrived (blocks 4 stories).
