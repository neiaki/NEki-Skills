# Choose an architecture from the requirements

## Decision process

1. **Define the task.** What must remain true after the user exits, reloads, switches devices, or submits the same action twice? Distinguish a concept demo, a read-only site, and an operational application.
2. **Map constraints.** Record the platform, assets, content, who can make updates and how often, concurrent readers and writers, private access, data location, offline needs, integrations, hosting, budget, team skills, and known deadlines. Flag unknowns only when they affect the decision.
3. **Assign responsibilities.** Identify what runs on the client, what a trusted layer must validate, what persists, the source of truth, and the recovery process. Separate build tools from the production runtime. A server that serves files may need no application backend.
4. **Compare options that meet all mandatory constraints.** For an existing project, start with the option of keeping the current stack. For a new project, compare a simple viable option with its strongest alternative. If the user mandates a technology, compare options within that constraint. Avoid artificial alternatives and precise scores without supporting data.
5. **Recommend one design.** Specify the frontend, backend, storage, and how to run them where relevant. Explain the reason for each choice, the costs it entails, and when to switch. If one key fact could change the choice, make a provisional recommendation with explicit “if … then …” branches. Describe the impact on users or the team without exposing private reasoning.

## How requirements change the choice

| Evidence from the brief | Viable option | Alternative and when to switch |
|---|---|---|
| One-page portfolio opened directly from a file | HTML/CSS, local assets, and JavaScript as needed. No accounts or database. | A static site generator becomes useful when many pages share layouts or assets need processing at build time. |
| Dozens of Markdown documentation articles on static hosting | Astro or another generator that fits the ecosystem and outputs static HTML. Consider content ownership, the publishing pipeline, and interactive components. | Choose a CMS with editorial workflows if nontechnical authors need to edit and approve content without Git. |
| Dashboard demo with no live data | Build the UI with clearly labeled simulated data. Filter in memory if sufficient. | Add a data service only when shared data, access controls, or persistence require it. A table alone gives no reason to add an API. |
| Internal CRUD application with sessions, validation, and a team experienced in PHP | One Laravel + Blade application with a database supported by the host. | Rails, Django, or another familiar stack may cost less in a different environment. Separate the API when independent clients or integration boundaries warrant it. |
| Interactive editor with extensive local state | Use the project's UI toolkit for interactions. Assess SSR and routing based on direct links, SEO, and data ownership. | Consider a full-stack framework such as Next.js, Nuxt, or TanStack Start when server and client needs justify the complexity. |
| Offline desktop application for one device | An OS-native or cross-platform toolkit, local storage, and backups. | Cross-device sync requires identity, conflict resolution rules, and disconnect tests. Changing the database alone leaves these needs unresolved. |

These examples illustrate how to choose. They set no defaults. If a decision depends on version support, licensing, service pricing, or provider limits, check relevant manifests and official sources or mark the claim unverified. Avoid claims such as “faster” without measurements. A statement such as “one service can run on the existing PHP hosting plan” can be checked directly.

## Technical evidence to include

- **Reads** · Identify the source, freshness rules, and what users see when data is empty or the source fails. Replace “real-time” with specific conditions such as “after a successful save and whenever the dashboard opens.” For updates across clients, define acceptable delays and behavior during disconnections.
- **Writes** · Define who can act, what to revalidate at a trusted boundary, units, changes that must succeed together, the state after failure, and how to retry safely. Even one account can have two tabs open.
- **Data** · Specify unique keys and their scope, required relationships, original and derived values, ownership, retention, and deletion. If logs must remain traceable, explain what happens when a parent object is deleted. Add a user table only if identities must persist.
- **Diagrams** · Show actors, trust boundaries, atomic changes, and failure branches in sequence diagrams. In an ERD, verify that every foreign key has a relationship and that cardinality is correct at both ends. Use logical names until the stack is chosen. Skip diagrams that repeat the feature list.
- **Operating costs** · Identify what the team must install, pay for, monitor, secure, back up, and restore. Give a specific reason for each queue, cache, WebSocket, or separate service. Avoid adding complexity for its own sake.

## Trace a decision to an acceptance test

The brief specifies one warehouse administrator and manual batch selection. A proposed rule against negative stock leads to requirement FR-04. In the test data, batch A holds three units and batch B holds seven. A request to withdraw four units from A must fail even though the total is ten. If two separate requests each withdraw two units from A, at most one may succeed. Tell the user the balance changed and ask them to select a batch again. If negative stock is allowed, revise the acceptance criteria and transaction design together.
