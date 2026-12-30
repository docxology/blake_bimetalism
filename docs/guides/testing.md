# Testing

Set `TEMPLATE_ROOT` to the absolute path of the [pinned Template checkout](../README.md#prepare-test-and-preview). Run the tests from the project root.

```bash
uv sync --locked --extra dev
PYTHONPATH="$TEMPLATE_ROOT" uv run --no-sync python -m pytest tests/ -q
```

CI configuration: `.github/workflows/tests.yml`. The suite is deterministic and offline; tests use real
files or temporary fixtures and avoid mocking conformance-critical behavior.
The repository-standard checks in `../verification.md` accompany the domain
test suite.
