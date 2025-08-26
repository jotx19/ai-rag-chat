from core.intents.base_intent import BaseIntent


class CodingIntent(BaseIntent):
    def can_handle(self, query: str) -> bool:
        return any(keyword in query.lower() for keyword in ["code", "python", "function", "class"])

    def handle(self, query: str) -> str:
        return self.llm.generate(f"Write code for: {query}")
