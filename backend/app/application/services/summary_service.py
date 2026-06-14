import json

from app.application.schemas.summary import DocumentSummaryResponse
from app.application.services.text_extractor import TextExtractor
from app.domain.entities.document_summary import DocumentSummary
from app.domain.repositories.document_repository import DocumentRepository
from app.domain.repositories.summary_repository import SummaryRepository
from app.infrastructure.llm.gemini_service import GeminiService

SUMMARY_PROMPT = """Analyze the following document and return JSON with exactly these fields:
- "short_summary": 2-3 sentence overview
- "detailed_summary": comprehensive multi-paragraph summary
- "key_takeaways": array of 5-8 bullet-point strings

Document title: {title}

Document text:
{text}
"""


class SummaryService:
    def __init__(
        self,
        document_repository: DocumentRepository,
        summary_repository: SummaryRepository,
        gemini_service: GeminiService,
    ) -> None:
        self._document_repository = document_repository
        self._summary_repository = summary_repository
        self._gemini_service = gemini_service
        self._extractor = TextExtractor()

    def get_summary(self, user_id: int, document_id: int) -> DocumentSummaryResponse | None:
        document = self._document_repository.get_by_id(document_id)
        if not document or document.user_id != user_id:
            raise ValueError("Document not found")

        summary = self._summary_repository.get_by_document(document_id)
        return self._to_response(summary) if summary else None

    def generate_summary(self, user_id: int, document_id: int) -> DocumentSummaryResponse:
        document = self._document_repository.get_by_id(document_id)
        if not document or document.user_id != user_id:
            raise ValueError("Document not found")
        if document.processing_status != "indexed":
            raise ValueError("Document must be indexed before generating summaries")

        text = self._extractor.extract(document.storage_path, document.file_type)
        if not text:
            raise ValueError("No text available for summarization")

        truncated = text[:12000]
        prompt = SUMMARY_PROMPT.format(title=document.original_filename, text=truncated)
        raw = self._gemini_service.generate_json(prompt)
        data = json.loads(raw)

        summary = DocumentSummary(
            id=None,
            document_id=document_id,
            short_summary=data["short_summary"],
            detailed_summary=data["detailed_summary"],
            key_takeaways=data["key_takeaways"],
        )
        saved = self._summary_repository.upsert(summary)
        return self._to_response(saved)

    def get_or_generate(self, user_id: int, document_id: int) -> DocumentSummaryResponse:
        existing = self.get_summary(user_id, document_id)
        if existing:
            return existing
        return self.generate_summary(user_id, document_id)

    @staticmethod
    def _to_response(summary: DocumentSummary) -> DocumentSummaryResponse:
        return DocumentSummaryResponse(
            document_id=summary.document_id,
            short_summary=summary.short_summary,
            detailed_summary=summary.detailed_summary,
            key_takeaways=summary.key_takeaways,
            created_at=summary.created_at,
        )
