# Blake Bimetallism: Manuscript Sources

This directory contains the 20 maintained Markdown chapters comprising the *Blake Bimetallism* synthesis manuscript. It acts as the core scientific payload of the project.

## Document Structure

The manuscript is aggressively modularized for programmatic parsing and rendering.

* `00-01`: Abstract, frontmatter, and framing of the monetary divide.
* `02a-02d`: The chronological macro-history of 18th Century Finance (1717–1797).
* `03a-03c`: The mythological mapping of Urizenic Materialism and Fourfold Vision.
* `04a-04c`: The historical rupture of 1816 and its topological reduction into Ulro.
* `05a-05f`: The Atlantic Crucible — American bimetallism, *America a Prophecy*, transatlantic comparison, 20th-century fiat consolidation, the Orcian state-level sound money rebellion, and the contemporary metal resurgence.
* `06`: Discussion — synthesis of Blake, Active Inference, epistemic bimetallism, and the CRR temporal grammar.
* `07`: Conclusion — the eternal stance of the Forge against the Mint and the normative close.

## Configuration & Bibliography

The manuscript validator checks `paper.version` against the package version in
[`pyproject.toml`](../../pyproject.toml). The date in `paper.date` identifies the
published paper under `preferred-citation` in [`CITATION.cff`](../../CITATION.cff). The
[repository release](../releases/v1.0.0.md) records the later adoption of the
repository standard.

In `config.yaml`, `publication.release_status` and `publication.intended_version`
describe the planned build. The original venue and date are recorded in
`publication.published_paper.journal` and `publication.published_paper.date`.
The configuration also sets `paper.subtitle`, `metadata.geometry`, CC BY 4.0
licensing, `llm.reviews`, `llm.translations`, and the `testing.max_*` failure
limits. The renderer discovers the manuscript in category order, with
`00_abstract.md` first and any local `*.tex` files appended after the prose source.

The bibliography provides historical and literary references. The [figure provenance guide](../README.md#figure-inputs-and-provenance) describes the illustrative inputs separately. The combined PDF build inserts a page break before the reference list so the bibliography opens on a new page.

## Cross-references

For links that must work in the combined PDF, use the same-document form `[§ Section](#sec-id)` aligned with Pandoc header attributes `{#sec-id}` in the target section (see `AGENTS.md`).

## Thematic through-lines

The argument repeatedly crosses **Mint versus Forge**, **Gresham / bimetallic arbitrage**, ***The Marriage of Heaven and Hell*** and **infernal method** printing (see `04a_illuminated_nonduality.md`), **Active Inference** and expected free energy (abstract and discussion), and contemporary **CBDC / metallic federalism** (late sections). Citations live in `references.bib`.
