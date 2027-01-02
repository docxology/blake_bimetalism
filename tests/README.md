# Tests

| Module | Checks |
|--- |--- |
| `test_analysis.py` | Absolute ratio gaps, weight bounds, and the designed damping function |
| `test_analyze_script.py` | Fixed example values, scope label, and repeatable JSON in temporary directories |
| `test_generate_figures_script.py` | End-to-end export matrix (seven renderers × two themes × PNG/PDF) in a temporary directory |
| `test_manuscript.py` | Numeric token formatting and the manuscript builder's designed inputs |
| `test_manuscript_cli.py` | Rejection of unknown formats before writing, output digests, and rendering without optional tools |
| `test_manuscript_metadata.py` | Paper version, publication date and manuscript links in the documentation index |
| `test_reference_scope.py` | Four source-bound references, other matching contexts, and rejection of unreviewed reuse |
| `test_historical_claim_ledger.py` | Every registered value appears only on reviewed manuscript lines |
| `test_viz_figures.py` | Real PNG generation for the seven plotters |
| `test_viz_theming.py` | Light/dark theme colors, light-mode text contrast, rcParams isolation, annotation layout, and timeline span |

CI runs the suite on Python 3.11 (the `requires-python` floor) and 3.15 (the
`.python-version` toolchain pin).

From the project root, prepare the [pinned Template and project environments](../docs/README.md#prepare-test-and-preview).
The ordinary suite is a local check.

```bash
PYTHONPATH="$TEMPLATE_ROOT" uv run --frozen --extra dev python -m pytest tests/ -q
```

For the coverage check, add `--cov=src`. The project configuration measures
branches and sets a 90% floor when coverage is enabled. GitHub tracks
dependency automation. Software coverage measures the executed code paths.
