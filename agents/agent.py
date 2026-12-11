from pathlib import Path
import ollama


class Agent:
    def __init__(self, model: str, prompt_file: str):
        self.model = model
        self.prompt = Path(prompt_file).read_text()

    def run(self, task: str):
        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": self.prompt
                },
                {
                    "role": "user",
                    "content": task
                }
            ]
        )

        return response["message"]["content"]