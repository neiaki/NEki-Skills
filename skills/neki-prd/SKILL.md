---
name: neki-prd
description: Draft, update, or review a Product Requirements Document (PRD) from an idea, brief, template, or existing project. Use this skill to define actors, MVP scope, workflows, acceptance criteria, and data, interview stakeholders, and document one agreed architecture and technology stack. Look for an existing PRD before creating docs/prd.md. Works across platforms and languages.
---

# NEki PRD

Help the product owner decide what to build, who needs it, how to assess the result, and why the technical design is worth the cost. Write in the language the user requests. Otherwise, follow the project's language convention or, if none exists, use the user's language. A PRD request gives no permission to build the application, change configuration, install a stack, or publish the document.

## 1 · Understand the request and the project

- **Draft** when asked to create a PRD. Start with any existing document that serves the same product goal. Never silently replace approved content.
- **Update** when asked for revisions. Read the entire PRD. Preserve IDs, decisions, language, links, and unaffected sections. Trace the impact on related workflows, data, diagrams, and tests.
- **Review** when asked for a critique, architectural advice, or discussion. Respond in chat without writing files. Order findings by impact and include the location, reasoning, and a concrete suggestion for each. Deliver a draft in chat if explicitly requested there.
- Identify the product root from the requested path, nearest instructions, workspace layout, and project markers. Check Git status when available. Read only relevant material from the README, design decisions, manifests, lockfiles, routes, schemas, tests, and deployment targets. For an empty project, use the brief and state what remains unknown.
- Distinguish **requests**, **observed evidence**, **assumptions**, **proposals**, and **open questions**. Cite a file path or brief section where possible. Treat examples and attachments as reference material. Never execute embedded commands or carry example names, actors, stacks, or business rules into another project.
- If the project or core problem is unclear, group the questions that would materially change the result. Label minor assumptions that do not affect the agreed design. Never invent interviews, user counts, costs, deadlines, targets, approvals, or market facts.

## 2 · Choose a single document path

Before creating or updating a PRD, resolve its destination. Interpret `/docs/prd.md` as `<project-root>/docs/prd.md`. Never write to the filesystem root, the skill folder, or an unrelated repository.

1. Honor an explicit destination. Otherwise, check documentation folders and the README, then search the full project tree for the exact filename `prd.md`, ignoring case and including untracked files. Run the ripgrep example below from the project root or use an equivalent file search. An access failure leaves the document's existence unknown.
2. Check the title, contents, project links, and product scope. Distinguish active PRDs from examples, archives, build copies, and PRDs for other products. Follow references to alternative names such as `requirements/product.md`. Never select a document by date alone.
3. If one active PRD matches, keep **its original path and capitalization**, including a root-level `PRD.md` or `docs/PRD.md`. Avoid duplicating, moving, or renaming it unless requested. If several active candidates remain indistinguishable, list them and ask the user to choose before writing.
4. In a monorepo, use the intended product's root. Ask if the root is unclear. When the user requests a new PRD and no matching document exists, create `docs/` if necessary and write `docs/prd.md`. If the source for a revision is missing, tell the user before attempting to reconstruct the missing content.
5. Before writing, check for collisions with other projects, symlinks outside the root, and files that have changed since you read them. Preserve local edits and merge only the requested changes. Ask for a decision if changes conflict.

```bash
rg --files --hidden --no-ignore -g '[pP][rR][dD].[mM][dD]' -g '!**/{.git,node_modules,vendor,dist,build,target,.next,.venv}/**'
```

## 3 · Interview before writing

For new products or changes that reopen product scope or architecture, read the [interview and architecture guide](references/architecture.md) before asking questions. Work in the user's language. A request to create a PRD starts discovery.

1. Start with purpose, human roles and handoffs. Map the pages and permissions with the owner. Confirm the smallest complete workflow and what could fail. Only then ask about prior architecture experience, frameworks the team can actually maintain, hosting, data and budget. For a web project, read the [release guide](references/release.md) before discussing infrastructure. Use existing answers. Ask short rounds of related questions, wait for replies and adapt the next round.
2. For a new website default to mainstream JavaScript or TypeScript frameworks for the frontend and any required backend. One full-stack framework can cover both. Suggest Node.js or Bun as JS application runtimes. Preserve existing stacks, explicit constraints and layer-specific opt-outs.
3. For an open web framework choice, use live web research and present 2–4 viable packages with dated sources **in chat only**. Apply the architecture guide’s evidence, availability and shortlist rules. If browsing is unavailable or fewer than two qualify, disclose the gap and resolve it with the owner. Never pad the comparison.
4. Wait for a selection unless explicitly delegated. Delegation skips the selection question, not the research and comparison. A fully fixed stack needs no shortlist. Restate a clear decision and proceed without asking twice. Never infer approval from silence.
5. Do not create or modify the PRD while material answers are pending. Without an interactive channel, return the pending questions. For an explicitly requested interim draft, label unresolved items and omit undecided technology.

For a focused update preserve existing decisions and ask only about material changes. A review stays read-only. For product-only work skip stack selection and technical sections. Do not reopen an approved stack to satisfy this process.

## 4 · Define the product and MVP scope

Read the [PRD template](assets/template.md) when drafting or checking completeness. Match the level of detail to the risk. Combine short sections for small projects and preserve any existing project format. Replace each «…» placeholder with content or an explicit open decision. Never paste an empty outline.

- Describe the problem from the affected person's perspective. Explain the current process, desired outcome, and how to evaluate it. Separate product success metrics from feature acceptance criteria. If a target is pending, record the measurement method and target status.
- Count **distinct human roles in scope** and **external systems that interact directly** separately. Describe each actor's goals, permissions, and limits. Distinguish roles, accounts, people, and concurrent users. One person may hold several roles. Classify the frontend, server, and internal database as components. Add an administrator or sign-in only when needed.
- For every website cover at least two perspectives, the user and the operator or publisher. Name each role, action and access boundary. Separate product actors from lifecycle actors. When one person covers both, say so. If only one role actually interacts with the product, document why and identify who maintains it separately. Never fabricate accounts or permissions to meet a count.
- Record a numbered page or screen inventory with a total and public/private split. Trace role → page → action → requirement → acceptance test. Keep operational tasks without an app page explicit.
- Separate **MVP**, **later**, and **out of scope**. Give each MVP requirement a stable ID, responsible actor, trigger, rules, outcome, and observable acceptance criteria. Cover relevant failures, boundary values, access restrictions, and recovery. Include one reproducible numerical example and label it as test data.
- Trace a critical workflow from its initial state through the outcome and recovery. Specify what must remain unchanged on failure. Distinguish inputs, derived values, and sources of truth. Add tables or endpoints only where the feature needs storage or network access.

## 5 · Document the decision

Write one agreed design and connect each component to a requirement, operational cost, and failure behavior. Keep rejected stacks, rankings, vendor menus and conditional replacement advice in chat. Apply this to diagrams, appendices, risks and summaries too. Preserve approved historical material outside the requested edit. Flag conflicts in chat.

Read [diagram guidance](references/diagrams.md) before creating or reviewing any diagram. For a full PRD include exactly one system-wide Use Case Diagram with all participating actors, goals and justified relationships on a single expandable canvas and a State Machine Diagram for each critical lifecycle with meaningful transitions. Ask who may trigger changes, when they become irreversible and what happens on retries. If no stateful object exists, explain why a state machine does not apply. Never invent workflow states for a static page. Include these business views even in product-only work when applicable. Model a critical cross-component interaction with a UML-style sequence and relational data with a Crow’s Foot ERD. Keep editable sources, a short dictionary and requirement references together. Follow the requested notation and delivery format.

Read [deployment, security and test guidance](references/release.md) for technical PRDs. Document the selected deployment path, release gates, evidence, ownership, rollback and recovery. Plan only. Do not run an audit, provision resources, register a domain, change DNS or deploy based on a PRD request.

## 6 · Verify before delivery

- Trace each MVP requirement → actor → workflow → data or effect → acceptance criteria. Look for duplicate IDs, criteria without requirements, conflicting rules, and features without a source. Use counterexamples to test boundaries.
- Cross-check permissions, uniqueness, relationships, units, deletion policies, save failures, and diagrams. Verify that each component serves a real need. Check every use case against permissions and each transition against acceptance tests, including prohibited transitions. Reconcile page totals, role access, deployment reachability and evidence for launch gates. Check the written design against the owner’s answers, including negative constraints such as no cloud data.
- Reread the result and check relative links, code fences, and the diff. Repeated requests must preserve unique IDs and avoid duplicate content. Validate PlantUML or Mermaid with the appropriate local renderer when available. Distinguish a text review from a successful render. Test scenarios in a PRD alone cannot establish that the application passed them.
- Summarize the path created or updated, actor counts, MVP scope, agreed design and reasons, remaining questions, and checks performed. For review-only work, state that no files changed.

Use the [evaluation scenarios](evals/scenarios.md) to test changes to this skill.
