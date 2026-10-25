# `scripts/` Block: Orchestration

This directory houses the "Thin Orchestrators" for the **Blake Bimetallism** project. Following the root Two-Layer Architecture, these scripts contain absolutely zero business logic or markdown text. They merely act as CLI endpoints bridging the domain layer (`src/`) with the output layer (`output/`).

## Core Endpoints

1. **`analyze.py`**: Interacts with the programmatic models of Gresham's Law. It passes explicit reserve figures (e.g., Hamilton's baseline) into the `MetaStabilityMetrics` object and serializes the resulting "Entropy Gap" into a JSON file, guaranteeing that the mathematical assertions in the manuscript are dynamically generated.
2. **`generate_figures.py`**: Bootstraps the `src/viz/` mathematical engine. It invokes the 7 renderers (e.g., the 2D Gresham phase-space streamplot, historic time series) and writes each one in a dark and a light theme as PNG and PDF to `output/figures/` for embedding via LaTeX.

### Execution
These scripts import the project as `projects.blake_bimetalism.*` and the template's `infrastructure` package, so they are executed by the host template's root DAG pipeline from the template root (this project is checked out there as `projects/blake_bimetalism/`):
```bash
./run.sh --pipeline --project blake_bimetalism
```
