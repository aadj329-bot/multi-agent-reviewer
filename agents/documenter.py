import json
from agents.agent import Agent


documenter = Agent(
    model="llama3.1:8b",
    prompt_file="prompts/documenter.txt"
)


def run(task: str, history: dict):
    payload = f"""
TASK:
{task}

WORKFLOW HISTORY:
{json.dumps(history, indent=2)}
"""
    return documenter.run(payload)