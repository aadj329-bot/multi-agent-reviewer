from agents.agent import Agent


architect = Agent(
    model="qwen2.5-coder:latest",
    prompt_file="prompts/architect.txt"
)


def run(task: str):
    return architect.run(task)



