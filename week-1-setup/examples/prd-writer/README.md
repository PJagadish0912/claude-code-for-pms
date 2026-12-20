# prd-writer: test runs

Each input was run through the skill in a **separate, fresh Claude Code process**
(`claude -p`), so the output depends only on the skill and the notes, not on the
conversation that built it.

## Inputs
| # | Input | Written by | What it tests |
|---|---|---|---|
| 1 | [Tech on the way notes](input-1-tech-on-the-way.md) | Skill author (Claude) | Normal messy notes |
| 2 | [Job notes / invoice disputes](input-2-job-notes.md) | Skill author (Claude) | Notes that are mostly solutions |
| 3 | [Messy meeting](input-3-messy-meeting.md) | **Separate Claude process that never saw the skill** | Realistic chaos: tangents, a disputed number, a disagreement, an unowned action, a buried insight |
| 4 | [Too thin](input-4-too-thin.md) | Skill author (Claude) | The "ask first, don't write" path |

Inputs 1, 2 and 4 were written by the same session that wrote the skill, which biases them
towards what the skill handles well. Input 3 reduces that bias but is still AI-written.
**The most honest test is notes written by a real person**, still to do.

## Outputs by version
| Input | v1 | v2 | v3 (current) |
|---|---|---|---|
| 1 | [v1](v1/output-1.md) | [v2](v2/output-1.md) | [output-1.md](output-1.md) |
| 2 | [v1](v1/output-2.md) | [v2](v2/output-2.md) | [output-2.md](output-2.md) |
| 3 | — | — | [output-3.md](output-3.md) |
| 4 | — | — | [output-4.md](output-4.md) |

## Review checklist

| Check | v1 (1, 2) | v2 (1, 2) | v3 (1–4) |
|---|---|---|---|
| No invented numbers, dates, owners | ✅ ✅ | ✅ ✅ | ✅ all |
| Problem rebuilt and flagged when notes jump to solution | ✅ ✅ | ✅ ✅ | ✅ all |
| Inferred claims kept out of the body | ✅ ❌ | ✅ ✅ | ✅ all |
| Non-goals not in the notes marked `(proposed)` | ❌ ❌ | ✅ ✅ | ✅ all |
| Priorities marked `(proposed)` unless the notes state them | ❌ ❌ | ❌ ❌ | ✅ all |
| Conflicts only from the notes, and labelled | ❌ ✅ | ✅ ⚠️ unlabelled | ✅ all |
| At most 5 open questions, ordered, rest in Later | ❌ 8, 9 | ❌ 9, 9 | ✅ 5 each |
| Thin notes → questions, no PRD | not tested | not tested | ✅ 3 questions, no PRD |
| Disputed number treated as unverified (input 3) | — | — | ✅ |
| Buried insight surfaced (input 3) | — | — | ✅ became open question #1 |
| Unowned action item flagged (input 3) | — | — | ✅ |
| Unrelated tangents left out (input 3) | — | — | ⚠️ unrelated PDF bug listed as a non-goal |

## What changed between versions
- **v1 → v2:** impact claims treated as assumptions; non-goals marked `(proposed)`;
  conflicts only when both sides are in the notes.
- **v2 → v3:** priorities marked `(proposed)` too (same reasoning as non-goals: it's the PM's
  call); open questions capped at 5, ordered by how much they block, rest in **Later**;
  thin notes must not produce a partial PRD; updating an existing PRD declared out of scope.

## Known issues
- An unrelated tangent (an invoice PDF bug) showed up as a non-goal, and SMS appeared in both
  Non-goals and Later (input 3). Minor noise, not a correctness problem.
- Output length runs ~90–100 lines, at the top of the 1–2 page target.
- Consistency across runs is only spot-checked here. Week 3 adds proper evals.
