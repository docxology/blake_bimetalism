# 🤖 AGENTS.md - `projects/blake_bimetalism/`

## 🎯 Directory Overview

This directory houses the `blake_bimetalism` research project, a 20-file scholarly manuscript that synthesizes William Blake's mystical-poetic critique of atomistic materialism with macroeconomic monetary history. The project traces a 500-year arc—from the 1558 Elizabethan debasement through the 1971 Nixon Shock to the 2026 American "Monetary Federalism" movement—reading structural Bimetallism (Gresham's Law, Newtonian ratios) alongside Blake's cosmology of Urizen (centralized abstraction) and Orc (tangible, earthly rebellion).

This project strictly adheres to the repository's **Two-Layer Architecture**, **Thin Orchestrator Pattern**, and **Zero-Mock Policy**. The historical account and the illustrative models have separate evidence requirements.

## 🏗️ Architecture Rules

### 1. Two-Layer Architecture Compliance
- **Generic Tools**: Do not write project-agnostic build/render code here. Rely exclusively on root `/infrastructure/`.
- **Domain Logic**: All business logic (quantitative mathematical analysis, topological Gresham's Law rendering) lives in `/src/` and its highly specialized `/src/viz/` programmatic engine.
- **Test Suite**: Located in `/tests/`, exercising the arithmetic, figure and output contracts with real functions and files.
- **Workflow Orchestration**: Lives in `/scripts/`, driving domain tasks before the pinned Template renderer consumes the prepared artifacts.

### 2. Thin Orchestrators (`scripts/`)
- Scripts (e.g., `scripts/analyze.py`, `scripts/generate_figures.py`) MUST NOT contain business logic.
- They import domain logic from `src` and reuse the pinned Template infrastructure.
- They output serialized results (e.g., the 7 mathematical figures as PNG + PDF) to `output/` so that the DAG pipeline can ingest and normalize them for LaTeX.

### 3. Zero-Mock Testing (`tests/`)
- All tests in `tests/test_*.py` operate without mocking core business logic.
- Tests verify model bounds for configured example inputs, output serialization, token formatting and plot generation.

## 📁 Directory Structure
- `src/`: Domain-specific analysis, including the `viz/` subpackage powering the programmatic visualizations.
- `tests/`: Local tests of the model and build code.
- `scripts/`: Thin scripts handling CLI ingestion and triggering the visualization generation.
- `docs/manuscript/`: The 20 structured scholarly Markdown chapters (`00_` through `07_conclusion.md`, including lettered `02_`–`05_` segments) and the BibTeX database (`references.bib`).
- `docs/`: Deep technical documentation of the modules.
- `output/`: Ephemeral output directory where charts and analysis metrics are deposited prior to finalizing root outputs.

## Preparation and preview

Follow the [pinned Template runbook](docs/README.md#prepare-test-and-preview)
for local tests, generation and the explicitly selected working project.
Use the tracked illustrative inputs for local preparation. External data
and release qualification have their own source and custody requirements.
