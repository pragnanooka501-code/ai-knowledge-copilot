from abc import ABC, abstractmethod

from app.domain.entities.document import Document


class DocumentRepository(ABC):
    @abstractmethod
    def get_by_id(self, document_id: int) -> Document | None:
        pass

    @abstractmethod
    def list_by_user(self, user_id: int) -> list[Document]:
        pass

    @abstractmethod
    def create(self, document: Document) -> Document:
        pass

    @abstractmethod
    def delete(self, document_id: int) -> bool:
        pass

    @abstractmethod
    def update_processing(
        self,
        document_id: int,
        *,
        status: str,
        chunk_count: int | None = None,
        error_message: str | None = None,
    ) -> None:
        pass
