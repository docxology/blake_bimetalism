"""Catch reuse of a ledger-registered number outside its reviewed manuscript lines."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from infrastructure.validation.evidence_registry import (
    _NUMBER_RE,
    _strip_nonclaim_markdown,
    EvidenceFact,
    VerifiedEvidenceRegistry,
)


ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "docs" / "manuscript"


def test_historical_ledger_values_have_only_reviewed_occurrences() -> None:
    """Check the same numeric variants and tolerance the pinned renderer accepts."""
    path = MANUSCRIPT / "historical_claim_ledger.json"
    claims = json.loads(path.read_text(encoding="utf-8"))["claims"]
    by_id = {claim["claim_id"]: claim for claim in claims}
    assert len(by_id) == len(claims)
    authorized = {claim_id: Counter() for claim_id in by_id}
    registries = {}
    for claim_id, claim in by_id.items():
        registries[claim_id] = VerifiedEvidenceRegistry(
            [EvidenceFact("number", str(claim["value"]), claim_id)]
        )
        for occurrence in claim["manuscript_occurrences"]:
            location = (occurrence["path"], occurrence["line_sha256"])
            authorized[claim_id][location] += occurrence["count"]
        assert authorized[claim_id]

    actual = {claim_id: Counter() for claim_id in by_id}
    for path in MANUSCRIPT.rglob("*.md"):
        relative = path.relative_to(ROOT).as_posix()
        for line in path.read_text(encoding="utf-8").splitlines():
            tokens = _NUMBER_RE.findall(_strip_nonclaim_markdown(line))
            if not tokens:
                continue
            fingerprint = sha256(line.strip().encode("utf-8")).hexdigest()
            for claim_id, registry in registries.items():
                count = sum(registry.has("number", token, fresh_only=True) for token in tokens)
                if count:
                    actual[claim_id][(relative, fingerprint)] += count

    assert actual == authorized
