"""
Thin orchestrator for Blake & Bimetallism project numerical analysis.
Ingests the Hamiltonian vs. Newtonian bimetallic baselines, calculating the 
Gresham Entropy Gap and serialization the metrics bridging 18th century finance 
to 20th century abstraction. Adheres strictly to the Thin Orchestrator Pattern.
"""
import json
from pathlib import Path

from infrastructure.core.logging.utils import get_logger
from src.analysis import (
    MetaStabilityMetrics, 
    compute_illuminated_inversion
)

logger = get_logger("blake_bimetalism.analyze")


def main(output_dir: Path | None = None) -> None:
    """
    Write the result of a fixed illustrative model to the selected directory.
    """
    logger.info("Starting Blake Bimetallism analysis pipeline...")
    
    if output_dir is None:
        output_dir = Path(__file__).resolve().parents[1] / "output" / "data"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Fixed example inputs, retained for comparisons across versions
    metrics = MetaStabilityMetrics(
        gold_reserves=2000000.0, 
        silver_reserves=40000000.0, 
        market_ratio=15.7, 
        mint_ratio=15.2
    )
    
    entropy_gap = metrics.gresham_entropy_gap
    inversion = compute_illuminated_inversion(metrics, prophetic_weight=0.8) # Strong Blakean visionary lens
    
    results = {
        "historical_market_ratio": metrics.market_ratio,
        "historical_mint_ratio": metrics.mint_ratio,
        "gresham_entropy_gap": entropy_gap,
        "visionary_inversion_gap": inversion,
        "evidence_kind": "illustrative_model",
        "conclusion": "In this example the configured weight scales the assumed ratio gap."
    }
    
    out_file = output_dir / "metastability_results.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)
        
    logger.info(f"Analysis completed successfully. Results saved to {out_file}")


if __name__ == "__main__":
    from src.reference_scope import check_references

    check_references(Path(__file__).resolve().parents[1])
    main()
