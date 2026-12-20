---
name: prd-writer
description: Turn messy product notes (meeting notes, Slack dumps, brain dumps, customer quotes) into a structured, reviewable PRD. Use when asked to write, draft, structure or clean up a PRD, product spec or feature brief.
---

# PRD writer

Turn rough notes into a PRD a team could review in 10 minutes. The job is **structure and
honesty**, not padding: a short PRD with clear open questions beats a long one that hides gaps.

## Inputs
- The notes (pasted, or a file path). Read every word; quotes and numbers matter.
- Product context if the repo has it (e.g. a product brief). Read it before writing.

If the notes are too thin to name **the user, the problem and one goal**, stop and ask up to
3 questions instead of writing. Otherwise write the draft and put remaining gaps in
Open questions; don't block on details.

## Rules
1. **Never invent facts.** No made-up numbers, research, quotes, deadlines, owners or
   technical constraints. If a section needs one, write `TBD` and add an Open question.
2. **Label what you inferred.** Anything not stated in the notes but reasonable to assume
   goes under Assumptions, not in the body as fact. This includes impact claims in
   "why it matters" (e.g. "this slows down payment"): state them only if the notes do.
3. **Problem before solution.** If the notes jump straight to a solution, reconstruct the
   problem from the evidence in the notes and flag that it needs validating.
4. **Metrics need a baseline and a target.** Write them as
   `metric: baseline TBD → target TBD` when the notes don't give values. Include one
   guardrail metric (something that must not get worse).
5. **Explicit non-goals, proposed not decided.** Always list what is out of scope; it
   prevents scope creep later. Scope is the PM's call: mark each non-goal the notes don't
   state as `(proposed)` so the author confirms or deletes it.
6. **Keep it short.** Aim for 1–2 pages. Bullets over paragraphs. No filler sections.
7. **Preserve conflicts, don't create them.** If the notes disagree (e.g. two stakeholders
   want different things), don't pick a winner silently: show both under Open questions,
   labelled **Conflict**. Only call something a conflict if both sides appear in the notes.

## Output format

```markdown
# PRD: <feature name>

| | |
|---|---|
| Status | Draft |
| Author | <from notes, else TBD> |
| Last updated | <today> |

## 1. Problem
Who has the problem, what it is, evidence from the notes (quote where possible),
and why it matters now.

## 2. Users and use cases
Primary user(s), plus 2–4 use cases written as "As a <user>, I want <x> so that <y>".

## 3. Goals and success metrics
- Goal(s): outcome, not output
- Metrics: `metric: baseline → target`
- Guardrail: what must not get worse

## 4. Non-goals
What this release deliberately does not do.

## 5. Proposed solution
The solution as described in the notes, at the level of user-facing behaviour.
Key flows as numbered steps. No implementation design unless the notes require it.

## 6. Requirements
| # | Requirement | Priority (Must/Should/Could) | Source |
|---|---|---|---|
Source = where in the notes it came from, or "inferred".

## 7. Risks and dependencies

## 8. Assumptions
Things inferred, not stated. Each one should be checkable.

## 9. Open questions
Numbered, each with who could answer it (role, not a made-up name) if the notes suggest one.
```

## After writing
Finish with a 3-line summary in chat: how many open questions, the riskiest assumption,
and the one question to answer first. If asked to save, write to `prds/<feature-slug>.md`.
