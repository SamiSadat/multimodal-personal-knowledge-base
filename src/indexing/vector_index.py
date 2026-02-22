import json
import os
from pathlib import Path
from typing import Any

import numpy as np

faiss = None
if os.getenv('USE_FAISS', '0') == '1':
    try:
        import faiss  # type: ignore
    except Exception:
        faiss = None


class _NumpyIndex:
    def __init__(self, vectors: np.ndarray):
        self.vectors = vectors.astype('float32')

    def search(self, q: np.ndarray, top_k: int):
        if q.ndim == 1:
            q = q[None, :]
        sims = q.astype('float32') @ self.vectors.T
        order = np.argsort(-sims, axis=1)[:, :top_k]
        scores = np.take_along_axis(sims, order, axis=1)
        return scores, order


class VectorIndex:
    def __init__(self, dim: int):
        self.backend = 'faiss' if faiss is not None else 'numpy'
        self.index: Any = faiss.IndexFlatIP(dim) if faiss is not None else None

    def build(self, vectors: np.ndarray) -> None:
        vectors = vectors.astype('float32')
        if self.backend == 'faiss':
            self.index.reset()
            self.index.add(vectors)
        else:
            self.index = _NumpyIndex(vectors)

    def search(self, q: np.ndarray, top_k: int):
        return self.index.search(q.astype('float32'), top_k)

    def save(self, index_path: Path, vectors_path: Path, vectors: np.ndarray) -> None:
        index_path.parent.mkdir(parents=True, exist_ok=True)
        np.save(vectors_path, vectors.astype('float32'))
        if self.backend == 'faiss':
            faiss.write_index(self.index, str(index_path))
        else:
            index_path.write_text(json.dumps({'backend': 'numpy'}), encoding='utf-8')

    @staticmethod
    def load(index_path: Path, vectors_path: Path) -> tuple[Any, np.ndarray]:
        vectors = np.load(vectors_path).astype('float32')
        if faiss is not None and index_path.exists():
            try:
                return faiss.read_index(str(index_path)), vectors
            except Exception:
                pass
        return _NumpyIndex(vectors), vectors
