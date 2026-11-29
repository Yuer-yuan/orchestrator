# Figure grammars for systems papers

Choose a grammar by the reader question. Geometry must expose the argument;
do not begin from a list of modules.

## Contents

- [Quick selection](#quick-selection)
- [Architecture and planes](#architecture-and-planes)
- [Flow and protocol](#flow-and-protocol)
- [Fields, provenance, and contracts](#fields-provenance-and-contracts)
- [State and heterogeneity](#state-and-heterogeneity)
- [Scheduling, resources, and search](#scheduling-resources-and-search)
- [Comparison, testbed, and multi-panel figures](#comparison-testbed-and-multi-panel-figures)

## Quick selection

| Reader question | Primary grammar | Required evidence | Common false grammar |
|---|---|---|---|
| Where does the contribution sit and what does it control? | Boundary/cutaway architecture | Input-state-decision-execution-feedback loop | Equal-stage pipeline |
| What is off-path versus on-path? | Control-plane/data-plane split | Policy, enforcement, telemetry | Layer-cake platform stack |
| How does an object move or transform? | Directed open topology | Payload/event labels, real branches | Decorative arrows |
| Who acts when? | Protocol timeline | Lifelines, messages, wait/execute intervals | Unordered box graph |
| Which states and transitions are legal? | State graph/lifetime bands | Event-labeled transitions | Closed decorative cycle |
| Which inputs determine which estimates or fields? | Field-provenance map | Source-to-field dependencies and conditioning | Predictor-to-output arrow spaghetti |
| How do multiple defined inputs instantiate one structured record? | Parameterized contract/ledger | Input ports, record fields, derived outputs | Sequential process cards |
| Why does one decision win? | Concrete schedule/allocation example | Workload, candidates, outcome | Abstract component inventory |
| Where does capacity or latency arise? | Occupancy/critical-path schematic | Capacity, overlap, dependency | Fabricated numeric chart |
| What is pruned, ranked, or committed? | Tree/lattice/candidate matrix | Explored and terminal states | Pseudocode in boxes |

## Architecture and planes

### Boundary or cutaway architecture

Use a few semantic layers or internal boundaries, with external actors at the
perimeter. Make the novel state/control mechanism the visual center. Trace a
complete input-to-feedback loop and keep existing substrate quieter.

An internal frame must denote a real system, trust, ownership, or persistence
boundary. Never frame the full canvas decoratively. Do not imply sequence
merely by placing components left to right.

### Control plane / data plane

Separate planes spatially. Give policy/control and request/data movement
different defined arrow styles. Show telemetry without creating an unreadable
circular web. Make clear where decisions leave the critical path and where
they are enforced.

## Flow and protocol

### Request, data, or dependency flow

Use directed topology only when order or transformation is the contribution.
Label important edges with payloads or events. Preserve real branches, fan-in,
skip paths, and feedback. Use an ellipsis when nodes or layers are omitted.

For computation graphs, render a faithful open DAG with explicit input and
output. Never substitute a ring, square, or uniformly spaced circle layout
for a branching graph.

### Distributed protocol timeline

Align participant lifelines and keep time in one direction. Draw messages
between participants and use restrained intervals for waiting, overlap, or
execution. Foreground the decisive order, race, or stall; subordinate
implementation messages that do not affect the claim.

## Fields, provenance, and contracts

### Field-provenance map

Use when structured features feed heterogeneous estimators, transforms, or
derived fields. Draw one source record, a compact asymmetric computation
region, and a structured destination record. Vary the internal primitive by
role—chips, vector cells, small distributions, state rows, or a mini-DAG—only
when each primitive has a defined paper meaning.

Avoid one long connector per source/field pair when those lines create more
visual work than semantic value. Align sources and destinations, use short
grouped ports or a labeled visual aggregation spine, or expose only the
module-level dependency when the internal mapping is not part of the claim.
Use an aggregation spine only when it cannot be mistaken for a runtime
communication bus. Never hide a dependency that the claim requires the reader
to verify. Choose this grammar over a contract or ledger when the reader must
verify which sources determine which individual fields.

### Parameterized contract or ledger

Use when multiple paper-defined inputs instantiate a structured record consumed
downstream. Make the contract or field ledger the visual center. Represent
independent inputs as ports or tabs, derived quantities as aligned record rows,
and a downstream consumer as a separate destination only when the handoff
matters.

When a configuration payload, key, handle, or metadata tuple is semantically
subordinate, represent it as a small docked tag sharing the boundary of the
mechanism it conditions. Do not confuse that payload with a provider service
or shared state that has independent ownership, addressability, or update
authority; use the grammar appropriate to that peer role instead. Represent
validity or calibration with a narrow accent, border, or field treatment
rather than flooding the whole structural shell with status color.

Choose this grammar over a field-provenance map when the claim is that multiple
defined inputs instantiate one structured record and exact field-by-field
lineage is secondary.

### Calibrate abstraction

Target structured technical abstraction between two failure modes:

- **Too literal/generic:** equal cards, stage pipelines, and one arrow per
  field resemble a business flowchart.
- **Too organic/conceptual:** clouds, waves, blobs, and decorative surfaces
  resemble an ML concept illustration and obscure state ownership.

Prefer records, ports, buses, matrices, fields, resource cells, and compact
meaning-bearing glyphs. Align peer modules at the macro level while allowing
their internal geometry to differ by semantic role.

## State and heterogeneity

### State machine or lifecycle

Use a small state graph or object-lifetime bands. Label transitions with
events or actions. Separate logical validity from physical location when both
matter. Let terminal or exceptional states break symmetry instead of forcing
a rectangular loop.

### Heterogeneous candidate or fleet set

Use a compact repeated set. Encode identity with color plus a non-color
channel such as shape, outline, or internal board geometry. Encode selection,
verification, rejection, or liveness independently. Add `…` for an open set
and a small inline legend when labels do not decode the channels.

Do not use brand logos or product names unless hardware identity is the
experimental variable.

## Scheduling, resources, and search

### Scheduling or allocation example

Show a small realistic instance: jobs or requests, resources, candidate
assignments, the decision, and its resulting schedule. Pair the decision with
a compact Gantt or occupancy view only when the outcome would otherwise remain
abstract.

### Resource, memory, latency, or critical path

Use schematic axes, occupancy bands, capacity lines, or dependency paths.
Clearly distinguish conceptual relationships from measured data and never
fabricate numeric precision. Route the request to a plotting workflow when the
claim depends on actual measurements.

### Algorithm or search space

Use a small tree, beam, lattice, or candidate matrix. Distinguish explored,
rejected, deferred, selected, and committed states. Show why candidates leave
the set; do not reproduce pseudocode as card-shaped steps.

### Claim chain or table replacement

Use a compact causal chain when relationships matter more than lookup. Vary
the technical primitive by semantic role instead of making equal cards.
Connect persistent outputs, evidence, or decisions between stages. Keep prose
in the caption.

## Comparison, testbed, and multi-panel figures

### Baseline/proposed or unsafe/safe comparison

Use matched panels with identical starting conditions. Change only the
relevant decision and expose the causal difference through ordering,
occupancy, topology, or an invariant—not through checkmarks alone.

### Experiment or testbed schematic

Show deployment topology, actor scale, links, workload source, and measurement
points. Keep this separate from conceptual architecture when their boundaries
or components differ.

### Multi-panel money figure

Combine grammars only when panels form one causal argument, such as setup ->
decision -> resource consequence. Give each panel a distinct reasoning step
and allocate area by semantic load rather than equal fractions.

Reserve an internal label band for each panel. Place the separator after the
preceding panel's complete label. Align corresponding lanes, cells, baselines,
and fan-in/fan-out points across panels.

Split the figure when panels merely repeat the same component inventory, when
exact labels cannot survive final placement, or when a shared canvas imposes
a false sequential reading on panels that need different grammars. Separate
figures do not need panel labels or a shared outer grouping.
