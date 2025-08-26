import ollama
from config.settings import MODEL_NAME

class LLMManager:
    def __init__(self, model: str = MODEL_NAME):
        self.model = model

    def generate(self, prompt: str) -> str:
        try:
            response = ollama.chat(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )
            return response["message"]["content"]
        except Exception as e:
            return f" LLM Error: {e}"
