import json
from pathlib import Path

from src.config import Settings, storage_paths
from src.ingestion.loaders import load_all_records, write_records_jsonl
from src.indexing.vector_index import VectorIndex


class KBBuilder:
    def __init__(self, data_dir: str = 'data', storage_dir: str = 'storage', backend: str | None = None):
        self.data_dir = Path(data_dir)
        self.storage_dir = storage_dir
        self.settings = Settings(embedder_backend=backend or Settings().embedder_backend)

    def _embedder(self):
        if self.settings.embedder_backend == 'sbert':
            from src.embeddings.sbert_embedder import SentenceTransformerEmbedder
            return SentenceTransformerEmbedder(self.settings.sbert_model)
        from src.embeddings.simple_embedder import SimpleHashEmbedder
        return SimpleHashEmbedder()

    def build(self) -> int:
        records = load_all_records(self.data_dir)
        if not records:
            raise ValueError('No records found in data directory.')

        embedder = self._embedder()
        vectors = embedder.encode([r.content for r in records])

        idx = VectorIndex(vectors.shape[1])
        idx.build(vectors)

        paths = storage_paths(self.storage_dir)
        write_records_jsonl(records, paths['records'])
        idx.save(paths['index'], paths['vectors'], vectors)
        paths['meta'].write_text(json.dumps({'embedder_backend': self.settings.embedder_backend}, indent=2), encoding='utf-8')
        return len(records)
