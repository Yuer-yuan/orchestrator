# Figure validation checklist

Apply these gates to the requested scope. A preview may be incomplete; report
its actual status instead of claiming completed paper integration.

## Contents

- [Editable source and vector export](#editable-source-and-vector-export)
- [1. Semantic pass](#1-semantic-pass)
- [2. Encoding pass](#2-encoding-pass)
- [3. Visual and anti-PPT pass](#3-visual-and-anti-ppt-pass)
- [4. Compactness and whitespace pass](#4-compactness-and-whitespace-pass)
- [5. Whole-paper consistency pass](#5-whole-paper-consistency-pass)
- [6. Compiled-paper pass](#6-compiled-paper-pass)

## Editable source and vector export

- Are labels live editable text, with separately addressable shapes and connectors?
- Is the diagram native to the declared source format, rather than a full-page image wrapper or auto-traced raster contours?
- Does the source parse and reopen in its intended editor when available? A parser check alone is not an editor round-trip test.
- Does the PDF contain vector paths and selectable labels, with intentional raster insets identified?
- Are source IDs unique and required labels present? Run `scripts/audit_vector_figure.py` for structural evidence, not semantic approval.
- Is the PDF exported from the authoritative source? Have font substitutions or source/export drift been checked? If an optional raster preview is generated, does it come from that same source or PDF?

## 1. Semantic pass

- Does the central claim become visible within three seconds?
- Does every object correspond to a defined paper concept?
- Are system boundary, ownership, grouping, multiplicity, and existing
  substrate accurate?
- Does every arrow have the correct source, destination, direction, event, and
  relationship type?
- Are labels exact, unique where required, and free of generated gibberish?
- Did an edit silently add or remove nodes, cards, arrowheads, states, or
  mechanisms?
- Does an architecture show one complete
  input--state--decision--execution--feedback loop?
- Does a mechanism figure show the concrete consequence or invariant it
  claims?
- Is a computation graph a faithful open DAG rather than an arbitrary closed
  ring or square?
- Do non-exhaustive sets use an ellipsis?
- Do boundary and attachment choices follow ownership and update authority,
  independently of visual prominence?
- Does every illustrative glyph have a paper-defined meaning, without
  implying unsupported item-level decisions, fixed counts or ordering?
- For aggregate statistics, are type, unit, aggregation window and
  conditioning variables consistent with the paper when specified?

## 2. Encoding pass

- Does each color, shape, border, line pattern, and arrow style have exactly one
  meaning within the figure?
- Are independent dimensions encoded independently?
- If device/backend identity matters, is it encoded by color plus a redundant
  non-color channel?
- Is verification/selection/rejection state separate from device identity?
- Are recurring entities encoded the same way as in the anchor and other paper
  figures?
- Is a compact legend present when the encodings are not self-evident?
- Does the figure remain interpretable in grayscale?
- Are there no generated vendor logos or decorative hardware icons?

## 3. Visual and anti-PPT pass

- Is it an academic technical figure rather than a slide, product flowchart,
  dashboard, or poster?
- Does every panel label remain wholly inside its own panel, with the separator
  placed after the preceding label rather than through or above it?
- Is there **no outermost frame** around the canvas?
- Does every internal border represent a real semantic boundary, record,
  resource, state, or group?
- Are semantically different objects represented by appropriate technical
  primitives rather than identical rounded cards?
- Is the novelty prominent without overpowering the existing substrate?
- Does the topology create hierarchy, rather than an equal-width numbered
  pipeline?
- Are title bands, icon-plus-sentence cards, shadows, gradients, 3D, and
  decorative connectors absent?
- Are crossings, clipping, alignment, arrowheads, and padding controlled?
- Do fan-out paths retain each required destination? Do aligned rows preserve
  many-to-one relationships, and do shared visual trunks avoid implying an
  unsupported runtime bus?
- Do equal-role modules share dimensions and centerlines, do corresponding
  cells align by column, and do parallel lanes share boundaries and row
  baselines?
- Are colors restrained and compatible with the paper-wide palette?
- Are exceptional paths indicated without visually overpowering the figure's
  primary mechanism?

## 4. Compactness and whitespace pass

- Are all four outer margins narrow, safe, and visually balanced?
- Is every corner occupied by content or justified semantic separation?
- Does every panel use its area instead of ending early?
- Have large unexplained gaps been repaired through placement and routing,
  without sacrificing meaningful separation or hiding dependencies?
- Is the interior compact, not merely enclosed by a large perimeter arrow?
- At a fixed column width, what are the printed height and minimum font size?
  Compare against the previous figure when compactness is requested.
- Are panel proportions based on semantic load rather than equal fractions?
- Are legends integrated compactly instead of placed in a large card?
- Has internal layout been repaired before any uniform outer-margin crop?

Inspect the vector rendering at actual column size as well as zoomed in.
Target ordinary labels around 8–9 pt unless venue requirements differ;
identify and review smaller exceptions. See [compact-layout.md](compact-layout.md).

## 5. Whole-paper consistency pass

Compare with the accepted anchor and at least one neighboring paper figure:

- same font family, case policy, and minimum final label size;
- same stroke hierarchy and arrow meanings;
- same semantic colors and recurring entity glyphs;
- same corner-radius policy;
- same panel-label and legend placement;
- comparable information density at single/double-column scale;
- no figure-specific decorative style.

If a new figure needs an exception, state the semantic reason. Do not make an
exception merely because a generation looks attractive.

## 6. Compiled-paper pass

- Is the intended `\columnwidth` or `\textwidth` placement correct?
- Are the smallest labels readable on the rendered PDF page?
- Does the caption state the claim rather than repeat every label?
- Does the float fit without forcing unnecessary double-column width?
- Does the page contain a large blank region?
  - If the blank is inside the figure, rebalance native geometry before trimming margins.
  - If the blank is outside the figure, inspect float placement, list glue,
    paragraph spacing, and column balancing; repair LaTeX only when integration or layout changes are in scope.
- Are cross-references resolved and the build free of new errors?
- Is the source image crisp and cropped only at uniform outer margins?
- At actual size, do the claim, novelty, reading order, heterogeneity, and
  feedback remain visible?

An integrated figure requires a passing rendered paper page. For preview-only
work without manuscript access, state that the paper gate remains unverified.
