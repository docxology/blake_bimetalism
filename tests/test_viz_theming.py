"""Theme and span regression tests for the programmatic figure renderers.

Figures are captured at the thin ``save_and_close`` I/O boundary so the live
Matplotlib artists can be inspected. All rendering logic runs for real.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pytest
from matplotlib.colors import to_rgba

from src.viz import (
    render_alchemical_bimetallism,
    render_fourfold_mapping,
    render_gsr_contemporary,
    render_historic_ratio,
    render_historic_reserves,
    render_timeline,
    render_topological_fracture,
)
from src.viz import core
from src.viz import fourfold as fourfold_module
from src.viz import fracture as fracture_module
from src.viz import gsr_contemporary as gsr_module
from src.viz import harmonograph as harmonograph_module
from src.viz import historic_ratio as historic_ratio_module
from src.viz import historic_reserves as historic_reserves_module
from src.viz import timeline as timeline_module

_RENDERERS = [
    ("timeline", render_timeline, timeline_module),
    ("fourfold_mapping", render_fourfold_mapping, fourfold_module),
    ("alchemical_bimetallism", render_alchemical_bimetallism, harmonograph_module),
    ("topological_fracture", render_topological_fracture, fracture_module),
    ("historic_ratio", render_historic_ratio, historic_ratio_module),
    ("historic_reserves", render_historic_reserves, historic_reserves_module),
    ("gsr_contemporary", render_gsr_contemporary, gsr_module),
]

_WHITE = (1.0, 1.0, 1.0, 1.0)
_BLACK = (0.0, 0.0, 0.0, 1.0)
_RC_KEYS = (
    "text.color",
    "axes.facecolor",
    "figure.facecolor",
    "axes.labelcolor",
    "xtick.color",
    "ytick.color",
    "grid.color",
    "axes.edgecolor",
    "savefig.facecolor",
)


def _capture(module, render_fn, tmp_path: Path, dark: bool):
    captured: dict[str, object] = {}
    original = module.save_and_close

    def capture(output_path, dark=True, fig=None):
        captured["fig"] = fig if fig is not None else plt.gcf()

    module.save_and_close = capture
    try:
        render_fn(tmp_path / "figure.png", dark=dark)
    finally:
        module.save_and_close = original
    fig = captured["fig"]
    assert fig is not None, "renderer never reached save_and_close"
    return fig


def _legend_frames(fig):
    return [ax.get_legend() for ax in fig.axes if ax.get_legend() is not None]


def _rc_snapshot() -> dict[str, object]:
    return {key: plt.rcParams[key] for key in _RC_KEYS}


@pytest.mark.parametrize("name,render_fn,module", _RENDERERS)
def test_light_mode_renders_white_axes_and_light_legends(
    tmp_path: Path, name: str, render_fn, module
) -> None:
    fig = _capture(module, render_fn, tmp_path, dark=False)
    try:
        for ax in fig.axes:
            assert to_rgba(ax.get_facecolor()) == _WHITE, f"{name}: {ax.get_facecolor()}"
        for legend in _legend_frames(fig):
            frame = legend.get_frame().get_facecolor()
            assert to_rgba(frame)[:3] == (1.0, 1.0, 1.0), f"{name}: legend frame {frame}"
            for text in legend.get_texts():
                assert to_rgba(text.get_color()) == _BLACK, (
                    f"{name}: legend label {text.get_color()}"
                )
    finally:
        plt.close(fig)


@pytest.mark.parametrize("name,render_fn,module", _RENDERERS)
def test_dark_mode_renders_dark_axes_and_dark_legends(
    tmp_path: Path, name: str, render_fn, module
) -> None:
    dark_bg = to_rgba(core.COLORS["background"])
    frame_bg = to_rgba(core.COLORS["background_light"])
    label_fg = to_rgba(core.COLORS["text_light"])
    fig = _capture(module, render_fn, tmp_path, dark=True)
    try:
        for ax in fig.axes:
            assert to_rgba(ax.get_facecolor()) == dark_bg, f"{name}: {ax.get_facecolor()}"
        for legend in _legend_frames(fig):
            frame = legend.get_frame().get_facecolor()
            assert to_rgba(frame)[:3] == frame_bg[:3], f"{name}: legend frame {frame}"
            for text in legend.get_texts():
                assert to_rgba(text.get_color()) == label_fg, (
                    f"{name}: legend label {text.get_color()}"
                )
    finally:
        plt.close(fig)


@pytest.mark.parametrize("dark", [True, False])
def test_render_does_not_mutate_global_rcparams(tmp_path: Path, dark: bool) -> None:
    before = _rc_snapshot()
    fig = _capture(
        historic_ratio_module, render_historic_ratio, tmp_path, dark=dark
    )
    plt.close(fig)
    assert _rc_snapshot() == before


@pytest.mark.parametrize("dark", [True, False])
def test_setup_figure_does_not_mutate_global_rcparams(dark: bool) -> None:
    before = _rc_snapshot()
    fig, ax = core.setup_figure(title="Test", dark=dark)
    try:
        expected = to_rgba(core.COLORS["background"]) if dark else _WHITE
        assert to_rgba(fig.get_facecolor()) == expected
        assert to_rgba(ax.get_facecolor()) == expected
    finally:
        plt.close(fig)
    assert _rc_snapshot() == before


def test_timeline_title_reports_plotted_span(tmp_path: Path) -> None:
    fig = _capture(timeline_module, render_timeline, tmp_path, dark=False)
    try:
        title = fig.axes[0].get_title()
    finally:
        plt.close(fig)
    assert "1710–2026" in title
    assert "1900" not in title
