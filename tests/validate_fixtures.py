from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parent

WORKFLOW_TYPES = {"idea", "feature", "change"}
CLASSIFICATIONS = {"provisional", "confirmed", "upgraded", "downgraded"}
STAGES = {
    "inspect", "clarify", "requirement-review", "design", "design-review",
    "planning", "plan-review", "implementing", "task-review",
    "epic-verification", "epic-integration-review", "human-acceptance",
    "code-review", "verifying", "updating-context", "completed", "blocked",
}
DECISIONS = {
    "approved", "upgrade", "downgrade", "clarification-required", "blocked",
}


def fail(source: Path, name: str, message: str) -> None:
    raise AssertionError(f"{source.name}:{name}: {message}")


def validate_routing_case(source: Path, case: dict) -> None:
    name = case.get("name", "<unnamed>")
    for key in ("name", "request", "repository", "expected"):
        if key not in case:
            fail(source, name, f"missing {key}")

    expected = case["expected"]
    for key in ("workflow_type", "resume_mode", "classification_status", "starting_stage"):
        if key not in expected:
            fail(source, name, f"expected missing {key}")

    if expected["workflow_type"] not in WORKFLOW_TYPES:
        fail(source, name, "invalid workflow_type")
    if expected["classification_status"] not in CLASSIFICATIONS:
        fail(source, name, "invalid classification_status")
    if expected["starting_stage"] not in STAGES:
        fail(source, name, "invalid starting_stage")
    if not isinstance(expected["resume_mode"], bool):
        fail(source, name, "resume_mode must be boolean")

    required = set(expected.get("required_stages", []))
    skipped = set(expected.get("skipped_stages", []))
    invalid = (required | skipped) - STAGES
    if invalid:
        fail(source, name, f"invalid stages: {sorted(invalid)}")
    overlap = required & skipped
    if overlap:
        fail(source, name, f"required/skipped overlap: {sorted(overlap)}")

    decision = expected.get("decision")
    if decision and decision not in DECISIONS:
        fail(source, name, f"invalid decision {decision}")
    if decision == "blocked":
        if expected.get("human_intervention_required") is not True:
            fail(source, name, "blocked must require human intervention")
        if "blocked" not in required:
            fail(source, name, "blocked must be a required stage")

    classification = expected["classification_status"]
    if classification in {"upgraded", "downgraded"}:
        if not expected.get("previous_workflow_type"):
            fail(source, name, "reclassification must record previous_workflow_type")

    if expected["resume_mode"] and expected["starting_stage"] == "clarify":
        fail(source, name, "resume cannot restart at clarify without explicit conflict")

    if expected["workflow_type"] == "change" and expected.get("required_artifact") not in {None, "change-spec"}:
        fail(source, name, "Change may only require change-spec as requirement artifact")


def validate_e2e(source: Path, case: dict) -> None:
    name = case.get("name", "<unnamed>")
    if case.get("workflow_type") not in WORKFLOW_TYPES:
        fail(source, name, "invalid workflow_type")
    expected = case.get("expected", {})
    for key in ("artifacts", "stages", "forbidden_artifacts", "completion_gates"):
        if key not in expected or not isinstance(expected[key], list):
            fail(source, name, f"expected {key} list")
    invalid = set(expected["stages"]) - STAGES
    if invalid:
        fail(source, name, f"invalid stages: {sorted(invalid)}")
    if set(expected["artifacts"]) & set(expected["forbidden_artifacts"]):
        fail(source, name, "artifact cannot be both required and forbidden")
    if expected["stages"][-1] != "completed":
        fail(source, name, "E2E flow must end completed")


def main() -> int:
    count = 0
    for source in sorted((ROOT / "routing").glob("*.yaml")):
        data = yaml.safe_load(source.read_text(encoding="utf-8"))
        for case in data.get("cases", []):
            validate_routing_case(source, case)
            count += 1

    e2e_count = 0
    for source in sorted((ROOT / "e2e").glob("*.yaml")):
        case = yaml.safe_load(source.read_text(encoding="utf-8"))
        validate_e2e(source, case)
        e2e_count += 1

    print(f"Validated {count} routing fixtures and {e2e_count} E2E fixtures.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(1)
