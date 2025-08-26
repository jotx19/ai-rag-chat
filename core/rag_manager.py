from database.vector_store import VectorStore
from ingestion.embedder import Embedder


class RAGManager:
    def __init__(self):
        self.vector_store = VectorStore()
        self.embedder = Embedder()

    def query(self, question: str) -> str:
        query_embedding = self.embedder.embed_text(question)
        docs = self.vector_store.search(query_embedding, top_k=2)
        context = "\n".join([doc["content"] for doc in docs])
        return f"Context:\n{context}\n\nQuestion: {question}"
