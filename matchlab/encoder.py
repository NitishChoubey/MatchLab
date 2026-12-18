from functools import lru_cache
import os
import numpy as np

MODEL = "sentence-transformers/all-MiniLM-L6-v2"


class Encoder:
    def __init__(self):
        import torch
        from sentence_transformers import SentenceTransformer
        torch.set_num_threads(2)
        self.net = SentenceTransformer(MODEL, device="cpu",
                                       local_files_only=os.getenv("MATCHLAB_DOWNLOAD") != "1")

    def encode(self, texts):
        return self.net.encode(texts, normalize_embeddings=True, show_progress_bar=False)

    def resume(self, text):
        tok = self.net.tokenizer
        ids = tok.encode(text, add_special_tokens=False, verbose=False)
        chunks = [tok.decode(ids[i:i+220]) for i in range(0, len(ids), 220)]
        mean = self.encode(chunks or [text]).mean(axis=0, keepdims=True)
        return mean / max(float(np.linalg.norm(mean)), 1e-8)


@lru_cache(maxsize=1)
def encoder():
    return Encoder()
