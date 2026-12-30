# NEki-Skills

Two skills I use in Codex and Claude Code to define what a product needs and check how its interface works.

| Skill | Example request | What you get |
|---|---|---|
| [`neki-prd`](skills/neki-prd/SKILL.md) | “Write an inventory app PRD and explain the architecture choice.” | A document covering actors, MVP scope, acceptance criteria, the agreed architecture, and release checks. |
| [`neki-frontend`](skills/neki-frontend/SKILL.md) | “Audit checkout. What happens if the connection drops during payment?” | Findings ranked by impact, with evidence and steps to verify each fix. |

## Installation

```bash
git clone https://github.com/neiaki/NEki-Skills.git
cd NEki-Skills
```

Copy the entire folder for each skill you want. This keeps its references and other resources together. Check existing installations for local changes before updating. If both agents share a skill directory, copy the folders to that location once.

```bash
# Codex
mkdir -p ~/.codex/skills
cp -R skills/neki-prd skills/neki-frontend ~/.codex/skills/

# Claude Code
mkdir -p ~/.claude/skills
cp -R skills/neki-prd skills/neki-frontend ~/.claude/skills/
```

## NEki PRD

> $neki-prd Write a PRD for a batik catalog on static hosting. Count the actors and explain whether we need a backend.

> $neki-prd Update the inventory PRD to reject withdrawals that exceed the selected batch's balance. Preserve the existing technical decisions.

> $neki-prd Check the requirements, user flows, acceptance criteria, and ERD for contradictions. Leave all files unchanged.

The agent inspects the project and looks for an active Product Requirements Document first. For new projects it maps customer and operator roles, page counts, and workflows with you before asking about team experience and hosting. New web projects default to established JavaScript or TypeScript frameworks for the UI and any required backend. One full-stack framework can cover both. Existing stacks and explicit preferences take precedence. For an open choice the agent researches current adoption and official documentation, then compares 2–4 viable designs in chat. If fewer qualify, it explains the constraint and asks how to proceed. Confirm or delegate the decision before drafting. The PRD records the decision and its rationale. If no active PRD applies, the agent creates `docs/prd.md` at the project root. It preserves existing paths and capitalization such as `docs/PRD.md`. A review alone leaves files unchanged.

One system-wide Use Case Diagram maps all participating roles to shared goals on a single canvas. It shows mandatory and conditional behavior when justified by the requirements. A State Machine Diagram shows the events and permissions that can change a business object. Editable PlantUML templates are included alongside sequence and data models.

[PRD template](skills/neki-prd/assets/template.md) · [Architecture decisions](skills/neki-prd/references/architecture.md) · [Deployment and release checks](skills/neki-prd/references/release.md) · [Diagram guidance](skills/neki-prd/references/diagrams.md) · [Evaluation scenarios](skills/neki-prd/evals/scenarios.md)

## NEki Frontend

Choose BUILD to create an interface, AUDIT for a read-only review, or FIX to correct an issue. Scope S covers affected P0 checks, M covers applicable P0 checks and related sections, and L covers the full matrix. The checklist contains 155 checks, including 32 P0 requirements.

> $neki-frontend FIX scope S. Restore focus on the close button without changing the layout.

> $neki-frontend Design a checkout screen for a store that uses a barcode scanner. Compare two layouts and explain your choice.

> $neki-frontend Review this page without editing code. Identify generic design choices, then test keyboard navigation and empty search results.

> $neki-frontend Audit this Laravel Blade and Bootstrap form. Keep the stack and check server-side validation.

> $neki-frontend Choose an approach for a documentation site with 80 Markdown articles on static hosting. Compare two options and explain the trade-offs.

> $neki-frontend Audit this JavaFX editor. Test save failure, window resizing, and keyboard navigation.

Start with the [skill instructions](skills/neki-frontend/SKILL.md). The skill covers web, native desktop, and hybrid interfaces. Checks depend on the toolkit, task, and screen features.

Keep the existing project's stack unless the user requests a change. For new projects, consider hosting, content, and interaction needs. A portable page may only need HTML and CSS. Astro may suit a documentation site. A transactional app may use server templates or an application framework the team already knows.

| Reference | Coverage |
|---|---|
| [Rules FE-001–140](skills/neki-frontend/references/rules-fe.md) | General and web checks |
| [Web adapter](skills/neki-frontend/references/adapter-web.md) | Versions, rendering, and styling |
| [Desktop adapter](skills/neki-frontend/references/adapter-desktop.md) | FE-141–155 for native and hybrid applications |
| [Evaluation scenarios](skills/neki-frontend/evals/scenarios.md) | Four prompts for testing agent behavior |
| [Anti-slop guide](skills/neki-frontend/references/anti-slop-banlist.md) | Before-and-after examples for visuals, copy, and motion |
| [QA template](skills/neki-frontend/references/qa-audit-template.md) | Test matrix, per-ID evidence, and blocked checks |

## Requirements

The Markdown guides need no additional software. The optional [scanner](skills/neki-frontend/scripts/scan.py) and [structure checker](skills/neki-frontend/scripts/check.py) use the Python 3.9+ standard library. Interaction testing requires a running application in a browser or on the target OS. Screenshots support visual findings only.
