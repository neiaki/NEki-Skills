# NEki-Skills

Five skills for Codex and Claude Code. Use them separately to plan a product, check an interface, capture a team decision, inspect a skill, or explain a project to its first users.

| When you need to… | Use | What happens |
|---|---|---|
| Agree on what to build | [neki-prd](skills/neki-prd/SKILL.md) | The agent interviews you, compares viable technology choices in chat and records one decision in the PRD. |
| Find a broken interaction | [neki-frontend](skills/neki-frontend/SKILL.md) | A read-only audit separates observed failures from checks that could not run. |
| Check a skill before adopting an update | [neki-skill-audit](skills/neki-skill-audit/SKILL.md) | Trace what the skill requests, what changed and what remains unverified without running it. |
| Stop repeating the same review comment | [neki-create-skill](skills/neki-create-skill/SKILL.md) | A recurring rule becomes a project-local skill with an example and a way to check it. |
| Show someone why a project is worth trying | [neki-readme](skills/neki-readme/SKILL.md) | The README starts with a real task, a first result and relevant screenshots when available. |

## Installation

Choose a skill and inspect its complete folder before copying it. For example, to use `neki-readme` in just one repository, copy its entire folder into your project at the location below. Keep the references and other resources together. Check for existing files before updating.

| Host | Project location | First request |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/neki-readme/` | `$neki-readme Review the opening of this README without editing it.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/neki-readme/` | `/neki-readme Review the opening of this README without editing it.` |

Start a session in the project and check the available skills. The example should return feedback in chat and leave the README unchanged. For personal use across projects, the corresponding user directories are `~/.agents/skills/` for Codex and `~/.claude/skills/` for Claude Code. If your agents already share a skill directory, keep one copy there.

## NEki Skill Audit

> $neki-skill-audit Compare the two local copies in review/old and review/new for proofreading a single file. Report new permissions and missing evidence.

Keep unreviewed copies outside agent discovery paths. The [inspection guide](skills/neki-skill-audit/references/inspection.md) covers instructions, helpers and access. A static review cannot guarantee safety. Recheck the exact copy after updates.

## NEki Create Skill

> $neki-create-skill Our coffee catalog uses approved pack shots. Turn that review rule into a Codex skill for this repo. Ask me about image limits first.

The agent checks the catalog and asks what counts as an approved photo. If you agree on `roastery-catalog`, the result lives at `.agents/skills/roastery-catalog/SKILL.md` in the target project. The creator can be installed personally while the skills it writes stay local.

Read the [coffee example](skills/neki-create-skill/references/coffee.md) and [scope checks](skills/neki-create-skill/references/trust.md). Project scope controls discovery. Review instructions before use because the agent can still have access to other tools.

## NEki README

> $neki-readme Rewrite this README for someone running the app for the first time. Show the queue on desktop and mobile if the repo has suitable screenshots.

The agent verifies claims against the project, preserves important notices and checks the paths a reader will follow. A CLI can lead with sample output. A visual app can use a [screenshot table](skills/neki-readme/references/screenshots.md) with links to full-size images.

## NEki PRD

> $neki-prd Plan a coffee shop site. Work out who takes orders and who can cancel them before choosing the stack.

The agent finds the active PRD and preserves its path. For a new project it creates `docs/prd.md` after the main decisions are settled. New web projects default to JavaScript or TypeScript frameworks for the UI and any required backend. A full-stack framework can cover both. Existing stacks and explicit preferences take precedence.

For an open web choice, the agent checks adoption and official documentation, then compares 2–4 viable designs. If fewer qualify, it explains the constraint. A single use case diagram maps the actors and their goals. State diagrams cover meaningful business lifecycles.

[PRD template](skills/neki-prd/assets/template.md) · [Architecture decisions](skills/neki-prd/references/architecture.md) · [Deployment and release checks](skills/neki-prd/references/release.md) · [Diagram guidance](skills/neki-prd/references/diagrams.md) · [Evaluation scenarios](skills/neki-prd/evals/scenarios.md)

## NEki Frontend

> $neki-frontend AUDIT checkout. What does the customer see if the connection drops after payment? Leave the code unchanged.

Choose BUILD to create an interface, AUDIT for a read-only review, or FIX to correct a defect. Scope S covers affected P0 checks, M adds the relevant sections, and L covers the full matrix. The checklist includes 155 checks with 32 P0 requirements. The agent uses the project's existing stack and distinguishes web, native desktop and hybrid interfaces.

| Reference | Coverage |
|---|---|
| [Rules FE-001–140](skills/neki-frontend/references/rules-fe.md) | General and web checks |
| [Web adapter](skills/neki-frontend/references/adapter-web.md) | Versions, rendering, and styling |
| [Desktop adapter](skills/neki-frontend/references/adapter-desktop.md) | FE-141–155 for native and hybrid applications |
| [Evaluation scenarios](skills/neki-frontend/evals/scenarios.md) | Four prompts for testing agent behavior |
| [Anti-slop guide](skills/neki-frontend/references/anti-slop-banlist.md) | Before-and-after examples for visuals, copy, and motion |
| [QA template](skills/neki-frontend/references/qa-audit-template.md) | Test matrix, per-ID evidence, and blocked checks |

## Requirements

The Markdown guides need no additional software. PlantUML renders the included PRD diagram sources. The optional [frontend scanner](skills/neki-frontend/scripts/scan.py) and [structure checker](skills/neki-frontend/scripts/check.py) use the Python 3.9+ standard library. Testing interactions requires a running app in a browser or on the target OS.
