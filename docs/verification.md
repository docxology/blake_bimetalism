# Verification — The Golden Compass and the Lunar Flux

Set `TEMPLATE_ROOT` to the absolute path of the [pinned Template
checkout](README.md#prepare-test-and-preview). From a clean checkout of
this project, run the following checks in the project environment.

```bash
uv sync --locked --extra dev
export PYTHONPATH="$TEMPLATE_ROOT"
uv run --no-sync python -m pytest tests/ -q
uv run --no-sync python scripts/check_versioning.py --root .
uv run --no-sync python scripts/build_api_docs.py --check
uv run --no-sync python scripts/render_manuscript.py --root . --validate-only
uv run --no-sync python scripts/check_compliance.py --root .
```

| Surface | Verified by |
| --- | --- |
| Repository tests | `uv run --no-sync python -m pytest tests/ -q` |
| CI workflows | `.github/workflows/tests.yml` |
| Manuscript sources | `uv run --no-sync python scripts/render_manuscript.py --root . --validate-only` (and render/check when applicable) |
| API docs freshness | `uv run --no-sync python scripts/build_api_docs.py --check` |
| Version consistency | `uv run --no-sync python scripts/check_versioning.py --root .` |
| Standard conformance | `uv run --no-sync python scripts/check_compliance.py --root .` |

## What this proves

The tests exercise the model, generate figures, and check the published
paper date and DOI against the original citation. The remaining commands
check manuscript sources, compare the API index with the source code,
and verify that package metadata, citation, changelog and build configuration
share the same development version.

Run the [Template preview](README.md#prepare-test-and-preview) separately
to inspect the rendered pages. Historical claims still require evidence
from their cited sources.
