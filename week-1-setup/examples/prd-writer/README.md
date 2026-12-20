# prd-writer: test runs

Two sets of messy, synthetic FieldFix notes, each run through the skill in a **separate,
fresh Claude Code process** (`claude -p`), so the output depends only on the skill and the
notes, not on the conversation that built it.

| Input | v1 output (first skill version) | Current output (after fixes) |
|---|---|---|
| [Tech on the way notes](input-1-tech-on-the-way.md) | [v1/output-1.md](v1/output-1.md) | [output-1.md](output-1.md) |
| [Job notes / invoice disputes](input-2-job-notes.md) | [v1/output-2.md](v1/output-2.md) | [output-2.md](output-2.md) |

## Review checklist (applied to every output)

| Check | v1 test 1 | v1 test 2 | v2 test 1 | v2 test 2 |
|---|---|---|---|---|
| No invented numbers, dates, owners | ✅ | ✅ | ✅ | ✅ |
| Problem rebuilt and flagged when notes jump to solution | ✅ | ✅ | ✅ | ✅ |
| Metrics as `baseline → target` with a guardrail | ✅ | ✅ | ✅ | ✅ |
| Inferred claims kept out of the body | ✅ | ❌ "disputes slow down payment" stated as fact | ✅ | ✅ "Why now: TBD" |
| Non-goals not in the notes marked as proposed | ❌ presented as decided | ❌ presented as decided | ✅ | ✅ |
| Conflicts only from the notes, and labelled | ❌ "optional vs on by default" not in notes | ✅ | ✅ | ⚠️ both conflicts kept, **label missing** |
| Length 1–2 pages | ✅ ~100 lines | ✅ ~100 lines | ✅ 92 lines | ✅ 96 lines |

**Fixes made between v1 and v2** (see the skill's Rules 2, 5 and 7):
1. Impact claims in "why it matters" count as inferences.
2. Non-goals the notes don't state are marked `(proposed)`: scope is the PM's call.
3. Only label something a conflict if both sides appear in the notes.

**Still open:** the Conflict label isn't applied consistently across runs. Candidate for a
proper eval in week 3 instead of re-running until it looks right.
