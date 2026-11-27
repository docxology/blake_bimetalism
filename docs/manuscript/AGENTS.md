---
description: Architectural specifications for the Blake Bimetallism manuscript parsing layer
---

# 🤖 AGENTS.md - Manuscript Subsystem

## 🎯 Subsystem Overview

The `docs/manuscript/` directory operates entirely on a Zero-Mock textual standard. It is strictly passive storage that is scraped, collated, and rendered by the `template/infrastructure/` layer.

## 🏗️ Technical Constraints

1. **Pandoc Compliance**: All markdown must be 100% compliant with Github-Flavored Markdown AND Pandoc extensions (namely `{#id}` header anchors, and `[@citation]` syntaxes).
2. **Auto-Numbering**: Section numbers are assigned at render time by `--number-sections`; filename prefixes like `00_` and `01_` are ordering cues only and do not define the rendered numbering.
3. **Equation Blocks**: Formal mathematical models (such as Bimetallic Arbitrage $M - c < R < M + c$) must be bracketed securely within `\begin{equation} \label{eq:example} ... \end{equation}` blocks for the pdflatex engine.
4. **Configuration Pipeline**: `config.yaml` is the source of truth for manuscript metadata, layout geometry, review toggles, and test gating; any layout change (for example `margin=1in`) must flow through the repository YAML parser.

## Discovery and cross-references

- **File inclusion**: `discover_manuscript_files()` in `infrastructure/rendering/manuscript_discovery.py` includes every non-excluded `*.md` in this directory, excludes `AGENTS.md`, `README.md`, `references.bib`, `preamble.md`, `config.yaml`, and `config.yaml.example`, then orders files as the abstract (`00_*.md`), main sections (`01_*.md` through `09_*.md`), supplemental sections (`S01_*.md` and similar), glossary (`98_*.md`), other markdown, and references (`99_*.md` last). Any local `*.tex` files are appended after the markdown list for direct compilation.
- **Internal links**: Prefer intra-manuscript anchors `[visible text](#sec-example)` matching a header `{#sec-example}` in any section file; avoid `other_section.md#slug` unless the slug matches a defined `{#id}` (combined output resolves `#sec-*` globally).
