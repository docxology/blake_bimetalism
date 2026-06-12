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

from .core import COLORS, MIN_FONT, apply_style, default_legend, save_and_close, style_axes_spines


def render_historic_reserves(output_path: Path, dark: bool = False) -> None:
    """Renders empirical divergence of Bank of England note issuance vs.
    gold reserves (1790–1821), showing the Urizenic credit expansion."""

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
    ax.set_facecolor(COLORS['background'])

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

    # Key event vlines
    events_top = [
        (1797, COLORS['orc_fire'],       '1797: Suspension\nof Specie', 'right'),
        (1816, COLORS['urizenic_blue'],  '1816: Coinage Act\n(Gold Std)', 'left'),
        (1821, COLORS['eden'],           "1821: Peel's Act\nResumption", 'right'),
    ]
    for xv, col, lbl, side in events_top:
        ax.axvline(x=xv, color=col, linestyle=':', alpha=0.90, linewidth=2)
        xtext = xv + 0.4 if side == 'left' else xv - 0.4
        ha    = 'left' if side == 'left' else 'right'
        ax.text(xtext, 24.5, lbl, color=col, rotation=90, va='center',
                ha=ha, fontsize=MIN_FONT, fontweight='bold')

    # Blakean annotation
    ax.text(1808, 16.8, "Urizen's Allegoric Riches:\nPaper displaces Gold",
            color='white' if dark else 'black', style='italic', fontsize=MIN_FONT, ha='center',
            bbox=dict(facecolor=COLORS['box_fill_dark'] if dark else COLORS['box_fill_light'], 
                      edgecolor=COLORS['orc_fire'],
                      boxstyle='round,pad=0.5', alpha=0.85))

    ax.set_title(
        "The Flight of Credit: Bank of England Notes vs. Gold Reserves (1790–1821)",
        color='white' if dark else 'black', pad=22, fontsize=24, fontweight='bold', fontfamily='serif',
    )
    ax.set_ylabel('Millions (£ Sterling)', color=COLORS['text_light'] if dark else 'black',
                  fontsize=18, labelpad=10)
    ax.set_ylim(0, 32)
    ax.grid(True, color=COLORS['grid'] if dark else '#e2e8f0', linestyle=':')
    style_axes_spines(ax, dark=dark)
    ax.tick_params(colors=COLORS['text_light'] if dark else 'black', labelsize=MIN_FONT)
    default_legend(ax, dark=dark, loc='upper left')

    # ── Bottom panel: reserve coverage ratio ──────────────────────────────────
    ax2.set_facecolor(COLORS['background'])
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
    style_axes_spines(ax2)
    ax2.tick_params(colors=COLORS['text_light'] if dark else 'black', labelsize=MIN_FONT)
    default_legend(ax2, loc='upper right')
    ax2.text(1806, 8, 'Nadir: ~6.7 % (1797 Suspension)',
             color=COLORS['orc_fire'], fontsize=MIN_FONT - 1, fontstyle='italic')

    # Source footnote
    ax2.text(0.01, 0.04,
             "Sources: Clapham 1944; Fetter 1965; Tooke 1838 (£M approximate annual averages)",
             transform=ax2.transAxes, fontsize=MIN_FONT - 1, color=COLORS['text_muted'],
             va='bottom', ha='left', fontstyle='italic')

    save_and_close(output_path, dark=dark, fig=fig)
