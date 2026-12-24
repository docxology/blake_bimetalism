"""
Bank of England Note Issuance vs. Physical Gold Reserves (1790–1821).

Renders the divergence between fiduciary paper credit and physical gold
subsistence during the Bank Restriction Period, annotating the 1797 Suspension,
the 1816 Coinage Act, and the 1821 Resumption. Includes the ratio of coverage
as a secondary line to make the abstraction gap quantitative.
"""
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


def render_historic_reserves(output_path: Path, dark: bool = False) -> None:
    """Compare embedded approximations of notes and reserves during restriction."""

    years    = [1790, 1793, 1795, 1797, 1799, 1801, 1803, 1805,
                1807, 1809, 1811, 1813, 1815, 1816, 1818, 1820, 1821]
    notes    = [10.0, 11.5, 14.0, 16.5, 15.8, 16.2, 16.8, 17.5,
                19.0, 21.0, 23.0, 26.5, 28.5, 27.0, 25.5, 22.0, 20.5]
    reserves = [ 8.0,  7.2,  6.5,  1.1,  4.2,  5.0,  5.8,  6.0,
                 4.5,  3.8,  3.2,  2.5,  2.0,  3.0,  5.5,  9.0, 11.8]

    notes_arr    = np.array(notes)
    reserves_arr = np.array(reserves)
    coverage_pct = (reserves_arr / notes_arr) * 100  # % reserve coverage

    fig, (ax, ax2) = plt.subplots(
        2, 1, figsize=(14, 10), sharex=True,
        gridspec_kw={'height_ratios': [3, 1.2]},
        constrained_layout=True
    )

    # ── Top panel: notes vs reserves ──────────────────────────────────────────
    apply_style(fig, ax, dark=dark)

    ax.fill_between(years, notes, color='#e53e3e', alpha=0.30,
                    label='Fiduciary Paper Credit (Notes Issued, £M)')
    ax.fill_between(years, reserves, color='#d69e2e', alpha=0.55,
                    label='Physical Gold Reserves (£M)')
    ax.fill_between(years, reserves, notes,
                    where=(np.array(notes) > np.array(reserves)),
                    color=COLORS['border'], alpha=0.20, interpolate=True,
                    label='Uncovered Credit Gap')

    ax.plot(years, notes,    color=COLORS['orc_fire'],    linewidth=3, marker='o', markersize=8, zorder=5)
    ax.plot(years, reserves, color=COLORS['gold_light'],  linewidth=3, marker='o', markersize=8, zorder=5)

    # Key event vlines and mode-aware callouts
    events_top = [
        (1797, 'orc_fire', '1797: Suspension\nof Specie'),
        (1816, 'urizenic_blue', '1816: Coinage Act\n(Gold Std)'),
        (1821, 'eden', '1821: Bank resumes\nCash Payments'),
    ]
    event_annotations = []
    for xv, token, lbl in events_top:
        col = COLORS[token]
        ax.axvline(x=xv, color=col, linestyle=':', alpha=0.90, linewidth=2)
        event_annotations.append(ax.annotate(
            lbl,
            xy=(xv, 23.5),
            xytext=(xv, 26.5),
            ha='center', va='bottom', fontsize=MIN_FONT - 1, fontweight='bold',
            color=ink(token, dark),
            bbox=dict(
                facecolor=COLORS['background'] if dark else 'white',
                edgecolor=col, boxstyle='round,pad=0.35', alpha=0.9,
            ),
            arrowprops=dict(arrowstyle='->', color=col, lw=1.5),
        ))

    # Blakean annotation
    ax.text(1808, 16.8, "Bank Restriction:\nNotes displace coin",
            color='white' if dark else 'black', style='italic', fontsize=MIN_FONT, ha='center',
            bbox=dict(facecolor=COLORS['box_fill_dark'] if dark else COLORS['box_fill_light'], 
                      edgecolor=COLORS['orc_fire'],
                      boxstyle='round,pad=0.5', alpha=0.85))

    ax.set_title(
        "Illustrative Bank of England Notes and Gold Reserves (1790–1821)",
        color='white' if dark else 'black', pad=22, fontsize=24, fontweight='bold', fontfamily='serif',
    )
    ax.set_ylabel('Millions (£ Sterling)', color=COLORS['text_light'] if dark else 'black',
                  fontsize=18, labelpad=10)
    ax.set_ylim(0, 40)
    ax.grid(True, color=COLORS['grid'] if dark else '#e2e8f0', linestyle=':')
    style_axes_spines(ax, dark=dark)
    ax.tick_params(colors=COLORS['text_light'] if dark else 'black', labelsize=MIN_FONT)
    default_legend(ax, dark=dark, loc='upper left')
    layout_annotations(fig, ax, event_annotations, direction=1, gap_px=6)

    # ── Bottom panel: reserve coverage ratio ──────────────────────────────────
    apply_style(fig, ax2, dark=dark)
    ax2.plot(years, coverage_pct, color=COLORS['chart_yellow'], linewidth=2.5,
             marker='D', markersize=7, label='Reserve Coverage (%)')
    ax2.fill_between(years, coverage_pct, 0,
                     color=COLORS['chart_yellow'], alpha=0.20)
    ax2.axhline(y=100, color=COLORS['eden'], linestyle='--', linewidth=1.5,
                alpha=0.7, label='100 % (Full Reserve)')
    ax2.axvline(x=1797, color=COLORS['orc_fire'], linestyle=':', alpha=0.75, linewidth=1.5)
    ax2.axvline(x=1821, color=COLORS['eden'],     linestyle=':', alpha=0.75, linewidth=1.5)

    ax2.set_ylabel('Reserve\nCoverage (%)', color=COLORS['text_light'] if dark else 'black',
                   fontsize=MIN_FONT, labelpad=8)
    ax2.set_xlabel('Year', color=COLORS['text_light'] if dark else 'black', fontsize=18, labelpad=8)
    ax2.set_ylim(0, 120)
    ax2.grid(True, color=COLORS['grid'] if dark else '#e2e8f0', linestyle=':')
    style_axes_spines(ax2, dark=dark)
    ax2.tick_params(colors=COLORS['text_light'] if dark else 'black', labelsize=MIN_FONT)
    default_legend(ax2, dark=dark, loc='upper right')
    ax2.text(1801, 48, '1797 scenario point: ~6.7 %',
             color=ink('orc_fire', dark), fontsize=MIN_FONT - 1, fontstyle='italic')

    # Source footnote
    ax2.text(0.01, 0.04,
             "Notes and reserves: embedded approximate points. Coverage is reserves divided by notes.",
             transform=ax2.transAxes, fontsize=MIN_FONT - 1, color=ink('text_muted', dark),
             va='bottom', ha='left', fontstyle='italic')

    save_and_close(output_path, dark=dark, fig=fig)
