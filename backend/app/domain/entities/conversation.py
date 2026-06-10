from dataclasses import dataclass
from datetime import datetime


@dataclass
class Conversation:
    id: int | None
    user_id: int
    title: str
    created_at: datetime | None = None
    updated_at: datetime | None = None
