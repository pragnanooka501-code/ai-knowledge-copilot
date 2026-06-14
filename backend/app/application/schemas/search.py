from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=1000)
    top_k: int = Field(default=10, ge=1, le=50)


class SearchResult(BaseModel):
    chunk_id: str
    text: str
    document_id: int | None
    original_filename: str | None
    score: float | None


class SearchResponse(BaseModel):
    query: str
    results: list[SearchResult]
