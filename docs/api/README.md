# API reference — The Golden Compass and the Lunar Flux

This directory documents the public API surface of The Golden Compass and the Lunar Flux.

- [index.md](index.md) — generated module/function/class index (source: `scripts/build_api_docs.py`)
- Regenerate with `python scripts/build_api_docs.py --write`
- Verify freshness with `python scripts/build_api_docs.py --check`

## Reproduce the illustrative example

Run Python from the repository root after setting up the
[pinned Template environment](../README.md#prepare-test-and-preview).
Set `PYTHONPATH` to the Template checkout for the logging dependency.

```python
from math import isclose

from src.analysis import MetaStabilityMetrics, compute_illuminated_inversion
from src.manuscript import ManuscriptBuilder

metrics = MetaStabilityMetrics(
    gold_reserves=2_000_000, silver_reserves=40_000_000,
    market_ratio=15.7, mint_ratio=15.2,
)
assert isclose(metrics.gresham_entropy_gap, 0.5)
assert isclose(compute_illuminated_inversion(metrics, 0.8), 0.1)
assert ManuscriptBuilder(metrics).generate_injection_data() == {
    "entropy_gap_value": 0.5,
    "visionary_dampening_0_5": 0.25,
    "visionary_dampening_1_0": 0.0,
}
```

Only the ratios enter the absolute gap. The inversion multiplies it by
one minus the weight. The default weight is 0.5, and values outside
`[0, 1]` raise `ValueError`. The manuscript helper rounds to two decimal
places. Its two fixed weights differ from the analysis script's 0.8.

## Prepare files for the renderer

- `python -m scripts.analyze` writes `output/data/metastability_results.json`.
  The `historical_market_ratio` and `historical_mint_ratio` keys store assumed
  inputs. The `gresham_entropy_gap` and `visionary_inversion_gap` keys store
  derived values. The record carries `evidence_kind="illustrative_model"`.
- `python -m scripts.generate_figures` writes seven figures in light and dark
  themes, each as PNG and PDF, to `output/figures/`. For one plot, pass a
  destination `Path` and `dark=True` to `src.figures.render_historic_ratio`.
  This function is re-exported from `src.viz` and returns `None`.
- See [figure provenance](../README.md#figure-inputs-and-provenance) for
  the assumptions behind the plotted points and schematic diagrams.
  Historical claims require the manuscript sources.

## Source surfaces

- `src/__init__.py`
- `src/analysis.py`
- `src/figures.py`
- `src/manuscript.py`
- `src/viz/__init__.py`
- `src/viz/core.py`
- `src/viz/fourfold.py`
- `src/viz/fracture.py`
- `src/viz/gsr_contemporary.py`
- `src/viz/harmonograph.py`
- `src/viz/historic_ratio.py`
- `src/viz/historic_reserves.py`
- `src/viz/timeline.py`
- `scripts/__init__.py`
- `scripts/_docxology_standard/__init__.py`
- `scripts/_docxology_standard/compliance.py`
- `scripts/_docxology_standard/manuscript.py`
- `scripts/_docxology_standard/versioning.py`
- `scripts/analyze.py`
- `scripts/build_api_docs.py`
- `scripts/check_compliance.py`
- `scripts/check_versioning.py`
- `scripts/generate_figures.py`
- `scripts/render_manuscript.py`

The repository overview in [`../../README.md`](../../README.md) and
[`../README.md`](../README.md) provides usage context.
