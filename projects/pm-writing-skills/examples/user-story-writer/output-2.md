# User stories: Owner weekly business summary

Source: `projects/pm-writing-skills/examples/prd-writer/output-3.md` · Last updated: 2026-12-20

## Release slice
Each owner gets one email a week that they can read on their phone. It shows 3 headline numbers, including what they are owed and how overdue it is, and links to the in-app dashboard. Owners can opt out. This follows the PRD's "fine-ish" compromise, which is not final.

## Stories

### US-1: Receive a weekly summary email
**As an** owner **I want** a summary of my business emailed to me once a week **so that** I'm not blind until month end.
Source: PRD R1, R2; §2 use case 1 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given an owner account with an email address on file, when the weekly send time arrives (proposed: Monday 7am, R2; time zone TBD), then the owner receives one summary email.
- **AC2** Given an owner has already received this week's summary, when nothing else changes during that week, then no second summary is sent for that week.
- **AC3 (unhappy path)** Given an owner account has no email address on file, when the send time arrives, then no email is sent, and TBD (whether the owner is told some other way).

**INVEST:** I ⚠️ an email without content (US-2/US-3) gives no value on its own, so ship them together · N ✅ V ⚠️ same reason · E ⚠️ the week window and time zone are TBD · S ✅ T ✅

### US-2: See 3 headline numbers
**As an** owner **I want** the summary to show 3 headline numbers **so that** I can see at a glance how my business is doing.
Source: PRD R3, R5 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given the weekly email, when the owner opens it, then it shows exactly 3 headline numbers, each with a label. Which 3 is TBD (candidates in R5: jobs completed, revenue, average job value, repeat customer %; plus unpaid invoices, R4).
- **AC2** Given the email is sent, when a tester compares each number with FieldFix data for the same period (period TBD), then the values match.
- **AC3 (unhappy path)** Given an owner had no activity in the period, when the send time arrives, then TBD (send with zeros or skip the email). If it is sent, it never shows a blank or error value.

**INVEST:** I ✅ N ✅ V ✅ E ⚠️ which 3 numbers is TBD · S ✅ T ⚠️ AC1 can't be tested until the 3 numbers are chosen

### US-3: See who owes me money and how overdue it is
**As an** owner **I want** to see which customers haven't paid and how overdue they are **so that** I know what money I'm owed.
Source: PRD R4; §1 owner quote (Rosa); §2 use case 2 · Priority: Must (proposed), pending owner calls

**Acceptance criteria**
- **AC1** Given an owner has unpaid invoices at send time, when they open the email, then it shows the unpaid invoices and how old each is. The format is TBD (one total, a count or a customer list) because it has to fit the 3-headline-number limit (R3). How age is measured and grouped is also TBD.
- **AC2** Given an invoice is marked paid before the send time, when the email is sent, then that invoice is not counted as unpaid.
- **AC3 (unhappy path)** Given an owner has no unpaid invoices, when the email is sent, then it shows an empty state (wording TBD) and no unpaid amount.
- **AC4 (unhappy path)** Given an invoice was listed as unpaid in one week's email and marked paid before the next send time, when the next email is sent, then that invoice is not included.

**INVEST:** I ✅ N ✅ V ✅ E ⚠️ payment-date reliability is unconfirmed (PRD §7); how age is measured is TBD · S ✅ T ⚠️ AC1 needs the format decided

### US-4: Read the summary on my phone
**As an** owner on the road **I want** the summary to be readable on my phone **so that** I can check it without logging into a web app.
Source: PRD R6; §2 use case 3 · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given the email is opened in a supported phone email client (list TBD) in portrait, when the owner views it, then every headline number and label can be read without zooming or scrolling sideways.
- **AC2 (unhappy path)** Given the phone email client blocks images, when the owner opens the email, then every headline number and label can still be read.

**INVEST:** I ⚠️ only testable once the US-2/US-3 content exists · N ✅ V ✅ E ✅ S ✅ T ⚠️ needs the list of supported clients

### US-5: Open the dashboard from the email
**As an** owner **I want** a link from the summary to the in-app dashboard **so that** I can follow up on anything that looks off.
Source: PRD R7; §2 use case 4 · Priority: Should (proposed)

**Acceptance criteria**
- **AC1** Given an owner who is signed in to FieldFix on their phone, when they tap the dashboard link in the email, then the FieldFix dashboard tab opens.
- **AC2 (unhappy path)** Given an owner who is not signed in, or who doesn't have the app installed, when they tap the link, then TBD.

**INVEST:** I ⚠️ needs a dashboard tab to exist · N ✅ V ✅ E ⚠️ the behaviour when signed out is TBD · S ✅ after splitting: this story covers only the link, and the dashboard tab's content is moved to "Not in this slice" (split by workflow step) · T ⚠️ AC2 is TBD

### US-6: Get a useful summary in a bad week
**As an** owner **I want** a bad week's summary to be framed in a set way (TBD) **so that** the summary is still useful when the numbers are down (intended outcome TBD).
Source: PRD R8; Open question 5 · Priority: Should (proposed)

**Acceptance criteria**
- **AC1** Given a week that meets the bad-week definition (TBD), when the email is sent, then it uses the bad-week content and tone (TBD).
- **AC2** Given a week that does not meet the definition, when the email is sent, then the standard content is used.
- **AC3 (unhappy path)** Given an account that has no earlier week of data, when the email is sent, then TBD (whether the bad-week logic applies).

**INVEST:** I ✅ N ✅ V ⚠️ the outcome is undefined · E ⚠️ the definition and tone are both TBD · S ✅ T ⚠️ can't be tested until "bad week" is defined. Effectively a placeholder for now.

## Inferred stories

### US-7: Only owners receive the summary
**As an** owner **I want** the summary sent to owners only **so that** the business summary goes to the person who runs the business.
Source: PRD R9 (marked `inferred` in the PRD) · Priority: Must (proposed)

**Acceptance criteria**
- **AC1** Given a user with the owner role, when the send time arrives, then they receive the summary.
- **AC2 (unhappy path)** Given a user with the technician role, when the send time arrives, then they don't receive the summary.
- **AC3** Given a user who is a dispatcher only, or both owner and dispatcher, when the send time arrives, then TBD.

**INVEST:** I ✅ N ✅ V ✅ E ⚠️ depends on whether FieldFix can tell owners and dispatchers apart (PRD §8) · S ✅ T ⚠️ AC3 is TBD

### US-8: Opt out of the summary
**As an** owner **I want** to stop receiving the weekly summary **so that** I don't get emails I don't want.
Source: PRD R10 (marked `inferred` in the PRD); §3 guardrail · Priority: Should (proposed)

**Acceptance criteria**
- **AC1** Given an owner receives the summary, when they use the opt-out option, then they get no summary at any later send time.
- **AC2 (unhappy path)** Given an owner has opted out, when they want the summary again, then TBD (how they opt back in, if at all).

**INVEST:** I ✅ N ✅ V ✅ E ✅ S ✅ T ⚠️ AC2 is TBD

## Not in this slice
- In-app dashboard tab content (PRD R7, §9 Q3: Lena's version)
- Week-over-week charts and sparklines (PRD §9 Later: charts conflict)
- SMS delivery (PRD §4 Non-goals)
- Payment reminders to customers or chasing overdue invoices (PRD §4)
- Technician-facing or per-technician summaries (PRD §4)
- Owner-configurable metrics or custom reports (PRD §4)
- Real-time or daily alerts (PRD §4)
- Invoice PDF logo fix (PRD §4)

## Dependencies
- Are payment dates reliable enough to show unpaid amounts and how old they are, given some users mark invoices paid weeks late? (US-3; Dev raised this)
- Can FieldFix tell owners, dispatchers and technicians apart as recipients? (US-7)
- Does an in-app dashboard tab exist? Can an email link open it in both the mobile app and the web app? (US-5)
- Do we store each owner's time zone and email address? (US-1)
- Can we measure opens, clicks to the dashboard and opt-outs for the PRD §3 metrics and guardrail? (US-1, US-5, US-8)

## Open questions
1. **Channel:** is the compromise (email with 3 numbers plus a dashboard link) the chosen channel, or do Lena's mock tests point to email-only or dashboard-only? *Blocks US-1, US-4, US-5, US-8.*
2. **What the summary is about:** money owed or activity metrics? Which 3 numbers? If unpaid invoices are included, is it one number or a customer list? *Blocks US-2, US-3, US-6.*
3. **Period and timing:** which days does "the week" cover, and in which time zone is the send time? *Blocks US-1, US-2, US-3.*
4. **Invoice age:** is age measured from the invoice date or the due date, and how is it grouped? *Blocks US-3.*
5. **Bad week:** what counts as a bad week, and what changes in the email? *Blocks US-6.*

**Later**
- What happens when the dashboard link is tapped while signed out or without the app installed? (US-5)
- Does a dispatcher-only user, or a combined owner/dispatcher, receive the summary? (US-7)
- Can an owner who opted out opt back in, and how? (US-8)
- What is the empty-state wording for no activity or no unpaid invoices? (US-2, US-3)
- What happens for an owner with no email address on file? (US-1)

---

- **Stories:** 8 (6 from the PRD, 2 inferred).
- **TBDs:** all 8 have at least one TBD in their acceptance criteria.
- **Unblocks the most:** confirming the channel (Open question 1) unblocks 4 stories (US-1, US-4, US-5, US-8). After that, choosing the 3 numbers unblocks 3 more.
