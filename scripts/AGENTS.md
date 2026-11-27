# 🤖 AGENTS.md - `blake_bimetalism/scripts/`

## 🎯 Directory Overview
This directory acts as the execution bridge between the `blake_bimetalism` mathematical domain logic (in `src/`) and the pinned Template render stages. Agents working here must strictly enforce the **Thin Orchestrator Pattern**.

## 🏗️ Architecture Rules

### 1. The Thin Orchestrator Pattern
- Files in this directory (e.g., `analyze.py`, `generate_figures.py`) MUST NOT contain any business logic, historical data arrays, or mathematical rendering code.
- Their exclusive purpose is to:
  1. Boot up the logger.
  2. Setup the output directories (e.g., `../output/data/` or `../output/figures/`).
  3. Import the heavy-lifting functions from the project-local `src` package.
  4. Invoke those functions to generate finalized JSONs, PNGs, or PDFs.
  5. Save the output to disk for the Template render stages to read.

### 2. Preparation and render
- Run the preparation modules from the project root before invoking Template Stages 03 and 04.
- The analysis and figures use the tracked example inputs. External inputs follow separate source and custody requirements.

### 3. File Responsibilities
- `analyze.py`: Ingests the `MetaStabilityMetrics` class from `src/analysis.py` to serialize the "Gresham Entropy Gap" and "Visionary Inversion Gap" metrics into `output/data/metastability_results.json`.
- `generate_figures.py`: Ingests the 7 mathematical rendering endpoints from `src/figures.py` and actively writes their PNG/PDF visual outputs to `output/figures/`.

Run preparation as local modules from the project root using the pinned
Template source on `PYTHONPATH`. See the [preparation guide](README.md).
