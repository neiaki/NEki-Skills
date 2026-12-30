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

## Filter candidate technologies after discovery

1. Preserve the existing project and team constraints. Default new web work to mainstream JS/TS frameworks on each required layer. Only suggest framework-free UI or a raw HTTP backend on explicit request. A runtime, build tool, CSS library or plain TypeScript alone does not satisfy this rule. A framework can emit static files. Do not force a production JS process onto static hosting. For a non-web client choose a toolkit appropriate to the platform.
2. Prefer technologies the team can maintain. The following are research leads, not a ranking or a fixed menu. For content-led sites consider Astro. For integrated UI and server workflows consider Next.js with React, or Nuxt for Vue teams. For an existing API, consider Angular, Vue or React with an appropriate routing/framework layer. Distinguish Angular from legacy AngularJS. Distinguish React as a UI library from a full-stack framework. For full-stack choices identify where server logic runs, such as Next.js Route Handlers or Nuxt server routes. When the use case requires an independent API, research established server frameworks such as Express or NestJS. If there is already an API, reuse it where appropriate. Do not add a service to meet a framework quota. A static project needs no backend solely for this rule.
3. Limit suggested JS/TS runtimes to Node.js and Bun. Distinguish build, package management and production runtime. Verify compatibility of the selected framework, database driver, deployment target and test tooling. Keep a mandated runtime even if outside this shortlist. Do not pitch another language to a JS-only team.
4. Ask about data before recommending storage. Start with SQLite for single-device durable writes, PostgreSQL for shared transactions, or MySQL when familiar and supported by the host. Verify concurrency, backup and restore, data ownership and persistent storage. Omit a database for static content when updates fit the publishing workflow.
5. Do not promise that a framework catches every error. Specify type checks, build verification and runtime tests separately.
6. For an offline single PC, explicitly ask whether hosting distributes updates or receives operational records. Verify cold start without internet, local assets, persistent data after an upgrade and recovery from disk loss.

## Live research before an open web decision

After discovery, use the internet for every new or reopened web framework choice, including delegated choices. Skip this step for a product-only brief, a fully specified stack with no remaining choice, a review without technology advice or an unrelated update. Verify changing technical claims separately when needed. Respect an explicit no-browsing instruction.

1. Search for the required capability and constraints, then check the project’s official documentation and maintenance or release information for **each framework** in each retained package. Verify production runtime, hosting model and critical integrations against relevant provider documentation. Distinguish version support from a generic tutorial. Start with public terms such as “TypeScript full stack static export supported features” or “Node API framework supported versions PostgreSQL”. Never send private code, hostnames, secrets or customer details in queries.
2. Check a recent independent adoption source such as the latest published Stack Overflow Developer Survey. Record the survey period and population. For omitted projects seek another credible usage signal. Do not substitute stars, a search rank, a parent library's adoption or an AI-generated ranking for evidence about the framework. Compare like categories. A survey measures respondents, not universal market share.
3. Keep choices with credible adoption, current maintenance, documented setup and troubleshooting for the decisive workflow, and an operational fit. Exclude niche, unsupported or preview-only defaults. Prefer what the team maintains successfully over a marginal ranking difference. A user-mandated exception should carry its risks and mitigation. If sources conflict, identify the uncertainty and do not promise compatibility.
4. In chat give the actual check date, a direct official link for each framework and a dated usage reference. Connect evidence to constraints and state any remaining uncertainty. Recheck changed constraints and mixed packages. Keep the comparison in chat. Cite only relevant sources for the chosen design in the PRD.
5. If a source fails, try another official page or credible dataset. If browsing is unavailable or forbidden, disclose the gap and offer an explicitly provisional comparison based on known constraints or ask for supplied sources. Do not claim live verification. Do not finalize an open recommendation on unverified evidence without explicit acceptance of the limitation.

## Compare in chat and settle the decision

Resolve conflicts before ranking. If offline writes and managed hosting are both required, clarify whether the host only distributes updates. Never assume permission to upload local records.

- **Open web choice.** Present 2–4 viable packages. Keep fixed layers unchanged. Count material differences in framework or architecture, never cosmetic variations such as package managers. For another platform, compare viable alternatives when available.
- **Shortfall.** With one viable package, explain what ruled out the others and ask whether to accept it or relax a constraint. With none, ask which constraint can change. Never add an unsupported option to reach two.
- **Comparison.** Put shared constraints above the table. Use one row per package. Identify UI, server framework or reason for omission, runtime, storage, authentication, deployment, decisive benefit, primary cost and supporting sources. Compare maintenance, team learning, backup requirements and the critical failure scenario on equal terms. Recommend one row and explain why.
- **Decision.** Ask which package to use unless selection was already delegated. Recheck interoperability and responsibilities if the owner mixes components. Explicit delegation settles selection only within known constraints after comparison. Silence, elapsed time, language familiarity and example code do not establish consent.
- **Document.** Carry forward the selected design, rationale and evidence. Leave the shortlist, discarded technologies and scores in chat.

## Technical evidence to include

- **Reads** · Identify the source, freshness rules, and what users see when data is empty or the source fails. Replace “real-time” with specific conditions such as “after a successful save and whenever the dashboard opens.” For updates across clients, define acceptable delays and behavior during disconnections.
- **Writes** · Define who can act, what to revalidate at a trusted boundary, units, changes that must succeed together, the state after failure, and how to retry safely. Even one account can have two tabs open.
- **Data** · Specify unique keys and their scope, required relationships, original and derived values, ownership, retention, and deletion. If logs must remain traceable, explain what happens when a parent object is deleted. Add a user table only if identities must persist.
- **Diagrams** · Show actors, trust boundaries, atomic changes, and failure branches in sequence diagrams. In an ERD, verify that every foreign key has a relationship and that cardinality is correct at both ends. Use logical names until the stack is chosen. Skip diagrams that repeat the feature list.
- **Operating costs** · Identify what the team must install, pay for, monitor, secure, back up, and restore. Give a specific reason for each queue, cache, WebSocket, or separate service. Avoid adding complexity for its own sake.

## Trace a decision to an acceptance test

The brief specifies one warehouse administrator and manual batch selection. A proposed rule against negative stock leads to requirement FR-04. In the test data, batch A holds three units and batch B holds seven. A request to withdraw four units from A must fail even though the total is ten. If two separate requests each withdraw two units from A, exactly one should succeed when both are valid and storage is healthy. Tell the user the balance changed and ask them to select a batch again. If negative stock is allowed, revise the acceptance criteria and transaction design together.
