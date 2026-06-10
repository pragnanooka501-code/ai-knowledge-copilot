from dataclasses import dataclass
from datetime import datetime


@dataclass
class Document:
    id: int | None
    user_id: int
    filename: str
    original_filename: str
    file_type: str
    file_size: int
    storage_path: str
    processing_status: str = "pending"
    chunk_count: int | None = None
    error_message: str | None = None
    created_at: datetime | None = None
