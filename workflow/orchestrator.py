from workflow.code_analysis import review_cycle
from workflow.context import load_context
from workflow.feedback import build_feedback
from workflow.history import create_history, add_cycle
from workflow.status import determine_status
from workflow.persistence import save_run, save_report
from agents.documenter import run as document_report


MAX_REVISIONS = 3


def finalize_workflow(
        history: dict,
        result: dict,
        task: str,
        status: str,
        revision_count: int
):
    
    history["status"] = status
    history["revision_count"] = revision_count
    history["final_result"] = result

    documentation = document_report(
        task,
        history
    )

    history["documentation"] = documentation

    run_number = save_run(history)

    save_report(
        run_number,
        documentation
    )

    return {
        "status": status,
        "revision_count": revision_count,
        "history": history,
        "documentation": documentation,
        **result
    }


def run_workflow(task: str):

    project_path, docs, context_text = load_context()

    print("\nRetrieved Context:")

    for item in docs:
        print(item["file"])

    attempt = 0
    feedback = None
    history = create_history(task)

    while True:

        result = review_cycle(
            task=task,
            context_text=context_text,
            feedback=feedback
        )

        print("\n=== VALIDATOR SUMMARY ===")

        for finding in result["validator"]["validations"]:

            print(
                f"{finding["id"]} | "
                f"Finding={finding["finding_assessment"]} | "
                f"Recommendation={finding["recommendation_assessment"]} | "
                f"Approach={finding["approach_assessment"]} | "
                f"Revision Required={finding["revision_required"]} | "
                f"Confidence={finding['confidence']}"
            )

        print(
            f"\nWorkflow Decision="
            f"{result["validator"]["workflow_decision"]}"
        )

        print("==================================\n")

        add_cycle(
            history,
            result
        )

        validator = result["validator"]

        if validator["workflow_decision"] == "PROCEED":

            status = determine_status(
                validator_output=validator,
                revision_count=attempt
            )

            return finalize_workflow(
                history=history,
                result=result,
                task=task,
                status=status.value,
                revision_count=attempt
            )

        if attempt >= MAX_REVISIONS:

            return finalize_workflow(
                history=history,
                result=result,
                task=task,
                status="MAX_REVISIONS_REACHED",
                revision_count=attempt
            )

        feedback = build_feedback(
            result["validator"],
            attempt + 1
        )

        attempt += 1

        print(
            f"\nRevision required. "
            f"Starting revision attempt "
            f"{attempt}/{MAX_REVISIONS}\n"
        )



