# Claude Code for PMs

How a product manager uses **Claude Code** for real product work: not coding for its own
sake, but shipping PM outcomes faster: specs, prototypes, data-backed decisions, and AI
features with a measured quality bar.

Built in public from December 2026. Examples use **FieldFix**, a fictional product (see
[`product/fieldfix-brief.md`](product/fieldfix-brief.md)), or clearly fake sample data, so
anyone can reuse them.

> Status: 🚧 work in progress. Launching 19 Jan 2027.

<a href="projects/medicine-reminder/"><img src="projects/medicine-reminder/demo.gif" alt="A medicine reminder from the demo arriving in Telegram, with the medicine names" width="260"></a>

<sub>The [medicine reminder demo](projects/medicine-reminder/): Claude reads a prescription, a person approves the schedule, and the reminder arrives in Telegram (fake sample data).</sub>

## Who this is for
Junior to mid-level product managers who want to use Claude Code in day-to-day PM work,
and anyone curious what an AI-native PM workflow looks like in practice.

## Projects

| Project | What it is | What it shows |
|---|---|---|
| [**Medicine reminder demo**](projects/medicine-reminder/) | Claude reads a prescription from Google Drive and proposes a schedule as a pull request. A person approves by merging; GitHub Actions sends reminders with the medicine names on Telegram. Fake data, demo only. | Connecting AI to real services with a human approval step, plus 24 automated tests |
| [**PM writing skills**](projects/pm-writing-skills/) | Two Claude Code skills: [`prd-writer`](.claude/skills/prd-writer/SKILL.md) (messy notes → PRD) and [`user-story-writer`](.claude/skills/user-story-writer/SKILL.md) (PRD → user stories). Tested on FieldFix examples. | AI guardrails: no invented facts, gaps flagged as questions, improved over 3 tested versions |

Each project has a README with what was built, how to try it, and **design notes**: why it
works this way and what Claude got wrong along the way. Skills live in `.claude/skills/`
so Claude Code loads them automatically when you open this repo.

### Coming next
- **Prototype and data:** a FieldFix PRD turned into a clickable prototype; feedback data
  turned into a recommendation.
- **AI feature with evals:** a support-ticket summariser with its spec and ~20 eval cases.

## Build log
See [`BUILD-LOG.md`](BUILD-LOG.md) for the dated record of what I tried, what broke and
what I decided.

## Licence
Code and skills: [MIT](LICENSE). Written guides: [CC BY 4.0](LICENSE-docs.md).

_Personal project. Views are my own. Not affiliated with any employer._
