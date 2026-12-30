"""Run Template Stage 04 with the project's mandatory reference checks."""

from pathlib import Path
import subprocess
import sys


def main() -> None:
    """Validate the registered working copy from the Template checkout."""
    project = Path(__file__).resolve().parents[1]
    template = Path.cwd().resolve()
    sys.path[:0] = [str(template), str(project)]
    from infrastructure.validation.publication.rendered_provenance import validate_current_rendered_provenance
    from src.reference_scope import validation_scope

    with validation_scope(project, template):
        subprocess.run(
            [sys.executable, "scripts/pipeline/stage_04_validate.py", "--project", "working/blake_bimetalism"],
            cwd=template,
            check=True,
        )
    receipt = validate_current_rendered_provenance(template, "working/blake_bimetalism")
    if not receipt.valid:
        raise ValueError(f"Rendered provenance drifted after Stage 04: {receipt.issues}")


if __name__ == "__main__":
    main()
