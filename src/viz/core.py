
import matplotlib.pyplot as plt
import numpy as np  # re-exported to the renderers alongside the shared styling helpers
from matplotlib.text import Text
from pathlib import Path
from typing import Any

# Refined Blakean color palette
COLORS = {
    'gold': '#d4af37',
    'gold_light': '#f6e05e',
    'silver': '#c0c0c0',
    'silver_light': '#e2e8f0',
    'primary': '#1D3557',
    'accent': '#E63946',
    'background': '#0d1117',
    'background_light': '#1a202c',
    'ulro': '#d9534f',
    'generation': '#f0ad4e',
    'beulah': '#5bc0de',
    'eden': '#5cb85c',
    'orc_fire': '#fc8181',
    'urizenic_blue': '#63b3ed',
    'text_light': '#e2e8f0',
    'text_muted': '#a0aec0',  # Lightened for better dark mode accessibility
    'grid': '#2d3748',
    'border': '#4a5568',
    'chart_yellow': '#ecc94b',
    'accent_magenta': '#ed64a6',
    'accent_violet': '#b794f4',
    'box_fill_dark': '#1a202c',
    'box_fill_light': '#f7fafc',
    'box_edge': '#4a5568',
}

MIN_FONT = 16  # Accessibility floor

# Dark-mode accents are tuned for a near-black canvas. The light-mode
# equivalents are dark inks that keep text at >= 4.5:1 contrast on white and
# on the light box fill while leaving the dark palette untouched.
LIGHT_TEXT_COLORS = {
    'gold': '#8a5a00',
    'gold_light': '#8a5a00',
    'silver': '#4a5568',
    'silver_light': '#4a5568',
    'ulro': '#b02a37',
    'generation': '#8a5a00',
    'beulah': '#1f6f8b',
    'eden': '#2f6b3a',
    'orc_fire': '#b02a37',
    'urizenic_blue': '#1D3557',
    'chart_yellow': '#7a5c00',
    'accent_magenta': '#a61c5c',
    'accent_violet': '#5b3ea8',
    'text_muted': '#4a5568',
}


def ink(token: str, dark: bool = True) -> str:
    """Return the readable text colour for ``token`` in the active theme."""
    if dark:
        return COLORS[token]
    return LIGHT_TEXT_COLORS.get(token, COLORS[token])


def _shift_position(ax: plt.Axes, artist: Any, dx: float, dy: float) -> None:
    """Shift an artist's data-space position by a display-space offset."""
    x, y = ax.transData.transform(artist.get_position())
    artist.set_position(ax.transData.inverted().transform((x + dx, y + dy)))


def _overlaps(first: Any, second: Any, gap: float = 0.0) -> bool:
    return not (
        first.x1 + gap <= second.x0
        or second.x1 + gap <= first.x0
        or first.y1 + gap <= second.y0
        or second.y1 + gap <= first.y0
    )


def _text_extent(annotation: Any, renderer: Any) -> Any:
    """Return the text-only extent, excluding annotation leader arrows."""
    return Text.get_window_extent(annotation, renderer)


def layout_annotations(
    fig: plt.Figure,
    ax: plt.Axes,
    annotations: list[Any],
    *,
    direction: float = 1.0,
    gap_px: float = 6.0,
    margin_px: float = 4.0,
    max_rows: int = 14,
) -> None:
    """Clamp annotations into the axes and stack colliding labels into rows.

    Call after the axes limits are final. Annotation anchors stay fixed; only
    text positions (and therefore leader arrows) move. ``direction`` is +1 to
    stack upward and -1 to stack downward.
    """
    if not annotations:
        return

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    axes_bbox = ax.get_window_extent(renderer)
    placed: list[Any] = []

    def clamp(annotation: Any) -> Any:
        for _ in range(10):
            bbox = _text_extent(annotation, renderer)
            dx = dy = 0.0
            if bbox.x0 < axes_bbox.x0 + margin_px:
                dx = axes_bbox.x0 + margin_px - bbox.x0
            elif bbox.x1 > axes_bbox.x1 - margin_px:
                dx = axes_bbox.x1 - margin_px - bbox.x1
            if bbox.y0 < axes_bbox.y0 + margin_px:
                dy = axes_bbox.y0 + margin_px - bbox.y0
            elif bbox.y1 > axes_bbox.y1 - margin_px:
                dy = axes_bbox.y1 - margin_px - bbox.y1
            if dx == 0.0 and dy == 0.0:
                break
            _shift_position(ax, annotation, dx, dy)
        return _text_extent(annotation, renderer)

    ordered = sorted(
        annotations, key=lambda item: _text_extent(item, renderer).x0
    )
    for annotation in ordered:
        base_bbox = clamp(annotation)
        base_x, base_y = ax.transData.transform(annotation.get_position())
        step = base_bbox.height + gap_px
        chosen = None

        for sign in (direction, -direction):
            for row in range(max_rows + 1):
                candidate_pos = ax.transData.inverted().transform(
                    (base_x, base_y + sign * row * step)
                )
                annotation.set_position(candidate_pos)
                bbox = _text_extent(annotation, renderer)
                inside = (
                    bbox.y0 >= axes_bbox.y0 + margin_px
                    and bbox.y1 <= axes_bbox.y1 - margin_px
                )
                if inside and not any(_overlaps(bbox, other, gap_px) for other in placed):
                    chosen = bbox
                    break
            if chosen is not None:
                break

        if chosen is None:
            annotation.set_position(
                ax.transData.inverted().transform((base_x, base_y))
            )
            chosen = base_bbox
        placed.append(chosen)


def apply_style(fig: plt.Figure, ax: plt.Axes, dark: bool = True) -> None:
    """Apply shared figure/axes facecolors (supports dark or light).

    Styling is applied to the figure and axes directly so rendering never
    mutates the process-global ``matplotlib.rcParams``.
    """
    bg = COLORS['background'] if dark else 'white'
    text_color = 'white' if dark else 'black'

    fig.set_facecolor(bg)
    ax.set_facecolor(bg)
    ax.tick_params(colors=text_color)
    for label in (ax.xaxis.label, ax.yaxis.label):
        label.set_color(text_color)
    for spine in ax.spines.values():
        spine.set_color(text_color)


def style_axes_spines(ax: plt.Axes, show_top_right: bool = False, dark: bool = True) -> None:
    """Hide top/right; style bottom/left like historic ratio/reserves charts."""
    border_color = COLORS['border'] if dark else 'black'
    for spine in ('bottom', 'left'):
        ax.spines[spine].set_color(border_color)
    for spine in ('top', 'right'):
        ax.spines[spine].set_visible(show_top_right)


def default_legend(ax: plt.Axes, dark: bool = True, **kwargs: Any) -> Any:
    """Legend with Blakean theme defaults; kwargs override."""
    defaults: dict[str, Any] = {
        'facecolor': COLORS['background_light'] if dark else 'white',
        'edgecolor': COLORS['border'] if dark else 'black',
        'labelcolor': COLORS['text_light'] if dark else 'black',
        'fontsize': MIN_FONT,
        'framealpha': 0.92,
    }
    defaults.update(kwargs)
    return ax.legend(**defaults)


def setup_figure(figsize=(12, 8), title=None, dark=True):
    """Create a figure with consistent Blakean styling (no global style mutation)."""
    fig, ax = plt.subplots(figsize=figsize, constrained_layout=True)
    apply_style(fig, ax, dark=dark)
    if title:
        color = 'white' if dark else 'black'
        ax.set_title(
            title,
            fontsize=24,
            fontweight='bold',
            fontfamily='serif',
            pad=25,
            color=color,
        )
    return fig, ax


def save_and_close(output_path: Path, dark: bool = True, fig: plt.Figure | None = None) -> None:
    """Save figure at 300 DPI and close. Pass ``fig`` when colorbars attach to a specific figure."""
    bg = COLORS['background'] if dark else 'white'
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig_save = fig if fig is not None else plt.gcf()
    fig_save.savefig(output_path, dpi=300, bbox_inches='tight', facecolor=bg)
    plt.close(fig_save)
