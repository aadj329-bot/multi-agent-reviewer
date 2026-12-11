from agents.agent import Agent


revision_architect = Agent(
    model="qwen2.5-coder:latest",
    prompt_file="prompts/architect_revision.txt"
)


def run(task: str):
    return revision_architect.run(task)