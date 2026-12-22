# User stories: Reschedule by SMS reply

Source: projects/pm-writing-skills/examples/user-story-writer/input-3-reschedule-request.md · Last updated: 2026-12-20

## Release slice
A customer can move a booked appointment by replying to the booking confirmation SMS, and the dispatcher sees the change without taking a phone call.

## Stories

### US-1: Ask to reschedule by replying to the confirmation SMS
**As a** customer **I want** to reply to my booking confirmation SMS to say I need a different time **so that** I don't have to phone the business.
Source: input line 1 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given I have a booked appointment and received its confirmation SMS, when I reply with a reschedule request in the format TBD (see OQ1), then I receive an acknowledgement SMS (wording TBD) within TBD minutes.
- **AC2 (unhappy path)** Given I reply with a message the system cannot recognise as a reschedule request, when it is received, then I receive a TBD response and the message goes to the dispatcher (see US-4 AC2).
- **AC3 (unhappy path)** Given my appointment is already completed or cancelled, or is inside the reschedule cutoff of TBD hours, when I reply asking to reschedule, then I receive an SMS (wording TBD) saying it can't be rescheduled by text, and the appointment does not change.

**INVEST:** I ✅ N ✅ V ✅ E ⚠️ request format and cutoff are TBD S ✅ T ⚠️ AC1 and AC2 can't be tested until OQ1 and OQ3 are answered

### US-2: Agree a new time by SMS
**As a** customer **I want** to settle on a new appointment time over SMS **so that** the whole reschedule happens without a call.
Source: input line 1 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given my reschedule request was acknowledged, when a new time is agreed using the method TBD (see OQ1), then my appointment moves to the new date and time and the old slot is released.
- **AC2 (unhappy path)** Given there is no available time within TBD days, when I ask to reschedule, then I am told by SMS (wording TBD), my original appointment stays as it is, and the request goes to the dispatcher.
- **AC3 (unhappy path)** Given the time I chose is taken before my choice is confirmed, when the system processes my reply, then I am told it's no longer available, and my original appointment stays as it is until a new time is agreed.

**INVEST:** I ⚠️ depends on US-1 N ✅ V ✅ E ⚠️ the method for agreeing a time (OQ1) drives the size S ⚠️ may need splitting by method once OQ1 is answered T ⚠️ AC1 isn't concrete until OQ1 is answered
*Split note:* US-1 to US-3 are split by workflow step (request → agree → confirm).

### US-3: Get confirmation of the new appointment time
**As a** customer **I want** an SMS confirming my new appointment **so that** I know the change went through.
Source: input line 1 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given my appointment was moved (US-2 AC1), when the change is saved, then I receive an SMS showing the new date and time (wording TBD).
- **AC2 (unhappy path)** Given the confirmation SMS fails to deliver, when the failure is detected, then the dispatcher can see that the customer has not been notified of the new time.

**INVEST:** I ⚠️ depends on US-2 N ✅ V ✅ E ✅ S ✅ T ✅

### US-4: Dispatcher sees SMS reschedules without a phone call
**As a** dispatcher **I want** rescheduled appointments, and requests that need my help, to show up in my schedule automatically **so that** I stop taking phone calls to reschedule.
Source: input line 2 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given a customer rescheduled by SMS, when I view the schedule, then the job shows the new time and is marked as rescheduled by the customer via SMS.
- **AC2 (unhappy path)** Given an SMS reschedule request could not be completed (not understood, no available time, inside the cutoff), when I view my work queue, then the request appears with the customer's original message so I can follow up.
- **AC3 (unhappy path)** Given no SMS reschedule requests are pending, when I view the queue, then I see an empty state, not an error.

**INVEST:** I ✅ N ✅ V ✅ E ✅ S ✅ T ✅

## Inferred stories

### US-5: Technician sees the updated job time
**As a** technician **I want** my job list to reflect customer reschedules **so that** I don't turn up at the old time.
Source: inferred · Priority: Should (proposed)

**Acceptance criteria**
- **AC1** Given a job assigned to me was rescheduled by SMS, when I open today's jobs, then the job shows at its new time, or is gone if it moved to another day.
- **AC2 (unhappy path)** Given I am already on the way to the job when the customer reschedules, when the change is saved, then TBD (see OQ4).

**INVEST:** I ⚠️ depends on US-2 N ✅ V ✅ E ⚠️ en-route behaviour TBD S ✅ T ⚠️ AC2 can't be tested yet

### US-6: Confirmation SMS tells customers they can reply to reschedule
**As a** customer **I want** the booking confirmation to tell me I can reply to reschedule **so that** I know the option exists.
Source: inferred · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given a job is booked, when the confirmation SMS is sent, then it includes instructions for rescheduling by reply (wording TBD).
- **AC2 (unhappy path)** Given the booking has no mobile number on file (e.g. entered by phone), when it is booked, then no confirmation SMS is sent and the dispatcher can see that SMS reschedule isn't available for this job.

**INVEST:** I ✅ N ✅ V ✅ E ✅ S ✅ T ⚠️ AC1 wording TBD

## Not in this slice
- Cancel an appointment by SMS reply (inferred)
- Reschedule through the web booking form (inferred)
- Notify the customer when the business reschedules them (inferred)

## Dependencies
- Does FieldFix send a booking confirmation SMS today? The brief doesn't list one among the current flows.
- Can we receive inbound SMS replies and reliably match them to the right booking (e.g. a customer with several open jobs)?
- Can the scheduling system share live technician availability so a new time can be agreed by SMS?
- Do bookings entered by phone always capture a mobile number?

## Open questions
1. **How is the new time agreed?** Does the system offer slots for the customer to pick, does the customer propose a time for the dispatcher to approve, or is it something else? *Blocks US-1, US-2, US-3, US-4.*
2. **Reschedule limits:** how close to the appointment can a customer still reschedule by SMS, and is there a limit on how many times? *Blocks US-1, US-2, US-5.*
3. **Unrecognised replies:** what reply does the customer get to a message the system can't interpret, and does every such message go to the dispatcher? *Blocks US-1, US-4.*
4. **Technician:** does a rescheduled job keep the same technician, and what happens if the technician is already on the way? *Blocks US-2, US-5.*
5. **SMS wording:** who writes and approves the acknowledgement, confirmation and error messages? *Blocks US-1, US-3, US-6.*

---

- 6 stories, 2 of them inferred (US-5, US-6).
- 5 of 6 stories have a TBD in their acceptance criteria; US-4 is the only one without.
- The question that unblocks the most stories is OQ1, how the new time is agreed (system-offered slots, or customer proposes and dispatcher approves). It blocks 4 stories.
