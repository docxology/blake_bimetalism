"""Exercise the paper metadata and documentation index against real files."""

import re
import tomllib
from datetime import date
from pathlib import Path

import pytest
import yaml

from scripts._docxology_standard.manuscript import load_config, validate_manuscript

ROOT = Path(__file__).resolve().parents[1]


def test_paper_matches_project_version_and_published_date() -> None:
    paper = load_config(ROOT)["paper"]
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert paper["version"] == project["project"]["version"] == citation["version"]
    assert date.fromisoformat(str(paper["date"])) == date.fromisoformat(str(citation["date-released"]))
    checks = {item["check"]: item["status"] for item in validate_manuscript(ROOT)}
    assert checks["manuscript.version"] == checks["manuscript.date"] == "pass"


@pytest.mark.parametrize(
    ("field", "bad_value"), [("version", "4.0"), ("date", ""), ("date", "2026-02-30")]
)
def test_manuscript_validator_rejects_bad_metadata(tmp_path: Path, field: str, bad_value: str) -> None:
    config = load_config(ROOT)
    config["paper"][field] = bad_value
    manuscript = tmp_path / "docs" / "manuscript"
    manuscript.mkdir(parents=True)
    (manuscript / "config.yaml").write_text(yaml.safe_dump(config), encoding="utf-8")
    (tmp_path / "pyproject.toml").write_bytes((ROOT / "pyproject.toml").read_bytes())
    checks = {item["check"]: item["status"] for item in validate_manuscript(tmp_path)}
    assert checks[f"manuscript.{field}"] == "fail"


def test_index_covers_existing_manuscript_documents() -> None:
    docs = ROOT / "docs"
    index = (docs / "documentation-index.md").read_text(encoding="utf-8")
    targets = set(re.findall(r"\]\((manuscript/[^)#]+\.md)(?:#[^)]*)?\)", index))
    expected = {path.relative_to(docs).as_posix() for path in (docs / "manuscript").rglob("*.md")}
    assert targets == expected
