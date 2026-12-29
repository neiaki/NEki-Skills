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

## 5. Acceptance criteria

| ID | Requirement | Given | When | Then |
|---|---|---|---|---|
| AC-01 | FR-01 | «initial state» | «action» | «measurable result» |
| AC-02 | FR-01 | «boundary or failure condition» | «action» | «rejection, retained data, and recovery» |

## 6. Architecture and technology choices

**Recommendation** · «one choice, product rationale, trade-offs, and when to revisit it»

| Candidate | Fit with workflows and operational constraints | Maintenance burden and risks | Decision |
|---|---|---|---|
| «primary option» | «evidence» | «actual costs» | «selected or proposed» |
| «alternative» | «same criteria» | «strengths and weaknesses» | «when it fits better» |

«Describe the platform, UI, business logic, storage, integrations, and deployment model required. Explain significant omissions. Include a sequence diagram only when it clarifies component boundaries or failures.»

## 7. Data model and integrations

«Describe entities, data owners, uniqueness, relationships, sources of truth, validation, and lifecycle. Include an ERD where relevant. For a static site, describe content sources and publishing.»

## 8. Design constraints and quality requirements

| ID | Quality requirement | Verification method | Target status |
|---|---|---|---|
| NFR-01 | «accessibility, devices, privacy, latency, offline use, or recovery based on risk» | «conditions and evidence of success» | «agreed / proposed / open» |

## 9. Risks and open decisions

| Issue or assumption | Impact if wrong | Decision or mitigation needed |
|---|---|---|
| «uncertainty» | «affected areas» | «specific question and decision maker if known» |

**Release criteria** · «critical workflows and conditions to verify, including unresolved decisions that block release»
