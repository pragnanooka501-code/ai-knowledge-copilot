from sqlalchemy.orm import Session

from app.domain.entities.document_summary import DocumentSummary
from app.domain.repositories.summary_repository import SummaryRepository
from app.infrastructure.models.document_summary import DocumentSummaryModel


class SQLAlchemySummaryRepository(SummaryRepository):
    def __init__(self, db: Session) -> None:
        self._db = db

    def get_by_document(self, document_id: int) -> DocumentSummary | None:
        model = (
            self._db.query(DocumentSummaryModel)
            .filter(DocumentSummaryModel.document_id == document_id)
            .first()
        )
        return self._to_entity(model) if model else None

    def upsert(self, summary: DocumentSummary) -> DocumentSummary:
        model = (
            self._db.query(DocumentSummaryModel)
            .filter(DocumentSummaryModel.document_id == summary.document_id)
            .first()
        )
        if model:
            model.short_summary = summary.short_summary
            model.detailed_summary = summary.detailed_summary
            model.key_takeaways = summary.key_takeaways
        else:
            model = DocumentSummaryModel(
                document_id=summary.document_id,
                short_summary=summary.short_summary,
                detailed_summary=summary.detailed_summary,
            )
            model.key_takeaways = summary.key_takeaways
            self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def delete_by_document(self, document_id: int) -> None:
        self._db.query(DocumentSummaryModel).filter(
            DocumentSummaryModel.document_id == document_id
        ).delete()
        self._db.commit()

    @staticmethod
    def _to_entity(model: DocumentSummaryModel) -> DocumentSummary:
        return DocumentSummary(
            id=model.id,
            document_id=model.document_id,
            short_summary=model.short_summary,
            detailed_summary=model.detailed_summary,
            key_takeaways=model.key_takeaways,
            created_at=model.created_at,
        )
