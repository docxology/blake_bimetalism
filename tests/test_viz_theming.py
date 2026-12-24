"""Theme and span regression tests for the programmatic figure renderers.

Figures are captured at the thin ``save_and_close`` I/O boundary so the live
Matplotlib artists can be inspected. All rendering logic runs for real.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pytest
from matplotlib.colors import to_rgba
from matplotlib.text import Annotation, Text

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


def _relative_luminance(color) -> float:
    rgba = to_rgba(color)

    def channel(value: float) -> float:
        return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4

    return (
        0.2126 * channel(rgba[0])
        + 0.7152 * channel(rgba[1])
        + 0.0722 * channel(rgba[2])
    )


def _contrast_ratio(first, second) -> float:
    high = max(_relative_luminance(first), _relative_luminance(second))
    low = min(_relative_luminance(first), _relative_luminance(second))
    return (high + 0.05) / (low + 0.05)


def _composite(foreground, background):
    rgba = to_rgba(foreground)
    under = to_rgba(background)
    alpha = rgba[3]
    return tuple(
        rgba[index] * alpha + under[index] * (1 - alpha) for index in range(3)
    ) + (1.0,)


def _text_extent(artist, renderer):
    return Text.get_window_extent(artist, renderer)


def _overlaps(first, second, gap: float = 2.0) -> bool:
    return not (
        first.x1 + gap <= second.x0
        or second.x1 + gap <= first.x0
        or first.y1 + gap <= second.y0
        or second.y1 + gap <= first.y0
    )


def _assert_clean_text_group(fig, ax, texts) -> None:
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    axes_bbox = ax.get_window_extent(renderer)
    extents = {}
    for text in texts:
        bbox = _text_extent(text, renderer)
        extents[text] = bbox
        assert bbox.x0 >= axes_bbox.x0 - 1, f"clipped left: {text.get_text()!r}"
        assert bbox.x1 <= axes_bbox.x1 + 1, f"clipped right: {text.get_text()!r}"
        assert bbox.y0 >= axes_bbox.y0 - 1, f"clipped bottom: {text.get_text()!r}"
        assert bbox.y1 <= axes_bbox.y1 + 1, f"clipped top: {text.get_text()!r}"
    items = list(extents.items())
    for index, (first, first_bbox) in enumerate(items):
        for second, second_bbox in items[index + 1:]:
            assert not _overlaps(first_bbox, second_bbox), (
                f"{first.get_text()!r} overlaps {second.get_text()!r}"
            )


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


def test_light_text_palette_meets_contrast_on_light_backgrounds() -> None:
    for token, color in core.LIGHT_TEXT_COLORS.items():
        for background in ("#ffffff", core.COLORS["box_fill_light"]):
            ratio = _contrast_ratio(color, background)
            assert ratio >= 4.5, f"{token} {color} on {background} is {ratio:.2f}:1"


@pytest.mark.parametrize("name,render_fn,module", _RENDERERS)
def test_light_mode_text_artists_meet_contrast(
    tmp_path: Path, name: str, render_fn, module
) -> None:
    fig = _capture(module, render_fn, tmp_path, dark=False)
    try:
        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
        for ax in fig.axes:
            axes_background = to_rgba(ax.get_facecolor())
            artists = [*ax.texts, ax.title, ax.xaxis.label, ax.yaxis.label]
            for artist in artists:
                content = artist.get_text()
                if not content.strip():
                    continue
                foreground = to_rgba(artist.get_color())
                alpha = artist.get_alpha()
                if alpha is not None:
                    foreground = (
                        foreground[0],
                        foreground[1],
                        foreground[2],
                        foreground[3] * alpha,
                    )
                bbox_patch = artist.get_bbox_patch()
                if bbox_patch is not None:
                    patch_color = to_rgba(bbox_patch.get_facecolor())
                    patch_alpha = bbox_patch.get_alpha()
                    if patch_alpha is not None:
                        patch_color = (
                            patch_color[0],
                            patch_color[1],
                            patch_color[2],
                            patch_color[3] * patch_alpha,
                        )
                    background = _composite(patch_color, axes_background)
                else:
                    background = axes_background
                ratio = _contrast_ratio(
                    _composite(foreground, background), background
                )
                weight = artist.get_fontweight()
                large = artist.get_fontsize() >= 18 or (
                    artist.get_fontsize() >= 14
                    and weight in ("bold", "semibold", 600, 700, 800, 900)
                )
                threshold = 3.0 if large else 4.5
                assert ratio >= threshold, (
                    f"{name}: {content[:40]!r} has {ratio:.2f}:1 contrast"
                )
    finally:
        plt.close(fig)


@pytest.mark.parametrize("dark", [False, True])
def test_timeline_annotations_do_not_overlap_or_clip(
    tmp_path: Path, dark: bool
) -> None:
    fig = _capture(timeline_module, render_timeline, tmp_path, dark=dark)
    try:
        ax = fig.axes[0]
        annotations = [text for text in ax.texts if isinstance(text, Annotation)]
        assert len(annotations) >= 16
        texts = [text for text in ax.texts if text.get_text().strip()]
        _assert_clean_text_group(fig, ax, texts)
    finally:
        plt.close(fig)


@pytest.mark.parametrize("dark", [False, True])
def test_fourfold_text_does_not_overlap_or_clip(tmp_path: Path, dark: bool) -> None:
    fig = _capture(fourfold_module, render_fourfold_mapping, tmp_path, dark=dark)
    try:
        ax = fig.axes[0]
        texts = [text for text in ax.texts if text.get_text().strip()]
        assert len(texts) >= 16
        _assert_clean_text_group(fig, ax, texts)
    finally:
        plt.close(fig)


@pytest.mark.parametrize("dark", [False, True])
def test_gsr_annotations_stay_below_title_and_separate(
    tmp_path: Path, dark: bool
) -> None:
    fig = _capture(gsr_module, render_gsr_contemporary, tmp_path, dark=dark)
    try:
        ax = fig.axes[0]
        annotations = [text for text in ax.texts if isinstance(text, Annotation)]
        assert len(annotations) == 5
        _assert_clean_text_group(fig, ax, annotations)
        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
        title_bbox = ax.title.get_window_extent(renderer)
        covid = next(
            text for text in annotations if "COVID-era" in text.get_text()
        )
        assert _text_extent(covid, renderer).y1 <= title_bbox.y0
    finally:
        plt.close(fig)


@pytest.mark.parametrize("dark", [False, True])
def test_reserves_annotations_and_footnote_do_not_overlap(
    tmp_path: Path, dark: bool
) -> None:
    fig = _capture(historic_reserves_module, render_historic_reserves, tmp_path, dark=dark)
    try:
        for ax in fig.axes:
            texts = [text for text in ax.texts if text.get_text().strip()]
            _assert_clean_text_group(fig, ax, texts)
    finally:
        plt.close(fig)
