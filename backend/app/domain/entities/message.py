from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass
class Message:
    id: int | None
    conversation_id: int
    role: str
    content: str
    sources: list[dict[str, Any]] | None = None
    created_at: datetime | None = None
