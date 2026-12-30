# Maintaining the interface reference

Check the documented command paths and output fields against `scripts/`.
Check Python names, signatures, validation, and return values against
`src/`. Keep the plotting exports aligned across both facades, and use
the [documentation index](../documentation-index.md) to locate the dated
review notes before making claims about figure rendering. Verify the
example in [README.md](README.md) against the test inputs and inspect the
filenames from each theme in `output/figures/`.

Preserve the distinction between assumed inputs, derived quantities,
schematic diagrams, and manuscript citations. Follow the
[documentation rules](../AGENTS.md) and run the
[project checks and Template preview](../README.md#prepare-test-and-preview)
on an exact candidate when the interface reference changes.
