from dataclasses import dataclass
from datetime import datetime


@dataclass
class DocumentSummary:
    id: int | None
    document_id: int
    short_summary: str
    detailed_summary: str
    key_takeaways: list[str]
    created_at: datetime | None = None
