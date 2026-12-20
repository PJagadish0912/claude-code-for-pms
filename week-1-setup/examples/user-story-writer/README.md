# user-story-writer: test runs

Each input was run through the skill in a **separate, fresh Claude Code process**
(`claude -p`). Two inputs are PRDs produced by [`prd-writer`](../prd-writer/), so this also
tests the two skills **as a chain**: messy notes → PRD → stories.

The skill was written with the lessons from `prd-writer` built in from the start (no invented
rules, priorities proposed, at most 5 open questions, thin input → ask), so there is only
one version so far.

## Inputs and outputs
| # | Input | What it tests | Output |
|---|---|---|---|
| 1 | [PRD: tech on the way](../prd-writer/output-1.md) (from prd-writer) | Chain from a PRD the skill's author's notes produced | [output-1.md](output-1.md) |
| 2 | [PRD: weekly owner summary](../prd-writer/output-3.md) (from prd-writer) | Chain from a PRD built on independently generated notes | [output-2.md](output-2.md) |
| 3 | [Two-line feature request](input-3-reschedule-request.md) | Strong temptation to invent rules (cutoffs, formats, wording) | [output-3.md](output-3.md) |
| 4 | ["make the app better for users"](input-4-too-thin.md) | The "ask first, don't write" path | [output-4.md](output-4.md) |

## Review checklist

| Check | Test 1 | Test 2 | Test 3 | Test 4 |
|---|---|---|---|---|
| Thin input → questions, no stories | — | — | — | ✅ 3 questions |
| At most 8 stories | ✅ 6 | ✅ 8 | ✅ 6 | — |
| Every story has an unhappy-path criterion | ✅ | ✅ | ✅ | — |
| No invented numbers or business rules in criteria | ✅ | ✅ | ✅ | — |
| Priorities `(proposed)` unless the input states them | ✅ | ✅ | ✅ | — |
| Every story traces to a source (PRD R#, input line, inferred) | ✅ | ✅ | ✅ | — |
| Inferred stories in their own section | ✅ | ⚠️ see below | ✅ | — |
| INVEST marks honest (⚠️ with reasons, not all ✅) | ✅ | ✅ | ✅ | — |
| At most 5 open questions, each naming stories it blocks | ✅ | ✅ | ✅ | — |

Checked automatically where possible (story count, unhappy paths, priority labels, question
count, numbers inside criteria) and by reading every output.

## Standout results
- **Test 3** turned a two-line request into 6 stories without inventing a single rule:
  reply format, reschedule cutoff and SMS wording are all `TBD`, and it noticed the product
  brief never mentions a booking confirmation SMS, which the whole feature depends on.
- **Tests 1 and 2** trace every story to a PRD requirement number, so a reviewer can go from
  ticket → PRD → original notes.

## Known issues
- **Inferred-in-the-source ambiguity (test 2):** two PRD requirements that the PRD itself
  marked `inferred` became regular stories, not "Inferred stories". The citation is honest,
  but the rule doesn't say what to do with inferences that come from upstream.
- **TBD density:** 16–27 `TBD`s per output. That's honest, but heavy to read. A single
  "decisions needed" table could make it easier to act on.
- **Length:** ~100–130 lines, including 98 lines from a two-line input.
- **Self-written inputs:** inputs 3 and 4 were written by the skill's author. Not yet tested on
  stories or PRDs written by a real person.
