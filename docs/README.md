# Blake Bimetallism documentation

The [project roadmap and dated review notes](TODO.md) are retained here.

The [local interface reference](api/README.md) covers command outputs, analysis
functions, manuscript values, and plotting exports.

The [manuscript](manuscript/README.md) pairs a historical account of British
and American monetary standards with a reading of William Blake. The historical
citations, designed models, and literary comparisons have distinct evidentiary roles.

## Manuscript map

### Abstract & Introduction (The Framing)
- `00_abstract.md`: Executive summary of the 500-year dual-value thesis.
- `01_introduction.md`: Establishes the Newtonian metrological regime vs. Blakean prophetic vision.

### British Financial Architecture (1558–1816)
- `02a_newtonian_standard.md`: Analyzes Isaac Newton's 1717 ratio (15.21:1) and the structural overvaluation of gold.
- `02b_gresham_entropy.md`: Introduces Gresham's Law as a metaphor for incentives under assumed market and mint ratios.
- `02c_bank_restriction_1797.md`: The 1797 suspension of specie payment and the psychological shock of unbacked paper.
- `02d_bullionist_controversy.md`: The Bullionist debates (Ricardo, Thornton) over the measurement of value.

### Blakean Mythopoetics (The Philosophical Engine)
- `03a_urizenic_materialism.md`: The geometry of the Mint; atomistic materialism and monetary ontology.
- `03b_los_and_fourfold_vision.md`: The Forge against the Mint; transmuting quantitative value into qualitative ontology.
- `03c_alchemical_forges.md`: Solving the dualistic meta-stability of silver and gold through Imagination.

### The Apogee of British Urizen
- `04a_illuminated_nonduality.md`: Overcoming the "Selfhood" through Blake's composite art forms.
- `04b_coinage_act_1816.md`: Lord Liverpool’s 1816 demonetization of silver and the consolidation of the Gold Standard.
- `04c_esoteric_finance.md`: Integrating Alexander Del Mar and Saree Makdisi on the structural violence of financial abstractions.

### The American Arc (1792–2026)
- `05a_atlantic_crucible.md`: Contrasts Hamilton's republican 15:1 ratio against Newton's imperial 15.21:1.
- `05b_america_prophecy.md`: The "Crime of 1873," William Jennings Bryan, and the political theology of the Free Silver crusade.
- `05c_transatlantic_gresham.md`: Jacksonian "Free Banking" and the Greenback suspension as the dialectic of centralization vs. populism.
- `05d_absolute_fiat_void.md`: 1913–1971; the Federal Reserve, the 1933 Gold Seizure, and the Nixon Shock explicitly decoupling currency from the labor theory of value.
- `05e_orcian_state_rebellion.md`: 2011–2026; "Monetary Federalism" and the state-level (e.g., Texas, Utah) constitutional rebellion to reclaim tangible gold and silver tender.
- `05f_contemporary_metal_resurgence.md`: 2010–2026; BRICS+ accumulation, the Silver Squeeze, and an illustrative ratio series and scenario.

### Discussion and conclusion
- `06_discussion.md`: The 500-year synthesis in formal terms—Blakean inversion, epistemic bimetallism, and a bounded CRR analogy.
- `07_conclusion.md`: The eternal stance of the Forge against the Mint; Jerusalem, contemporary forges, and the valuation of the imaginative human form.

## Figure inputs and provenance

| Figure | What the repository supplies | Interpretation |
|--- |--- |--- |
| [Historical ratio](../src/viz/historic_ratio.py) | Embedded approximate market points on two irregular year grids. Mint ratios serve as reference values. | Lines connect the points and shading shows the sign of assumed market-to-mint differences. Monetary histories give context for the reference ratios. |
| [Bank of England notes and reserves](../src/viz/historic_reserves.py) | Embedded approximate note and reserve quantities. The lower panel divides one by the other. | The plot illustrates a coverage gap. Historical citations concern the restriction and resumption, and the repository supplies no archival data table for the plotted knots. |
| [Contemporary ratio and Fed assets](../src/viz/gsr_contemporary.py) | Embedded mixed-interval ratio knots, approximate annual Fed assets, and dashed 2026 scenario segments. | Reference lines and event dates supply context. The plot supports an illustrative comparison; dated benchmark observations and a separate analysis would be needed to make market or causal claims. |
| [Four schematic figures](../src/viz/__init__.py) | Timeline, Fourfold diagram, harmonograph, and phase-space illustration. | Dates and concepts come from the manuscript. The schematic figures visualize chosen relationships. |

The source tables for the illustrative figures are the arrays within the
plotters. References in the manuscript provide historical context. A measured
series would require a separately curated dataset with sources, observation dates,
units, extraction methods and a distinction between observations and projections.

The [analysis script](../scripts/analyze.py) uses a fixed example.
The gap is the absolute difference between the two supplied ratios. The
inversion scales that gap by one minus the chosen weight. The JSON field
`evidence_kind` records this scope, including for the legacy `historical_*`
keys. The tests exercise these input/output relationships, manuscript token
formatting and actual figure generation.

## Prepare, test, and preview

Check out [Docxology Template at
`87704feae0a4490ef7dad9c931d268e8c30273c2`](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2)
and prepare its locked environment. Set `TEMPLATE_ROOT` to the absolute path of
that checkout. From this project root, use the separate project lock:

```bash
uv sync --frozen --extra dev
PYTHONPATH="$TEMPLATE_ROOT" uv run --frozen --extra dev python -m pytest tests/ -q
PYTHONPATH="$TEMPLATE_ROOT" uv run --frozen --extra dev python -m scripts.analyze
PYTHONPATH="$TEMPLATE_ROOT" uv run --frozen --extra dev python -m scripts.generate_figures
```

Use a fresh, isolated export of this project at
`projects/working/blake_bimetalism` for each Template checkout. Keep
the project and Template environments separate. Run the preparation commands
above in the exported directory. Run the following from Template, using Pandoc,
pandoc-crossref and XeLaTeX from its configured toolchain.

```bash
uv run --frozen python scripts/pipeline/stage_03_render.py --project working/blake_bimetalism
uv run --frozen python projects/working/blake_bimetalism/scripts/validate_references.py
```

### Reference checks

The analysis, figure preparation and validation commands check the four
[reference records](manuscript/reference_records.json) against the exact source
lines. These records document Hamilton’s proposed ratio, two lines of
Blake’s *London*, and the date of Nixon’s address. The original
[historical ledger](manuscript/historical_claim_ledger.json) retains the
statutory fine weights. The [other uses of these numbers](manuscript/reference_number_contexts.json)
are a change detector. They confer no evidence.

The validation command invokes Template Stage 04. The pinned release lacks
occurrence matching, so it receives no additional evidence files.
For the [location-aware Template revision](https://github.com/docxology/template/tree/5b3b6a1a2776081ba4a51c85a334b9bd4b985b96),
use the same procedure in a second disposable export. The project’s development dependencies include
`markdown-it-py` for the newer evidence collector. The command verifies a
copy of the four records under `data/` immediately before and after
Stage 04, then checks the rendered provenance. Preserve this file with
the resulting preview. It contributes to the source fingerprint.

Start every render from a fresh, unlinked project export without `.git`
or a `data/` directory. The source guard rejects a previously prepared
ledger, including an interrupted run. Keep each preview in its own Template
checkout. Never copy its generated `data/` back to the repository or into
another preview. The archived SDK would use those numbers without checking
the recorded locations.

Calling raw Stage 04 on the newer revision leaves all four records outside
automatic discovery and fails evidence validation. Raw validation on the
older revision can accept the same digits in different contexts. Run the
project command above for both revisions.

Each figure is written to `output/figures/` in both themes as PNG and PDF.
The manuscript references the dark PNG so PDF, HTML and slide outputs can all
use it. Inspect `output/pdf/`, `output/web/`, `output/slides/` and the
validation report under `output/reports/`. Historical numeric claims still
require source-bound evidence for full qualification. Preparation uses the
tracked arrays only, and any access to external data follows its own source
and custody requirements.

## Repository standard and navigation

- [documentation-index.md](documentation-index.md) — complete index of repository and standard documents
- [repository-standard.md](repository-standard.md) — docxology public-repository standard followed here
- [verification.md](verification.md) — reproducible verification commands and scope
- [guides/getting-started.md](guides/getting-started.md) · [guides/testing.md](guides/testing.md) · [guides/manuscript-rendering.md](guides/manuscript-rendering.md) · [guides/versioning-and-releases.md](guides/versioning-and-releases.md)
- [manuscript/README.md](manuscript/README.md) — manuscript sources and build/validation notes
- [api/README.md](api/README.md) — API reference index
