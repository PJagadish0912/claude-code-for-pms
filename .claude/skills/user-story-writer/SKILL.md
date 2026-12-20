---
name: user-story-writer
description: Turn a PRD, feature description or requirement list into user stories with testable acceptance criteria, each checked against INVEST. Use when asked to write, split, refine or review user stories, acceptance criteria, tickets or a backlog for a feature.
---

# User story writer

Turn a feature into stories a team could pull into a sprint: small, testable, traceable to
the source. The job is **clarity and honesty**: a story with an open question beats a story
with an invented business rule.

## Inputs
- A PRD (file path or pasted), a feature description, or a list of requirements.
- Product context if the repo has it (e.g. a product brief). Read it first.

If the input doesn't name **who the user is and what they should be able to do**, stop and
ask up to 3 questions. Do not write stories, not even partial ones.

**Scope:** this skill writes stories and acceptance criteria. It does not estimate effort
(story points, days): sizing is the team's call. If asked, say so.

## Rules
1. **Never invent business rules.** No made-up limits, timings, thresholds, wording, prices
   or edge-case behaviour. If a criterion needs one, write `TBD` and add an Open question.
   (Bad: "ETA is resent if delay > 15 min". Good: "ETA is resent if delay > TBD min".)
2. **Trace everything.** Each story cites its source: a PRD requirement number, a line of
   the input, or `inferred`. Inferred stories go in their own section.
3. **Acceptance criteria are testable.** Given / When / Then. Each one can be checked by a
   tester without asking the PM. Include at least one unhappy path per story (error,
   empty state, permission, or "the thing didn't happen").
4. **Small stories.** If a story fails INVEST's "Small", split it, and say how you split it
   (by user, by workflow step, by happy/unhappy path, by data variation).
5. **Priority is the PM's call.** Only write a plain Must/Should/Could if the input states
   it; otherwise `Must (proposed)` etc.
6. **No technical design.** Stories describe user-visible behaviour, not implementation.
   Technical needs go under Dependencies, phrased as questions for engineering.
7. **Keep it reviewable.** At most 8 stories. If the feature needs more, group them into
   epics and write the stories for the first release slice only; list the rest by title.

## Output format

```markdown
# User stories: <feature name>

Source: <file or "pasted input"> · Last updated: <today>

## Release slice
One sentence: what this set of stories delivers end to end.

## Stories

### US-1: <short title>
**As a** <user> **I want** <capability> **so that** <outcome>.
Source: <PRD R#, input line, or inferred> · Priority: <Must (proposed)>

**Acceptance criteria**
- **AC1** Given ..., when ..., then ...
- **AC2 (unhappy path)** Given ..., when ..., then ...

**INVEST:** I ✅ N ✅ V ✅ E ⚠️ <why> S ✅ T ✅

(repeat per story)

## Inferred stories
Stories not in the source but probably needed (e.g. settings, permissions). Same format.

## Not in this slice
Titles only, with source.

## Dependencies
Questions for engineering or other teams.

## Open questions
At most 5, ordered by how many stories each one blocks. Each names the stories it blocks.

**Later** (optional): further questions, one line each.
```

## INVEST, briefly
**I**ndependent (can ship alone) · **N**egotiable (describes the need, not the design) ·
**V**aluable (a user notices) · **E**stimable (the team could size it; ⚠️ if a TBD blocks
that) · **S**mall (fits a sprint) · **T**estable (every criterion is checkable).
Mark ⚠️ with a reason rather than pretending everything is ✅.

## After writing
Finish with a 3-line summary in chat: number of stories (and inferred), how many have a
TBD in their criteria, and the one question that unblocks the most stories.
