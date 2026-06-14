from datetime import datetime

from pydantic import BaseModel


class DocumentSummaryResponse(BaseModel):
    document_id: int
    short_summary: str
    detailed_summary: str
    key_takeaways: list[str]
    created_at: datetime | None
