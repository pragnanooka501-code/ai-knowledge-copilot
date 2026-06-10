from app.application.services.ingestion_service import IngestionService
from app.core.database import SessionLocal
from app.infrastructure.embeddings.embedding_service import get_embedding_service
from app.infrastructure.repositories.document_repository import SQLAlchemyDocumentRepository
from app.infrastructure.vector.chroma_store import get_chroma_store


def process_document_task(document_id: int, user_id: int) -> None:
    db = SessionLocal()
    try:
        service = IngestionService(
            SQLAlchemyDocumentRepository(db),
            get_chroma_store(),
            get_embedding_service(),
        )
        service.process_document(document_id, user_id)
    finally:
        db.close()
