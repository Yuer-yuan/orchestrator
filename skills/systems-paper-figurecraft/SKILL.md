---
name: systems-paper-figurecraft
description: Plan, design, redraw, and validate compact editable vector figures and consistent figure sets for computer-systems papers. Use for architecture, scheduling, resource, protocol, lifecycle, and mechanism diagrams, with optional image-model composition exploration and actual-column LaTeX validation. Preserve measured plots rather than reconstructing measurements.
---

# Systems Paper Figurecraft

Turn the paper's argument into a readable architecture or mechanism figure.
Default to **editable vector source + vector PDF**, using the PDF itself for
preview. PNG is optional: generate it only when requested or needed for an
internal visual check or a viewer limitation; do not deliver it by default.
A PNG inside an SVG, PDF, PPTX, or draw.io file is still a raster image, not
an editable diagram.

## 1. Choose scope and production route

- **Critique or plan:** inspect the paper and figure; return a concrete revision contract. Do not generate or edit files merely to answer a question.
- **Preview or redraw:** create a versioned editable figure. Test in an isolated manuscript copy when available.
- **Integrate:** replace the matching figure and relevant caption within the requested scope, then compile and inspect the containing page.
- **Whole-paper program:** assign each figure a distinct argument role and shared visual tokens; preserve accepted measured plots.

Respect a requested editor or source format. Otherwise preserve an existing
native vector source when practical; SVG with live text is a useful default
for new diagrams. Native draw.io, TikZ, or another reproducible vector source
may better fit the user's editor. Read
[editable-production.md](references/editable-production.md) before authoring.

Use image generation **optionally for composition exploration** when a new
visual grammar would benefit, or when requested. Treat its output as a raster
draft, then implement the accepted semantics with native vector objects.
Do not require image generation to rename labels, move components, route
edges, or tighten an existing vector layout.

Use **`gpt-image2.5`** for image generation and image-model edits, including
optional composition drafts, unless the user explicitly requests another
model. Use the supported image tool and select `gpt-image2.5` when its interface
exposes model selection. A model name in prompt text does not select the
backend. If the tool hides model selection, use it only when its documented
backend is `gpt-image2.5`; otherwise report that the requested model cannot be
verified and continue with native vectors when the image step is optional.
Do not silently substitute another model, provider or paid API after a
failure. Retry a failed optional image request once at most before continuing
through the vector route or reporting the specific remaining limitation.

Honor raster-only requests and label that format accurately. A raster draft
that looks vector-like is not an editable source.

## 2. Recover the argument and preserve semantics

Read the relevant motivation, design, implementation, evaluation, figure and
caption. Use [contracts.md](references/contracts.md) for a figure brief, paper-wide
program and encoding ledger when those records help. Write a contract covering:

- the one claim a reader should understand quickly;
- objects, state, inputs, outputs, ownership and system boundaries;
- each meaningful edge's source, destination, direction and interaction;
- multiplicities, aggregation, exclusions and unsupported implications;
- semantic authority versus style-only references;
- paper width, source format and provisional footprint budget.

For architecture, trace `workload -> state -> decision component -> execution
-> feedback`. For a mechanism, expose a concrete consequence or invariant.
Match objects and relationships to paper evidence; resolve contradictory
sources before drawing through them. Preserve paper-defined distinctions,
such as model graphs versus service dependencies, metadata versus training
data, and capacity versus compute activity.

Architecture locates components, state and control. A scheduling figure
explains decision order and outcomes. Do not repeat algorithm steps in an
architecture if a neighboring figure already owns that explanation.

Inspect a supplied reference figure itself. Learn its argument, composition
and styling separately; do not import its mechanisms or topology.

## 3. Freeze the visual contract

Read [visual-system.md](references/visual-system.md) and
[figure-grammars.md](references/figure-grammars.md). Choose a topology,
cutaway, state map, resource diagram or another grammar by the reader's
question, rather than arranging module names into boxes.

Freeze font, final label size, strokes, arrow meanings, semantic colors,
shapes, padding and source/export dimensions. Prefer existing manuscript
tokens. Neutral plus one or two accents usually suffices. Give each visual
channel one meaning, with redundant non-color cues where necessary.

Use technical primitives where geometry carries meaning: queues, records,
plugin slots, execution contexts, resource tiles, cache cells, lifelines and
open graphs. Mark non-exhaustive examples with an ellipsis; do not fabricate
capacities or measured-looking bars.

Reject slide-like layouts: equal generic cards, title banners, decorative
icons, uniform bold type, gradients, shadows, gratuitous layers or arrows.
No canvas-wide outer frame. Internal borders must represent a real component,
state, resource or ownership boundary. Do not add A/B panels or deployment
frames by default; each must answer a distinct question worth its area.

## 4. Design at paper size, then compress geometry

Read [compact-layout.md](references/compact-layout.md). Work in final-size
points or explicitly compute source-to-column scale. Follow venue rules;
otherwise target ordinary labels around 8–9 pt and report smaller exceptions.
Shorten labels or reorganize geometry before reducing type. Do not enlarge
the whole figure merely to rescue dense text.

Set a provisional width and height before drawing. This is an area budget,
not a mandatory aspect ratio. Compare revisions at the same width, caption
and minimum type size. Report height/area change when compactness matters.

Tighten internal layout before trimming outside margins:

1. Merge repeated metadata and boxes without separate behavior.
2. Move verbose explanation to the caption or existing prose.
3. Put communicating objects near actual ports; align peer objects.
4. Reduce long connectors; separate crossings and unrelated attachments.
5. Inspect each row, column and corner for unexplained empty regions.

Preserve separation that expresses ownership or independent paths. Do not
fill whitespace with invented modules, hardware decorations or more text.
Avoid rigid occupancy percentages: a perimeter loop can fill the bounding
box while its interior remains mostly empty. Inspect the composition itself.

## 5. Author and refine native objects

Build from the semantic contract, including when an image draft supplied the
composition. Do not trace raster letters into outlines or embed a full-page
preview as the final diagram. Use stable object IDs and sensible groups;
keep labels, shapes and connectors separate, with explicit ports/endpoints.
Keep the source and exports reproducible.

For optional image exploration, use
[generation-prompts.md](references/generation-prompts.md). Reject a wrong overall
grammar instead of polishing it. Keep image-model edits bounded and recheck
the entire result. If a model repeatedly misroutes an edge, resolve its
geometry in the vector source instead of repeatedly regenerating the line.

When moving a native component, move its ports and labels consistently and
verify actual endpoints. Feedback must originate at the observed resource
and terminate at the correct state/controller, not a nearby cache box.

## 6. Validate before claiming completion

Use [validation.md](references/validation.md):

1. **Semantic:** objects, ownership, counts, ports and edges match the paper; no invented mechanisms or evidence.
2. **Editable/vector:** labels remain text, objects are individually editable, source reopens, and PDF contains vector paths/text. Image wrappers and outlined labels do not satisfy this gate.
3. **Visual/compactness:** hierarchy, actual-size type, internal whitespace, crossings, clipping, clearance and grayscale readability.
4. **Consistency:** compare font, colors, shapes, strokes and density with a neighboring figure; explain intentional exceptions.
5. **Paper:** compile at intended width and inspect caption, float behavior, references, page count and column balance.

For SVG/PDF evidence, run `scripts/audit_vector_figure.py`; see its limits in
[editable-production.md](references/editable-production.md). It does not prove
correct architecture or visual quality. Inspect the source and rendering.

For previews, compile a copy when practical. If access prevents a gate,
report checks performed and remaining uncertainty. Do not call an uncompiled
draft a completed paper integration. Diagnose figure-internal whitespace
separately from TeX float/list/paragraph spacing.

## 7. Deliver within scope

Deliver editable source and vector PDF for an authored figure, with actual
format and validation status. Open or display the PDF directly for preview.
Additional editor formats and user-facing PNG exports are conditional on
user need or a specific viewer limitation. Temporary raster renders used
for internal inspection are not default deliverables. Save versioned
alternatives for previews.
Integrate only the matching figure, caption, description and label when
requested; preserve measured plots, equations, results and unrelated prose.

If a compact figure releases paper space, report that effect. Do not stretch
it, add invisible padding, alter margins or silently rewrite prose to retain
a page count. Balance the manuscript only when in scope. Using this skill
does not itself authorize publishing, syncing or committing.

Read [iteration-playbook.md](references/iteration-playbook.md) when feedback
points to an unclear hierarchy, excessive abstraction or repeated connector
failures. It contains a synthetic example and concrete structural repairs.
