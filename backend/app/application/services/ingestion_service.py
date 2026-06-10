from app.application.services.chunking import TextChunker
from app.application.services.text_extractor import TextExtractor
from app.core.config import get_settings
from app.domain.repositories.document_repository import DocumentRepository
from app.infrastructure.embeddings.embedding_service import EmbeddingService
from app.infrastructure.vector.chroma_store import ChromaStore

settings = get_settings()


class IngestionService:
    def __init__(
        self,
        document_repository: DocumentRepository,
        chroma_store: ChromaStore,
        embedding_service: EmbeddingService,
    ) -> None:
        self._document_repository = document_repository
        self._chroma_store = chroma_store
        self._embedding_service = embedding_service
        self._chunker = TextChunker(settings.chunk_size, settings.chunk_overlap)
        self._extractor = TextExtractor()

    def process_document(self, document_id: int, user_id: int) -> None:
        document = self._document_repository.get_by_id(document_id)
        if not document or document.user_id != user_id:
            return

        self._document_repository.update_processing(
            document_id, status="processing", error_message=None
        )

        try:
            text = self._extractor.extract(document.storage_path, document.file_type)
            if not text:
                raise ValueError("No text could be extracted from the document")

            chunks = self._chunker.chunk(text)
            if not chunks:
                raise ValueError("Document produced no chunks after processing")

            embeddings = self._embedding_service.embed_texts(chunks)
            ids = [f"doc_{document_id}_chunk_{i}" for i in range(len(chunks))]
            metadatas = [
                {
                    "user_id": user_id,
                    "document_id": document_id,
                    "chunk_index": i,
                    "original_filename": document.original_filename,
                }
                for i in range(len(chunks))
            ]

            self._chroma_store.delete_by_document(document_id)
            self._chroma_store.add_chunks(
                ids=ids,
                embeddings=embeddings,
                documents=chunks,
                metadatas=metadatas,
            )

            self._document_repository.update_processing(
                document_id,
                status="indexed",
                chunk_count=len(chunks),
                error_message=None,
            )
        except Exception as exc:
            self._document_repository.update_processing(
                document_id,
                status="failed",
                error_message=str(exc)[:500],
            )
