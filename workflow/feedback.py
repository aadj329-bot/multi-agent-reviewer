def build_feedback(validator_output: dict, attempt: int) -> dict:
    """
    Build revision feedback for the Revision Architect.
    Only findings requiring revision are returned.
    """

    findings_to_revise = []

    for finding in validator_output.get("validations", []):

        if finding.get("revision_required"):

            findings_to_revise.append(
                {
                    "id": finding["id"],
                    "finding_assessment":
                        finding["finding_assessment"],
                    "recommendation_assessment":
                        finding["recommendation_assessment"],
                    "approach_assessment":
                        finding["approach_assessment"],
                    "notes":
                        finding["notes"]
                }
            )

    return {
        "revision_attempt": attempt + 1,
        "findings_to_revise":
            findings_to_revise
    } 