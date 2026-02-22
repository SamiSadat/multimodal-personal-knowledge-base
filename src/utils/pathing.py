from pathlib import Path


def slugify_path(path: Path) -> str:
    return str(path).replace('\\', '/').replace(':', '').replace(' ', '_')
