import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.indexing.builder import KBBuilder


def main() -> None:
    p = argparse.ArgumentParser(description='Build multimodal personal KB index')
    p.add_argument('--data-dir', default='data')
    p.add_argument('--storage-dir', default='storage')
    p.add_argument('--embedder', default='simple', choices=['simple', 'sbert'])
    args = p.parse_args()

    n = KBBuilder(args.data_dir, args.storage_dir, backend=args.embedder).build()
    print(f'Indexed {n} records')


if __name__ == '__main__':
    main()
