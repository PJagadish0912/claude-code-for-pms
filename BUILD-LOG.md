# Build log

One entry per working session: what I tried, what broke, what I decided.

## 2026-12-20: Repo set up
- **Tried:** set up the repo structure with Claude Code: README, rules for Claude
  (`CLAUDE.md`), weekly folders, licences and a fictional product brief.
- **Decided:** keep everything generic and Claude Code-focused; use a fictional product
  (FieldFix) so all examples are shareable.
- **Next:** review the FieldFix brief, then build the `prd-writer` skill.

## 2026-12-20: prd-writer skill
- **Tried:** wrote a `prd-writer` skill and tested it on two sets of messy synthetic notes,
  each in a fresh `claude -p` process.
- **What broke (v1):** it presented non-goals as decided, stated an inferred impact as fact,
  and invented a stakeholder conflict that wasn't in the notes.
- **Fixed (v2):** non-goals marked `(proposed)`, impact claims treated as assumptions,
  conflicts only when both sides are in the notes. Re-ran both tests: those issues gone.
- **Still open:** the Conflict label isn't applied consistently. Saved for a week 3 eval.
- **Next:** `user-story-writer` skill.
