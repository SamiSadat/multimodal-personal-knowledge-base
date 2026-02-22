from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    embedder_backend: str = 'simple'  # simple | sbert
    sbert_model: str = 'sentence-transformers/all-MiniLM-L6-v2'


def storage_paths(storage_dir: str) -> dict[str, Path]:
    base = Path(storage_dir)
    return {
        'base': base,
        'records': base / 'records.jsonl',
        'vectors': base / 'vectors.npy',
        'index': base / 'index.faiss',
        'meta': base / 'meta.json',
    }
