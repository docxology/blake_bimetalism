"""
Tests for the `analyze.py` orchestrator.
Validates I/O bounds for JSON emission under the Thin Orchestrator pattern.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from projects.blake_bimetalism.scripts.analyze import main


def test_main_writes_expected_keys(tmp_path: Path) -> None:
    """main() writes a JSON file with the expected result keys."""
    # Run main in the real project tree — it writes to projects/blake_bimetalism/output/data/
    main()

    out_file = (
        Path(__file__).parent.parent / "output" / "data" / "metastability_results.json"
    )
    assert out_file.exists(), f"Output file not found at {out_file}"

    with out_file.open() as f:
        data = json.load(f)

    assert "historical_market_ratio" in data
    assert "historical_mint_ratio" in data
    assert "gresham_entropy_gap" in data
    assert "visionary_inversion_gap" in data
    assert "conclusion" in data


def test_main_writes_correct_values() -> None:
    """main() produces numerically correct output from the hardcoded inputs."""
    main()

    out_file = (
        Path(__file__).parent.parent / "output" / "data" / "metastability_results.json"
    )
    with out_file.open() as f:
        data = json.load(f)

    # market_ratio=15.7, mint_ratio=15.2 → entropy_gap = 0.5
    assert abs(data["gresham_entropy_gap"] - 0.5) < 1e-9
    assert data["historical_market_ratio"] == pytest.approx(15.7)
    assert data["historical_mint_ratio"] == pytest.approx(15.2)
    # visionary_inversion must be a float
    assert isinstance(data["visionary_inversion_gap"], float)


def test_main_is_idempotent() -> None:
    """Calling main() twice produces the same output file."""
    main()
    out_file = (
        Path(__file__).parent.parent / "output" / "data" / "metastability_results.json"
    )
    with out_file.open() as f:
        first = json.load(f)

    main()
    with out_file.open() as f:
        second = json.load(f)

    assert first == second
