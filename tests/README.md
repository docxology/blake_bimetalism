# Test Framework: Blake Bimetallism

The `tests/` directory bounds the computational execution of the Blake Bimetallism metrics. It runs alongside the master `template/tests/` infrastructure but focuses solely on validating the structural and mathematical logic defined in the `src/` directory.

## Architecture

This folder contains `pytest` execution units structurally asserting:

* **`test_analysis.py`**: Validates the mathematical bounds of the Historical Gresham's Law entropy equations and prophetic inversions.
* **`test_analyze_script.py`**: Verifies that the Deep Orchestrator outputs the `metastability_results.json` correctly mapped to the DAG pipeline.
* **`test_manuscript.py`**: Verifies the dynamic LaTeX injection bounds against the 20-file (`00_` through `07_conclusion.md`) markdown repository architecture.
* **`test_viz_figures.py`**: Renders all 7 figures to a real PNG under `tmp_path` and asserts non-trivial output.

### Execution Command

The host template's root pipeline runs these tests at **Stage 03: Run Tests**; no CI workflow is defined in this repository. To trigger them independently, run them from the host template root (the suite imports the project as `projects.blake_bimetalism.*` and depends on the template's `infrastructure` package, so a bare clone of this directory cannot collect them):

```bash
uv run pytest projects/blake_bimetalism/tests/ -v
```
