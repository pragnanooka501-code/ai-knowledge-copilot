from sqlalchemy.orm import Session

from app.domain.entities.document import Document
from app.domain.repositories.document_repository import DocumentRepository
from app.infrastructure.models.document import DocumentModel
from app.infrastructure.repositories.mappers import document_to_entity


class SQLAlchemyDocumentRepository(DocumentRepository):
    def __init__(self, db: Session) -> None:
        self._db = db

    def get_by_id(self, document_id: int) -> Document | None:
        model = self._db.query(DocumentModel).filter(DocumentModel.id == document_id).first()
        return document_to_entity(model) if model else None

    def list_by_user(self, user_id: int) -> list[Document]:
        models = (
            self._db.query(DocumentModel)
            .filter(DocumentModel.user_id == user_id)
            .order_by(DocumentModel.created_at.desc())
            .all()
        )
        return [document_to_entity(model) for model in models]

    def create(self, document: Document) -> Document:
        model = DocumentModel(
            user_id=document.user_id,
            filename=document.filename,
            original_filename=document.original_filename,
            file_type=document.file_type,
            file_size=document.file_size,
            storage_path=document.storage_path,
        )
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return document_to_entity(model)

    def delete(self, document_id: int) -> bool:
        model = self._db.query(DocumentModel).filter(DocumentModel.id == document_id).first()
        if not model:
            return False
        self._db.delete(model)
        self._db.commit()
        return True

    def update_processing(
        self,
        document_id: int,
        *,
        status: str,
        chunk_count: int | None = None,
        error_message: str | None = None,
    ) -> None:
        model = self._db.query(DocumentModel).filter(DocumentModel.id == document_id).first()
        if not model:
            return
        model.processing_status = status
        if chunk_count is not None:
            model.chunk_count = chunk_count
        model.error_message = error_message
        self._db.commit()
