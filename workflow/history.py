from datetime import datetime


def create_history(task: str) -> dict:
    return{
        "task": task,
        "created_at": datetime.now().isoformat(),
        "cycles": [],
        "revision_count": 0,
        "status": None,
        "final_result": None,
        "metrics": {
            "total_cycles": 0,
            "supported_findings": 0,
            "partially_supported_findings": 0,
            "unsupported_findings": 0,
            "duplicate_findings": 0,
            "revisions_required": 0
        }

    }
    

def add_cycle(
        history: dict,
        result: dict,
):
    history["cycles"].append(
        {
            "cycle": len(history["cycles"]) + 1,
            "timestamp": datetime.now().isoformat(),
            "decision": result["validator"]["workflow_decision"],
            "architect": result["architect"],
            "reviewer": result["reviewer"],
            "validator": result["validator"]
        }
    )