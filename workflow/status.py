from enum import Enum


class WorkflowStatus(str, Enum):
    ACCEPTED = "ACCEPTED"
    REVISED = "REVISED"
    OPTIONAL_IMPROVEMENT = "OPTIONAL_IMPROVEMENT"
    MAX_REVISIONS_REACHED = "MAX_REVISIONS_REACHED"
    FAILED = "FAILED"


def determine_status(
        validator_output: dict,
        revision_count: int
) -> WorkflowStatus:

    findings = validator_output.get(
        "validated_findings", []
    )

    if revision_count > 0:
        return WorkflowStatus.REVISED

    if findings and all(
        finding["finding_status"] == "SUPPORTED"
        and not finding["revision_required"]
        for finding in findings
    ):
        return WorkflowStatus.OPTIONAL_IMPROVEMENT

    return WorkflowStatus.ACCEPTED