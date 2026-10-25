# William Blake & Bimetallism

**William Blake and Bimetallism: Meta-stability, Macroeconomics, and Nonduality in Poetics and Finance**

This project provides a dense, deeply scholarly manuscript of twenty markdown sources mapping William Blake's anti-materialist cosmology against 500 years of structural macroeconomic history. It leverages the mathematical boundaries of Bimetallism (1558 Elizabethan debasement through the 2026 American Monetary Federalism movement) to frame Blake's "Fourfold Vision" and critique the entropic meta-stability mandated by Gresham's Law.

## Project Scope & Highlights

1. **Macroeconomic History**: Analyzes the structural disparities between Newton's imperial 15.21:1 ratio (1717) and Hamilton's republican 15:1 ratio (1792), identifying the specific mechanical miscalibrations that guaranteed 19th-century transatlantic financial volatility.
2. **Political Theology of Money**: Integrates deep academic orthodoxy (Milton Friedman, Marc Flandreau, Angela Redish) to map the conflict between agrarian silver (tangible labor; Orc) and centralized gold (abstract hierarchy; Urizen). Explores the ultimate culmination of Urizenic abstraction in the 1913–1971 decoupling of currency from the labor theory of value.
3. **Prophetic Inversion**: Details how Blake's illuminated methodologies dissolve dualistic boundaries, providing a philosophical critique of the "Crime of 1873", the "Cross of Gold", and the modern fiat void. 
4. **Programmatic Visualization**: The manuscript is natively supported by a dedicated `src/viz/` subpackage that programmatically generates 7 high-fidelity mathematical charts, including the phase-space Topological Fracture of Gresham's Law and the Transatlantic Specie Flow bounds.

## Repository & Pipeline

This is a Layer 2 research package built atop the template's Two-Layer Architecture. It features 100% Zero-Mock test coverage to validate its numerical/historic assertions and its 20-file manuscript DAG integration.

### Execution

To generate the mathematical figures, execute the analysis, run the Zero-Mock tests, and automatically combine and typeset all manuscript markdown sources with their academic bibliography into a finalized LaTeX/PDF document, invoke the host template's root pipeline from the template root (this project is checked out there as `projects/blake_bimetalism/`):

```bash
./run.sh --pipeline --project blake_bimetalism
```

Every module in `src/`, `scripts/`, and `tests/` imports the template's `infrastructure` package and the project itself as `projects.blake_bimetalism.*`, so the suite and the script entry points only run from such a checkout (`uv run pytest projects/blake_bimetalism/tests/ -v`); a bare clone of this directory cannot collect them. Runtime and dev dependencies are declared in `pyproject.toml` and pinned in `uv.lock` (`uv sync --extra dev`).
