from typing import List

import numpy as np


class SimpleHashEmbedder:
    def __init__(self, dim: int = 384):
        self.dim = dim

    def encode(self, texts: List[str]) -> np.ndarray:
        mat = np.zeros((len(texts), self.dim), dtype='float32')
        for i, text in enumerate(texts):
            for token in text.lower().split():
                idx = hash(token) % self.dim
                mat[i, idx] += 1.0
        norms = np.linalg.norm(mat, axis=1, keepdims=True) + 1e-8
        return (mat / norms).astype('float32')
