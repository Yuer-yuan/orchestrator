# Figure contracts

Use these compact records to keep reasoning explicit without loading paper
details into a production prompt too early. Use only the records needed by
the requested scope.

## Contents

- [Paper-wide figure program](#paper-wide-figure-program)
- [Figure brief](#figure-brief)
- [Visual-system contract](#visual-system-contract)
- [Encoding ledger](#encoding-ledger)
- [Edit invariant ledger](#edit-invariant-ledger)
- [Completion record](#completion-record)

## Paper-wide figure program

Create this table before designing a set. Give each row one distinct job.

| ID | Claim earned | Figure job | Grammar | Width | Paper evidence | Reused tokens/entities | Status |
|---|---|---|---|---|---|---|---|
| Fig. X | One falsifiable sentence | Architecture / mechanism / evidence | Cutaway / timeline / etc. | `columnwidth` / `textwidth` | Sections, equations, measurements | Anchor tokens and recurring entities | Proposed / accepted |

Delete a row when its claim repeats prose, a table, or another figure. Merge
rows only when the combined panels form one causal argument and remain
readable at final size.

## Figure brief

```text
Figure ID and role:
Reader's three-second claim:
Why the claim earns figure space:
Target placement: [columnwidth | textwidth], width/height in points:
Authoritative editable source and exporter:
Minimum printed label size:
Semantic authority: [paper text/caption + confirmed target version -> reconciled source figure]
Style authority: [anchor/reference that supplies compatible visual tokens]

Paper evidence:
- [section/caption/artifact] supports [object or relationship]

System boundary:
Existing substrate:
Novel mechanism or state:
Inputs:
Outputs:
Ownership/control:
Feedback:

Objects and exact counts:
Edges, direction, interaction mode, and relationship type:
Required branches/fan-in/skip paths:
Independent-boundary basis: [ownership | causal independence | update authority | independent addressability]
Visual-emphasis basis: [claim salience | context/substrate role]
Common rank patterns, when applicable: [peer | nested | conditioning metadata | field | status]
Macro-edge inventory, meanings, and priorities:
Micro-edge policy: [required visible edges | relationships encoded spatially]
Meaning of every claim-bearing glyph or mini-example; neutral guides:
Assumptions that the illustration must not imply:
Aggregate/statistical field semantics, when applicable: [type | unit | aggregation window | conditioning variables | uncertainty]
Exact text whitelist:
Known contradictions or uncertainty:

Grammar selected and why:
Visual center:
Reading order:
Objects intentionally omitted:
```

Resolve paper evidence and accepted user corrections before drawing when a
contradiction changes ownership, count, topology or arrow direction. Ask only
when the necessary semantic choice remains unresolved.

## Visual-system contract

Freeze this once for a paper. Revise it when user direction, semantics,
readability or venue constraints warrant a change; propagate shared tokens.

```text
Anchor figure:
Font family:
Case policy:
Text levels and minimum final size:
Major/internal/guide stroke weights:
Solid arrow meaning:
Dashed arrow meaning:
Other line meanings:
Corner policy by semantic class:
Stable semantic colors:
Recurring shapes/glyphs:
Panel-label format and position:
Legend format:
Single-column width/height budget:
Double-column width/height budget, if needed:
Printed type and geometry comparison basis:
Outermost frame: forbidden
Documented exceptions:
```

## Encoding ledger

Assign one semantic dimension to each channel. Do not use one channel twice.

| Dimension | Meaning | Primary channel | Redundant channel | Legend entry |
|---|---|---|---|---|
| Semantic role | Existing / state / mechanism | Fill or stroke color | Region placement | Optional |
| Entity identity | Device/backend/actor | Shape or glyph | Color or line pattern | Often needed |
| State/outcome | Active/rejected/selected | Fill, border, or status label | Explicit text | Often needed |
| Relationship | Data/control/feedback/optional | Line style and arrowhead | Short edge label | When ambiguous |
| Multiplicity | Exact/open set | Repetition/count | `…` for open set | Rarely |
| Semantic rank | Paper-defined independence/ownership/salience | Module, containment, docked tab, row, or accent | Scale and placement | Rarely |

Check specifically that vendor/device identity does not also mean
verified/rejected status. Keep metadata visually subordinate when the paper
defines it as scoped conditioning; allow independent services or state to have
peer rank when evidence supports that role. Scope status color to a border,
strip, or field unless status is the object's primary identity. Verify that
critical distinctions survive grayscale.

## Edit invariant ledger

Use one row per meaningful revision. For optional image-model edits, keep
each request bounded to one correction.

| Revision | Single correction | Must preserve | Post-edit condition | Whole-figure recheck |
|---|---|---|---|---|
| rN | One exact defect | Labels, counts, edges, colors, geometry | One observable result | Pass / reject |

Reject the revision when any preserved element drifts. Continue from the last
accepted source or draft, not from the rejected edit.

## Completion record

```text
Accepted claim:
Figure role:
Authoritative editable source:
Vector PDF (default preview):
Optional raster output: [none | requested format and reason]
Target width and printed height:
Minimum printed font size:
Editable/vector pass: [pass | fail | N/A — reason]
Semantic pass: [pass | fail | N/A — reason]
Visual pass: [pass | fail | N/A — reason]
Consistency pass: [pass | fail | N/A — no anchor/neighbor]
Compiled-paper pass: [pass | fail | N/A — no integration requested]
PDF page inspected: [page | N/A — reason]
Uniform-margin crop performed: [no | yes, parameters]
Remaining uncertainty:
```

Use `N/A` only when the selected mode lacks the relevant artifact or evidence.
Do not mark the record complete when no containing PDF page was rendered and
inspected for a request that includes paper integration.
