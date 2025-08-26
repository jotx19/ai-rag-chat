from core.intents.base_intent import BaseIntent


class RAGIntent(BaseIntent):
    def __init__(self, llm, rag):
        super().__init__(llm)
        self.rag = rag

    def can_handle(self, query: str) -> bool:
        return "document" in query.lower() or "knowledge" in query.lower()

    def handle(self, query: str) -> str:
        context = self.rag.query(query)
        return self.llm.generate(f"Answer the question using context.\n{context}")
