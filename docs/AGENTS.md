# 🤖 AGENTS.md - `blake_bimetalism/doc/`

## 🎯 Directory Overview

This directory acts as the central Reference Hub for the `blake_bimetalism` manuscript architecture. Any autonomous agents modifying the primary manuscript or root pipeline MUST adhere to the index documented in `./doc/README.md`.

## 🏗️ Architecture Rules

### 1. Parity Between Documentation and Pipeline

- If a new chapter (e.g., `07_conclusion.md` or `S01_supplement.md`) is added to the `docs/manuscript/` directory, it MUST simultaneously be indexed in `docs/README.md`.
- Similarly, if any new Python programmatic charts are added to a module in `src/viz/` (one renderer per module, re-exported through `src/viz/__init__.py` and `src/figures.py`), they MUST be logged under the **The `src/viz/` Programmatic Engine** block here.
- Documentation drift is strictly prohibited under the project's Zero-Mock governance structure.

### 2. Scholarly Verification

- Trace historical claims in the documentation to the manuscript bibliography and historical claim ledger. Keep the illustrative figure inputs separate from historical evidence.
- Never stub or hallucinate historical metadata in this directory. If unsure, query `references.bib`.

### 3. Read-Only Context

- Agents should aggressively read `docs/README.md` to acquire the overall 20-file conceptual mapping before proposing structural edits to the manuscript itself.

### 4. Markdown Rendering & Caption Styling

- **Zero-Warning Pandoc Generation**: For images to properly render as LaTeX/Pandoc figures, the markdown image syntax (`![alt-text](path){#fig-id}`) MUST be placed on a standalone line, entirely isolated by blank lines above and below it.
- **No Hardcoded "Figure" Labels**: Pandoc automatically prefixes "Figure X: " to the caption text at compile time. Never include "Figure N:" inside the markdown `![alt-text]` brackets, or the PDF will double-render the label.

Document each figure's input class, including embedded approximate knots,
reference lines, interpolation and scenarios. Use the runbook in [README.md](README.md)
for stage names and the qualified Template target.
