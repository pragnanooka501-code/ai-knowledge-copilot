from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_current_user_id, get_summary_service
from app.application.schemas.summary import DocumentSummaryResponse
from app.application.services.summary_service import SummaryService

router = APIRouter(prefix="/documents", tags=["summaries"])


@router.get("/{document_id}/summary", response_model=DocumentSummaryResponse)
def get_summary(
    document_id: int,
    user_id: int = Depends(get_current_user_id),
    summary_service: SummaryService = Depends(get_summary_service),
) -> DocumentSummaryResponse:
    try:
        summary = summary_service.get_summary(user_id, document_id)
        if not summary:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Summary not found")
        return summary
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("/{document_id}/summary", response_model=DocumentSummaryResponse)
def generate_summary(
    document_id: int,
    user_id: int = Depends(get_current_user_id),
    summary_service: SummaryService = Depends(get_summary_service),
) -> DocumentSummaryResponse:
    try:
        return summary_service.get_or_generate(user_id, document_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
