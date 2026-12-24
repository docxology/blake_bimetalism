"""Illustrative gold-to-silver ratios and Fed assets with scenario markers."""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

from .core import (
    COLORS,
    MIN_FONT,
    apply_style,
    default_legend,
    ink,
    layout_annotations,
    save_and_close,
    style_axes_spines,
)


def render_gsr_contemporary(output_path: Path, dark: bool = False) -> None:
    """Plot embedded approximate knots, reference ratios, and a 2026 scenario."""
    # The retained arrays have mixed intervals and no dated benchmark ledger.
    years = [
        2010.0, 2011.0, 2011.5, 2012.0, 2013.0, 2014.0, 2015.0,
        2016.0, 2017.0, 2018.0, 2019.0,
        2020.0, 2020.25, 2020.5, 2020.75,
        2021.0, 2021.25, 2021.5, 2021.75,
        2022.0, 2022.25, 2022.5, 2022.75,
        2023.0, 2023.25, 2023.5, 2023.75,
        2024.0, 2024.25, 2024.5, 2024.75,
        2025.0, 2025.25, 2025.5, 2025.75,
        2026.0, 2026.08, 2026.25,
    ]
    gsr = [
        68.0, 41.0, 44.0, 53.0, 62.0, 65.0, 74.0,
        72.0, 77.0, 82.0, 86.0,
        89.0, 125.45, 101.0, 79.0,
        69.0, 68.0, 72.0, 75.0,
        79.0, 80.0, 91.0, 83.0,
        82.0, 79.0, 79.0, 81.0,
        88.0, 82.0, 83.0, 85.0,
        90.0, 80.0, 72.0, 65.0,
        55.0, 46.0, 63.0,
    ]

    # ── Fed balance sheet proxy (trillions USD, annual) ───────────────────────
    fed_years  = [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018,
                  2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
    fed_bs     = [ 2.3,  2.9,  2.9,  3.8,  4.5,  4.5,  4.5,  4.4,  4.1,
                   4.2,  7.4,  8.8,  8.5,  7.8,  7.0,  6.8,  6.5]

    years_arr = np.array(years)
    gsr_arr   = np.array(gsr)

    fig, (ax, ax2) = plt.subplots(
        2, 1, figsize=(18, 12), sharex=False,
        gridspec_kw={'height_ratios': [3, 1.2]},
        constrained_layout=True,
    )

    # ── Top panel: GSR ────────────────────────────────────────────────────────
    apply_style(fig, ax, dark=dark)

    # Fiat expansion shading
    ax.axvspan(2020.0, 2021.0, alpha=0.14, color=COLORS['orc_fire'], zorder=0,
               label='2020–2021 context window')

    # Reference lines
    ax.axhline(y=15.21, color=COLORS['gold_light'], linestyle=':', linewidth=1.6, alpha=0.55)
    ax.text(2010.15, 17.8, "Newton's 1717 Mint Ratio (15.21 : 1)",
            color=ink('gold_light', dark), fontsize=MIN_FONT, alpha=0.75 if dark else 1.0,
            fontstyle='italic')

    ax.axhline(y=16.0, color=COLORS['eden'], linestyle=':', linewidth=1.2, alpha=0.38)
    ax.text(2021.4, 14.0, "Bryan's 16:1 Free Silver",
            color=ink('eden', dark), fontsize=MIN_FONT - 1, alpha=0.60 if dark else 1.0,
            fontstyle='italic')

    historical = years_arr < 2026
    scenario = years_arr >= 2025.75
    ax.plot(years_arr[historical], gsr_arr[historical],
            color=COLORS['silver_light'], linewidth=3.2, zorder=4,
            marker='.', label='Embedded approximate ratio knots')
    ax.plot(years_arr[scenario], gsr_arr[scenario],
            color=COLORS['chart_yellow'], linewidth=2.4, linestyle='--',
            marker='D', zorder=4, label='2026 illustrative scenario')

    # Zone bands
    ax.axhspan( 0,  60, alpha=0.07, color=COLORS['chart_yellow'])
    ax.axhspan(85, 135, alpha=0.07, color=COLORS['orc_fire'])
    ax.text(2024.5, 30, 'Illustrative\nLower Band',
            ha='center', va='center', fontsize=MIN_FONT, color=ink('chart_yellow', dark),
            alpha=0.85 if dark else 1.0, fontstyle='italic')
    ax.text(2010.8, 113, 'Illustrative\nUpper Band',
            ha='center', va='center', fontsize=MIN_FONT, color=ink('orc_fire', dark),
            alpha=0.85 if dark else 1.0, fontstyle='italic')

    # Event annotations
    events = [
        (2020.25, 125.45, 'orc_fire',       'COVID-era illustrative knot\n(2020)',     'center', -0.9, 113.0, 'top'),
        (2021.0,   69.0,  'urizenic_blue',  'Silver Squeeze\n(Feb 2021)',                'left',    0.05, 82.0, 'bottom'),
        (2022.25,  80.0,  'generation',     'Russian reserve freeze\n(2022 context)',    'left',    0.05, 98.0, 'bottom'),
        (2023.5,   79.0,  'accent_violet',  'BRICS+ Summit\nJohannesburg (Aug 2023)',    'right',  -0.18, 86.0, 'bottom'),
        (2026.08,  46.0,  'chart_yellow',   '2026 scenario knot\n46:1 illustration',     'right',  -0.05, 60.0, 'bottom'),
    ]
    event_annotations = []
    for (xv, yv, token, label, ha, xoff, y_text, va) in events:
        col = COLORS[token]
        ax.axvline(x=xv, color=col, linestyle='--', alpha=0.65, linewidth=1.8, zorder=3)
        ax.plot(xv, yv, 'o', color=col, markersize=11, zorder=7)
        event_annotations.append(ax.annotate(
            label,
            xy=(xv, yv),
            xytext=(xv + xoff, y_text),
            fontsize=MIN_FONT - 1, color=ink(token, dark), fontweight='bold',
            ha=ha, va=va,
            arrowprops=dict(arrowstyle='->', color=col, lw=1.5),
            bbox=dict(
                facecolor=COLORS['box_fill_dark'] if dark else COLORS['box_fill_light'],
                edgecolor=col, boxstyle='round,pad=0.45', alpha=0.92,
            ),
        ))

    ax.set_title(
        'Illustrative Gold-to-Silver Ratios and Federal Reserve Assets (2010–2026)',
        color='white' if dark else 'black', fontsize=26, fontweight='bold', fontfamily='serif', pad=22,
    )
    ax.set_ylabel('Ounces of Silver per Ounce of Gold (GSR)',
                  color=COLORS['text_light'] if dark else 'black', fontsize=18, labelpad=10)
    ax.set_xlim(2009.5, 2026.6)
    ax.set_ylim(0, 140)
    ax.tick_params(colors=COLORS['text_light'] if dark else 'black', labelsize=MIN_FONT)
    ax.grid(True, color=COLORS['grid'] if dark else '#e2e8f0', linestyle=':', alpha=0.55)
    style_axes_spines(ax, dark=dark)
    default_legend(ax, dark=dark, loc='upper left')
    layout_annotations(fig, ax, event_annotations, direction=1, gap_px=8)

    # ── Bottom panel: Fed balance sheet ──────────────────────────────────────
    apply_style(fig, ax2, dark=dark)
    ax2.fill_between(fed_years[:-1], fed_bs[:-1], color=COLORS['orc_fire'], alpha=0.25)
    ax2.plot(fed_years[:-1], fed_bs[:-1], color=COLORS['orc_fire'], linewidth=3,
             marker='D', markersize=6, label='Embedded annual approximations ($T)')
    ax2.plot(fed_years[-2:], fed_bs[-2:], color=COLORS['chart_yellow'], linewidth=2.4,
             linestyle='--', marker='D', markersize=6, label='2026 illustrative scenario')
    ax2.axvline(x=2020, color=COLORS['orc_fire'], linestyle=':', alpha=0.7, linewidth=1.5)
    ax2.axvline(x=2022, color=COLORS['generation'], linestyle=':', alpha=0.6, linewidth=1.4)
    ax2.set_ylabel('Fed Balance\nSheet ($T)', color=COLORS['text_light'] if dark else 'black',
                   fontsize=MIN_FONT, labelpad=8)
    ax2.set_xlabel('Year', color=COLORS['text_light'] if dark else 'black', fontsize=18, labelpad=8)
    ax2.set_xlim(2009.5, 2026.6)
    ax2.set_ylim(0, 11)
    ax2.grid(True, color=COLORS['grid'] if dark else '#e2e8f0', linestyle=':', alpha=0.5)
    style_axes_spines(ax2, dark=dark)
    ax2.tick_params(colors=COLORS['text_light'] if dark else 'black', labelsize=MIN_FONT)
    default_legend(ax2, dark=dark, loc='upper left')

    # Evidence scope
    ax2.text(0.01, 0.04,
             "Embedded approximate knots; line segments interpolate. Dashed series: scenario.",
             transform=ax2.transAxes, fontsize=MIN_FONT - 1, color=ink('text_muted', dark),
             va='bottom', ha='left', fontstyle='italic')

    save_and_close(output_path, dark=dark, fig=fig)
