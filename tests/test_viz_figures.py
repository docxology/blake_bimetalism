"""Regression tests for programmatic figure renderers (real PNG I/O, no mocks)."""

from __future__ import annotations

from pathlib import Path

import pytest

from projects.blake_bimetalism.src.viz import (
    render_alchemical_bimetallism,
    render_fourfold_mapping,
    render_gsr_contemporary,
    render_historic_ratio,
    render_historic_reserves,
    render_timeline,
    render_topological_fracture,
)

_RENDERERS = [
    ("timeline", render_timeline),
    ("fourfold_mapping", render_fourfold_mapping),
    ("alchemical_bimetallism", render_alchemical_bimetallism),
    ("topological_fracture", render_topological_fracture),
    ("historic_ratio", render_historic_ratio),
    ("historic_reserves", render_historic_reserves),
    ("gsr_contemporary", render_gsr_contemporary),
]


@pytest.mark.parametrize("name,render_fn", _RENDERERS)
def test_render_writes_nonempty_png(tmp_path: Path, name: str, render_fn) -> None:
    out = tmp_path / f"{name}.png"
    render_fn(out)
    assert out.is_file(), f"Expected {out} to exist"
    assert out.stat().st_size > 1000, f"Expected non-trivial PNG at {out}"
