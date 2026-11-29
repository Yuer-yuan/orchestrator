# Systems-paper visual system

## Contents

- [Core visual character](#core-visual-character)
- [No-outer-frame rule](#no-outer-frame-rule)
- [Anti-PPT composition](#anti-ppt-composition)
- [Whole-paper consistency contract](#whole-paper-consistency-contract)
- [Semantic encoding discipline](#semantic-encoding-discipline)
- [Composition and compactness](#composition-and-compactness)
- [Typography](#typography)
- [Stroke and arrow vocabulary](#stroke-and-arrow-vocabulary)
- [Default restrained palette](#default-restrained-palette)

## Core visual character

- Optimize for technical comprehension at final PDF scale.
- Use compact, flat vector schematics on white or very light-gray
  backgrounds with thin dark strokes and minimal decoration.
- Build one dominant silhouette around the contribution. Use narrow gutters,
  tight padding, aligned guides, and purposeful whitespace.
- Establish hierarchy through topology, containment, placement, stroke, and
  scale before color.
- Use short noun phrases in the figure and move explanations to the caption.
- Use technical primitives whose geometry carries meaning: state nodes,
  persistent-record strips, resource tiles, queue bands, memory cells,
  timelines, lifelines, tensor grids, board glyphs, and open graph topology.
- Keep the figure understandable in grayscale and under common color-vision
  deficiencies.

## No-outer-frame rule

Default every paper figure to no canvas-wide outer border. Do not place the
entire composition inside a rounded rectangle, slide card, or decorative
container.

Use an internal border only when it denotes a real semantic object:

- a system or trust boundary;
- a persistent record or table;
- a resource pool, queue, or memory object;
- a grouped state or protocol phase.

Prefer alignment, whitespace, a light divider, or a shared baseline for purely
visual grouping. The strongest visible border must belong to a real paper
concept, not the image canvas.

## Anti-PPT composition

Reject:

- equal-width numbered cards;
- large title banners that repeat the caption;
- one icon and one sentence per box;
- generic left-to-right stage pipelines;
- identical rounded rectangles for modules, devices, states, and records;
- excessive symmetry that hides causal importance;
- shadows, gradients, glossy fills, 3D, mascots, stock icons, and product UI;
- a wide canvas with sparse content centered in the middle;
- a panel that ends early and leaves an unused half, corner, or side strip.

Prefer asymmetric but balanced composition. Give the contribution the largest
or most distinctive region and keep the existing substrate quieter. Let
semantic geometry—not a presentation grid—determine alignment.

## Whole-paper consistency contract

Freeze these tokens before the first figure and reuse them:

| Token | Contract |
|---|---|
| Type | one font family; at most title, label, annotation levels |
| Case | one sentence/title-case policy |
| Stroke | major component, internal subdivision, and guide weights |
| Arrows | one meaning each for solid, dashed, dotted, and double-headed |
| Corners | one small radius for state/component boxes; square for records/resources when useful |
| Panel label | one `(a)` style and position |
| Legend | compact inline row, same symbols and order |
| Density | stable final-size label scale and gutter |
| Frame | no outermost frame |

Use the accepted anchor's font, stroke, shape and color tokens for later
vector figures and any optional image-model drafts.

## Semantic encoding discipline

Assign one meaning per visual channel. Do not overload fill color.

- Use stable paper-wide colors for recurring semantic roles.
- If device/vendor identity matters, encode it with color **and** a redundant
  non-color channel such as outline pattern, shape, or internal board geometry.
- Encode verified/rejected, active/revoked, or safe/unsafe state separately
  from identity—typically with status fill, border treatment, or explicit
  labels.
- Keep device identity stable across architecture, mechanism, and evaluation
  schematics.
- Use `…` after examples when a fleet, backend set, graph, or resource list is
  non-exhaustive.
- Add a compact legend when an encoding is not self-evident from adjacent
  labels. Do not put the legend in a large framed card.
- Never use generated vendor logos or decorative GPU icons.

Derive independent boundaries from ownership, causal independence, update
authority and addressability; use claim salience separately for emphasis.
Dock a configuration payload or key to its consumer when it is subordinate,
but keep an independently owned provider service or state visible as a peer.
An estimate or empirical statistic is not automatically a success/validity
state. Apply status accents only when the paper defines that state.
Use [contracts.md](contracts.md) to record these distinctions.

For computation/model graphs, use a faithful open DAG. Show input/output,
branching, fan-in, skip edges, and optional ellipses where they matter. Avoid
arbitrary closed rings, four-node squares, or uniformly spaced circles that
misrepresent connectivity.

## Composition and compactness

- Center architecture figures on the new state/control mechanism between
  workload inputs and execution substrate; keep feedback in the same loop.
- Use a compact multi-panel layout only when panels make distinct reasoning
  steps. Allocate area by semantic importance, not equal fractions.
- Align repeated resource cells and state rows to shared guides.
- Route long arrows along group boundaries and keep one dominant reading
  direction.
- Remove repeated figure-level titles.
- Keep margins narrow but safe and gutters uniform.
- Inspect four edges, four corners and spaces between groups. A large
  unexplained empty strip is a reason to reconsider placement; meaningful
  separation for ownership or independent paths is not a defect.
- Do not use bounding-box occupancy as proof of compactness: a perimeter
  connector can enclose mostly empty space. Compare printed height at a fixed
  column width and readable type size. See [compact-layout.md](compact-layout.md).

## Typography

- Harmonize with the paper: neutral sans serif for dense schematics or a
  restrained serif compatible with LaTeX.
- Use at most three text levels: region heading, component label, annotation.
- Avoid all caps except brief protocol states.
- Follow venue requirements; otherwise target ordinary labels at 8–9 pt at
  final placement, with smaller exceptions reviewed and reported.
- Avoid paragraph prose, repeated caption sentences, and overly long arrow
  labels.

## Stroke and arrow vocabulary

- Major semantic boundary/component: medium dark stroke.
- Internal subdivision, guide, or secondary connector: light stroke.
- Solid arrow: primary data/control transition.
- Dashed arrow: choose exactly one paper-wide meaning, such as asynchronous
  feedback, optional path, or logical dependency.
- Dotted/dash-dot line: use only when the figure contract defines it.
- Put arrowheads only at semantic destinations.
- Use double-headed arrows only for genuinely bidirectional semantics.

## Default restrained palette

Use as starting points and adapt to the paper's accepted anchor:

| Role | Fill | Stroke/text | Meaning |
|---|---|---|---|
| Neutral substrate | `#F5F6F7` | `#30343B` | Existing system |
| Persistent state / primary structure | `#DCEAF7` | `#315B7D` | Shared state, main structure |
| Active / valid | `#DDEFE6` | `#356B52` | Valid state or successful outcome |
| Novel mechanism / selected decision | `#F6E3C5` | `#9A5A16` | Contribution or chosen action |
| Model / auxiliary path | `#E7E0F3` | `#655080` | Prediction or auxiliary mechanism |
| Unsafe / rejected / revoked | `#F7D7D5` | `#A23A35` | Exceptional state only |

Do not use every color. Most figures need neutral plus one or two accents.
When device identity also uses color, rely on redundant shape/line encoding
and keep status colors visually dominant and unambiguous.
