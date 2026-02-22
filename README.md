# Multimodal Personal Knowledge Base

Embedding-based personal knowledge base supporting semantic search across text notes, diagram captions, and code snippets via unified indexing and retrieval.

## Features
- Unified ingestion for `text`, `code`, and `diagram` artifacts
- Embedding-based semantic search (Sentence Transformers)
- Optional FAISS indexing with NumPy fallback
- Metadata-preserving retrieval results
- CLI search and FastAPI endpoint

## Data Layout
- `data/text/` -> `.txt`, `.md`
- `data/code/` -> code files (`.py`, `.js`, `.ts`, `.java`, `.cpp`, etc.)
- `data/diagrams/` -> image files (`.png`, `.jpg`) with optional caption sidecar `.txt`

## Quick Start
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
```

Build index:
```bash
python scripts/build_index.py --data-dir data --storage-dir storage
```

Search:
```bash
python scripts/search.py --query "vector database indexing for code snippets" --top-k 5
```

Run API:
```bash
uvicorn scripts.api:app --host 127.0.0.1 --port 8002 --reload
```

## Validation Results
Smoke test executed with sample data in:
- `data/text/embeddings_notes.txt`
- `data/code/vector_utils.py`
- `data/diagrams/architecture.png` + `data/diagrams/architecture.txt`

Build:
```bash
python scripts/build_index.py --data-dir data --storage-dir storage --embedder simple
```

Output:
```text
Indexed 3 records
```

Search:
```bash
python scripts/search.py --query "vector index for code snippets and notes" --top-k 5
```

Sample results (top hits):
```json
[
  { "modality": "diagram", "title": "architecture.png" },
  { "modality": "text", "title": "embeddings_notes" },
  { "modality": "code", "title": "vector_utils.py" }
]
```

## Resume-style Summary
Implemented an embedding-based multimodal personal knowledge base enabling unified semantic search across text notes, diagrams, and code snippets through shared indexing and retrieval workflows.
