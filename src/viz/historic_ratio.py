"""
Historic Gold-to-Silver Ratio: Transatlantic Arbitrage Dynamics (1717–1873).

Plots Newton's frozen English Mint Ratio (15.21:1), Hamilton's US Mint Ratio
(15:1 → 16:1 after 1834), and the fluctuating European market reality, with
fill-between regions encoding the Gresham 'escape velocity' profit margins.
Annotates five key monetary events with rotated labels.
"""
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

from .core import COLORS, MIN_FONT, apply_style, default_legend, save_and_close, style_axes_spines


def render_historic_ratio(output_path: Path, dark: bool = False) -> None:
    """Renders empirical divergence between Newton's 1717 Mint Ratio, Hamilton's US ratio,
    and the European Market Ratio, showing the transatlantic arbitrage dynamics (1717–1873)."""

    # ── UK context data ───────────────────────────────────────────────────────
    years_uk = [
        1717, 1720, 1725, 1730, 1735, 1740, 1745, 1750, 1755,
        1760, 1765, 1770, 1775, 1780, 1785, 1790, 1795, 1797,
        1800, 1805, 1810, 1814, 1816,
    ]
    market_ratio = [
        15.13, 15.04, 14.92, 14.81, 14.78, 14.94, 14.70, 14.55, 14.30,
        14.14, 14.41, 14.62, 14.75, 14.72, 14.85, 14.90, 15.32, 15.45,
        15.68, 15.62, 15.77, 15.04, 15.20,
    ]
    mint_ratio_uk = [15.21] * len(years_uk)

    # ── US context data ───────────────────────────────────────────────────────
    years_us = [1792, 1795, 1800, 1805, 1810, 1815, 1820, 1825, 1830, 1834,
                1840, 1845, 1850, 1855, 1860, 1865, 1870, 1873]
    mint_ratio_us = [15.0, 15.0, 15.0, 15.0, 15.0, 15.0, 15.0, 15.0, 15.0,
                     16.0, 16.0, 16.0, 16.0, 16.0, 16.0, 16.0, 16.0, 16.0]

    # ── Extended market ratio (full span to 1873) ─────────────────────────────
    years_market_ext = [
        1717, 1720, 1730, 1740, 1750, 1760, 1770, 1780, 1790, 1797,
        1800, 1810, 1816, 1820, 1830, 1840, 1850, 1860, 1870, 1873,
    ]
    market_ratio_ext = [
        15.13, 15.04, 14.81, 14.94, 14.55, 14.14, 14.62, 14.72, 14.90, 15.45,
        15.68, 15.77, 15.20, 15.35, 15.80, 15.85, 15.70, 15.30, 15.57, 15.92,
    ]

    fig, ax = plt.subplots(figsize=(16, 9))
    apply_style(fig, ax, dark=dark)

    # ── Main series ───────────────────────────────────────────────────────────
    ax.plot(
        years_market_ext, market_ratio_ext,
        label='European Market Ratio (Silver:Gold)',
        color=COLORS['chart_yellow'], linewidth=3,
        marker='o', markersize=6, zorder=4,
    )
    ax.plot(
        years_uk, mint_ratio_uk,
        label="Newton's English Mint Ratio (15.21:1 — frozen)",
        color=COLORS['silver_light'], linestyle='--', linewidth=2.5, zorder=3,
    )
    ax.plot(
        years_us, mint_ratio_us,
        label="Hamilton's US Mint Ratio (15:1 → 16:1 after 1834)",
        color=COLORS['eden'], linestyle='-.', linewidth=2.5,
        marker='s', markersize=6, zorder=3,
    )

    # ── Fill-between: Gresham arbitrage zones ─────────────────────────────────
    mr  = np.array(market_ratio)
    muk = np.array(mint_ratio_uk)
    ax.fill_between(
        years_uk, mint_ratio_uk, [market_ratio[i] for i in range(len(years_uk))],
        where=(mr < muk), interpolate=True,
        color=COLORS['silver_light'], alpha=0.14,
        label='Silver Undervalued → Drained Abroad (Gresham)',
    )
    ax.fill_between(
        years_uk, mint_ratio_uk, [market_ratio[i] for i in range(len(years_uk))],
        where=(mr > muk), interpolate=True,
        color=COLORS['chart_yellow'], alpha=0.14,
        label='Gold Undervalued → Imported',
    )

    # ── Shaded Bank Restriction ───────────────────────────────────────────────
    ax.axvspan(1797, 1821, alpha=0.10, color=COLORS['orc_fire'], zorder=0)
    ax.text(1809, 13.92, 'Bank Restriction Period\n(1797–1821)',
            ha='center', fontsize=MIN_FONT - 1, color=COLORS['orc_fire'],
            fontstyle='italic', va='top')

    # ── Key event vlines (per-event y-offsets reduce rotated-label overlap) ───
    events = [
        (1717, COLORS['silver_light'],     "Newton fixes\nGold Ratio", 15.35),
        (1792, COLORS['eden'],             'US Coinage Act\nHamilton 15:1', 14.10),
        (1797, COLORS['orc_fire'],         'Bank Restriction\n27 Feb 1797', 15.55),
        (1816, COLORS['urizenic_blue'],    'British Coinage Act\n(Gold Standard)', 14.10),
        (1821, COLORS['beulah'],           "Peel's Act\nResumption", 15.35),
        (1834, COLORS['accent_violet'],    'US ratio revised\n16:1', 13.98),
        (1844, COLORS['accent_magenta'],   'Bank Charter Act\n(Peel 1844)', 14.28),
        (1873, COLORS['orc_fire'],         '"Crime of 1873"\nSilver demonetized', 14.10),
    ]
    for yr, col, lbl, ty in events:
        ax.axvline(x=yr, color=col, linestyle=':', alpha=0.75, linewidth=1.8)
        x_text = yr + 0.4 + (0.25 if yr in (1834, 1844) else 0.0)
        ax.text(x_text, ty, lbl, color=col, rotation=90,
                va='bottom', ha='center', fontsize=MIN_FONT - 2, fontweight='bold')

    # ── Axes decoration ───────────────────────────────────────────────────────
    ax.set_title(
        "Transatlantic Arbitrage: British, American & Market Ratios (1717–1873)",
        color='white' if dark else 'black', pad=28, fontsize=26, fontweight='bold', fontfamily='serif',
    )
    ax.set_xlabel('Year', color=COLORS['text_light'] if dark else 'black', fontsize=18, labelpad=10)
    ax.set_ylabel('Ounces of Silver per Ounce of Gold',
                  color=COLORS['text_light'] if dark else 'black', fontsize=18, labelpad=10)
    ax.set_xlim(1690, 1878)
    ax.set_ylim(13.8, 16.4)
    ax.grid(True, color=COLORS['grid'] if dark else '#e2e8f0', linestyle=':')
    style_axes_spines(ax, dark=dark)
    ax.tick_params(colors=COLORS['text_light'] if dark else 'black', labelsize=MIN_FONT)

    # Source footnote
    ax.text(0.01, 0.02,
            "Sources: Quinn 1996 (JEH); Flandreau 1996 (JEH); Laughlin 1898; Horsefield 1960",
            transform=ax.transAxes, fontsize=MIN_FONT - 1, color=COLORS['text_muted'],
            va='bottom', ha='left', fontstyle='italic')

    default_legend(ax, dark=dark, loc='upper left')
    fig.tight_layout()
    save_and_close(output_path, dark=dark, fig=fig)
