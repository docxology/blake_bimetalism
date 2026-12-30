"""Keep the reference ledger local to four reviewed manuscript occurrences."""

import shutil
from datetime import date
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

import pytest

from src.reference_scope import check_references

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "docs/manuscript"
LEDGER = ROOT / "docs/manuscript/reference_records.json"


def _read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_precise_reference_bindings():
    weights = {
        claim["claim_id"]: claim["value"]
        for claim in _read(PAPER / "historical_claim_ledger.json")["claims"]
    }
    silver = Fraction(weights["us-coinage-act-1792-dollar-fine-silver"])
    gold = Fraction(weights["us-coinage-act-1792-eagle-fine-gold"])
    # Coinage Act, section 9. The eagle has a face value of ten dollars.
    ratio = silver * 10 / gold
    assert ratio.denominator == 1
    expected = {
        "hamilton-fine-metal-ratio": (
            "00_abstract.md", str(ratio), f"Hamilton's initial {ratio}:1"
        ),
        "blake-london-se-london7": ("01_introduction.md", "7", "lines 7–8"),
        "blake-london-se-london8": ("01_introduction.md", "8", "lines 7–8"),
        "nixon-convertibility-address-day": (
            "05d_absolute_fiat_void.md", "15", "15 August 1971"
        ),
    }
    claims = _read(LEDGER)["claims"]
    assert len(claims) == len(expected)
    assert {item["claim_id"] for item in claims} == set(expected)
    for item in claims:
        filename, value, text = expected[item["claim_id"]]
        assert item["kind"] == "number" and item["value"] == value
        assert item["artifact_path"] == LEDGER.relative_to(ROOT).as_posix()
        occurrence, = item["manuscript_occurrences"]
        path = PAPER / filename
        assert occurrence["path"] == path.relative_to(ROOT).as_posix()
        assert occurrence["count"] == 1
        line, = [s for s in path.read_text(encoding="utf-8").splitlines() if text in s]
        digest = sha256(line.strip().encode()).hexdigest()
        assert occurrence["line_sha256"] == digest
        sources = item["primary_sources"]
        assert sources and all(s["href"].startswith("https://") and s["locator"] for s in sources)
        if filename == "01_introduction.md":
            assert f"SE-LONDON{value}, E27" in sources[0]["locator"]
            assert sources[0]["href"] in line
        if filename == "05d_absolute_fiat_void.md":
            assert date.fromisoformat(item["date"]) == date(1971, 8, int(value))
            assert sources[0]["href"] in line
    assert check_references(ROOT) == LEDGER.read_bytes()


@pytest.fixture
def project(tmp_path):
    shutil.copytree(PAPER, tmp_path / "docs/manuscript")
    check_references(tmp_path)
    return tmp_path


@pytest.mark.parametrize("value", ["7", "8", "15", "15.0"])
def test_unrelated_claim_cannot_borrow_a_number(project, value):
    path = project / "docs/manuscript/appendix"
    path.mkdir()
    (path / "table.md").write_text(f"Unrelated claim {value}.")
    with pytest.raises(ValueError, match="Reference scope changed"):
        check_references(project)


@pytest.mark.parametrize("mutation", ["duplicate", "move", "edit", "reuse"])
def test_context_changes_fail(project, mutation):
    source = project / "docs/manuscript/00_abstract.md"
    text = source.read_text()
    line, = [s for s in text.splitlines() if "Hamilton's initial" in s]
    if mutation == "duplicate":
        source.write_text(text + "\n" + line)
    elif mutation == "move":
        source.rename(source.with_name("misplaced.md"))
    elif mutation == "edit":
        source.write_text(text.replace("Hamilton's initial", "A different"))
    else:
        source.write_text(text.replace(line, line + " Another 15."))
    with pytest.raises(ValueError, match="Reference scope changed"):
        check_references(project)


def test_reference_must_have_a_source(project):
    ledger = project / LEDGER.relative_to(ROOT)
    data = _read(ledger)
    data["claims"][0]["primary_sources"] = []
    ledger.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="Invalid evidence"):
        check_references(project)


def test_incomplete_ledger_cannot_authorize(project):
    ledger = project / LEDGER.relative_to(ROOT)
    data = _read(ledger)
    data["claims"].pop()
    ledger.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="Missing reference"):
        check_references(project)


def test_existing_data_is_preserved(project):
    from src.reference_scope import _stage_reviewed_records

    path = project / "data"
    path.mkdir()
    with pytest.raises(ValueError, match="fresh preview"):
        with _stage_reviewed_records(project):
            pytest.fail("Pre-existing data was accepted")
    assert path.is_dir()


def test_archival_renderer_receives_no_new_facts(project):
    from src.reference_scope import _stage_reviewed_records, evidence

    ids = {row["claim_id"] for row in _read(LEDGER)["claims"]}
    with _stage_reviewed_records(project):
        if hasattr(evidence, "ClaimOccurrence"):
            registry = evidence.build_project_evidence_registry(project)
            scoped = [f for f in registry.facts() if f.source_field in ids]
            assert {f.source_field for f in scoped} == ids
            assert len(scoped) == 4
            for fact in scoped:
                occurrence, = fact.occurrences
                assert occurrence.count == 1
                assert registry.has("number", fact.value, manuscript_path=occurrence.path,
                                    line_sha256=occurrence.line_sha256)
                assert not registry.has("number", fact.value, manuscript_path="docs/manuscript/unrelated.md",
                                        line_sha256=occurrence.line_sha256)
        else:
            ledgers = [p.name for p in (project / "docs/manuscript").rglob("*claim*ledger*.json")]
            assert ledgers == ["historical_claim_ledger.json"]
            assert not (project / "data").exists()
    assert (project / "data").exists() == hasattr(evidence, "ClaimOccurrence")


def test_interrupted_preview_does_not_enter_the_archival_workflow(project):
    from src.reference_scope import _stage_reviewed_records

    with pytest.raises(RuntimeError, match="Interrupted preview"):
        with _stage_reviewed_records(project):
            raise RuntimeError("Interrupted preview")
    if (project / "data").exists():
        with pytest.raises(ValueError, match="fresh preview"):
            check_references(project)
    else:
        assert check_references(project) == LEDGER.read_bytes()


def test_misdirected_preview_fails(project):
    from src.reference_scope import validation_scope

    with pytest.raises(ValueError, match="Template checkout"):
        with validation_scope(project, project.parent):
            pytest.fail("Unregistered preview was accepted")


@pytest.mark.parametrize("mutation", ["lost", "edited", "replaced", "extra"])
def test_projection_must_match_before_and_after_validation(tmp_path, mutation):
    from src.reference_scope import _verify_projection

    path = tmp_path / "reference_claim_ledger.json"
    body = LEDGER.read_bytes()
    path.write_bytes(body)
    identity = path.stat()
    _verify_projection(path, identity, body)
    if mutation == "lost":
        path.unlink()
    elif mutation == "edited":
        path.write_bytes(body + b" ")
    elif mutation == "replaced":
        replacement = tmp_path / "replacement"
        replacement.write_bytes(body)
        replacement.replace(path)
    else:
        (tmp_path / "other.json").write_bytes(body)
    with pytest.raises(ValueError, match="lost or changed"):
        _verify_projection(path, identity, body)
