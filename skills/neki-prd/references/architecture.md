# Interview and architecture decisions

## Discovery in conversation

Read back what is known from the brief and project. Separate observed code, owner decisions, assumptions and unanswered questions. Ask two or three related questions per round when possible. Wait after each round. Skip settled or irrelevant topics. Use the answers to narrow the next round.

- **First turn for a vague website.** Ask what a successful visit accomplishes, who uses and manages the service, and which pages are needed or how many the owner expects. Invite an example if the count is unknown. No stack names yet.
- **Role walkthrough.** For coffee, ask who browses, orders, takes payment, prepares drinks, changes prices, handles cancellations and publishes updates. A customer, cashier, barista and owner are candidates. Split an employee role only when tasks or permissions differ. Ask whether customers use the software themselves. Confirm who operates it when closed. Capture prohibited actions and who covers absences.
- **Pages.** Offer a numbered map derived from tasks. Count each distinct navigable screen once, including login if present. Group dynamic URLs by template. List dialogs, empty, loading and error states under the parent. Count a shared page once even when access varies. Ask the owner to reconcile any mismatch with their expected count. Confirm visitor-to-staff handoffs, stale data, duplicate actions and recovery.
- **Outcome.** Ask for a real example from trigger to completion. Who performs and approves each step? What breaks today? What must ship first, what can wait, and how will success be measured?
- **Operational rules.** Ask about data ownership, quantities, exceptions, permissions, audit needs, concurrent writers, integrations, privacy, recovery and failure tolerance. Ask what must work after a restart or network outage.
- **Team.** Who will build and operate it? Which architectures have they shipped and what was hard to operate? Which languages, frameworks, runtimes and tools can they maintain today? Which are required or excluded? Never infer expertise from a sample, popularity, or a repository dependency. Check willingness to learn before introducing another ecosystem.
- **Delivery.** Confirm devices, installation rights, hosting, data residency, managed services, budget, timeline and ongoing support where material. Ask about the consequence of a choice in plain language before naming a framework.

For a coffee shop, first distinguish opening hours and a menu from orders and payment. If orders matter, ask who accepts an order and how a failed payment is reconciled. A reference to a familiar stack in an example does not settle these questions.

## Selection in chat

Filter candidates by hard constraints before comparing them. Resolve contradictions first. For example, clarify whether managed hosting delivers updates, holds live records, or both when offline writes are mandatory. Never assume permission to upload local data.

Offer a small set of viable packages when there is a real choice. For each, cover UI, runtime, business logic, database, authentication, deployment, backups and maintenance as applicable. Explain omitted layers. Compare by the same criteria, including team learning cost and the failure that matters most. State one recommendation with a reason. If only one fits, explain it and ask for confirmation. Do not pad the shortlist.

Ask which package the owner chooses and what they would change. If they mix components, check interoperability, operating responsibilities and trust boundaries before confirming the revised package. Resolve material gaps before writing. No response, a time limit, a preference for a language, or an example is not consent. Explicit delegation can settle selection once constraints are known. Record the selected package and its rationale only. Keep comparisons and paths not taken out of the PRD.

## Filter the shortlist after discovery

1. Preserve the existing project and team constraints. For a new website use an established framework by default. Plain HTML/CSS/JS alone requires an explicit opt-out. A framework can emit static files. Do not force a production JS process onto static hosting. For a non-web client choose a toolkit appropriate to the platform.
2. When the owner is open to JS/TS, prioritize familiar, actively maintained choices. For content-led sites consider Astro. For integrated UI and server workflows consider Next.js with React, or Nuxt for Vue teams. For an existing API, consider Angular, Vue or React with an appropriate routing/framework layer. Distinguish Angular from legacy AngularJS. Distinguish React as a UI library from a full-stack framework. No separate service without an integration or operating need.
3. Limit suggested JS/TS runtimes to Node.js and Bun. Distinguish build, package management and production runtime. Verify compatibility of the selected framework, database driver, deployment target and test tooling. Keep a mandated runtime even if outside this shortlist. Do not pitch another language to a JS-only team.
4. Ask about data before recommending storage. Start with SQLite for single-device durable writes, PostgreSQL for shared transactions, or MySQL when familiar and supported by the host. Verify concurrency, backup and restore, data ownership and persistent storage. Omit a database for static content when updates fit the publishing workflow.
5. Prefer documented, widely adopted options that fit the team. Check official maintenance status, concrete documentation for the required integration, support channels, deployment examples and local experience. Use the [Stack Overflow survey](https://survey.stackoverflow.co/2026/technology/data) as one dated adoption signal. Refresh evidence before making current claims. Rankings cannot establish compatibility. Avoid niche defaults and promises that a framework catches all errors. Specify type checks, build verification and runtime tests separately.
6. For an offline single PC, explicitly ask whether hosting distributes updates or receives operational records. Verify cold start without internet, local assets, persistent data after an upgrade and recovery from disk loss.

## Technical evidence to include

- **Reads** · Identify the source, freshness rules, and what users see when data is empty or the source fails. Replace “real-time” with specific conditions such as “after a successful save and whenever the dashboard opens.” For updates across clients, define acceptable delays and behavior during disconnections.
- **Writes** · Define who can act, what to revalidate at a trusted boundary, units, changes that must succeed together, the state after failure, and how to retry safely. Even one account can have two tabs open.
- **Data** · Specify unique keys and their scope, required relationships, original and derived values, ownership, retention, and deletion. If logs must remain traceable, explain what happens when a parent object is deleted. Add a user table only if identities must persist.
- **Diagrams** · Show actors, trust boundaries, atomic changes, and failure branches in sequence diagrams. In an ERD, verify that every foreign key has a relationship and that cardinality is correct at both ends. Use logical names until the stack is chosen. Skip diagrams that repeat the feature list.
- **Operating costs** · Identify what the team must install, pay for, monitor, secure, back up, and restore. Give a specific reason for each queue, cache, WebSocket, or separate service. Avoid adding complexity for its own sake.

## Trace a decision to an acceptance test

The brief specifies one warehouse administrator and manual batch selection. A proposed rule against negative stock leads to requirement FR-04. In the test data, batch A holds three units and batch B holds seven. A request to withdraw four units from A must fail even though the total is ten. If two separate requests each withdraw two units from A, exactly one should succeed when both are valid and storage is healthy. Tell the user the balance changed and ask them to select a batch again. If negative stock is allowed, revise the acceptance criteria and transaction design together.
