"""
Gresham's Phase-Space: Topological Fracture of the 1816 Coinage Act.

A streamplot of the vector field governing bimetallic dynamics, where the
monometallic attractor at origin represents the Gold Standard (Ulro) and
the escape trajectories represent silver's flight under Gresham's Law.
Annotated with the Velde stability bound M−c < R < M+c, the 1797 and 1816
fracture boundaries, and interpretive quadrant labels.
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from .core import COLORS, MIN_FONT, apply_style, np, save_and_close
from pathlib import Path


def render_topological_fracture(output_path: Path, dark: bool = False) -> None:
    """Renders Gresham's phase-space as a topological fracture visualization.

    Streamplot of the bimetallic dynamical system. The monometallic attractor
    at origin (Gold Standard / Ulro) draws gold inward while silver escapes along
    chaotic trajectories when R > M + c (Velde bound breached, 1816).
    """
    fig, ax = plt.subplots(figsize=(16, 10))
    apply_style(fig, ax, dark=dark)
    ax.set_title(
        "Gresham's Phase-Space: Topological Fracture of Bimetallic Meta-Stability",
        fontsize=26, fontweight='bold', fontfamily='serif', pad=28, color='white' if dark else 'black',
    )

    # ── Vector field ──────────────────────────────────────────────────────────
    Y, X = np.mgrid[-3:3:120j, -3:3:120j]
    V = 0.5 * Y + Y * (X**2)
    U = -X + 2 * Y**2
    speed = np.sqrt(U**2 + V**2)
    strm = ax.streamplot(X, Y, U, V, color=speed, linewidth=2.0,
                         cmap='magma', density=1.6)

    cbar = fig.colorbar(strm.lines, ax=ax, fraction=0.042, pad=0.04)
    cbar.set_label('Arbitrage Escape Velocity (normalised)',
                   rotation=270, labelpad=22,
                   fontsize=MIN_FONT, fontweight='bold', color='white' if dark else 'black')
    cbar.ax.tick_params(labelsize=MIN_FONT, colors='white' if dark else 'black')

    # ── Stability envelope ellipse (Velde bound) ──────────────────────────────
    theta = np.linspace(0, 2 * np.pi, 300)
    ax.plot(1.2 * np.cos(theta), 1.8 * np.sin(theta),
            color=COLORS['chart_yellow'], linewidth=1.8, linestyle='--',
            alpha=0.60, label='Velde Stability Bound: M−c < R < M+c')

    # ── Monometallic attractor (gold standard / Ulro) ─────────────────────────
    for r, a in [(2.0, 0.04), (1.4, 0.08), (0.7, 0.14), (0.3, 0.25)]:
        ax.add_patch(plt.Circle((0, 0), r, color=COLORS['gold'], alpha=a, linewidth=0))
    ax.plot([0], [0], marker='o', color=COLORS['gold_light'],
            markersize=24, markeredgecolor='white' if dark else 'black', markeredgewidth=2.5, zorder=6)
    ax.text(0, 0.42, "Monometallic Attractor\nGold Standard · Ulro · 1816",
            ha='center', va='bottom', fontsize=MIN_FONT, fontweight='bold', color='white' if dark else 'black',
            bbox=dict(facecolor=COLORS['box_fill_dark'] if dark else COLORS['box_fill_light'], 
                      alpha=0.92,
                      edgecolor=COLORS['gold_light'], boxstyle='round,pad=0.5', lw=2))

    # ── Escape nodes (silver flight) ──────────────────────────────────────────
    silver_nodes = [(-2.3, -2.0), (2.3, 2.1), (-2.0, 2.3)]
    for sx, sy in silver_nodes:
        ax.plot(sx, sy, marker='X', color=COLORS['silver_light'],
                linestyle='none', markersize=18, markeredgecolor='white' if dark else 'black',
                markeredgewidth=2, zorder=6, alpha=0.9)

    ax.text(2.3, -2.6,
            "Lunar Flight Nodes\n(Silver Arbitrage Escape — Gresham)",
            ha='center', va='top', fontsize=MIN_FONT, fontweight='bold', color='white' if dark else 'black',
            bbox=dict(facecolor=COLORS['box_fill_dark'] if dark else COLORS['box_fill_light'], 
                      alpha=0.92,
                      edgecolor=COLORS['silver_light'], boxstyle='round,pad=0.5', lw=2))

    # ── Quadrant interpretive labels ──────────────────────────────────────────
    for (tx, ty, lbl, col) in [
        (-2.7,  2.7, "Silver Lunar\nDominance", COLORS['silver_light']),
        ( 2.7,  2.7, "Bimetallic\nEquilibrium", COLORS['generation']),
        (-2.7, -2.7, "Gresham\nRupture Zone", COLORS['orc_fire']),
        ( 2.7, -2.7, "Gold Solar\nConcentration", COLORS['gold']),
    ]:
        ax.text(tx, ty, lbl, ha='center', va='center',
                fontsize=MIN_FONT - 1, color=col, fontstyle='italic', alpha=0.65)

    # ── Axes ──────────────────────────────────────────────────────────────────
    ax.set_xlabel("Gold Intensity Matrix (Static Attractor Axis)",
                  fontsize=18, fontweight='bold', color=COLORS['text_light'] if dark else 'black')
    ax.set_ylabel("Silver Flux Dispersion (Volatile Escape Axis)",
                  fontsize=18, fontweight='bold', color=COLORS['text_light'] if dark else 'black')
    ax.tick_params(axis='both', which='major',
                   labelsize=MIN_FONT, colors=COLORS['text_light'] if dark else 'black')
    ax.grid(color=COLORS['grid'] if dark else '#e2e8f0', linestyle='--', linewidth=0.5, alpha=0.45)

    ax.legend(loc='lower right', fontsize=MIN_FONT,
              facecolor=COLORS['background_light'],
              edgecolor=COLORS['border'], labelcolor=COLORS['text_light'] if dark else 'black',
              framealpha=0.92)

    # Source footnote
    ax.text(0.01, 0.02,
            "Phase-space after Velde 2005 (WP-05-18); Flandreau 2004; Del Mar 1895",
            transform=ax.transAxes, fontsize=MIN_FONT - 1, color=COLORS['text_muted'],
            va='bottom', fontstyle='italic')

    save_and_close(output_path, dark=dark, fig=fig)
