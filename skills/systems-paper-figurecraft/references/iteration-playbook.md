# Iteration playbook

Use this reference when feedback says a figure is flowchart-like, overly
abstract, not recognizably a systems-paper figure, rigid, loose, cluttered,
semantically ambiguous, or wasteful of paper area.

## Contents

- [Synthetic recovery example](#synthetic-recovery-example)
- [Translate critique into structural repair](#translate-critique-into-structural-repair)
- [Escalate connector failures](#escalate-connector-failures)
- [Audit illustrative micro-examples](#audit-illustrative-micro-examples)
- [Durable rules](#durable-rules)

## Synthetic recovery example

Consider a synthetic storage paper that introduces split-phase checkpointing.
Applications continue writing dirty pages while a background copier moves an
epoch's pages to object storage. A Snapshot Index records copied page ranges;
an epoch barrier permits log truncation only after the index proves the
checkpoint complete.

### Weak first attempt

The first draft uses an equal row:

`applications -> dirty pages -> checkpoint service -> object store`

It is information-complete but argument-poor. Equal stages imply a product
pipeline, hide the ordering invariant, and make the epoch barrier look like an
ordinary processing step.

### Recovery

1. Restate the claim: the Snapshot Index makes background copying compatible
   with crash-consistent epoch completion and safe log truncation.
2. Recenter the composition on the divided Snapshot Index and epoch barrier.
3. Put application writes at the boundary and existing object storage in a
   quiet substrate region.
4. Show dirty-page discovery feeding the copier, copy acknowledgements updating
   the index, and only a complete index opening the log-truncation gate.
5. Use a compact cutaway plus a short lifetime strip that remains
   single-column.
6. Reject the base layout until copy order, barrier direction, incomplete
   state, and completion feedback survive final-size inspection.
7. Fix later defects one at a time with an invariant ledger.
8. Crop only uniform outer whitespace after internal balance is accepted.
9. Compile and inspect the containing page.

## Translate critique into structural repair

Treat user critique as evidence about grammar or semantic hierarchy, not as a
request for cosmetic polish.

| Critique or symptom | Likely diagnosis | Structural response | Do not |
|---|---|---|---|
| “Too much like a flowchart” | Sequential silhouette or equal card grammar | Change to a state, provenance, contract/ledger, resource, topology, or timeline grammar; split panels if the shared canvas creates false order | Recolor the same pipeline |
| “Make it more abstract” | Literal modules dominate | Replace prose cards with structured records, ports, matrices, fields, or meaning-bearing technical glyphs | Jump to clouds, blobs, waves, or decorative curves |
| “This does not look like a systems-paper figure” | Abstraction has become conceptual/ML-like and lost ownership or state | Restore square records, explicit boundaries, resource/state fields, grouped ports, and control outlets | Preserve organic surfaces merely because they look novel |
| “Too rigid” | Macro alignment leaked into identical internal grids | Keep shared baselines/gutters but vary internal primitives by role and use asymmetric semantic weight | Break alignment or add decoration |
| “Too loose; too many arrows” | Semantic rank is unresolved or field-level edges dominate | Inventory and prioritize macro/micro edges; align ports/rows; dock subordinate metadata; use containment or grouped ports for unambiguous relations | Delete claim-critical dependencies blindly |
| “What does this line/symbol mean?” | Decorative or semantically overloaded micro-geometry | Define its paper meaning, replace it with a faithful technical glyph, or remove it | Invent an explanation after generation |
| A small parameter looks like a peer module | Conditioning metadata is visually over-promoted | Dock it as a tag/inset sharing the conditioned mechanism's boundary | Give it a large box, saturated fill, or independent arrow |
| A status/output block has odd color weight | State color is applied to structure rather than status | Reuse the normal structural shell and apply a narrow status accent to the affected field | Flood the whole module with success/failure color |
| Half-empty panel or bottom strip | Internal balance or uniform outer margin issue | Rebalance semantic content first; crop only a uniform external margin afterward | Crop through an internally sparse composition |
| Correct content but unreadable at one column | Too many jobs, labels, or panels | Shorten, split, or remove duplicated explanation | Widen automatically or shrink type |

Move one rung at a time on the abstraction ladder:

`generic cards -> structured systems abstraction -> organic concept art`

The middle is the usual target. A systems figure can be lively through
heterogeneous technical primitives and asymmetric emphasis while retaining
explicit ownership, state, and typed relationships.

## Escalate connector failures

A connector defect can come from ambiguous semantics or crowded geometry.
Use this sequence for native sources and optional image drafts:

1. Verify source, destination, direction and semantic level against the paper.
2. In the native source, correct named ports and connector endpoints; move
   attached labels with the component and inspect the full rendering.
3. If a raster draft repeatedly misroutes other edges, stop image line repair
   and implement the verified topology in native vector objects.
4. When geometry remains crowded, align source/destination rows, shorten
   ports, move labels out of the record or expose the module-level relation.
   A visual aggregation spine must not imply an unsupported runtime bus.
5. Recheck all affected edges at final paper width. Do not hide a required
   dependency to reduce connector count.

Collapsing internal edges is allowed only when containment, attachment, or
aligned fields makes the relationship unambiguous and the reader does not need
the internal dependency to verify the claim.

## Audit illustrative micro-examples

Before accepting chips, token/item sequences, checkmarks, crosses, repeated
tiles, tiny graphs, or status marks, ask:

- What exact paper entity or event does each mark represent?
- Does repetition imply a fixed count or exhaustive set?
- Does a row imply order, causality, or independent trials?
- Do checks/crosses imply per-item independent decisions?
- Does the paper actually define this item-level process, or only an aggregate
  estimate, interval, distribution, or empirical statistic?

When an item-level example asserts more than the paper supports, replace it
with a labeled aggregate field, scale, interval, summary record, or faithful
concrete trace. Visual intuition never overrides mechanism semantics.

For footprint and font calculations, use [compact-layout.md](compact-layout.md).
For live labels, native objects and exports, use
[editable-production.md](editable-production.md).

## Durable rules

- Preserve the semantic source when migrating style; a style reference is a
  token library, not a new topology.
- Palette changes cannot repair a wrong argument grammar.
- Macro alignment does not require uniform internal geometry.
- Give visual prominence in proportion to semantic rank.
- Every claim-bearing glyph and semantic connector must have a paper-grounded
  meaning; mark neutral guides and dividers as non-semantic.
- Stabilize the base layout before local edits.
- Give one image edit one purpose and recheck the entire image afterward.
- Change geometry when connector repairs cascade or remain unstable.
- Judge whitespace inside the figure separately from whitespace on the page.
- Judge readability in the compiled paper.
