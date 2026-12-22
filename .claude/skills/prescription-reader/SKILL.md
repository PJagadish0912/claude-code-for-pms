---
name: prescription-reader
description: Read a prescription (a local file or a Google Drive file) and propose a medicine reminder schedule as schedule.json for a human to check and approve. Demo only, never medical advice. Use when asked to read a prescription, build a medicine schedule, or set up the med-reminder demo.
---

# Prescription reader (demo)

Turn a prescription into a **proposed** reminder schedule. A human must check and approve it
before any reminder is sent. This is a demo of AI + automation, **not medical software**.

## Inputs
- A prescription: a file path, pasted text, or a Google Drive file (use the Google Drive
  connector's read tools if available; otherwise ask the user to download and share the file).
- The user's preferred times for each part of the day, if given. Otherwise use the defaults
  in `slot_times` below and say so.

## Rules (never break)
1. **Never guess.** If a medicine name, dose, frequency or day is unclear, illegible or
   ambiguous, do not schedule it: put it in `unclear` with the exact source text and why.
2. **Copy, don't change.** Name and dose are copied exactly as written. Never convert, round,
   correct spelling, suggest alternatives or add medical advice.
3. **As-needed is not scheduled.** "SOS", "PRN", "if needed", "if fever" etc. go in
   `not_scheduled` with the reason. Reminders are only for fixed schedules.
4. **Times are preferences, not prescription.** Map "1-0-1"-style patterns to slots
   (morning-afternoon-night). Clock times come from `slot_times`, which the user controls.
   "At bedtime" maps to the `bedtime` slot.
5. **Keep instructions short and verbatim** ("after food", "at bedtime"). No new ones.
6. **Always `status: "proposed"`.** Never write `"approved"`. Only the human changes that.
   Exception: in the daily Drive check (`week-4-automation/med-reminder/DRIVE-CHECK.md`)
   write `"approved-by-merge"`, delivered **only** as a pull request: the human approves
   by merging it. Never merge, and never push a schedule straight to `main`.
7. **Cite the source.** Each entry carries `source_text`: the exact line it came from.
8. **Durations need a start date.** Copy each duration as written ("30 days", "8 weeks").
   Set `start_date` (YYYY-MM-DD) only from a date written on the prescription, and add
   `start_date_source` with the exact text. Dates like 03/04 are ambiguous: if day and month
   can't be told apart, leave `start_date` as `null` and add it to `unclear`. Reminders stop
   when a course ends only if `start_date` is set.

## Output: `schedule.json`

```json
{
  "status": "proposed",
  "demo_only": true,
  "timezone": "Asia/Kolkata",
  "slot_times": {"morning": "08:00", "afternoon": "14:00", "night": "20:00", "bedtime": "22:00"},
  "source": "<file name or Drive link>",
  "start_date": "2026-12-21",
  "start_date_source": "Date: 21/12/2026",
  "medicines": [
    {
      "name": "Tab. Metformin 500 mg",
      "slots": ["morning", "night"],
      "days": "daily",
      "instructions": "after food",
      "duration": "30 days",
      "source_text": "1. Tab. Metformin 500 mg 1-0-1 after food x 30 days"
    }
  ],
  "not_scheduled": [{"name": "...", "reason": "SOS / as needed", "source_text": "..."}],
  "unclear": [{"source_text": "...", "why": "..."}]
}
```

`days` is `"daily"` or a list of lowercase three-letter days, e.g. `["sun"]`.

## After writing
Show a plain-English table of what will be reminded and when, then list `not_scheduled` and
`unclear`. End with: **"Check every line against the prescription. To approve, change
`status` to `approved` yourself."** Never approve on the user's behalf.
