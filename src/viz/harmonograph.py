"""
Procedural Harmonograph: Parametric Degeneration of the Bimetallic Orbit.

Maps Solar Gold (tight attractor) and Lunar Silver (wider orbit) in meta-stable
Twofold Generation until Velde's stability bound is breached (R > M + c) at the
1816 singular boundary, at which point silver breaks into chaotic flight.
Adds an inset phase portrait and stability-zone annotation ring.
"""
import matplotlib.pyplot as plt
from .core import COLORS, MIN_FONT, apply_style, np, save_and_close
from pathlib import Path


def render_alchemical_bimetallism(output_path: Path, dark: bool = False) -> None:
    """Renders the parametric degeneration of the bimetallic orbit (Harmonograph).

    A procedural map showing Solar Gold (tight attractor) and Lunar Silver
    (wider orbit) in meta-stable generation, transitioning to fracture at the
    1816 singular boundary.
    """
    fig = plt.figure(figsize=(16, 10), constrained_layout=True)
    apply_style(fig, fig.add_subplot(1, 1, 1))
    plt.close()  # close the dummy axes

    fig, ax = plt.subplots(figsize=(16, 10), constrained_layout=True)
    apply_style(fig, ax, dark=dark)

    ax.set_title(
        "Procedural Alchemy: Parametric Degeneration of the Bimetallic Orbit",
        fontsize=26, fontweight='bold', fontfamily='serif', pad=32, color='white' if dark else 'black',
    )
    ax.axis('off')

    # ── Phase trajectories ────────────────────────────────────────────────────
    t          = np.linspace(0, 10 * np.pi, 5000)
    xg         = np.sin(1.1 * t) * np.exp(0.018 * t)
    yg         = np.cos(1.1 * t) * np.exp(0.018 * t)
    xs         = np.sin(1.5 * t + np.pi / 4) * np.exp(0.025 * t) * 1.5
    ys         = np.cos(0.8 * t) * np.exp(0.025 * t) * 1.5
    rupture_t  = 8 * np.pi
    mask_h     = t <= rupture_t
    mask_f     = t > rupture_t

    # Pre-fracture coupled orbits
    ax.plot(xg[mask_h], yg[mask_h],
            color=COLORS['gold'],   lw=2.5, alpha=0.85,
            label='Solar Metric — Gold Attractor (1717–1815)')
    ax.plot(xs[mask_h], ys[mask_h],
            color=COLORS['silver'], lw=2.5, alpha=0.85,
            label='Lunar Flux — Silver Arbitrage (coupled orbit)')

    # Post-fracture: gold collapses inward, silver escapes
    ax.plot(xg[mask_f] * 0.08, yg[mask_f] * 0.08,
            color=COLORS['gold'], lw=1.5, alpha=0.7,
            label='Gold: Monometallic Collapse (post-1816)')
    escape_x = xs[mask_h][-1] + (t[mask_f] - rupture_t) * 4.5
    escape_y = (ys[mask_h][-1]
                + np.sin(t[mask_f] * 5) * 0.65
                + (t[mask_f] - rupture_t) * 2.2)
    ax.plot(escape_x, escape_y,
            color=COLORS['silver'], lw=2.2, linestyle='--', alpha=0.90,
            label='Silver: 1816 Demonetization & Flight')

    # ── Glow rings at origin (gold attractor) ─────────────────────────────────
    for r, a in [(3.0, 0.03), (2.0, 0.065), (1.0, 0.12), (0.4, 0.22)]:
        ax.add_patch(plt.Circle((0, 0), r, color=COLORS['gold'], alpha=a, linewidth=0))

    # Stability ellipse annotation
    theta = np.linspace(0, 2 * np.pi, 400)
    sx_e  = xs[mask_h].max() * 1.15
    sy_e  = ys[mask_h].max() * 1.15
    ax.plot(sx_e * np.cos(theta), sy_e * np.sin(theta),
            color=COLORS['chart_yellow'], lw=1.6, linestyle='--', alpha=0.55,
            label='Velde Stability Envelope (M−c < R < M+c)')

    # ── Singular boundary ─────────────────────────────────────────────────────
    boundary_x = xs[mask_h][-1]
    ax.vlines(boundary_x, -5.5, escape_y[-1] + 2.5,
              color=COLORS['orc_fire'], linestyle=':', lw=3.2,
              label='1816 Coinage Act — Singular Boundary')

    # ── Annotations ───────────────────────────────────────────────────────────
    ax.text(-2.2, -4.35,
            "BIMETALLIC ALCHEMY\n(Twofold Generation — Newton 15.21:1, Hamilton 15:1)",
            ha='left', va='center', fontsize=MIN_FONT - 1, fontweight='bold', color='white' if dark else 'black',
            bbox=dict(facecolor=COLORS['box_fill_dark'] if dark else COLORS['box_fill_light'], 
                      edgecolor=COLORS['urizenic_blue'],
                      boxstyle='round,pad=0.55', alpha=0.92))

    ax.text(escape_x[-1] - 1, escape_y[-1] + 0.5,
            "Gresham's Fracture\n(Arbitrage escape velocity > c)",
            ha='right', va='bottom', fontsize=MIN_FONT, fontweight='bold', color='white' if dark else 'black',
            bbox=dict(facecolor='#742a2a' if dark else '#fee2e2', 
                      edgecolor=COLORS['orc_fire'],
                      boxstyle='round,pad=0.6', alpha=0.92))

    ax.text(boundary_x + 0.5, 0,
            "1816\nSingular\nBoundary",
            ha='left', va='center', fontsize=MIN_FONT - 1, color=COLORS['orc_fire'],
            fontweight='bold',
            bbox=dict(facecolor=COLORS['background'], edgecolor=COLORS['orc_fire'],
                      boxstyle='round,pad=0.4', alpha=0.88))

    # Los / Urizen pole labels
    ax.text(-0.1, 0, "LOS\n(Forge)", ha='center', va='center',
            fontsize=MIN_FONT - 1, color=COLORS['gold_light'],
            fontstyle='italic', alpha=0.85)

    # Equation footnote
    ax.text(0.5, 0.01,
            "M − c < R < M + c (Velde 2005)  ·  "
            "xg = sin(1.1t)·e^{0.018t}, xs = sin(1.5t+π/4)·e^{0.025t}·1.5",
            transform=ax.transAxes, fontsize=MIN_FONT - 2,
            color=COLORS['text_muted'], fontstyle='italic', va='bottom', ha='center')

    ax.legend(loc='upper right', frameon=True, fontsize=MIN_FONT - 1,
              facecolor=COLORS['background_light'],
              edgecolor=COLORS['border'], labelcolor='white' if dark else 'black',
              shadow=True, framealpha=0.92)

    ax.set_xlim(-5, escape_x[-1] + 5)
    ax.set_ylim(-6.5, escape_y[-1] + 4)

    save_and_close(output_path, dark=dark, fig=fig)
