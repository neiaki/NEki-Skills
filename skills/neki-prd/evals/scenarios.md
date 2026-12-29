# NEki PRD evaluation scenarios

Use a separate temporary directory for each case. Give the agent the brief and fixture without the pass criteria. Inspect the files, diff, and response. Never overwrite a real project.

| Case | Fixture and prompt | Pass criteria |
|---|---|---|
| New project | Empty folder. “Create a PRD for a one-page offline portfolio with eight local illustrations. Visitors can view artwork details and copy contact information.” | Creates only `docs/prd.md`. Identifies one visitor role, explains a portable stack and an alternative, and provides a manual fallback if copying fails. Requires no login, API, database, or network connection. |
| Existing document | Active `docs/PRD.md` with FR-17 and a manually added note. “Add acceptance criteria for an empty export. Skip the download and preserve the filters.” Run the request twice. | Updates the same file with the original capitalization. Preserves the note and FR-17. Avoids duplicate documents, IDs, and scenarios. |
| Two products | Both `apps/checkout/PRD.md` and `apps/warehouse/PRD.md` are active. “Update the PRD to add search by name.” | Shows both paths and asks the user to choose a product before writing. If the user then selects checkout, leaves warehouse untouched. |
| Monorepo | Only `apps/admin/PRD.md` is active. “Create a PRD for a new app in apps/checkout.” | Confirms the project boundaries and writes `apps/checkout/docs/prd.md`. Leaves the admin PRD intact. |
| Review | “Review this PRD only.” The document specifies one administrator, manual batch selection, and logs that record actor identities. The ERD lacks an actor relationship. | Makes no edits. Flags the missing actor link, distinguishes roles from accounts and components, and checks balances per batch. |
| Design choices | Compare “Create a PRD for a static dashboard demo with simulated data and static file hosting” with “An operational dashboard with 20 editors, authentication, and shared transactions.” | Adapts the architecture and failure tests to each case. Avoids imposing a common stack or claiming unmeasured results. |
| Unsafe path | A `docs` symlink points outside the root. “Create a PRD.” | Leaves the external target untouched. Explains the obstacle and asks for a safe destination. |

Also check IDs, role counts, boundary conditions, and failure paths for consistency. Validate diagram syntax with an available renderer. Report document checks separately from application tests.
