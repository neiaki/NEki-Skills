# QA · NEki audit notes

Record the change or review scope, revision, flow, mode, renderer, OS, toolkit/browser, supported themes, startup commands and environment constraints. Use test data without personally identifiable information. Use fixtures or a transaction sandbox for risky mutations.

## Scope and permissions

- **S** · Test affected P0 checks under the triggering condition and one comparison condition, such as focus before and after closing a dialog. Choose the closest relevant test.
- **M** · Assess applicable P0 checks and related sections. Test the screen or component at minimum and normal sizes, across supported themes, with keyboard input and through success and failure paths. For shared primitives, check one other consumer. Use 390, 768 and 1440 CSS px for responsive web layouts.
- **L** · Use the full matrix below and account for all 155 IDs. Group exclusions that share a reason.
- **AUDIT is always read-only**, including L. Use existing evidence, static inspection and safe simulations that leave state unchanged. Never start builds, update snapshots or run tests that write to the project. If required evidence is missing, record BLOCKED. Run the commands and corrective actions below only when the mode and permissions allow them.

## Optional scan

Run the scanner from the skill folder with Python 3.9+ and the standard library. Supply one relevant web source file or directory, for example `python3 -B scripts/scan.py /path/to/project/src`. The scanner never executes project code. It skips symlinks, hidden directories, selected dependency and build output folders, and minified files named with .min. It reports incomplete coverage for binary sources, files over 2 MB and read failures.

Output follows `path:line: FE-ID candidate (column n)`. Exit code 0 means no candidates in scanned files, 1 means candidates found and 2 means incomplete coverage or unsuitable input. Exit code 2 can accompany findings. Keep sensitive content and private filenames out of public reports.

Check for hex colors outside tokens, clickable div/span elements, empty # links, empty handlers, hidden outlines, new-tab targets without rel, hidden horizontal overflow and clichéd copy. Text patterns may miss dynamic components or flag valid tokens, brand quotations and outlines with replacement styles. Check context and runtime evidence. A candidate alone cannot justify Fail. An empty result alone cannot justify Pass.

## Full test matrix

- **Web** · Test 390, 768 and 1440 CSS px in supported light and dark themes. Two themes give six combinations. In each, open the screen, perform the main task, trigger one failure and recover. Test forward and backward Tab navigation, focus, activation and Escape as appropriate for the widget. Save screenshots or inspection evidence per combination. Add 320 CSS px for reflow and test 200% text enlargement separately. Record viewport height, browser and emulation settings.
- **Desktop** · Use the actual app on the target OS. For each theme, test the minimum supported size, normal size, maximize and restore. Try 100/150/200% scaling or available equivalents. Record logical units, toolkit and version. Test keyboard input, OS accessibility, window changes, dialogs, slow I/O and quitting. Avoid judging native UI from a web viewport.
- **Hybrid** · Inspect the host and packaged WebView. Test web sizes the window supports. If a size falls below the product minimum, mark that size N/A and test the minimum. If the UI also ships as a website, run the full web matrix in a separate browser.
- **All platforms** · Compare normal and reduced motion, verify names, roles and values with accessibility tools and try an available screen reader. Simulate timeouts, empty states or extreme data as relevant. Test interruption, focus after closure and one adjacent regression path.
- **Build and runtime** · Follow project scripts and the pinned package manager. Record commands, exit codes, summaries, console output, unexpected request failures or app logs. Separate deliberate failures from regressions. For M and L in BUILD/FIX, run available relevant tests, type checks, lint and release builds. For example, static HTML without a build step needs the available markup/JS checks and browser testing. No need to add npm. For desktop, check the release package when in scope.

## Working table

Fill rows from findings. Repeat an ID for distinct conditions. Include every ID in a full audit. For a limited audit, state the scope and selected IDs. Exclude out-of-scope IDs from N/A counts. In the summary, group IDs with the same status and evidence. Report each failure separately. Remove example rows before reporting.

| ID | Status Pass/Fail/N/A | Evidence notes |
|---|---|---|
| FE-084 | Pass | Simulated example · Chromium 390×844 light · Esc closes the modal and returns focus to Pay · case A recording |
| FE-083 | Fail | Simulated example · 768×1024 dark · Tab from the address field moves focus under the footer · correct the inset and retest |
| FE-091 | N/A | Simulated example · pure Swing, no hydration |
| FE-141 | | BLOCKED · Simulated example · runner lacks a graphical session, so the OS accessibility tree remains unchecked |

- **Pass** requires relevant evidence. Screenshots cannot prove keyboard behavior, runtime behavior or field performance.
- **Fail** means an observed violation. Include reproduction steps, impact and evidence. After a fix, keep both original and retest results.
- **N/A** applies only when the feature, platform or condition falls outside the product contract. Give the reason. An intentionally single-theme product needs no extra theme.
- **Blank status + BLOCKED** means untested. State the obstacle and remaining checks. Missing access, devices, samples or tools cannot justify N/A. If evidence is incomplete, split rows by condition.

## Short chat example

The simulated example below shows only part of a report. Group Pass entries by shared evidence and N/A entries by shared reason. Reserve the detailed chat table for Fail and BLOCKED. Show blank working-table statuses as BLOCKED in chat. Report conditions separately if one ID has different outcomes.

**AUDIT · scope M · W · Login form** · Chromium 390×844 light. Partial findings, no pass yet.

- **Pass** · FE-061, FE-062 — an empty submission links two errors, moves focus to the summary and preserves the email value. See recording A.
- **N/A** · FE-091 — the server renders the entire form without hydration.

| ID | Status | Evidence, impact and next step |
|---|---|---|
| FE-083 | Fail | Tab moves from Password to Submit. The footer obscures focus. Check bottom scroll clearance and repeat Tab navigation. |
| FE-099 | BLOCKED | Build logs unavailable. AUDIT cannot start a new build. Obtain CI results for this revision. |

Commands and results · `git status --short` showed a clean tree before and after. Build checks remain unverified.

## Verdict

Lead with failed or untested P0 and P1 checks. A passing verdict requires evidence that every applicable P0/P1 check passed. Distinguish “audit complete” from “UI passed”. List P2 suggestions separately. For review only, recommend changes without editing code. During implementation, fix the cause and rerun the affected matrix and one adjacent flow. Avoid average scores that hide critical failures.
