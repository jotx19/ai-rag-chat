from sentence_transformers import SentenceTransformer
from config.settings import EMBED_MODEL


class Embedder:
    def __init__(self):
        self.model = SentenceTransformer(EMBED_MODEL)

    def embed_text(self, text: str):
        return self.model.encode(text)
