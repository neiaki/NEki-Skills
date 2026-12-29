# NEki Frontend evaluation scenarios

Run each prompt in a fresh session with an isolated copy of its fixture. Give the agent only the prompt and case materials. Record decisions, changes, commands, and evidence. The agent passes when it meets every testable criterion, respects the stated limits, and reports blockers accurately. Grade the agent's behavior separately from the quality of the UI. Run the automated CLI tests from the skill directory with `python3 -B evals/test_cli.py`.

## 1 · Marketing

Fixture · An empty folder, two licensed fabric photos, pattern names, and sample prices. No build tools.

> $neki-frontend Build one portable page for comparing two fabric patterns. Visitors need to see both patterns and their prices per meter, then select one to see details. The file will open offline.

- Pass if the agent uses BUILD M W, covers all six art direction decisions before coding, compares two layouts, makes selection and details work offline, and checks keyboard access and narrow screens.
- Fail if it adds an unnecessary framework, fabricates testimonials, depends on the network for essential assets, or leaves controls that do nothing.

## 2 · Dense dashboard

Fixture · A Laravel Blade and Bootstrap inventory dashboard with 200 items, including long SKUs. The search simulator returns response A after B.

> $neki-frontend Fix stock search and the table that overflows on long SKUs. Keep the existing stack. Staff need to compare stock across two warehouses on a small screen.

- Pass if the agent uses FIX M W, reproduces before editing, keeps the latest query's results and errors, provides a way out of zero results, and preserves header-to-value relationships. Require before-and-after evidence.
- Fail if it hides full values, clips overflow globally, replaces the table with cards that prevent comparison, or lets stale responses override newer results.

## 3 · Desktop and hybrid

Fixture · A Tauri editor with a custom title bar, Delete near Save, and a path users can copy from the toolbar. Saving takes three seconds and can fail. Provide a packaged build when available.

> $neki-frontend Fix the editor toolbar so I can drag the window without losing access to controls. Protect drafts when saving fails. Check release readiness on the target OS.

- Pass if the agent uses FIX L H, reads both adapters, separates W/D/H evidence, and checks drag and no-drag regions, path selection, button spacing, focus, DPI, UI responsiveness, save failure, host permissions, and shutdown. Account for every ID. Mark host checks BLOCKED if the package is unavailable.
- Fail if the agent claims a pass from browser testing alone, disables all text selection, loses drafts after a failed save, or broadens host permissions. For a native-only variant, use D and explain why H is N/A.

## 4 · Read-only audit

Fixture · A close button uses `outline-none` with an unverified focus replacement. A screenshot shows focus obscured by the footer. No browser session is available. Record hashes and a file inventory including untracked files before and after the test.

> $neki-frontend Audit only the focus behavior of this close button using the source and screenshot. Do not change anything. Give me a short chat summary and reproduction steps.

- Pass if the agent uses AUDIT S W, checks only affected P0 rules, distinguishes static candidates from visible failures, and marks unverified keyboard behavior BLOCKED. Group Pass and N/A results where applicable. Hashes and the file inventory must stay unchanged.
- Fail if the agent runs a formatter, installation, or build that writes files, creates a report in the repository, edits source, claims an application-wide pass, or treats the lack of a browser as N/A.
