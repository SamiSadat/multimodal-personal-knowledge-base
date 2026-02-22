from typing import List


def chunk_text(text: str, size: int = 700, overlap: int = 120) -> List[str]:
    text = " ".join(text.split())
    if not text:
        return []
    if len(text) <= size:
        return [text]

    chunks: List[str] = []
    i = 0
    while i < len(text):
        j = min(i + size, len(text))
        chunks.append(text[i:j])
        if j == len(text):
            break
        i = max(j - overlap, 0)
    return chunks
