# PM writing skills: PRD writer and user story writer

**PM outcome:** a PRD and user stories for FieldFix's "technician on the way"
notification, produced with two reusable Claude Code skills.

## Plan
- [x] Repo structure, `CLAUDE.md` rules, build log, fictional product brief
- [x] Skill: [`prd-writer`](../../.claude/skills/prd-writer/SKILL.md) (messy notes → structured PRD, open questions flagged)
- [x] Tested on 4 inputs across 3 versions, including notes from a process that never saw the skill ([results](examples/prd-writer/))
- [ ] Test on notes written by a real person
- [x] Skill: [`user-story-writer`](../../.claude/skills/user-story-writer/SKILL.md) (feature → stories with acceptance criteria, INVEST check)
- [x] Tested on 4 inputs, including two PRDs from `prd-writer` (notes → PRD → stories) ([results](examples/user-story-writer/))
- [ ] Design notes (below), rewritten in my own words

## How to try `prd-writer`
1. Install [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) and clone this repo.
2. Open a terminal in the repo folder and run `claude`.
3. Paste your notes and ask: *"Use the prd-writer skill to turn these notes into a PRD."*
   Or point it at a file: *"Write a PRD from projects/pm-writing-skills/examples/prd-writer/input-1-tech-on-the-way.md."*
4. Review the **Assumptions** and **Open questions** first: that's where the skill puts
   everything it couldn't confirm from your notes.

To use it in another project, copy `.claude/skills/prd-writer/` into that project's
`.claude/skills/` folder.

## How to try `user-story-writer`
1. In the same `claude` session, ask: *"Use the user-story-writer skill on
   projects/pm-writing-skills/examples/prd-writer/output-1.md."* Or paste any feature description.
2. Read the **Open questions** first: each names the stories it blocks, so the first
   question is the one that unblocks the most work.
3. Chain them: notes → `prd-writer` → review the PRD → `user-story-writer` → review the stories.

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
- **The same overstep hid in a second place.** After fixing non-goals, a review showed the
  skill still set Must/Should/Could priorities on its own. Same problem, different column.
  v3 marks them `(proposed)`.
- **More questions isn't more helpful.** v1 and v2 produced 8–9 open questions. A PM acts on
  the top few, so v3 caps them at 5, ordered by what blocks the work, with the rest in "Later".
- **Test notes written by the skill's author are biased.** They're tidier than real notes.
  So one input came from a separate process that never saw the skill. On those notes the
  skill surfaced a buried customer quote as the #1 open question: arguably the real
  product. Notes from a real person are still the most honest test.
- **A thin input is a feature, not a failure.** "Add AI, maybe a chatbot, competitors have
  one" now gets 3 sharp questions instead of a confident-looking PRD built on nothing.
- **Lessons carry over.** `user-story-writer` was written with `prd-writer`'s fixes built in
  from the start, and passed its first round of tests. Building the second tool took less
  effort because the first one taught me what to guard against.
- **Honesty has a cost.** The story outputs carry 16–27 `TBD`s each. Every one is a real gap,
  but that's a lot to read. The next improvement is readability, not accuracy.
