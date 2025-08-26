from core.llm_manager import LLMManager
from core.rag_manager import RAGManager
from core.intents.rag_intent import RAGIntent
from core.intents.coding_intent import CodingIntent
from core.intents.fallback_intent import FallbackIntent


class Orchestrator:
    def __init__(self):
        self.llm = LLMManager()
        self.rag = RAGManager()

        self.intents = [
            RAGIntent(self.llm, self.rag),
            CodingIntent(self.llm),
            FallbackIntent(self.llm),
        ]

    def handle(self, query: str) -> str:
        for intent in self.intents:
            if intent.can_handle(query):
                return intent.handle(query)
        return "Sorry, I couldn't understand your request."
