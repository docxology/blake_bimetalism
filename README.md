# The Golden Compass and the Lunar Flux

*William Blake, Bimetallic Meta-stability, and the Architecture of Value*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19335195.svg)](https://doi.org/10.5281/zenodo.19335195)

**Published paper:** version v1 (2026-04-03),
[10.5281/zenodo.19335196](https://doi.org/10.5281/zenodo.19335196); all versions:
[10.5281/zenodo.19335195](https://doi.org/10.5281/zenodo.19335195). Read it online at
[danielarifriedman.com/papers/2026_Bimetalism](https://danielarifriedman.com/papers/2026_Bimetalism/).
This repository holds the source that builds the paper. It was created after
that version was published, so its text may differ from the published record. See [CITATION.cff](CITATION.cff) to cite it.
License: [CC BY 4.0](LICENSE).

This manuscript reads British and American monetary history alongside Blake's
work on abstraction, imagination and value. The numerical examples explore
assumed ratios and tensions within designed models. The contemporary and
historical plots use embedded illustrative series. The discussion uses active
inference and coherence–rupture–regeneration as interpretive comparisons.

- [Manuscript and citations](docs/manuscript/README.md)
- [Figure provenance, local tests and Template preview](docs/README.md)
- [Test scope](tests/README.md)

The software tests cover model bounds, result serialization, token formatting
and figure generation. Historical claims depend on the cited sources.

<!-- docxology-public-standard -->
## Public-repository standard

This repository follows the docxology public-repository standard
([`docs/repository-standard.md`](docs/repository-standard.md)).

- **Documentation:** [`docs/README.md`](docs/README.md) · [`docs/documentation-index.md`](docs/documentation-index.md) · [`docs/verification.md`](docs/verification.md)
- **Guides:** [`docs/guides/getting-started.md`](docs/guides/getting-started.md) · [`docs/guides/testing.md`](docs/guides/testing.md) · [`docs/guides/manuscript-rendering.md`](docs/guides/manuscript-rendering.md) · [`docs/guides/versioning-and-releases.md`](docs/guides/versioning-and-releases.md)
- **Manuscript:** [`docs/manuscript/README.md`](docs/manuscript/README.md)
- **API reference:** [`docs/api/README.md`](docs/api/README.md)
- **Tests:** Follow the [pinned Template setup](docs/README.md#prepare-test-and-preview) and run `PYTHONPATH="$TEMPLATE_ROOT" uv run --no-sync python -m pytest tests/ -q` (see [`tests/`](tests/) and CI under [`.github/workflows/`](.github/workflows/))
- **License:** see [`LICENSE`](LICENSE)
- **Citation:** see [`CITATION.cff`](CITATION.cff) and [`CHANGELOG.md`](CHANGELOG.md)

