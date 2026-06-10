from dataclasses import dataclass
from datetime import datetime


@dataclass
class User:
    id: int | None
    email: str
    hashed_password: str
    full_name: str | None
    created_at: datetime | None = None
