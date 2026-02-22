from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class KBRecord:
    record_id: str
    modality: str
    source: str
    title: str
    content: str
    metadata: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
