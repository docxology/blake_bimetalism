"""Exercise manuscript format selection through the public CLI."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def render(output: Path, formats: str) -> subprocess.CompletedProcess[str]:
    # Use the built-in renderers even on hosts with optional tools installed.
    return subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/render_manuscript.py"),
            "--formats",
            formats,
            "--output-dir",
            str(output),
        ],
        cwd=ROOT,
        env={**os.environ, "PATH": str(output.parent / "no-tools")},
        capture_output=True,
        text=True,
        check=False,
    )


def test_unknown_format_rejected_before_writing(tmp_path: Path) -> None:
    output = tmp_path / "render"
    result = render(output, "md,hmtl")

    assert result.returncode == 2, result.stderr
    assert "unsupported manuscript formats: hmtl" in result.stderr
    assert not result.stdout
    assert not output.exists()


@pytest.mark.parametrize("formats", ["md", "md,html,pdf"])
def test_valid_formats_without_optional_tools(tmp_path: Path, formats: str) -> None:
    output = tmp_path / "render"
    result = render(output, formats)

    assert result.returncode == 0, result.stderr
    manifest = json.loads((output / "render_manifest.json").read_text(encoding="utf-8"))
    expected = {"_combined_manuscript.md"}
    if "html" in formats:
        expected.add("manuscript.html")
    assert manifest["formats"] == formats.split(",")
    assert manifest["skipped"] == (["pdf"] if "pdf" in formats else [])
    assert {path.name for path in output.iterdir()} == expected | {"render_manifest.json"}
    assert manifest["outputs"] == {
        name: hashlib.sha256((output / name).read_bytes()).hexdigest() for name in expected
    }
