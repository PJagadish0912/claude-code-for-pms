# Medicine reminder demo: prescription → Telegram (or WhatsApp)

> ⚠️ **Demo only. Not medical software.** It shows how Claude Code, a Claude skill,
> GitHub Actions and a messaging API can be connected. Do not rely on it for anyone's health.
> Always follow the prescriber's and pharmacist's instructions.

**PM outcome:** a working end-to-end flow (read a prescription, propose a schedule, a human
approves it, reminders arrive on Telegram with the medicine names), built with guardrails a
real product would need.

**Status:** proven end to end on 22 Dec 2026 (see [BUILD-LOG.md](../../BUILD-LOG.md)), then
switched off. Automatic reminders and the daily Drive check don't run in this repo. To see it
work, use **Actions → med-reminder → Run workflow** and pick a time of day: it sends that
slot's reminder once, marked as a test. To run it for real in your fork, uncomment the
`schedule:` lines in `.github/workflows/med-reminder.yml`.

## Demo

A reminder arriving in Telegram, with the medicine names from the approved schedule
(fake sample prescription; sent with the preview button, so it's marked "TEST PREVIEW"):

<img src="demo.gif" alt="A medicine reminder from the demo arriving in Telegram, with the medicine names" width="300">

▶️ [Watch the 4-second video (MP4)](demo.mp4)

## How it works

```
Prescription (file or Google Drive)
        │  Claude Code + prescription-reader skill
        ▼
schedule.json  status: "proposed"   ← AI never approves
        │  a human checks every line, sets status: "approved"
        ▼
GitHub Actions (every 15 min, when switched on) → send_reminders.py → Telegram (or Twilio WhatsApp)
```

| Piece | File |
|---|---|
| Skill that reads the prescription | [`.claude/skills/prescription-reader/SKILL.md`](../../.claude/skills/prescription-reader/SKILL.md) |
| Sample prescription (fake) | [`sample/prescription-sample.md`](sample/prescription-sample.md) |
| Proposed schedule (skill output) | [`schedule.json`](schedule.json) |
| Reminder sender (Python, standard library only) | [`send_reminders.py`](send_reminders.py) |
| Tests (12) | [`tests/`](tests/) |
| Scheduler | [`.github/workflows/med-reminder.yml`](../../.github/workflows/med-reminder.yml) |

## Guardrails (the product decisions)
1. **The AI proposes, a human approves.** The skill always writes `status: "proposed"`.
   The sender refuses to run until a person changes it to `"approved"`.
2. **No guessing.** Unclear or illegible lines are not scheduled; they're listed under `unclear`.
3. **"As needed" (SOS) medicines are never reminded.** Only fixed schedules.
4. **Copy, don't change.** Names, doses and instructions are copied verbatim, with the exact
   source line for each entry, so every reminder can be checked against the prescription.
5. **Times are your preference.** The prescription says "1-0-1"; *you* decide what
   "morning" means in `slot_times`.
6. **Courses end.** Reminders stop after "30 days" / "8 weeks", counted from the
   prescription date (if the date is unambiguous).
7. **Off by default.** The GitHub workflow does nothing until you switch it on.

## Test results
The skill was run on the [sample prescription](sample/prescription-sample.md) in a fresh
Claude Code process. The sample has deliberate traps.

| Trap in the sample | Result |
|---|---|
| "1-0-1", "0-0-1 at bedtime" patterns | ✅ mapped to morning/night and bedtime |
| Weekly dose ("once a week (Sunday)") | ✅ Sundays only |
| "SOS if fever" | ✅ not scheduled, reason given |
| Illegible line ("2 tsp tds??") | ✅ not scheduled, flagged as unclear |
| Status | ✅ left as `proposed` |

**What testing caught:** on its first run ([output](sample/reader-run-1.md)) the skill pointed
out that the sender ignored durations, so reminders would never stop. Fixed by adding a
start date and course-end logic, covered by tests. [Second run](sample/reader-run-2.md).

## Try it yourself (about 20 minutes)

**Choose a channel.** **Telegram (recommended, free):** the message shows the medicine names.
Message @BotFather, send `/newbot`, then add two secrets: `TELEGRAM_BOT_TOKEN` (from BotFather)
and `TELEGRAM_CHAT_ID` (your chat ID; send your bot a message first). If both are set, the
script uses Telegram and skips steps 1 and 2's Twilio settings.
**WhatsApp via Twilio:** works, but a free trial only sends Twilio's own template text, not the
medicine names. Steps 1 and 2 below.

**1. Twilio WhatsApp sandbox (10 min)**
- Sign up at twilio.com (free trial).
- In the Console, open **Messaging → Try it out → Send a WhatsApp message**.
- From **your own WhatsApp**, send the `join <code>` message shown there to the sandbox number.

**2. GitHub settings (5 min)**: in your fork: Settings → Secrets and variables → Actions
- **Secrets:** `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`,
  `TWILIO_WHATSAPP_FROM` (e.g. `whatsapp:+14155238886`, the sandbox number),
  `REMINDER_TO` (`whatsapp:+<your number with country code>`)
- **Trial accounts:** the workflow uses a default template
  ID from this repo's own Twilio trial. **Replace it with yours**: add a `TWILIO_CONTENT_SID` secret with the `HX…` ID shown in the
  **API** tab of Twilio's **Try out WhatsApp → Send a message** page. Also copy the **From** number from that page: it differs per account. Trial accounts reject free-text messages
  and only allow Twilio's own templates.
- **Variable:** `MED_REMINDER_ENABLED` = `true`

**3. Test the connection**: Actions → med-reminder → Run workflow (test message ticked).
You should get "Test from the med-reminder demo" on WhatsApp.

**4. Make your own schedule**: in Claude Code, in this repo:
*"Use the prescription-reader skill on <your sample file>."* Check every line, then change
`status` to `"approved"` yourself and commit.

**5. Wait for the next slot.** Reminders arrive within the 15-minute slot of each time.

## Honest limits
- **Why Telegram:** this demo started on WhatsApp. Twilio's free trial blocked custom text,
  so the phone showed a generic appointment template instead of the medicines. Telegram's
  bot API is free and sends the full text, which is the whole point of the reminder.
- **Sandbox rules ([Twilio docs](https://www.twilio.com/docs/whatsapp/sandbox)):** your
  sandbox "join" expires after 3 days; free-form messages only arrive within 24 hours of your
  last message to the sandbox. Before a demo, send the join message again. Real use needs an
  approved WhatsApp sender and message templates.
- **Timing:** GitHub can delay scheduled runs, so a reminder may arrive a few minutes late,
  and in rare cases twice or not at all. Fine for a demo, not for medicine.
- **Privacy:** this public repo contains only the fake sample. If you adapt it for real,
  keep the schedule in a **private** repository. Never commit a real prescription or
  phone number (the number lives in a GitHub secret).
- **Trial template wording:** on a trial account the reminder is squeezed into Twilio's
  sample template, so it reads like an appointment message (date in `{{1}}`, time and
  medicines in `{{2}}`). Real use needs your own approved template, e.g.
  "Time for your {{1}} medicines: {{2}}".
- **Not built yet:** "reply 1 when taken" with an alert to a family member if there's no reply.

## Daily Drive check (Claude reads the prescription, a human approves)
A scheduled Claude task runs every morning and follows [`DRIVE-CHECK.md`](DRIVE-CHECK.md):
1. Looks in a Google Drive folder for the latest prescription document.
2. If it changed since the current schedule, reads it with the `prescription-reader` skill.
3. Opens a **pull request** with the proposed `schedule.json`. Claude never merges.
4. **Merging the pull request is the approval**; the reminders use it from the next slot.

To set this up in your own fork: create a Drive folder, put its ID in `drive_folder_id` in
`schedule.json`, and create a scheduled Claude Code task with the Google Drive connector that
follows `DRIVE-CHECK.md`.
