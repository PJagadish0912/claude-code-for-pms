# Week 1 · Setup: Claude Code as a PM

**PM outcome:** a PRD and user stories for FieldFix's "technician on the way"
notification, produced with two reusable Claude Code skills.

## Plan
- [x] Repo structure, `CLAUDE.md` rules, build log, fictional product brief
- [x] Skill: [`prd-writer`](../.claude/skills/prd-writer/SKILL.md) (messy notes → structured PRD, open questions flagged)
- [x] Tested on 2 different inputs, fixed, re-tested ([results](examples/prd-writer/))
- [ ] Skill: `user-story-writer` (feature → stories with acceptance criteria, INVEST check)
- [ ] Design notes (below), rewritten in my own words

## How to try `prd-writer`
1. Install [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) and clone this repo.
2. Open a terminal in the repo folder and run `claude`.
3. Paste your notes and ask: *"Use the prd-writer skill to turn these notes into a PRD."*
   Or point it at a file: *"Write a PRD from week-1-setup/examples/prd-writer/input-1-tech-on-the-way.md."*
4. Review the **Assumptions** and **Open questions** first: that's where the skill puts
   everything it couldn't confirm from your notes.

To use it in another project, copy `.claude/skills/prd-writer/` into that project's
`.claude/skills/` folder.

## Design notes

> DRAFT: written by Claude from the test results. Rewrite in your own words before launch.

- **The hardest part wasn't the format, it was honesty.** A PRD template is easy. The value
  is in rules that stop the AI from filling gaps with plausible fiction: no invented
  numbers, inferences moved to Assumptions, gaps turned into Open questions.
- **Testing in a fresh process mattered.** Each test ran in a separate `claude -p` process,
  so the result reflects what a new user would get, not a conversation that already knew
  the context.
- **v1 overstepped on scope.** It presented non-goals as decided, though the notes never
  said them. Scope is the PM's call, so v2 marks them `(proposed)`.
- **v1 invented a conflict.** It framed "optional vs on by default" as a disagreement no
  one in the notes had. v2 only flags conflicts where both sides are in the notes.
- **Not solved yet:** the same skill sometimes skips the **Conflict** label. Re-running until it
  looks right would hide that, so it's logged as a week 3 eval case instead.
