# Getting started

William Blake, bimetallic meta-stability, and the architecture of value: source, model, and figure pipeline for the published paper, with explicit illustrative-series boundaries.

## Setup and checks

Set `TEMPLATE_ROOT` to the absolute path of the [pinned Template checkout](../README.md#prepare-test-and-preview).

```bash
uv sync --locked --extra dev
PYTHONPATH="$TEMPLATE_ROOT" uv run --no-sync python -m pytest tests/ -q
```

- Documentation map: [../README.md](../README.md)
- Verification commands: [../verification.md](../verification.md)
- Standard contract: [../repository-standard.md](../repository-standard.md)
- Manuscript: [../manuscript/README.md](../manuscript/README.md)
