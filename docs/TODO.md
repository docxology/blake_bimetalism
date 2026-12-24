# blake_bimetalism — canonical backlog

Open, owner-local work only. Completed work belongs in `CHANGELOG.md` and Git history; the resolved entries below are retained for traceability.

## Resolved — PR #44 (commit 77ba14e69b90ac39f8caefb78227c4eca27ebabb)

## Workflowz review — 2026-11-10

Bounded read-only review of the figure engine (`src/viz/`), the analysis/manuscript domain, and the toolchain pins. All findings below are observable rendering or packaging defects, each with a probe that runs from the repository root. The `src/viz/` renderers import only `matplotlib`/`numpy`/`pathlib` plus the relative `.core` module (no `infrastructure` / `projects.*` imports), so every figure probe runs in this bare clone with `PYTHONPATH=.` and the Agg backend, independent of the host template documented in `AGENTS.md:44` and `README.md:26`. Probes capture the figure by patching each module's imported `save_and_close` symbol so the figure is inspectable before close; this doubles a thin I/O boundary only, never the rendering logic (consistent with the Zero-Mock policy in `AGENTS.md:22-24`).

- [x] **BB-1 (P1) — Light-mode reserves figure forces a dark axes background, rendering default (`dark=False`) text unreadable.**
  - Status: Resolved in `77ba14e69b90ac39f8caefb78227c4eca27ebabb` (PR #44); covered by `tests/test_viz_theming.py`.
  - Outcome: `render_historic_reserves(..., dark=False)` produces top and bottom axes whose facecolor is white (the light background selected by `apply_style`), so the black tick/label text used in light mode is legible.
  - Evidence: `src/viz/historic_reserves.py:38` calls `apply_style(fig, ax, dark=dark)`, but `src/viz/historic_reserves.py:39` immediately overrides with `ax.set_facecolor(COLORS['background'])` (always `#0d1117`, see `src/viz/core.py:15`), and `src/viz/historic_reserves.py:86` repeats it for `ax2`. Meanwhile light mode selects black text at `src/viz/historic_reserves.py:82` and `:102` (`COLORS['text_light'] if dark else 'black'`), i.e. black-on-near-black when `dark=False` (the default at `:16`). `src/viz/historic_ratio.py:50` shows the correct pattern (no facecolor override after `apply_style`).
  - Probe (passes after fix):
    ```bash
    PYTHONPATH=. MPLBACKEND=Agg python - <<'PY'
    from pathlib import Path
    from unittest.mock import patch
    import src.viz.historic_reserves as m
    captured = {}
    with patch.object(m, "save_and_close", lambda p, dark=True, fig=None: captured.setdefault("fig", fig)):
        m.render_historic_reserves(Path("/tmp/reserves.png"), dark=False)
    fc = captured["fig"].axes[0].get_facecolor()
    assert fc == (1.0, 1.0, 1.0, 1.0), f"light-mode top axes facecolor is {fc}, expected white"
    print("ok")
    PY
    ```
  - Dependencies/constraints: remove the two unconditional `COLORS['background']` overrides and let `apply_style` own the background for both modes (apply `apply_style` to `ax2` as well); keep dark mode pinned to `COLORS['background']`. No API or data change.

- [x] **BB-2 (P1) — Reserves bottom panel ignores the `dark` flag in its shared styling helpers.**
  - Status: Resolved in `77ba14e69b90ac39f8caefb78227c4eca27ebabb` (PR #44); covered by `tests/test_viz_theming.py`.
  - Outcome: In `render_historic_reserves`, the bottom panel's spines and legend follow the caller's `dark` argument exactly like the top panel, so a single figure is thematically consistent in both modes.
  - Evidence: the top panel forwards the flag (`style_axes_spines(ax, dark=dark)` at `src/viz/historic_reserves.py:81`, `default_legend(ax, dark=dark, ...)` at `:83`), but the bottom panel drops it: `style_axes_spines(ax2)` at `src/viz/historic_reserves.py:101` and `default_legend(ax2, loc='upper right')` at `:103`. Both helpers default to `dark=True` (`src/viz/core.py:51` and `:60`), so in light mode the bottom legend keeps a dark `facecolor` and light `labelcolor` (`src/viz/core.py:63-65`) against the light figure.
  - Probe (passes after fix):
    ```bash
    PYTHONPATH=. MPLBACKEND=Agg python - <<'PY'
    from pathlib import Path
    from unittest.mock import patch
    import src.viz.historic_reserves as m
    captured = {}
    with patch.object(m, "save_and_close", lambda p, dark=True, fig=None: captured.setdefault("fig", fig)):
        m.render_historic_reserves(Path("/tmp/reserves.png"), dark=False)
    leg = captured["fig"].axes[1].get_legend()
    frame_fc = leg.get_frame().get_facecolor()
    label_color = leg.get_texts()[0].get_color()
    assert frame_fc == (1.0, 1.0, 1.0, 0.92), f"light-mode bottom legend frame is {frame_fc}, expected white"
    assert label_color == "black", f"light-mode bottom legend label is {label_color}, expected black"
    print("ok")
    PY
    ```
  - Dependencies/constraints: one-argument change (`dark=dark`) at the two cited lines; independent of BB-1 and closable on its own.

- [x] **BB-3 (P2) — Harmonograph and fracture legends/annotation boxes hardcode dark backgrounds while their label color follows `dark`, so light mode yields dark text on a dark legend.**
  - Status: Resolved in `77ba14e69b90ac39f8caefb78227c4eca27ebabb` (PR #44); covered by `tests/test_viz_theming.py`.
  - Outcome: In light mode the harmonograph and fracture legends use the shared light defaults (white frame, black labels), matching the other charts; dark mode is unchanged.
  - Evidence: `src/viz/harmonograph.py:112-115` sets `facecolor=COLORS['background_light']` and `edgecolor=COLORS['border']` unconditionally but `labelcolor='white' if dark else 'black'` at `:114`, so `dark=False` paints black labels on the always-dark `background_light` frame; the "1816 Singular Boundary" box repeats it with `facecolor=COLORS['background']` at `:97`. `src/viz/fracture.py:93-96` has the same legend (`facecolor=COLORS['background_light']` at `:94`, `labelcolor=... if dark else 'black'` at `:95`). The mode-aware helper already exists as `default_legend` (`src/viz/core.py:60-70`) and is used correctly in `src/viz/historic_ratio.py:130`.
  - Probe (passes after fix):
    ```bash
    PYTHONPATH=. MPLBACKEND=Agg python - <<'PY'
    from pathlib import Path
    from unittest.mock import patch
    import src.viz.harmonograph as h, src.viz.fracture as f
    for mod, fn in ((h, h.render_alchemical_bimetallism), (f, f.render_topological_fracture)):
        captured = {}
        with patch.object(mod, "save_and_close", lambda p, dark=True, fig=None: captured.setdefault("fig", fig)):
            fn(Path("/tmp/out.png"), dark=False)
        leg = captured["fig"].axes[0].get_legend()
        assert leg.get_frame().get_facecolor() == (1.0, 1.0, 1.0, 0.92), (
            f"{mod.__name__}: light-mode legend frame is {leg.get_frame().get_facecolor()}, expected white")
    print("ok")
    PY
    ```
  - Dependencies/constraints: route both legends through `default_legend(ax, dark=dark, ...)` (preserving `loc`, `fontsize=MIN_FONT`/`MIN_FONT-1`, and harmonograph's `shadow=True`) and make the harmonograph boundary-box facecolor mode-dependent like its peer boxes at `src/viz/harmonograph.py:82`. Purely presentational; no numerical output changes.

- [x] **BB-4 (P2) — Timeline title/docstrings advertise 1710–1900 while the plotted data extends to 2026.**
  - Status: Resolved in `77ba14e69b90ac39f8caefb78227c4eca27ebabb` (PR #44); covered by `tests/test_viz_theming.py`.
  - Outcome: The rendered timeline title and the module/function docstrings state the actual plotted span, covering the contemporary 2026 event already drawn on the chart.
  - Evidence: `financial_years` ends in `2026` at `src/viz/timeline.py:20` (label at `:30`), the axis runs to 2035 at `src/viz/timeline.py:132` and decade ticks to 2030 at `:116`, yet the title says "(1710–1900)" at `src/viz/timeline.py:54` and the docstrings repeat "1710–1900" at `:2` and `:17-18`. The figure therefore mislabels its own extent.
  - Probe (passes after fix):
    ```bash
    PYTHONPATH=. MPLBACKEND=Agg python - <<'PY'
    from pathlib import Path
    from unittest.mock import patch
    import src.viz.timeline as m
    captured = {}
    with patch.object(m, "save_and_close", lambda p, dark=True, fig=None: captured.setdefault("fig", fig)):
        m.render_timeline(Path("/tmp/timeline.png"), dark=False)
    title = captured["fig"].axes[0].get_title()
    assert "2026" in title or "2030" in title, f"title {title!r} still omits the contemporary span"
    print("ok")
    PY
    ```
  - Dependencies/constraints: wording-only fix (e.g. "(1710–2026)"); keep it consistent across `:2`, `:17`, and `:54`, and derive the upper year from `max(financial_years)` if a dynamic title is preferred. Independent of the theming items.

- [x] **BB-5 (P3) — Shared style helpers mutate global pyplot state, leaking one figure's theme into the next.**
  - Status: Resolved in `77ba14e69b90ac39f8caefb78227c4eca27ebabb` (PR #44); covered by `tests/test_viz_theming.py`.
  - Outcome: Rendering a dark figure followed by a light figure (the batch case when generating all seven charts in both modes) does not leave the previous figure's `plt.style` active, so each figure's appearance depends only on its own `dark` argument.
  - Evidence: `apply_style` calls the process-global `plt.style.use('dark_background')` / `plt.style.use('default')` at `src/viz/core.py:41` and `:44`, and `setup_figure` repeats the same global mutation at `src/viz/core.py:76` and `:79`. `plt.style.use` rewrites global `rcParams` rather than scoping them to the figure, so mixed-mode sequential generation inherits residual settings (e.g. text/axes colors) that the per-axes facecolor calls do not reset.
  - Probe (passes after fix):
    ```bash
    PYTHONPATH=. MPLBACKEND=Agg python - <<'PY'
    import matplotlib.pyplot as plt
    from pathlib import Path
    from unittest.mock import patch
    import src.viz.historic_ratio as m
    before = plt.rcParams["text.color"]
    captured = {}
    with patch.object(m, "save_and_close", lambda p, dark=True, fig=None: captured.setdefault("fig", fig)):
        m.render_historic_ratio(Path("/tmp/ratio.png"), dark=True)
    after = plt.rcParams["text.color"]
    assert after == before, f"rendering leaked global style: text.color {before!r} -> {after!r}"
    print("ok")
    PY
    ```
  - Dependencies/constraints: wrap figure construction/styling in `with plt.style.context(...)` (or set the required rcParams on the figure/axes objects) inside `apply_style`/`setup_figure` so globals are restored; verify all seven renderers still produce byte-styled dark and light output. No dependency or API change; `setup_figure` is not called by the renderers shown, so the change is localized to `src/viz/core.py`.

## Open

- [ ] **BB-6 (P3) — `.python-version` pins a bare minor release instead of the reproducible patch target.**
  - Outcome: The toolchain selector names the exact interpreter, `3.15.2`, matching the preferred target for this review, so every contributor and CI resolve the identical patch release.
  - Evidence: `.python-version:1` contains only `3.15`. `pyproject.toml:15` declares the compatibility floor `requires-python = ">=3.11"`, which is a supported-version floor rather than the toolchain pin and should be left as-is; there is no conflicting dependency, deployment, or scientific-reproducibility constraint visible in `pyproject.toml:16-26` (`matplotlib>=3.10.0`, `numpy>=2.2.0`, `pytest>=9.0.0`) that would require a different patch pin.
  - Probe (currently FAILS; passes after fix):
    ```bash
    test "$(cat .python-version)" = "3.15.2" && echo "ok"
    ```
  - Dependencies/constraints: set the pin to `3.15.2`; do not raise `requires-python` or bump `matplotlib`/`numpy`/`pytest` floors, since the packet shows no evidence they are outdated. `uv.lock` was not included in the packet, so re-resolve/verify the lock against `3.15.2` in the normal dependency-sync step rather than assuming its current contents.

### Coverage and exclusions

Reviewed the four project files (`.python-version`, `AGENTS.md`, `README.md`, `pyproject.toml`) and twelve source excerpts (`src/__init__.py`, `src/analysis.py`, `src/manuscript.py`, `src/figures.py`, and the `src/viz/` engine). Per the packet this is a bounded review: `scripts/`, `tests/`, the `manuscript/` Markdown and `references.bib`, `manuscript/config.yaml`, `doc/`, `uv.lock`, and `src/viz/gsr_contemporary.py` were not provided, so no claims are made about them. No mock/stub/fallback substitutes were found in the shown production code — the logging facade (`infrastructure.core.logging.utils.get_logger` at `src/analysis.py:9`, `src/manuscript.py:8`, `src/figures.py:7`) and the `projects.blake_bimetalism.*` imports are declared host-template architecture, not silent fakes. No generated TODO or task board exists here; this is a hand-written `TODO.md` proposal. Re-review trigger: any reported figure-rendering defect, a change to the `src/viz/` styling contract, or a toolchain/lockfile update.
