from core.intents.base_intent import BaseIntent


class FallbackIntent(BaseIntent):
    def can_handle(self, query: str) -> bool:
        return True  # Always catches if no other intent matches

    def handle(self, query: str) -> str:
        return self.llm.generate(f"Chat with user: {query}")
