"""
Thin orchestrator for Blake & Bimetallism project programmatic figure generation.
Acts as the CLI entrypoint invoking the 7 rendering methods from `src/viz/`
(e.g., Timeline, Fourfold Mapping, Gresham phase-space streamplot, Contemporary GSR).
Adheres strictly to the Thin Orchestrator Pattern.
"""
from pathlib import Path
from infrastructure.core.logging.utils import get_logger
from src.figures import (
    render_timeline,
    render_fourfold_mapping,
    render_alchemical_bimetallism,
    render_topological_fracture,
    render_historic_ratio,
    render_historic_reserves,
    render_gsr_contemporary
)

logger = get_logger("blake_bimetalism.figures")


def main(output_dir: Path | None = None) -> None:
    """
    Main orchestration step. Calculates timelines and theoretical mappings.
    Generates both 'dark' and 'light' (print-ready) variants, in PNG and PDF formats.
    ``output_dir`` overrides the default ``output/figures`` directory.
    """
    logger.info("Starting Blake Bimetallism figure generation pipeline...")

    if output_dir is None:
        output_dir = Path(__file__).resolve().parents[1] / "output" / "figures"
    figures_dir = Path(output_dir)
    figures_dir.mkdir(parents=True, exist_ok=True)

    # Dictionary of all generating algorithms
    renderers = {
        "timeline": render_timeline,
        "fourfold_mapping": render_fourfold_mapping,
        "alchemical_bimetallism": render_alchemical_bimetallism,
        "topological_fracture": render_topological_fracture,
        "historic_ratio": render_historic_ratio,
        "historic_reserves": render_historic_reserves,
        "gsr_contemporary": render_gsr_contemporary,
    }

    for name, render_func in renderers.items():
        for is_dark in [True, False]:
            theme = "dark" if is_dark else "light"
            
            # Export PNG
            png_path = figures_dir / f"{name}_{theme}.png"
            render_func(png_path, dark=is_dark)
            logger.info(f"{name} ({theme}) generated at {png_path}")
            
            # Export PDF for publication vector rendering
            pdf_path = figures_dir / f"{name}_{theme}.pdf"
            render_func(pdf_path, dark=is_dark)
            logger.info(f"{name} ({theme}) generated at {pdf_path}")

    logger.info("All figure generations completed successfully.")


if __name__ == "__main__":
    from src.reference_scope import check_references

    check_references(Path(__file__).resolve().parents[1])
    main()
