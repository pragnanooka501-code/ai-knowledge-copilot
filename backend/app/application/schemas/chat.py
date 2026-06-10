from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ConversationCreate(BaseModel):
    title: str | None = Field(default="New Chat", max_length=255)


class ConversationResponse(BaseModel):
    id: int
    title: str
    created_at: datetime | None
    updated_at: datetime | None


class MessageSource(BaseModel):
    document_id: int | None = None
    original_filename: str | None = None
    chunk_text: str | None = None
    score: float | None = None


class MessageResponse(BaseModel):
    id: int
    role: str
    content: str
    sources: list[MessageSource] | None = None
    created_at: datetime | None


class SendMessageRequest(BaseModel):
    content: str = Field(min_length=1, max_length=8000)


class SendMessageResponse(BaseModel):
    user_message: MessageResponse
    assistant_message: MessageResponse
