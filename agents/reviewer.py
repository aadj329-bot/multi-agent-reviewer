from agents.agent import Agent


reviewer = Agent(
    model="deepseek-r1:latest",
    prompt_file="prompts/reviewer.txt"
)


def run(task: str):
    return reviewer.run(task)  