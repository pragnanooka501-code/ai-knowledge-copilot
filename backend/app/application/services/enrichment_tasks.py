from app.application.services.summary_service import SummaryService
from app.core.database import SessionLocal
from app.infrastructure.llm.gemini_service import get_gemini_service
from app.infrastructure.repositories.document_repository import SQLAlchemyDocumentRepository
from app.infrastructure.repositories.summary_repository import SQLAlchemySummaryRepository


def enrich_document_task(document_id: int, user_id: int) -> None:
    """Generate AI summaries after document indexing."""
    db = SessionLocal()
    try:
        doc_repo = SQLAlchemyDocumentRepository(db)
        gemini = get_gemini_service()

        summary_service = SummaryService(
            doc_repo, SQLAlchemySummaryRepository(db), gemini
        )

        try:
            summary_service.generate_summary(user_id, document_id)
        except Exception:
            pass
    finally:
        db.close()
