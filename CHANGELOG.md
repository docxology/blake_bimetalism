# Changelog

All notable changes to `blake_bimetalism` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Calendar Versioning](https://calver.org/) for new development.

## [Unreleased]

### Fixed

- Reject unknown manuscript formats before creating the output directory.
  For example, `--formats md,hmtl` now exits with status 2 and names `hmtl`.

## [2026.12.30] (planned)

### Changed

- Use CalVer for the development package and the manuscript build. Keep the
  published paper as the preferred citation and preserve the original 1.0.0
  citation and configuration under `docs/releases/v1.0.0/`.
- Align CodeMeta with the CC BY 4.0 license, generate the API version from
  the package manifest, and document model inputs and figure outputs.

### Fixed

- Bound the legal ratio, two Blake line numbers and the date of Nixon’s
  address to their sources. The checked preview guards these locations on
  both Template revisions and keeps the archived renderer’s inputs separate.
- Aligned the manuscript version with the package and restored the published
  paper date from the citation record. Validation now checks both fields.
- Removed three links to absent template chapters from the documentation index.

## [1.0.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
