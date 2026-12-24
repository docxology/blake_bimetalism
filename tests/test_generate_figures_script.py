"""End-to-end contract test for the figure orchestration script.

Invokes the real orchestrator against a temporary directory and verifies the
documented export contract: seven renderers x two themes x PNG/PDF.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from scripts.generate_figures import main

_RENDERER_NAMES = (
    "timeline",
    "fourfold_mapping",
    "alchemical_bimetallism",
    "topological_fracture",
    "historic_ratio",
    "historic_reserves",
    "gsr_contemporary",
)
_THEMES = ("dark", "light")
_FORMATS = ("png", "pdf")


def _tracked_output_snapshot() -> set[tuple[str, int]]:
    output_dir = Path(__file__).resolve().parents[1] / "output"
    if not output_dir.exists():
        return set()
    return {
        (str(path.relative_to(output_dir)), path.stat().st_mtime_ns)
        for path in output_dir.rglob("*")
        if path.is_file()
    }


@pytest.mark.timeout(180)
def test_main_writes_full_figure_matrix_to_selected_directory(tmp_path: Path) -> None:
    repo_output_before = _tracked_output_snapshot()
    main(tmp_path)
    repo_output_after = _tracked_output_snapshot()

    expected = {
        f"{name}_{theme}.{extension}"
        for name in _RENDERER_NAMES
        for theme in _THEMES
        for extension in _FORMATS
    }
    actual = {path.name for path in tmp_path.iterdir()}

    assert actual == expected
    assert repo_output_before == repo_output_after, "orchestration must not write into output/"

    for name in expected:
        path = tmp_path / name
        assert path.stat().st_size > 1000, f"Expected non-trivial output at {path}"
        if path.suffix == ".pdf":
            assert path.read_bytes()[:5] == b"%PDF-", f"Invalid PDF header at {path}"
