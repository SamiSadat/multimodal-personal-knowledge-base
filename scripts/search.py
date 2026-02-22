import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.retrieval.pipeline import KBRetriever


def main() -> None:
    p = argparse.ArgumentParser(description='Semantic search over personal KB')
    p.add_argument('--query', required=True)
    p.add_argument('--storage-dir', default='storage')
    p.add_argument('--top-k', type=int, default=5)
    p.add_argument('--modality', choices=['text', 'code', 'diagram'])
    args = p.parse_args()

    retriever = KBRetriever(args.storage_dir)
    results = retriever.search(args.query, top_k=args.top_k, modality=args.modality)
    print(json.dumps(results, indent=2, ensure_ascii=True))


if __name__ == '__main__':
    main()
