from abc import ABC, abstractmethod

from app.domain.entities.document_summary import DocumentSummary


class SummaryRepository(ABC):
    @abstractmethod
    def get_by_document(self, document_id: int) -> DocumentSummary | None:
        pass

    @abstractmethod
    def upsert(self, summary: DocumentSummary) -> DocumentSummary:
        pass

    @abstractmethod
    def delete_by_document(self, document_id: int) -> None:
        pass
