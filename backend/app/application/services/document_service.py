import os
import uuid
from pathlib import Path

from fastapi import UploadFile

from app.application.schemas.document import DocumentResponse
from app.core.config import get_settings
from app.domain.entities.document import Document
from app.domain.repositories.document_repository import DocumentRepository

settings = get_settings()


class DocumentService:
    def __init__(
        self,
        document_repository: DocumentRepository,
        chroma_store=None,
    ) -> None:
        self._document_repository = document_repository
        self._chroma_store = chroma_store
        self._upload_dir = Path(settings.upload_dir)
        self._upload_dir.mkdir(parents=True, exist_ok=True)

    def list_documents(self, user_id: int) -> list[DocumentResponse]:
        documents = self._document_repository.list_by_user(user_id)
        return [self._to_response(doc) for doc in documents]

    async def upload_document(self, user_id: int, file: UploadFile) -> DocumentResponse:
        if not file.filename:
            raise ValueError("Filename is required")

        extension = Path(file.filename).suffix.lower()
        if extension not in settings.allowed_extensions:
            raise ValueError("Only PDF, DOCX, and TXT files are allowed")

        content = await file.read()
        file_size = len(content)
        max_size = settings.max_upload_size_mb * 1024 * 1024
        if file_size > max_size:
            raise ValueError(f"File exceeds maximum size of {settings.max_upload_size_mb}MB")

        stored_filename = f"{uuid.uuid4().hex}{extension}"
        storage_path = self._upload_dir / str(user_id) / stored_filename
        storage_path.parent.mkdir(parents=True, exist_ok=True)

        with open(storage_path, "wb") as f:
            f.write(content)

        document = Document(
            id=None,
            user_id=user_id,
            filename=stored_filename,
            original_filename=file.filename,
            file_type=extension.lstrip("."),
            file_size=file_size,
            storage_path=str(storage_path),
        )
        created = self._document_repository.create(document)
        return self._to_response(created)

    def delete_document(self, user_id: int, document_id: int) -> None:
        document = self._document_repository.get_by_id(document_id)
        if not document:
            raise ValueError("Document not found")
        if document.user_id != user_id:
            raise ValueError("Not authorized to delete this document")

        if self._chroma_store:
            self._chroma_store.delete_by_document(document_id)

        if os.path.exists(document.storage_path):
            os.remove(document.storage_path)

        self._document_repository.delete(document_id)

    @staticmethod
    def _to_response(document: Document) -> DocumentResponse:
        return DocumentResponse(
            id=document.id,
            filename=document.filename,
            original_filename=document.original_filename,
            file_type=document.file_type,
            file_size=document.file_size,
            processing_status=document.processing_status,
            chunk_count=document.chunk_count,
            error_message=document.error_message,
            created_at=document.created_at,
        )
