from app.application.schemas.chat import MessageSource
from app.application.schemas.qa import CrossDocumentQAResponse
from app.application.services.rag_service import RAGService


class QAService:
    def __init__(self, rag_service: RAGService) -> None:
        self._rag_service = rag_service

    def ask(
        self,
        user_id: int,
        question: str,
        document_ids: list[int] | None = None,
    ) -> CrossDocumentQAResponse:
        answer, sources, doc_count = self._rag_service.cross_document_answer(
            question, user_id, document_ids
        )
        return CrossDocumentQAResponse(
            question=question,
            answer=answer,
            sources=[MessageSource(**s) for s in sources],
            documents_searched=doc_count,
        )
