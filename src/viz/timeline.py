"""
Dual-Axis Prophetic / Financial Timeline (1710–1900).

Renders the chronological co-emergence of British/American monetary fractures
and Blake's prophetic output on a single horizontal axis, with era-band shading
for the Bank Restriction Period (1797–1821) and the US Greenback Suspension
(1862–1879). Includes the 1844 Bank Charter Act and additional Blakean works.
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from pathlib import Path

from .core import COLORS, MIN_FONT, apply_style, save_and_close


def render_timeline(output_path: Path, dark: bool = False) -> None:
    """Renders a dual-axis chronology: British/American financial collapse vs.
    Blake's prophetic ascent (1710–1900)."""

    financial_years  = [1717, 1792, 1797, 1816, 1821, 1844, 1873, 1896, 2026]
    financial_labels = [
        "1717: Newton's Mint Ratio\n(15.21:1 — Bimetallic Lock)",
        "1792: US Coinage Act\n(Hamilton 15:1)",
        "1797: Bank Restriction\n(Suspension of Specie)",
        "1816: British Coinage Act\n(De jure Gold Standard)",
        "1821: Bank resumes\nCash Payments",
        "1844: Bank Charter Act\n(Peel — Ledger Enclosure)",
        "1873: 'Crime of '73'\n(Standard Silver Dollar Omitted)",
        "1896: Bryan — Cross of Gold\n(Free Silver Defeated)",
        "2026: Contemporary Resurgence\n(Bimetallic Return)",
    ]
    # Stagger vertical and horizontal positions to reduce label overlap
    financial_heights = [0.95, 2.05, 1.15, 2.15, 0.95, 2.05, 1.15, 2.15, 1.05]
    financial_x_off = [0, -5, 4, -4, 5, 0, -3, 4, -4]

    blake_years  = [1789, 1793, 1794, 1797, 1804, 1820, 1827]
    blake_labels = [
        "1789: Book of Thel\n'Silver Rod / Golden Bowl'",
        "1793: America a Prophecy\n(Orc fires vs. Urizen)",
        "1794: Songs of Experience\n'Mind-forg'd manacles'",
        "1797–1807: The Four Zoas\n(Vala & Urizenic War)",
        "1804–1820: Jerusalem\n(Los builds Golgonooza)",
        "1820: Blake plates Jerusalem\n(Final illuminated copy)",
        "1827: Blake dies\n(Engraves Dante to last day)",
    ]
    blake_heights = [-0.95, -1.55, -2.35, -1.05, -1.65, -2.45, -0.95]
    blake_has     = ['center', 'center', 'center', 'center', 'center', 'center', 'center']
    blake_x_off   = [-5, -2, 2, 5, 0, 0, 0]

    fig, ax = plt.subplots(figsize=(22, 11), constrained_layout=True)
    apply_style(fig, ax, dark=dark)

    ax.set_title(
        "Dual-Axis Chronology: Financial Collapse and Prophetic Ascent (1710–1900)",
        fontsize=26, fontweight='bold', fontfamily='serif', pad=32, color='white' if dark else 'black',
    )

    # ── Centre spine ─────────────────────────────────────────────────────────
    ax.hlines(0, 1710, 2030, color='#888888', linewidth=2.5, alpha=0.7)

    # ── Shaded era bands ─────────────────────────────────────────────────────
    ax.axvspan(1797, 1821, alpha=0.09, color=COLORS['orc_fire'], zorder=0)
    ax.text(1809, -3.45, 'Bank Restriction Period (1797–1821)',
            ha='center', fontsize=MIN_FONT - 1, color=COLORS['orc_fire'], fontstyle='italic')

    ax.axvspan(1862, 1879, alpha=0.09, color=COLORS['eden'], zorder=0)
    ax.text(1870.5, -3.15, 'US Greenback Suspension (1862–1879)',
            ha='center', fontsize=MIN_FONT - 1, color=COLORS['eden'], fontstyle='italic')

    # ── Section labels ────────────────────────────────────────────────────────
    bg = COLORS['background']
    ax.text(1712, 2.2, 'FINANCIAL EVENTS', fontsize=MIN_FONT, fontweight='bold',
            color=COLORS['urizenic_blue'], fontstyle='italic', va='center', ha='left',
            bbox=dict(facecolor=bg, edgecolor=COLORS['urizenic_blue'],
                      boxstyle='round,pad=0.4', alpha=0.9))
    ax.text(1712, -2.95, "BLAKE'S PROPHETIC WORKS", fontsize=MIN_FONT, fontweight='bold',
            color=COLORS['generation'], fontstyle='italic', va='center', ha='left',
            bbox=dict(facecolor=bg, edgecolor=COLORS['generation'],
                      boxstyle='round,pad=0.4', alpha=0.9))

    # ── Financial events ──────────────────────────────────────────────────────
    ax.vlines(financial_years, 0, 0.5,
              color=COLORS['silver_light'], linestyles='solid', alpha=0.9, linewidth=2.5)
    ax.plot(financial_years, [0.5] * len(financial_years),
            'o', color=COLORS['urizenic_blue'], markersize=12, zorder=5)

    for yr, lbl, ht, xo in zip(
            financial_years, financial_labels, financial_heights, financial_x_off):
        ax.vlines(yr, 0.5, ht - 0.06, color=COLORS['silver_light'],
                  linestyles='dotted', alpha=0.8)
        fc = COLORS['primary'] if yr < 1850 else '#3a1e2f'
        ec = COLORS['urizenic_blue'] if yr < 1850 else COLORS['accent_magenta']
        ax.text(yr + xo, ht, lbl, ha='center', va='bottom', fontsize=MIN_FONT - 1,
                color='white' if dark else 'black',
                bbox=dict(facecolor=COLORS['box_fill_dark'] if dark else COLORS['box_fill_light'], 
                          edgecolor=ec,
                          boxstyle='round,pad=0.45', alpha=0.93))

    # ── Blake events ──────────────────────────────────────────────────────────
    ax.vlines(blake_years, -0.5, 0,
              color=COLORS['generation'], linestyles='solid', alpha=0.9, linewidth=2.5)
    ax.plot(blake_years, [-0.5] * len(blake_years),
            'o', color=COLORS['generation'], markersize=12, zorder=5)

    for yr, lbl, ht, ha, xoff in zip(
            blake_years, blake_labels, blake_heights, blake_has, blake_x_off):
        ax.vlines(yr, ht + 0.06, -0.5, color=COLORS['generation'],
                  linestyles='dotted', alpha=0.8)
        ax.text(yr + xoff, ht, lbl, ha=ha, va='top', fontsize=MIN_FONT - 1,
                color='black',
                bbox=dict(facecolor='#feebc8', edgecolor=COLORS['generation'],
                          boxstyle='round,pad=0.4', alpha=0.93))

    # ── Decade tick marks ─────────────────────────────────────────────────────
    ax.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)
    for tick in range(1720, 2031, 40):
        ax.plot([tick, tick], [-0.06, 0.06], color='#aaaaaa', linewidth=2)
        ax.text(tick, -0.18, str(tick), ha='center', va='top',
                fontsize=MIN_FONT, fontweight='bold', color='#cccccc', alpha=0.9)

    # ── Legend patches ────────────────────────────────────────────────────────
    legend_items = [
        mpatches.Patch(facecolor=COLORS['urizenic_blue'], label='Financial Events'),
        mpatches.Patch(facecolor=COLORS['generation'],    label="Blake's Prophetic Works"),
        mpatches.Patch(facecolor=COLORS['orc_fire'],      alpha=0.5, label='Bank Restriction (1797–1821)'),
        mpatches.Patch(facecolor=COLORS['eden'],          alpha=0.5, label='US Greenback Suspension (1862–1879)'),
    ]
    ax.legend(handles=legend_items, loc='upper right', fontsize=MIN_FONT,
              facecolor=COLORS['background_light'], edgecolor=COLORS['border'],
              labelcolor=COLORS['text_light'] if dark else 'black', framealpha=0.92)

    ax.set_xlim(1708, 2035)
    ax.set_ylim(-3.75, 3.0)
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    save_and_close(output_path, dark=dark, fig=fig)
