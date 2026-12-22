I've written the proposed schedule to `week-4-automation/med-reminder/schedule.json`. **It's a demo only, not medical advice**, and no reminders will be sent until you approve it.

## Reminders

| Medicine | When | Days | Instructions | Duration | Last day |
|---|---|---|---|---|---|
| Tab. Metformin 500 mg | Morning 08:00 and night 20:00 | Daily | after food | 30 days | 19 Jan 2027 |
| Tab. Amlodipine 5 mg | Morning 08:00 | Daily | none written | 30 days | 19 Jan 2027 |
| Tab. Atorvastatin 10 mg | Bedtime 22:00 | Daily | at bedtime | 30 days | 19 Jan 2027 |
| Cap. Vitamin D3 60,000 IU | Morning 08:00 | Sundays | after breakfast | 8 weeks | 14 Feb 2027 |

- **Clock times:** you didn't give any, so these are the skill's defaults (India time). The prescription doesn't set them. Change `slot_times` if they don't suit, especially 08:00 if breakfast is later, as Metformin is "after food" and Vitamin D3 is "after breakfast".
- **Start date:** courses are counted from the prescription date, 21/12/2026. If the medicines were started later, change `start_date`, or reminders will stop too early.

## Not scheduled
- **Tab. Paracetamol 650 mg:** this is SOS (as needed), "if fever > 100F, max 3/day", so it gets no fixed reminder.

## Unclear: check with the doctor or pharmacist
- **Syp. Cough linctus:** the line reads "2 tsp tds?? (illegible)". The dose and frequency can't be relied on and no duration is given, so I didn't guess. **There will be no reminder for this one.**

I edited no other files, so the `BUILD-LOG.md` entry that `CLAUDE.md` asks for after each session still needs adding.

**Check every line against the prescription. To approve, change `status` to `approved` yourself.**
