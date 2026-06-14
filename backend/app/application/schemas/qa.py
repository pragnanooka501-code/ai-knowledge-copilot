from pydantic import BaseModel, Field

from app.application.schemas.chat import MessageSource


class CrossDocumentQARequest(BaseModel):
    question: str = Field(min_length=1, max_length=4000)
    document_ids: list[int] | None = None


class CrossDocumentQAResponse(BaseModel):
    question: str
    answer: str
    sources: list[MessageSource]
    documents_searched: int
