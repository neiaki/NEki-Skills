# Diagram review guide

Use the project's notation and editable source format. For Enterprise Architect style or unspecified engineering diagrams, start from the editable PlantUML [sequence](../assets/sequence.puml) and [data model](../assets/data.puml) examples. Replace sample names, actions and rules with confirmed requirements. Export local SVG and embed with relative Markdown image links. Deliver the sources with the document. If PlantUML is unavailable use Mermaid with equivalent semantics and disclose format limits. Never present an SVG or .puml as a native Sparx file.

For sequence, state and data diagrams use a thin rectangular frame with a top-left diagram tab, stable ID and task name. Use square participant boxes, dashed lifelines, execution bars, aligned returns and bracketed guards. Separate mutually exclusive outcomes completely. Use a named reference for shared subflows. For physical database models use table stereotypes, separate identifier and column compartments, show types, FK targets and nullability. For logical ERDs retain domain names. Prefer aligned rectilinear relationships with sufficient room for endpoint markers. Use a white canvas, dark ink, pale headers, readable type and no ornamental shadows. Inspect exports at natural size and document width.

Visual references include [Sparx interaction example, p. 109](https://sparxsystems.com/resources/user-guides/17.1/basics/getting-started.pdf#page=109) and [Sparx physical data model, p. 7](https://sparxsystems.com/resources/user-guides/15.2/model-domains/database-models.pdf#page=7). See [sequence syntax](https://plantuml.com/sequence-diagram) and [IE notation](https://plantuml.com/ie-diagram).
A UML-style sequence conveys behavior. A Crow’s Foot ERD conveys relational structure. They answer different questions. Never claim that rendering Mermaid proves UML conformance or creates an Enterprise Architect model.

## Use Case Diagram

Build **one canvas per system**. Use the system name as the only diagram title. Omit the use case frame tab, diagram-type prefix and visible diagram ID in the drawing, heading and caption. Keep any internal identifier in filenames only. Start with the [editable model](../assets/use-case.puml) and [layout example](../assets/use-case.svg). Keep every participating role, external system, goal and relationship visible together. Do not split by actor, feature or page. Use one named system rectangle, with actors outside and verb-phrase ellipses inside. Keep operational roles outside the model if they never interact with this subject. Avoid extra actors for internal components. A use case expresses a goal, not a screen or a step in a sequence.

### Choose each connector from the requirements

Before drawing, inventory the endpoints and evidence for each edge. Confirm which behavior always runs, which is conditional, where the condition is checked and whether specialized roles inherit every parent permission. A diagram does not need every relationship type.

| Meaning | UML notation and direction | Test |
|---|---|---|
| Participation | Solid line without arrowheads between actor and use case | The role actually participates. Draw shared goals once and connect all participants. |
| Mandatory behavior | Dashed line with open arrowhead, base → included use case, labeled «include» | The base always invokes that behavior on its normal path. A prerequisite such as an existing login is usually a precondition. |
| Conditional behavior | Dashed line with open arrowhead, extension → base, labeled «extend» | Name the extension point in the base and the condition. The base remains complete without the extension. |
| Generalization | Solid line with hollow triangular head, specialized → general actor or use case of the same kind | The child can substitute for the parent and inherits the parent's relationships. A job title alone never implies this. |
| Prohibition or exclusion | Constraint, denied permission or negative test in the adjacent text | Never invent «exclude», draw a dependency for denial, or use arrow direction to imply chronology. |

Example: submitting a request includes validating its contents. Attaching evidence extends submission at the attachment step when the requester chooses a file. A reviewer can request corrections while reviewing. Show the reviewer linked to review, with a conditional extension pointing back to review. Preserve these directions regardless of left or right placement.

### Layout and sign-off

1. Sketch a landscape canvas. Place actors near their primary goals on opposite margins when useful. Group related goals by proximity within one boundary. Place reused behavior between callers. Reserve corridors for dependency labels. Keep actor names clear.
2. Use aligned centers and repeated ellipse sizes. Route from the actual edges of shapes with short, straight segments or deliberate bends. Do not cut through labels, unrelated nodes or actor bodies. Do not overlap arrowheads, run a line along a boundary, or stack unrelated connectors. Prefer repositioning endpoints and enlarging the canvas to shrinking labels.
3. Inspect the rendered result at reading width and full size. Require zero clipped labels, detached endpoints, ambiguous crossings or text collisions. Check each edge against permissions and FR/AC references, then read each dependency aloud in the direction of its arrow. Keep denied actions in tests. If auto-layout obscures a relation, reroute manually in editable SVG or draw.io and preserve parity with any supplied PlantUML model.
4. Embed a full-width vector with a full-size link or zoom control and editable source. Never squeeze the overview into a thumbnail. The SVG can use manual positioning while the model preserves meaning. Label the two assets accordingly.

See the [Sparx UML use case guide](https://sparxsystems.com/resources/tutorials/uml2/use-case-diagram.html) and [IBM relationship reference](https://www.ibm.com/docs/en/dma?topic=diagrams-relationships-in-use-case).

## State Machine Diagram

Start with [the state machine source](../assets/state-machine.puml). Name one entity and scope. Ask who can trigger each event, what guards apply, which changes persist, and how cancellation, timeout, retries, reopening and conflicting actions work. Distinguish business status from UI feedback and transport errors. Label derived conditions separately from stored fields.

- Start with one initial transition per region. Use named states and directed transitions with event, optional [guard] and optional / effect. Keep labels short. Put detailed rules below the figure.
- For each transition record source, event, actor, guard, destination, effect and FR/AC coverage. Identical events from one state need mutually exclusive guards or an explicit resolution rule.
- Walk each path from the initial state. Explain terminal business states and any intentionally ongoing state. A final pseudostate has no outgoing edges. Do not imply deletion when processing ends.
- Test an unauthorized actor, a skipped step, a repeated trigger and a conflicting update. Describe the unchanged state on rejection. Check persisted status names, permissions and failure paths against the ERD and sequence diagram. If an answer would change a transition, clarify before finalizing.

Render both views with local PlantUML when possible. If no renderer is available, deliver source and a readable role or transition table. Do not silently label a flowchart as a UML use case diagram.

## Interaction

- Title each view with an action and the FR/AC IDs. State initial state and final invariant outside the frame. Use one operation per view. Split retry or reconciliation into a referenced view when nesting obscures the result.
- Order lifelines from initiating human through UI, trusted logic and persistence to any external participant. Model logical responsibilities accurately even when they share a process. Name the actor by role. Avoid decorative icons.
- Use solid call arrows, dashed replies, paired activation intervals for active work, short verb phrases and stable terms. Put mutually exclusive guards in an `alt` frame, optional actions in `opt` and actual repetition in `loop`. Match replies to callers. End failed branches without falling into success.
- For writes show authorization, duplicate detection, atomic boundaries and commit before success. Distinguish rollback from a lost acknowledgement. Follow one concrete failed attempt through recovery and verify no second effect. Put guard conditions on the correct side of the trust boundary.
- For Mermaid keep activations crossing multiple branches balanced outside the frame. Use a separate frame for a second scenario. Avoid relying on renderer-specific extensions.

## Logical data model

- Use singular entity names, stable IDs, PK, FK and unique constraints. Indicate nullable relationships and composite uniqueness explicitly in a dictionary. Two independently unique columns do not express one composite key.
- Read every association in both directions, including self-references. A required child FK means one parent per child. A parent may still have zero children. Decide whether an association is identifying and explain the convention. Use `||` for exactly one, `o|` or `|o` for zero or one, `o{` for zero or many and `|{` for one or many on the right. Mirror symbols at the left.
- Trace every FK to exactly one relationship and every persisted field to a requirement. State units, derived balances, deletion and retention rules. Never imply a total is stored if it is calculated. Split dense domains into labeled views with shared key names.

## Delivery check

Render locally where available. Inspect at the intended reading width. Check for clipped guards, overlapping arrows, crossed labels, unreadable keys, detached endpoints and ambiguous self-links. Use a neutral background, dark text and a restrained accent. Prefer vector output and a full-size view. For the use case overview expand the single canvas. For other views split by scenario before shrinking text. Re-render after edits. If rendering or visual inspection is unavailable, state exactly which check remains.

For draw.io deliver editable shapes and connectors when requested. A single embedded SVG does not support editing individual elements. Keep Mermaid source alongside exported views. Never upload project data to a public renderer without approval.

References: [OMG UML 2.5.1, clause 17](https://www.omg.org/spec/UML/2.5.1), [Mermaid sequences](https://mermaid.js.org/syntax/sequenceDiagram.html), [Mermaid ER notation](https://mermaid.js.org/syntax/entityRelationshipDiagram.html), [draw.io Mermaid image editing](https://www.drawio.com/docs/manual/mermaid/mermaid-image/).
