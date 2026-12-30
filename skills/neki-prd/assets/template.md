# PRD — «product or feature name»

**Status** · «draft / approved with supporting evidence»

**Scope** · «release, channel, or module»

**Sources** · «brief, documents, code, and decisions actually reviewed»

## 1. Summary and objectives

«Who faces the problem, at what stage, and with what consequences? How does the process work today? State the desired outcome in one sentence.»

| Outcome | Measurement method and source | Baseline, target, and time frame |
|---|---|---|
| «change for the user» | «event, numerator, and denominator where relevant» | «verified values or pending agreement» |

## 2. Actors and access boundaries

«Count human roles and external systems separately. Include account and concurrent user counts if known. Explain how counts differ when one person holds several roles.»

| Actor | Type | Goal | Permissions | Access limits |
|---|---|---|---|---|
| «name» | «human / external system» | «task» | «objects and actions» | «scope or restrictions» |

**Website operations** · «who publishes, updates, restores and supports the service, their access, and whether they also use the product»

### Page and permission map

«Total unique screens, public and restricted subtotals, count convention and owner confirmation. Use a workflow inventory for non-visual products.»

| Page | Purpose and access | Permitted and denied actions | Handoff and failure state | Requirements and tests |
|---|---|---|---|---|
| P-01 | «screen, role» | «action and restriction» | «next step and recovery» | «FR and AC IDs» |

### «System name»

«Use only the system name as the diagram title and omit the corner tab and visible diagram ID. Embed one full-width diagram for the entire system, with all participating actors and shared goals. Link its full-size vector and editable source. State the system boundary, permissions, FR IDs and tests. Explain each mandatory inclusion, extension condition and extension point, or specialization in a caption when present.»

## 3. Scope and requirements

**MVP** · «smallest outcome that delivers value»

**Later** · «deferred features and reasons»

**Out of scope** · «deliberate exclusions»

| ID | Actor and trigger | Requirement and business rules | Outcome | Basis |
|---|---|---|---|---|
| FR-01 | «who and when» | «behavior and limits» | «observable change» | «mandate / proposal» |

## 4. User workflows

### «Primary task» · «related IDs»

1. «Prerequisites and entry point»
2. «Actions, decisions, and validation»
3. «Outcome and how the user verifies it»

**Exceptions** · «trigger, message, retained data, corrective steps, and retry procedure»

### State Machine Diagram

«For each critical lifecycle embed its diagram, link the source and explain whether state is stored or derived. Omit the table when no lifecycle applies and briefly explain why.»

| From | Actor and event | Guard and effect | To | FR and AC |
|---|---|---|---|---|
| «state» | «role and trigger» | «condition and result» | «state» | «IDs» |

«State the outcome of invalid, duplicate and concurrent requests.»

## 5. Acceptance criteria

| ID | Requirement | Given | When | Then |
|---|---|---|---|---|
| AC-01 | FR-01 | «initial state» | «action» | «measurable result» |
| AC-02 | FR-01 | «boundary or failure condition» | «action» | «rejection, retained data, and recovery» |

## 6. Agreed architecture

**Decision** · «selected design, scope and who selected it or delegated the decision»

**Rationale** · «constraints satisfied and reasons for omitted layers. For a researched web choice, cite dated support evidence for the selected frameworks. Keep comparisons in chat.»

| Responsibility | Selected component | Requirement and rationale | Operational impact or failure behavior |
|---|---|---|---|
| «one necessary responsibility per row» | «confirmed component» | «FR or NFR and reason» | «owner, dependency or recovery action» |

«Explain deployment and data boundaries. Show the critical interaction with its precondition, transaction outcome and failure path. Reference the relevant tests.»

## 7. Data model and integrations

«Describe entities, data owners, uniqueness, relationships, sources of truth, validation, and lifecycle. Include a Crow’s Foot ERD and dictionary for relational data. For a static site, describe content sources and publishing.»

## 8. Design constraints and quality requirements

| ID | Quality requirement | Verification method | Target status |
|---|---|---|---|
| NFR-01 | «accessibility, devices, privacy, latency, offline use, or recovery based on risk» | «conditions and evidence of success» | «agreed / proposed / open» |

## 9. Deployment and release readiness

«Selected target, build and delivery path, persistent data, reachability, DNS and TLS responsibility, monitoring, rollback, backup and restore. Explain material exclusions such as a loopback-only service.»

| Gate | Owner | Test or audit and scope | Required evidence and blocking condition | Status |
|---|---|---|---|---|
| RG-01 | «responsible role» | «method and environment» | «artifact and decision rule» | «planned, blocked, passed or failed» |

## 10. Risks and open decisions

| Issue or assumption | Impact if wrong | Decision or mitigation needed |
|---|---|---|
| «uncertainty» | «affected areas» | «specific question and decision maker if known» |

**Release criteria** · «critical workflows and conditions to verify, including unresolved decisions that block release»
