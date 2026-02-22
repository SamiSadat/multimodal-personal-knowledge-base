import json
from pathlib import Path
from typing import List

from src.utils.chunking import chunk_text
from src.utils.pathing import slugify_path
from src.utils.types import KBRecord

TEXT_EXTS = {'.txt', '.md'}
CODE_EXTS = {'.py', '.js', '.ts', '.tsx', '.java', '.cpp', '.c', '.cs', '.go', '.rs', '.sql'}
IMAGE_EXTS = {'.png', '.jpg', '.jpeg', '.webp'}


def _read_text(path: Path) -> str:
    return path.read_text(encoding='utf-8', errors='ignore')


def load_text_records(text_dir: Path) -> List[KBRecord]:
    records: List[KBRecord] = []
    for path in sorted(text_dir.rglob('*')):
        if path.suffix.lower() not in TEXT_EXTS:
            continue
        raw = _read_text(path)
        for idx, chunk in enumerate(chunk_text(raw)):
            records.append(KBRecord(
                record_id=f"text::{slugify_path(path)}::{idx+1}",
                modality='text',
                source=str(path),
                title=path.stem,
                content=chunk,
                metadata={'chunk': idx + 1}
            ))
    return records


def load_code_records(code_dir: Path) -> List[KBRecord]:
    records: List[KBRecord] = []
    for path in sorted(code_dir.rglob('*')):
        if path.suffix.lower() not in CODE_EXTS:
            continue
        raw = _read_text(path)
        for idx, chunk in enumerate(chunk_text(raw, size=900, overlap=140)):
            records.append(KBRecord(
                record_id=f"code::{slugify_path(path)}::{idx+1}",
                modality='code',
                source=str(path),
                title=path.name,
                content=chunk,
                metadata={'language': path.suffix.lower().lstrip('.'), 'chunk': idx + 1}
            ))
    return records


def load_diagram_records(diagram_dir: Path) -> List[KBRecord]:
    records: List[KBRecord] = []
    for path in sorted(diagram_dir.rglob('*')):
        if path.suffix.lower() not in IMAGE_EXTS:
            continue
        caption_sidecar = path.with_suffix('.txt')
        caption = _read_text(caption_sidecar) if caption_sidecar.exists() else path.stem.replace('_', ' ').replace('-', ' ')
        records.append(KBRecord(
            record_id=f"diagram::{slugify_path(path)}",
            modality='diagram',
            source=str(path),
            title=path.name,
            content=caption.strip(),
            metadata={'caption_sidecar': str(caption_sidecar) if caption_sidecar.exists() else None}
        ))
    return records


def load_all_records(data_dir: Path) -> List[KBRecord]:
    return (
        load_text_records(data_dir / 'text')
        + load_code_records(data_dir / 'code')
        + load_diagram_records(data_dir / 'diagrams')
    )


def write_records_jsonl(records: List[KBRecord], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open('w', encoding='utf-8') as f:
        for r in records:
            f.write(json.dumps(r.to_dict(), ensure_ascii=False) + '\n')


def read_records_jsonl(path: Path) -> list[dict]:
    out = []
    with path.open('r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out
