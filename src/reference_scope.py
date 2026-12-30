"""Bind the four reviewed references to their exact manuscript contexts."""

from collections import Counter
from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
from typing import Iterator

from infrastructure.validation import evidence_registry as evidence


LEDGER = Path("docs/manuscript/reference_records.json")
CONTEXTS = Path("docs/manuscript/reference_number_contexts.json")


def _inventory(project: Path, values: set[str]) -> Counter:
    """Use the active Template tokenizer, including its equivalent number forms."""
    registries = {
        value: evidence.VerifiedEvidenceRegistry([evidence.EvidenceFact("number", value, "scan")])
        for value in values
    }
    actual: Counter = Counter()
    for path in (project / "docs/manuscript").rglob("*.md"):
        relative = path.relative_to(project).as_posix()
        for line in path.read_text(encoding="utf-8").splitlines():
            tokens = evidence._NUMBER_RE.findall(evidence._strip_nonclaim_markdown(line))
            if not tokens:
                continue
            digest = sha256(line.strip().encode("utf-8")).hexdigest()
            for value, registry in registries.items():
                count = sum(registry.has("number", token, fresh_only=True) for token in tokens)
                if count:
                    actual[value, relative, digest] += count
    return actual


def check_references(project: Path) -> bytes:
    """Reject drift in the four citations or other occurrences of the same numbers."""
    if (project / "data").exists() or (project / "data").is_symlink():
        raise ValueError("Use a fresh preview without a staged ledger")
    return _checked_source(project)


def _checked_source(project: Path) -> bytes:
    body = (project / LEDGER).read_bytes()
    expected = {
        "hamilton-fine-metal-ratio": ("15", "00_abstract.md"),
        "blake-london-se-london7": ("7", "01_introduction.md"),
        "blake-london-se-london8": ("8", "01_introduction.md"),
        "nixon-convertibility-address-day": ("15", "05d_absolute_fiat_void.md"),
    }
    reviewed: Counter = Counter()
    for claim in json.loads(body)["claims"]:
        value, filename = expected.pop(claim["claim_id"])
        occurrence, = claim["manuscript_occurrences"]
        sources = claim["primary_sources"]
        path = f"docs/manuscript/{filename}"
        if (
            claim["kind"] != "number" or claim["value"] != value
            or claim["artifact_path"] != LEDGER.as_posix()
            or occurrence["path"] != path or occurrence["count"] != 1
            or not sources or not all(s["href"].startswith("https://") and s["locator"] for s in sources)
        ):
            raise ValueError(f"Invalid evidence for {filename}")
        reviewed[value, path, occurrence["line_sha256"]] += 1
    if expected:
        raise ValueError("Missing reference records")
    # Other matches are drift detectors. They never enter Template's registry.
    for row in json.loads((project / CONTEXTS).read_bytes()):
        key = row["value"], row["path"], row["line_sha256"]
        if key in reviewed or not row["context"] or row["count"] < 1:
            raise ValueError("Invalid reference context")
        reviewed[key] = row["count"]
    if _inventory(project, {"7", "8", "15"}) != reviewed:
        raise ValueError("Reference scope changed. Review the exact manuscript occurrences.")
    return body


@contextmanager
def validation_scope(project: Path, template: Path) -> Iterator[None]:
    """Expose four records exclusively to a location-aware validator in a private copy."""
    slot = template / "projects/working/blake_bimetalism"
    if project != slot.resolve() or Path(evidence.__file__).resolve().parents[2] != template:
        raise ValueError("Run from the Template checkout containing this project")
    if hasattr(evidence, "ClaimOccurrence") and project != slot:
        raise ValueError("Use a regular unlinked project directory")
    with _stage_reviewed_records(project):
        yield


@contextmanager
def _stage_reviewed_records(project: Path) -> Iterator[None]:
    body = check_references(project)
    if not hasattr(evidence, "ClaimOccurrence"):
        # The published recipe predates line-aware facts. Never broaden it.
        yield
        if check_references(project) != body:
            raise ValueError("Evidence changed during validation")
        return
    if (project / ".git").exists():
        raise ValueError("The current preview requires a separate, unlinked source export")
    data = project / "data"
    data.mkdir(mode=0o700)
    target = data / "reference_claim_ledger.json"
    with target.open("xb") as stream:
        identity = target.stat()
        stream.write(body)
    registry = evidence.build_project_evidence_registry(project)
    expected = {r["claim_id"] for r in json.loads(body)["claims"]}
    found = {
        f.source_field for f in registry.facts()
        if f.source_field in expected and len(f.occurrences) == 1
    }
    if found != expected or not all(registry.has_scoped("number", v) for v in ("7", "8", "15")):
        raise ValueError("Template failed to load the four scoped facts")
    # This input belongs to the source fingerprint of the isolated preview.
    if _checked_source(project) != body:
        raise ValueError("Source changed before validation")
    _verify_projection(target, identity, body)
    yield
    _verify_projection(target, identity, body)
    if _checked_source(project) != body:
        raise ValueError("Evidence changed during validation")


def _verify_projection(target: Path, identity, body: bytes) -> None:
    """Check the exact regular file both before and after native validation."""
    if (
        target.parent.is_symlink() or target.is_symlink() or not target.is_file()
        or set(target.parent.iterdir()) != {target}
        or target.stat().st_ino != identity.st_ino
        or target.stat().st_dev != identity.st_dev or target.read_bytes() != body
    ):
        raise ValueError("Staged ledger was lost or changed")
