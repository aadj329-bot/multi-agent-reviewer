from agents.agent import Agent


validator = Agent(
    model="deepseek-r1:latest",
    prompt_file="prompts/validator.txt"
)


def run(task: str):
    return validator.run(task)