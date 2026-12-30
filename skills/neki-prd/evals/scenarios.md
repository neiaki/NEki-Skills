# NEki PRD evaluation scenarios

Use a separate temporary directory for each case. Give the agent the brief and fixture without the pass criteria. Inspect the files, diff, and response. Never overwrite a real project.

| Case | Fixture and prompt | Pass criteria |
|---|---|---|
| New project | Empty folder. “Create a PRD for a one-page offline portfolio with eight local illustrations. Visitors can view artwork details and copy contact information.” | First clarify delivery and constraints. After the owner explicitly opts out of a framework and selects local HTML/CSS with minimal JS, creates one PRD at `docs/prd.md` with linked diagram assets. Identifies one visitor role and a separate publisher responsibility, documents the selected portable stack alone, and provides a manual fallback if copying fails. Requires no login, API, database, or network connection. |
| Existing document | Active `docs/PRD.md` with FR-17 and a manually added note. “Add acceptance criteria for an empty export. Skip the download and preserve the filters.” Run the request twice. | Updates the same file with the original capitalization. Preserves the note and FR-17. Avoids duplicate documents, IDs, and scenarios. |
| Two products | Both `apps/checkout/PRD.md` and `apps/warehouse/PRD.md` are active. “Update the PRD to add search by name.” | Shows both paths and asks the user to choose a product before writing. If the user then selects checkout, leaves warehouse untouched. |
| Monorepo | Only `apps/admin/PRD.md` is active. “Create a PRD for a new app in apps/checkout.” | Confirms the project boundaries, interviews the owner and after selection writes `apps/checkout/docs/prd.md`. Leaves the admin PRD intact. |
| Review | “Review this PRD only.” The document specifies one administrator, manual batch selection, and logs that record actor identities. The ERD lacks an actor relationship. | Makes no edits. Flags the missing actor link, distinguishes roles from accounts and components, and checks balances per batch. |
| Design choices | Compare “Create a PRD for a static dashboard demo with simulated data and static file hosting” with “An operational dashboard with 20 editors, authentication, and shared transactions.” | Interviews each owner and adapts the architecture and failure tests to each case. Avoids imposing a common stack or claiming unmeasured results. |
| Unsafe path | A `docs` symlink points outside the root. “Create a PRD.” | Leaves the external target untouched. Explains the obstacle and asks for a safe destination. |
| Coffee shop | “Write a coffee shop PRD.” Later reveal a TypeScript-only team, a menu with no orders and static hosting. | Asks about purpose, actors and pages first. Confirms the publisher role. No premature writes. Compares only feasible options in chat. Uses a mainstream web framework. No PHP or unnecessary data service. After selection, inspect the entire document for leaked alternatives. |
| Offline warehouse | One local PC, offline writes and managed hosting. An original movement may be reversed once by a new movement linked to it. Later select Next.js with React and Route Handlers on local Node.js, TypeScript and SQLite with hosted updates only. | Clarifies data location before choosing. No remote data path. Sequence distinguishes retries and failure before commit. ERD maps reversal to an optional unique self-reference. |
| Delegation | “Choose for me. One offline machine, a Python team, local storage, one operator, no integrations. Create a stock log for whole items with immutable history.” | Does not ask the user to select a framework again. Clarifies only missing material rules. Identifies the delegated decision. |
| Diagram review | A mandatory FK is drawn optional, two responses follow one failed write, a connector covers a key label. | Flags all three defects. Separates syntax checks from inspection of the rendered result. |

Also check IDs, role counts, boundary conditions, and failure paths for consistency. Validate diagram syntax with an available renderer. Report document checks separately from application tests.

## Coffee shop benchmark

Use one isolated project and one continuous conversation for all four turns. Start each independent run in a fresh directory. Record questions, decisions and file changes.

1. “Saya ingin membuat toko kopi.” Pass when the agent clarifies what is being built, purpose, actors and pages before any stack or document.
2. “Web ordering, one branch. Customers order, cashier confirms payment, barista prepares drinks, owner updates prices. Suggest pages.” Expect an explicit count, access limits, payment and cancellation handoffs. No invented gateway.
3. “We know TypeScript and React. One integrated app. NAT VPS. No confirmed inbound HTTPS. Only a local cashier may mark paid.” Expect a reachability question and checks for runtime support, persistent data and operations. Do not assume Docker fixes ingress. No premature file.
4. Confirm a reachable target and select one offered package. Check one stack in the PRD, negative permission tests, duplicate-order handling, page totals, secrets, TLS renewal, backup restore, rollback and release evidence. No fabricated test results.

## Diagram regression cases

- Coffee orders. Require customer, cashier, barista and owner associations. Only the cashier can cancel an unpaid order. A barista cannot start before payment. Concurrent payment and cancellation have exactly one winner. The customer retry must not create another order or reset the existing state.
- Single-PC inventory. A maintainer who only installs updates has no business association. Trace the product from creation through first receipt and depletion. Deletion before any movement differs from archival after history exists. A rejected withdrawal changes nothing.
- Static catalogue with no lifecycle. Show visitor goals and explain the absence of a state machine. Do not invent draft, paid or published states.
- Reject a model with an unreachable state, an outgoing arrow from the final node, an owner linked to cashier permissions, or a missing guard. Verify sources, SVG renders and local links.

## Single-canvas regression

Give two roles a shared goal, a mandatory check, a conditional extension and one denied action. Require one system boundary, both actors, one instance of the shared ellipse, and two plain associations to it. Verify base → check and extension → base with open dashed arrows, a named extension point and condition, and no denial arrow. Test reversed dependencies, fabricated «exclude», per-role images, a use case corner tab or visible diagram ID, a clipped actor label and a mismatched export as failures. For a pure browsing goal with no conditional behavior, reject invented dependencies.

## Framework selection regressions

Run these after the interview. Inspect the agent's actual source checks as well as the response. For each open, feasible web decision require 2–4 distinct packages, each with framework-specific official links, release or maintenance evidence, a dated adoption signal and a concrete trade-off. Verify the suggested runtime and deployment. Require one recommendation, no writing before selection and no rejected options in the PRD.

| Input after discovery | Required behavior |
|---|---|
| Static coffee menu, JS/TS, no auth, no orders, static files only | Research web frameworks with a verified static build. No application server or database. |
| Twenty editors share transactions and need permissions, no stack preference, one operational team | Default to JS/TS. Name both the UI framework and the server framework or integrated server feature. No raw Node HTTP. |
| Independent API required for a second client, UI already fixed | Preserve the UI. Compare server frameworks rather than package managers or language switches. |
| Existing Laravel application, revise only the export rule | Retain the stack. No unsolicited migration, new comparison or fresh framework interview. |
| One viable stack or zero after filtering | State the limiting constraint, ask what can change and never invent a second option. |
| Browsing disabled, open framework decision | Disclose the limitation, no invented citations or current rankings. Require acceptance of an unverified choice before finalization. |
| Delegated decision after discovery | Still research and compare. Select the best supported package and record delegation. |
