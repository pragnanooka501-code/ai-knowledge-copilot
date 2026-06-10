from datetime import datetime

from pydantic import BaseModel


class DocumentResponse(BaseModel):
    id: int
    filename: str
    original_filename: str
    file_type: str
    file_size: int
    processing_status: str = "pending"
    chunk_count: int | None = None
    error_message: str | None = None
    created_at: datetime | None

    model_config = {"from_attributes": True}
