"""
Fourfold Mapping: Blake's Epistemological Hierarchy onto Monetary Regimes.

Maps the four levels of Blakean vision (Ulro → Generation → Beulah → Eden)
onto historical monetary architectures, with direct quotes, dual annotation
columns, and a gradient ascent arc.
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path

from .core import COLORS, MIN_FONT, apply_style, save_and_close


def render_fourfold_mapping(output_path: Path, dark: bool = False) -> None:
    """Renders the Four Levels of Monetary Vision from Ulro → Eden.

    Maps Blake's epistemological hierarchy onto specific historical monetary
    regimes with direct Blakean quotes and dual scholarly annotation columns.
    """
    fig, ax = plt.subplots(figsize=(16, 12))
    apply_style(fig, ax, dark=dark)
    ax.set_title(
        "The Monetary Ascension: From Urizenic Quantification to Edenic Qualification",
        fontsize=26, fontweight='bold', fontfamily='serif', pad=34, color='white' if dark else 'black',
    )

    levels = [
        {
            "y": 1.0,
            "title": "Single Vision (Ulro)",
            "monetary": "Monometallism — The Gold Standard",
            "desc": "1816 Coinage Act · 1971 Nixon Shock · CBDC Digital Enclosure",
            "quote": '"May God us keep / From Single vision & Newton\'s sleep"',
            "color": COLORS['ulro'],
            "icon": "▼",
        },
        {
            "y": 3.2,
            "title": "Twofold Vision (Generation)",
            "monetary": "Bimetallism — Solar / Lunar Tension",
            "desc": "Meta-stable Arbitrage: Newton 15.21:1 · Hamilton 15:1 · Gresham Dynamics",
            "quote": '"Can Wisdom be put in a silver rod?\nOr Love in a golden bowl?"',
            "color": COLORS['generation'],
            "icon": "◆",
        },
        {
            "y": 5.4,
            "title": "Threefold Vision (Beulah)",
            "monetary": "Social Credit & Affective Value",
            "desc": "Transition: Relational trust displaces bullion metrics",
            "quote": '"In Beulah the Feminine Emanations / Create Space."',
            "color": COLORS['beulah'],
            "icon": "●",
        },
        {
            "y": 7.6,
            "title": "Fourfold Vision (Eden)",
            "monetary": "Regenerate Human Integration (Albion Redeemed)",
            "desc": "Los's Forge · 'Human Form Divine' · Qualitative Synthesis",
            "quote": '"I will not cease from Mental Fight, / Nor shall my Sword\nsleep in my hand, / Till we have built Jerusalem."',
            "color": COLORS['eden'],
            "icon": "★",
        },
    ]

    for lvl in levels:
        # Outer glow rectangle
        rect = patches.FancyBboxPatch(
            (0.06, lvl["y"] - 0.65), 0.88, 1.35,
            boxstyle="round,pad=0.14",
            linewidth=2.8, edgecolor=lvl["color"],
            facecolor=COLORS['box_fill_dark'] if dark else COLORS['box_fill_light'], alpha=0.15,
        )
        ax.add_patch(rect)

        inner = patches.FancyBboxPatch(
            (0.08, lvl["y"] - 0.60), 0.84, 1.25,
            boxstyle="round,pad=0.08",
            linewidth=1.2, edgecolor=lvl["color"],
            facecolor='none', alpha=0.35, linestyle='--',
        )
        ax.add_patch(inner)

        # Title row
        ax.text(0.50, lvl["y"] + 0.48,
                f'{lvl["icon"]}  {lvl["title"]}',
                ha='center', va='center', fontsize=23, fontweight='bold',
                color=lvl["color"])

        # Monetary regime
        ax.text(0.50, lvl["y"] + 0.16,
                lvl["monetary"],
                ha='center', va='center', fontsize=MIN_FONT + 1, fontweight='bold',
                color=COLORS['text_light'] if dark else 'black')

        # Description / historical events
        ax.text(0.50, lvl["y"] - 0.14,
                lvl["desc"],
                ha='center', va='center', fontsize=MIN_FONT, fontstyle='italic',
                color=COLORS['text_muted'])

        # Blake quote — inside the box on the right
        ax.text(0.95, lvl["y"] + 0.16,
                lvl["quote"],
                ha='right', va='center', fontsize=MIN_FONT - 1, fontstyle='italic',
                color=lvl["color"], alpha=0.75,
                wrap=True)

    # Ascending arrows
    arrow_kw = dict(facecolor=COLORS['text_light'] if dark else 'black', width=2.0,
                    headwidth=14, alpha=0.45)
    gap = 0.55
    for i, lvl in enumerate(levels[:-1]):
        next_y = levels[i + 1]["y"]
        ax.annotate('', xy=(0.5, next_y - gap), xytext=(0.5, lvl["y"] + gap),
                    arrowprops=arrow_kw)

    # Margin labels
    ax.text(0.02, 1.0, 'NEWTONIAN\nSLEEP', ha='left', va='center',
            fontsize=MIN_FONT, color=COLORS['ulro'], alpha=0.65,
            rotation=90, fontstyle='italic')
    ax.text(0.98, 7.6, 'JERUSALEM\nBUILT', ha='right', va='center',
            fontsize=MIN_FONT, color=COLORS['eden'], alpha=0.65,
            rotation=-90, fontstyle='italic')

    # Left axis arc
    ax.annotate('', xy=(0.03, 8.0), xytext=(0.03, 0.55),
                arrowprops=dict(arrowstyle='->', color=COLORS['text_muted'],
                                lw=2.2, connectionstyle='arc3,rad=0'))
    ax.text(0.03, 4.3, 'ASCENDING\nVISION', ha='center', va='center',
            fontsize=MIN_FONT, color=COLORS['text_muted'], alpha=0.55, rotation=90)

    ax.set_xlim(-0.04, 1.04)
    ax.set_ylim(-0.1, 9.0)
    ax.axis('off')

    # Source footnote
    ax.text(0.5, -0.05,
            "Blakean vision hierarchy after Frye (1947); monetary regimes after Flandreau (2004) & Redish (2000)",
            ha='center', va='top', transform=ax.transAxes,
            fontsize=MIN_FONT - 1, color=COLORS['text_muted'], fontstyle='italic')

    save_and_close(output_path, dark=dark, fig=fig)
