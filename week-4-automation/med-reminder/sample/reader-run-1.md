The schedule is written and is valid JSON. The `BUILD-LOG.md` update needs your permission, so I'm leaving that and finishing with the summary.

## Proposed reminders (demo only, not medical advice)

| Time | Days | Medicine | Instruction | Duration |
|---|---|---|---|---|
| 08:00 (morning) | Daily | Tab. Metformin 500 mg | after food | 30 days |
| 08:00 (morning) | Daily | Tab. Amlodipine 5 mg | none written | 30 days |
| 08:00 (morning) | Sundays | Cap. Vitamin D3 60,000 IU | after breakfast | 8 weeks |
| 20:00 (night) | Daily | Tab. Metformin 500 mg | after food | 30 days |
| 22:00 (bedtime) | Daily | Tab. Atorvastatin 10 mg | at bedtime | 30 days |

You didn't give preferred times, so these are the skill's defaults (Asia/Kolkata). You can change them in `slot_times`. The 08:00 reminder suits "after food" and "after breakfast" only if breakfast is finished by then.

**Not scheduled**
- **Tab. Paracetamol 650 mg:** SOS / as needed ("if fever > 100F, max 3/day").

**Unclear, so not scheduled**
- **`6. Syp. Cough linctus 2 tsp tds?? (illegible)`:** the dose and frequency are uncertain, and no duration is given. Confirm it with the prescriber or pharmacist.

## Before you use it
- **Reminders won't stop on their own:** `send_reminders.py` never reads `duration`, so they would continue past 30 days or 8 weeks until someone edits the schedule.
- **Build log not updated:** `CLAUDE.md` asks for a dated entry after each session. If you allow the edit, I'll add one covering this run and the duration gap.

The schedule is in `week-4-automation/med-reminder/schedule.json`, with status `proposed`. No reminders have been sent.

**Check every line against the prescription. To approve, change `status` to `approved` yourself.**
