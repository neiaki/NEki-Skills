---
name: neki-frontend
description: Design, build, audit, or fix web, native desktop, and hybrid interfaces in any language or framework. Use for UI technology choices, distinctive visual direction, UX, components, accessibility, icons, motion, state, and QA. Skip backend-only and CLI-only tasks.
---

# NEki Frontend

## 1 · Choose a work mode, scope, and renderer

State the combination and task in one sentence. For example, “FIX · scope S · W · Form — restore focus after the dialog closes.” Answer explanation-only requests without changing the project. Follow the requested language for UI copy and reports, then the relevant project conventions.

| Work mode | What to do |
|---|---|
| BUILD | Implement a new flow from the initial need through completion, including failure and recovery. |
| AUDIT | Read only. Inspect code, existing artifacts, and safe test sessions. Do not edit, install, format, refresh snapshots, run builds that write files, or change data. Report findings and verification steps. Mark checks that require prohibited actions as BLOCKED. |
| FIX | Reproduce the issue and capture baseline evidence. Make the smallest change that addresses the cause, repeat the failing case, and check the closest related behavior. |

| Scope | When to use it and what to check |
|---|---|
| S | A small edit or focused audit. Check only affected P0 rules, including direct consequences and verification evidence. Changing the focus color involves FE-081 and FE-083. |
| M | A component, new screen, or change across states or shared behaviors. Assess applicable P0 rules and relevant P1/P2 sections. |
| L | Full audit or release candidate. Account for all 155 IDs and run the full matrix for supported environments. |

Honor the requested scope. Explain any necessary scope change without expanding permission to edit. A component review can be AUDIT M. A release check does not authorize deployment.

- **W** · Browser UI, including server templates, static pages, and client applications. Use the [web adapter](references/adapter-web.md) for stack, theme, and browser behavior.
- **D** · Desktop toolkit. Read the [desktop adapter](references/adapter-desktop.md) for host behavior, windows, and FE-141–155. Use OS and toolkit APIs for native controls.
- **H** · Hybrid. Read both adapters. Apply W to content, D to the host, and H to the bridge. Test the packaged application and report evidence for each layer.

Classify the task separately from scope. **Marketing** highlights the offer and supporting evidence. **App** supports efficient work and comparison. **Commerce** keeps units and totals clear. **Form** protects input and supports correction. Combine them as needed. A checkout terminal can use App + Commerce + Form.

## 2 · P0 index

Look up each selected ID in [FE-001–140](references/rules-fe.md) or [FE-141–155](references/adapter-desktop.md). Read only the sections or IDs needed. A full browser-only audit can group FE-141–155 under N/A. The reference files define the criteria and exceptions.

- FE-001 · Project evidence and versions.
- FE-002 · Renderer, task, and expected outcome.
- FE-003 · Decoration that interferes with the task.
- FE-004 · Template cloning and unsupported claims.
- FE-005 · Working actions and clearly identified simulations.
- FE-011 · Distinguishable active surfaces.
- FE-012 · Purpose of accent colors.
- FE-031 · Shared design token source.
- FE-032 · Layer order and input targets.
- FE-041 · Causes of overflow and clipping.
- FE-042 · Information density suited to the task.
- FE-051 · Data states and recovery.
- FE-052 · W · Shareable state and URL privacy.
- FE-061 · Labels and associated error messages.
- FE-062 · Safe recovery of entered values.
- FE-071 · Reduced motion preferences.
- FE-081 · Measured contrast.
- FE-082 · Cues beyond color.
- FE-083 · Visible, unobscured focus.
- FE-084 · Keyboard access, modal behavior, and focus restoration.
- FE-085 · Roles and semantic structure.
- FE-091 · W · Consistent hydration where applicable.
- FE-092 · Secrets and untrusted data.
- FE-099 · Project checks and runtime logs.
- FE-100 · QA evidence for the selected scope and mode.
- FE-115 · High-impact transactions with uncertain outcomes.
- FE-125 · Flash limits.
- FE-128 · Account isolation and authorization.
- FE-141 · D · OS accessibility.
- FE-142 · D · Responsiveness during I/O and shutdown.
- FE-143 · D · Document protection.
- FE-153 · H · Per-window permissions and host validation.

## 3 · Follow the selected workflow

### Discover

Check instructions, Git status, manifests, lockfiles, scripts, targets, and one comparable screen. Trace a route through its template or widget, styles, action, and response. Identify the renderer from code in use. If only a screenshot or brief is available, explain the limits of that evidence.

Respect the user's choices and the existing architecture. On a new project, consider the server, runtime, renderer, CSS, and components separately. When the choice is open, compare two viable options against hosting, content, interaction, and team needs. A portable page may need only HTML and CSS. Consider Astro for content collections, server templates for forms and sessions, an application framework for state across routes, or OS toolkits for desktop integration. Avoid choosing a stack based on popularity.

### Tokenize

Read the [anti-slop guide](references/anti-slop-banlist.md) for visual changes, copy, or design audits. **Before coding a new screen or project**, prepare the Art Direction Brief described there. Compare two content orders and choose according to the task. Respect project tokens, native controls, and accessibility conventions. Trace one component from theme definition to rendered output.

### Build or inspect

In BUILD or FIX, identify who owns each state and what happens on save, cancellation, delay, and failure. In AUDIT, inspect only. For relevant web source, use the [optional scanner](scripts/scan.py) as described in the [QA guide](references/qa-audit-template.md). Verify each candidate manually before assigning a status.

### Verify and correct

Read the [audit template](references/qa-audit-template.md) for each review or verification. In BUILD or FIX, address in-scope P0 issues before P1 issues. Retest failures and related flows. If a failure repeats twice without new evidence, isolate the cause and change approach. If blocked, continue independent checks and record the gaps. Never change a baseline just to make a check pass.

Report impact, location, evidence, exact commands and results, and scope limits. Withhold a pass when relevant P0/P1 checks fail or remain untested. Limit conclusions to the scope examined.

## Skill maintenance

After changing this skill, run `python3 -B scripts/check.py` from the skill directory to verify IDs, the P0 index, and links. Use the [evaluation scenarios](evals/scenarios.md) to assess agent behavior when instructions change.
