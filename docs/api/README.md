# Local interfaces

Blake Bimetallism exposes Python functions and two local command modules.
The shipped project has no HTTP service, remote API, or live-data command.
For environment setup and the pinned Template lane, see
[Prepare, test, and preview](../README.md#prepare-test-and-preview).

## Command modules

Run these commands from the project root in the prepared environment.
Template supplies the logging infrastructure on `PYTHONPATH`.

| Command | Inputs and outputs |
| --- | --- |
| [`python -m scripts.analyze`](../../scripts/analyze.py) | Uses fixed illustrative inputs and writes `output/data/metastability_results.json`. The Python entry point `main(output_dir=None)` accepts an alternate directory and creates it if needed. The module exposes no CLI options. |
| [`python -m scripts.generate_figures`](../../scripts/generate_figures.py) | Calls each of the seven plotters for both themes in PNG and PDF, writing `output/figures/<renderer-name>_<theme>.<extension>`. The Python entry point `main(output_dir=None)` accepts an alternate directory and creates it if needed. The filename stems come from the module's renderer map. The module exposes no CLI options. |

The analysis JSON includes the assumed market and mint ratios under the
legacy `historical_market_ratio` and `historical_mint_ratio` keys, the
calculated `gresham_entropy_gap` and `visionary_inversion_gap`, the
`evidence_kind` marker set to `illustrative_model`, and a short
`conclusion` string. The [figure inputs guide](../README.md#figure-inputs-and-provenance)
records which plots use approximate points, reference values, or scenarios.

## Analysis and manuscript values

| Python interface | Contract |
| --- | --- |
| [`MetaStabilityMetrics(gold_reserves, silver_reserves, market_ratio, mint_ratio)`](../../src/analysis.py) | Holds four supplied quantities. Its `gresham_entropy_gap` property returns the absolute difference of the two ratios. Reserve values are retained on the record and do not enter the formula. |
| [`compute_illuminated_inversion(metrics, prophetic_weight=0.5)`](../../src/analysis.py) | Returns the ratio gap multiplied by one minus the weight. A weight below zero or above one raises `ValueError`. |
| [`bimetallic_discourse_terms()`](../../src/analysis.py) | Returns the project's fixed list of terms as strings. |
| [`ManuscriptBuilder(metrics).generate_injection_data()`](../../src/manuscript.py) | Returns a mapping containing `entropy_gap_value`, `visionary_dampening_0_5`, and `visionary_dampening_1_0`, each rounded to two decimal places. Template preparation and rendering happen in the orchestration workflow. |

## Plotting

[`src.figures`](../../src/figures.py) and
[`src.viz`](../../src/viz/__init__.py) both export the following plotters.
Each accepts `output_path` as a `pathlib.Path` and a `dark=False` theme
argument, writes the figure at that path, and returns no value.
The shared [save helper](../../src/viz/core.py) creates parent directories
and closes the figure.

| Export | Plot source |
| --- | --- |
| `render_timeline` | [Conceptual timeline](../../src/viz/timeline.py) |
| `render_fourfold_mapping` | [Fourfold diagram](../../src/viz/fourfold.py) |
| `render_alchemical_bimetallism` | [Harmonograph](../../src/viz/harmonograph.py) |
| `render_topological_fracture` | [Phase-space illustration](../../src/viz/fracture.py) |
| `render_historic_ratio` | [Approximate historical ratio series](../../src/viz/historic_ratio.py) |
| `render_historic_reserves` | [Approximate notes and reserves series](../../src/viz/historic_reserves.py) |
| `render_gsr_contemporary` | [Approximate contemporary ratios and scenarios](../../src/viz/gsr_contemporary.py) |

The shared [plotting helpers](../../src/viz/core.py) apply figure and axes
properties directly for the selected theme; they do not change process-global
Matplotlib style or `rcParams`. Each theme therefore renders in isolation, and
the dark and light palettes are selected per figure via the `dark` argument.
The [dated review notes](../TODO.md) retain the history of the theme fixes.
