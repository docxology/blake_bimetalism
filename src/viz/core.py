
import matplotlib.pyplot as plt
import numpy as np  # re-exported to the renderers alongside the shared styling helpers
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
