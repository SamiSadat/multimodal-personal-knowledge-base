import json
from typing import List

from src.config import Settings, storage_paths
from src.ingestion.loaders import read_records_jsonl
from src.indexing.vector_index import VectorIndex


class KBRetriever:
    def __init__(self, storage_dir: str = 'storage'):
        self.paths = storage_paths(storage_dir)
        self.records = read_records_jsonl(self.paths['records'])
        self.index, self.vectors = VectorIndex.load(self.paths['index'], self.paths['vectors'])

        backend = 'simple'
        if self.paths['meta'].exists():
            backend = json.loads(self.paths['meta'].read_text(encoding='utf-8')).get('embedder_backend', 'simple')
        self.backend = backend

        if backend == 'sbert':
            from src.embeddings.sbert_embedder import SentenceTransformerEmbedder
            self.embedder = SentenceTransformerEmbedder(Settings().sbert_model)
        else:
            from src.embeddings.simple_embedder import SimpleHashEmbedder
            self.embedder = SimpleHashEmbedder(dim=self.vectors.shape[1])

    def search(self, query: str, top_k: int = 5, modality: str | None = None) -> List[dict]:
        qv = self.embedder.encode([query])
        scores, ids = self.index.search(qv, min(max(top_k * 3, top_k), len(self.records)))

        results: List[dict] = []
        for score, idx in zip(scores[0], ids[0]):
            rec = dict(self.records[int(idx)])
            rec['score'] = float(score)
            if modality and rec.get('modality') != modality:
                continue
            results.append(rec)
            if len(results) >= top_k:
                break
        return results
