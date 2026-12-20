# PRD: Technician on the way notifications

| | |
|---|---|
| Status | Draft |
| Author | TBD |
| Last updated | 2026-12-20 |

## 1. Problem
FieldFix customers get a booking confirmation and then hear nothing until the technician arrives. The notes say: "customers get booking confirmation then nothing until tech knocks on door". So they contact support to ask where the technician is.

**Evidence from the notes:**
- Support says "where is my technician" is the #1 ticket type. The estimate is "maybe 30–40% of tickets", and Priya (support lead) thinks it is higher. This is an estimate and needs validating with real ticket data.
- Dispatch: "we already call customers when running late but only if we remember". Updates are manual and inconsistent.
- Customers not being home may cause no-shows. This is mentioned as a possible benefit, with no data behind it.

**Why now:** the notes say "need this before spring busy season". No exact date is given.

> The notes start from a solution (SMS with ETA). The problem above is rebuilt from support and dispatch comments and should be validated before build.

## 2. Users and use cases
- **Primary:** Customer (receives updates)
- **Secondary:** Technician (their location and status trigger updates), Owner / dispatcher (turns the feature on, handles delays)

**Use cases:**
- As a **customer**, I want to know when the technician has left for my job and roughly when they will arrive, so that I don't have to contact support and I can be home.
- As a **dispatcher**, I want customers told automatically when a tech is on the way or running late, so that I don't have to remember to call.
- As an **owner**, I want to choose whether my business sends these messages, so that I can control messaging costs.
- As a **technician**, I want my location shared only while I'm driving to a job, so that I'm not tracked all day.

## 3. Goals and success metrics
**Goals:**
- Customers know when their technician is coming without having to ask.
- Fewer "where is my technician" contacts to support and dispatch.

**Metrics:**
- Share of support tickets that are "where is my technician": baseline TBD (estimated 30–40%+) → target TBD
- Calls from dispatch to customers about running late: baseline TBD → target TBD
- Customer-not-home no-show rate: baseline TBD → target TBD
- Share of businesses that turn the feature on: baseline 0 → target TBD

**Guardrails:**
- Messaging cost per job must stay within a limit owners accept (TBD).
- Technicians must not be tracked outside en-route windows (zero tolerance).

## 4. Non-goals
- Tracking technicians all day, or showing their location outside an en-route window
- Two-way chat between customer and technician
- Changes to booking, assignment, invoicing or payment flows
- Optimising dispatch routes or calculating ETAs for scheduling
- Supporting every messaging channel in this release (which channel ships first is an open question)

## 5. Proposed solution
The notes suggest an automatic message, by SMS or possibly WhatsApp, when a technician leaves their previous job. It would include an ETA and possibly a live map link "like ride apps".

**Key flow:**
1. The owner turns on "on the way" notifications for their business. The feature is optional per business.
2. The technician finishes the previous job, or starts the trip to the next one.
3. The customer gets a message saying the technician is on the way, with an ETA and possibly a live tracking link.
4. If the technician is delayed after the ETA was sent, the customer is updated. How this works is TBD (Open question 3).
5. Location sharing stops when the technician arrives.

## 6. Requirements
| # | Requirement | Priority | Source |
|---|---|---|---|
| R1 | Send the customer a notification with an ETA when the technician heads to their job | Must | Notes: "SMS when tech leaves previous job, with ETA" |
| R2 | Owners can turn notifications on or off per business | Must | Notes: Raj, "optional per business" |
| R3 | Technician location is shared only while en route to a job | Must | Notes: tech privacy concern |
| R4 | Tell the customer if the ETA changes significantly after it was sent | Should | Notes: "Q: what if tech gets delayed after ETA sent?" |
| R5 | Live map link showing the technician's position while en route | Could | Notes: "maybe live map link like ride apps" |
| R6 | WhatsApp as an alternative channel in some markets | Could | Notes: "whatsapp instead of sms in some markets" |
| R7 | Show the owner which notifications were sent per job, and their cost | Should | Inferred from SMS cost concern |

## 7. Risks and dependencies
- **Cost:** SMS costs may stop owners from turning the feature on, which would limit the impact. Raj raised this.
- **Technician trust:** if techs see this as surveillance, they may resist or work around it. One tech already raised a privacy concern.
- **ETA accuracy:** a wrong ETA could create more support tickets, not fewer.
- **Timeline:** the "before spring busy season" deadline has no fixed date, so the scope may need cutting.
- **Dependencies:** an SMS (and possibly WhatsApp) provider; technician location and status signals from the mobile app; customer phone numbers stored for each job.

## 8. Assumptions
- Customers' phone numbers are captured at booking and can receive SMS. Check the booking data.
- The technician app can tell when a tech leaves a job, through a status change or location. Check with engineering.
- Proactive updates will reduce "where is my technician" tickets, rather than only changing when they arrive. Check with a pilot.
- The support ticket share (30–40%+) reflects reality. Check by tagging a sample of real tickets.
- Customers would rather get a message than a phone call. Check with customer interviews or the feedback in week 2.

## 9. Open questions
1. What share of tickets are really "where is my technician"? *(Support lead)*
2. How do we weigh the owner's cost concern against the customer need? Should the feature be optional (Raj's ask) or on by default? What cost per message is acceptable? *(Owner)*
3. What happens when a technician is delayed after the ETA is sent? Is the update automatic or triggered by dispatch, and what delay triggers it? *(Dispatch, Product)*
4. Is a live map link acceptable to technicians if it only covers the en-route window? *(Technicians)*
5. Which markets need WhatsApp instead of SMS, and is it needed in the first release? *(Owner, Support)*
6. What is the actual deadline for "before spring busy season"? *(Owner)*
7. What "trigger" counts as leaving the previous job: the tech tapping "en route", job completion, or location? *(Engineering, Technicians)*
8. Is reducing no-shows a goal for this release or just a side benefit, and do we have no-show data? *(Dispatch)*

---
**Open questions:** 8.
**Riskiest assumption:** proactive ETA messages will cut "where is my technician" tickets, and the 30–40% figure is real.
**Answer first:** what share of support tickets really are "where is my technician"? Tag a sample of real tickets.
