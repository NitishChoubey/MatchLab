import faiss
import numpy as np


class Index:
    def __init__(self, vectors):
        self.db = faiss.IndexFlatIP(vectors.shape[1])
        self.db.add(np.ascontiguousarray(vectors, dtype="float32"))

    def scores(self, query):
        # Full scan keeps eligible jobs that would fall outside a small top-k.
        scores, positions = self.db.search(query, self.db.ntotal)
        return {int(i): float(v) for i, v in zip(positions[0], scores[0])}
