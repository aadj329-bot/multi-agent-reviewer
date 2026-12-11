import json
from agents.architect import run as architect
from agents.revision_architect import run as revision_architect
from agents.reviewer import run as reviewer
from agents.validator import run as validator
from workflow.context import load_context


def review_cycle(
    task: str,
    context_text: str,
    feedback: dict | None = None
    ):
    

    if feedback is None:
        print("\nRunning Architect...\n")
        architect_output = architect(
        f"""
        Task: {task}

        Project Context: {context_text}
        """
        )
    else:
        print("\nRunnning Revision Architect...\n")
        architect_output = revision_architect(
        f"""
        Task: {task}

        Project Context: {context_text}
        
        Revision Feedback:
        {json.dumps(feedback, indent=2)}
        """
        )
    # Debugging statement
    print(architect_output)
    print("\nRunning Reviewer...\n")

    review_output = reviewer(
        f"""
    Original Task: {task}

    Project Context: {context_text}

    Solution: {architect_output}
    """
    )
    # Debugging statement
    print(review_output)
    print("\nValidating review suggestions...\n")

    validator_output = json.loads(validator(
        f"""
    Original Task: {task}

    Project Context: {context_text}

    First Suggestion: {architect_output}

    Suggested changes: {review_output}
    """
    )
    )
    
    return {
        "architect": architect_output,
        "reviewer": review_output,
        "validator": validator_output
    }

    

