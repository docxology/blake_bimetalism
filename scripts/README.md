# Project preparation

`python -m scripts.analyze` writes a marked illustrative result under
`output/data/`. `python -m scripts.generate_figures` writes the seven plots in
both themes as PNG and PDF under `output/figures/`.

Run both modules from the project checkout with the pinned Template source
on `PYTHONPATH`. See the [preparation and preview guide](../docs/README.md#prepare-test-and-preview).

Both preparation commands check the source-bound references. Run
`scripts/validate_references.py` from Template using the command in the
guide. It repeats the check around the native Stage 04 validation and
keeps extra evidence out of the archived renderer.
