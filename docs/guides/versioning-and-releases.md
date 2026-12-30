# Versioning and releases

The planned development version is `2026.12.30`. New versions follow
`YYYY.MM.DD` with an optional numeric suffix for another edition on the
same day. Keep the package, lockfile, CodeMeta, citation, changelog,
`src.viz.__version__` and manuscript build version aligned. Regenerate
the API index with `python scripts/build_api_docs.py --write`.

## Citing the paper

The [published paper, v1](https://doi.org/10.5281/zenodo.19335196)
dates to 2026-04-03. The [concept DOI](https://doi.org/10.5281/zenodo.19335195)
covers all paper versions. The build keeps the original paper date in
`paper.date`. The `published_paper` record and the preferred citation
identify that edition. Record the Git commit when citing development code.

The [1.0.0 release notes](../releases/v1.0.0.md) are dated 2026-12-26.
The [original citation](../releases/v1.0.0/CITATION.cff) and
[build configuration](../releases/v1.0.0/config.yaml) preserve the metadata
used before CalVer.

Before release, run the [verification checks](../verification.md), update
release notes under `docs/releases/`, and tag only with maintainer
authorization. Never move or delete tags or minted DOIs.
