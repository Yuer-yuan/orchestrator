# Optional image-model composition prompt

Use this template for raster composition exploration, not as a requirement
for vector authoring. Native-source production follows
[editable-production.md](editable-production.md). Skip image generation when
the existing vector source and requested changes already define the layout.

Use `gpt-image2.5` for these generation and image-edit templates unless the
user requests another model. Select it through the supported tool's model
setting when available; putting its name in this prompt does not configure
the backend. Follow the model-selection and fallback rules in
[SKILL.md](../SKILL.md).

Prepare the figure contract and encoding ledger before filling this prompt.

```text
Use case: scientific-educational
Asset type: [compact single-column | double-column] [architecture | mechanism | lifecycle | timeline | topology] figure for a computer-systems paper
Final placement: [columnwidth | textwidth], target aspect ratio [x:y]

Accepted visual system: use [anchor/reference path] only for typography, stroke hierarchy, palette, arrow vocabulary, corner radius, panel labels, legend format, and density. Reuse its visual grammar, not its labels, mechanism, logos, or exact geometry.

Primary claim: the reader must understand within three seconds that [one sentence].
Novel mechanism/state: [paper contribution].
Existing substrate: [existing system].

Whole-figure narrative:
- First visual focus: [visual center].
- Reading order: [region -> region -> region].
- Complete causal/control loop: [input -> state -> decision -> action -> feedback].
- Secondary details: [items], kept visibly subordinate.

Composition:
- [exact semantic regions, nesting, topology, and approximate width/height proportions].
- Use [state nodes / persistent-record strips / resource tiles / timelines / open DAG / lifelines / queues] because their geometry expresses the mechanism.
- Use narrow safe margins, uniform small gutters, disciplined guides, and high readable information density.
- Keep each panel's semantic content spread across its usable area; preserve meaningful separation and repair unexplained empty strips.
- Do not distribute modules uniformly or force semantically different objects into identical rectangles.
- No outermost frame around the canvas. Internal borders are allowed only for real system boundaries, state records, resources, or groups.

Functional arrows:
- [source] -> [destination]: “[edge label]”; [solid/dashed meaning].

Encoding ledger:
- semantic role: [fill/stroke mapping].
- device/entity identity: [color + redundant shape/outline/internal glyph].
- state/outcome: [independent fill/border/label mapping].
- relationship types: [solid/dashed/dotted meanings].
- non-exhaustive sets: show trailing “…” after [set].
- legend: [none because labels suffice | compact unframed inline legend with exact entries].

Required visual objects: [exact objects, counts, branches, fan-in, skip edges, rows, tiles, equations].

Text whitelist (verbatim; add no other text):
“...”, “...”

Style: publication-ready academic systems schematic; crisp flat vector-like appearance; thin dark strokes; restrained pale semantic colors; readable in grayscale; typography and label scale matching the anchor.

Hard anti-PPT constraints:
- no equal-width numbered cards;
- no large title banner repeating the caption;
- no generic icon-plus-sentence modules;
- no generic left-to-right product pipeline;
- no shadows, gradients, glossy cards, 3D, dashboard styling, logos, or watermarks;
- no decorative outer border;
- no large dead zones or half-empty panels.

Invariants: [exact labels, counts, grouping, ownership, arrow directions, topology, and mechanisms that must not drift].

Production stage: this image is a raster composition draft. The accepted topology will be authored as native editable vector objects, with live labels and explicit connectors. Do not claim this generated image is the final vector deliverable.
```

## Contents

- [Computation-graph addendum](#computation-graph-addendum)
- [Heterogeneous-device addendum](#heterogeneous-device-addendum)
- [Surgical image-edit template](#surgical-image-edit-template)

## Computation-graph addendum

Include when drawing a model graph:

```text
Render the model as an open directed acyclic graph with explicit input and
output, visible branch and fan-in, and the exact skip edges listed above. Use
an ellipsis for omitted layers. Do not create a closed ring, square, or
uniform circle layout.
```

## Heterogeneous-device addendum

Include when devices/backends are central:

```text
Device identity and verification/selection outcome are independent semantic
dimensions. Give each device identity a stable color plus a redundant
shape/outline/internal-board pattern. Show verified/rejected/selected status
with a separate fill, border, or status row. End representative candidates
with an ellipsis. Do not use GPU-brand logos and do not let a device color
imply a status.
```

## Surgical image-edit template

```text
Make one surgical image edit only: [precise correction].
Preserve exactly: [semantic and layout invariants].
Do not change: [all other labels, arrows, objects, counts, colors, geometry,
panel proportions, and no-outer-frame rule].
After the edit, [explicit direction/count/alignment/occupancy condition] must
hold.
```

Use a full regeneration instead of surgical editing when the composition
grammar, visual center, panel proportions, or anti-PPT gate is wrong.

When repeated image edits alter unrelated connections, stop line repair in
the raster draft. Resolve the verified topology in the vector source and
validate its endpoints, rendering and final paper width.
