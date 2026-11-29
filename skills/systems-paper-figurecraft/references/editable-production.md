# Editable vector production

## Choose one authoritative source

Use the user's editor when specified. Otherwise prefer the existing figure
source and its exporter. For a new figure, live-text SVG is a practical
portable default. Native draw.io XML offers convenient GUI editing; TikZ
suits a TeX-centered workflow. Use PPTX only when that is the intended editor.
Do not generate every format by default.

The source must expose individual semantic objects and labels:

- **SVG:** live `<text>`/`<tspan>`, native paths and shapes, stable IDs, logical
  groups. No full-canvas `<image>` or hidden HTML screenshot.
- **draw.io:** native cells with editable labels and source/target-connected
  edges. A pasted SVG/PNG inside one cell is not a native reconstruction.
- **TikZ:** named nodes/coordinates and editable labels/paths; include the
  compilable source and its dependencies or build command.
- **PPTX:** native text/shapes/connectors; no slide-sized image replacement.

Use a shared layout specification or one source exporter for PDF and any
optional raster rendering when practical. Avoid hand-maintaining independent
geometries that drift.
Document which source is authoritative if both a generator and editable
export are delivered; regeneration may overwrite direct edits to the export.

## Raster concepts and reference images

An image-model draft can suggest composition, but the paper and accepted
semantic contract determine topology. Rebuild records, labels, resources
and connectors as native objects. Do not trace noisy raster borders or turn
text into hundreds of contour paths. Do not copy a generated arrow error
merely to match the reference image.

An intentional photograph, heatmap, or raster inset can coexist with vector
annotations. State that exception and its role. A wholly schematic figure
normally has no raster content. A PDF containing an embedded PNG is not a
vector export of the architecture.

## Precision and editing

- Use named nodes, ports and connectors; keep an edge inventory with relation
  type and source/target IDs. Do not identify a connection only by color.
- Avoid lines through unrelated nodes; use explicit junction dots only for
  real fan-in/fan-out. A crossing is not a junction.
- Keep control metadata separate from data delivery and telemetry. Endpoint
  errors remain scientific errors even when the figure looks polished.
- Use font metrics for text fit and calculate the final-paper font size.
  Preserve live text in source and selectable text in PDF; embed fonts in PDF
  when supported. Report substitutions and recheck widths.
- Keep revision artifacts separate from accepted paper figures until the
  requested integration step. Reopen the source in the intended editor when
  available and confirm a label and a connector can be edited separately.
  XML parsing alone does not prove editor round-trip fidelity.

## Export and evidence

Export vector PDF from the native source and use it directly for preview.
If a visual inspection tool needs a raster image, render a temporary image
from that same PDF or source. Deliver PNG only when the user requests it or
a specific viewer limitation requires it. Check labels, vector content and
fonts in the PDF. At final placement,
`font_final = font_in_export * column_width / export_page_width` for an
ordinary uniformly scaled figure. Apply additional TeX scaling if present.

Run the lightweight audit for SVG/PDF delivery:

```bash
python scripts/audit_vector_figure.py \
  --svg figure.svg --pdf figure.pdf \
  --column-width-pt 240 --min-font-pt 8 \
  --require-label Scheduler --output audit.json
```

The script uses Python's standard library for SVG and requires PyMuPDF only
when a PDF is supplied. Resolve dependencies through the available workspace
runtime; do not assume an interpreter has them installed.

It detects missing live text, duplicate IDs, raster image elements, missing
required text, empty PDF path/text content and too-small PDF fonts at the
specified column width. `--allow-raster-assets` permits an explicitly intended
raster inset; the report still records the count. Outlined text does not pass
as editable labels. The script does **not** establish correct ownership,
meaningful grouping, edge attachment, unobstructed routing, whitespace
quality, editor compatibility, font licensing, or paper integration. Those
require source inspection and rendered/editor evidence.

Deliver the authoritative source, vector PDF, and a concise record of checks
and any remaining limits. The PDF is the default preview; a separate PNG is
optional. Never use a file extension as evidence of editability.
