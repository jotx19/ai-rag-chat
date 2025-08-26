import pickle
import numpy as np
import os
from config.settings import VECTOR_DB_PATH


class VectorStore:
    def __init__(self):
        self.db_path = VECTOR_DB_PATH
        self.vectors = []
        self.load()

    def add(self, embedding, content: str):
        self.vectors.append({"embedding": embedding, "content": content})
        self.save()

    def search(self, query_embedding, top_k=2):
        if not self.vectors:
            return []
        scores = [
            (doc, self.cosine_similarity(query_embedding, doc["embedding"]))
            for doc in self.vectors
        ]
        scores = sorted(scores, key=lambda x: x[1], reverse=True)
        return [doc for doc, _ in scores[:top_k]]

    def cosine_similarity(self, a, b):
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    def save(self):
        with open(self.db_path, "wb") as f:
            pickle.dump(self.vectors, f)

    def load(self):
        if os.path.exists(self.db_path):
            with open(self.db_path, "rb") as f:
                self.vectors = pickle.load(f)
