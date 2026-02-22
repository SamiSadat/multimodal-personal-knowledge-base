import sys
from pathlib import Path
from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.retrieval.pipeline import KBRetriever

app = FastAPI(title='Multimodal Personal KB API', version='1.0.0')
retriever: Optional[KBRetriever] = None


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=2)
    top_k: int = Field(5, ge=1, le=50)
    modality: Optional[str] = Field(None)


@app.on_event('startup')
def startup() -> None:
    global retriever
    try:
        retriever = KBRetriever('storage')
    except Exception:
        retriever = None


@app.get('/health')
def health() -> dict:
    return {'status': 'ok', 'index_loaded': retriever is not None}


@app.post('/search')
def search(req: SearchRequest) -> dict:
    if retriever is None:
        return {'results': [], 'error': 'index not built'}
    return {'results': retriever.search(req.query, top_k=req.top_k, modality=req.modality)}
