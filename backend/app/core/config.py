import json
from functools import lru_cache
from typing import Any

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict



class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "AI Knowledge Copilot"
    debug: bool = False

    database_url: str = "postgresql://postgres:postgres@db:5432/ai_knowledge"    
    secret_key: str = "change-me-in-production-use-a-long-random-string"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    upload_dir: str = "uploads"
    max_upload_size_mb: int = 25
    allowed_extensions: list[str] = {".pdf", ".docx", ".txt"}

    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]

    # RAG / Vector store
    chroma_host: str = "chromadb"
    chroma_port: int = 8000
    chroma_collection: str = "document_chunks"
    embedding_model: str = "all-MiniLM-L6-v2"
    chunk_size: int = 500
    chunk_overlap: int = 50
    rag_top_k: int = 5

    # Gemini
    gemini_api_key: str | None = None
    gemini_model: str = "gemini-2.0-flash"

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: Any) -> list[str]:
        if isinstance(value, str):
            return [v.strip() for v in value.split(",")]
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
