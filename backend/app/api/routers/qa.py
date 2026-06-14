from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_current_user_id, get_qa_service
from app.application.schemas.qa import CrossDocumentQARequest, CrossDocumentQAResponse
from app.application.services.qa_service import QAService

router = APIRouter(prefix="/qa", tags=["qa"])


@router.post("/ask", response_model=CrossDocumentQAResponse)
def cross_document_qa(
    data: CrossDocumentQARequest,
    user_id: int = Depends(get_current_user_id),
    qa_service: QAService = Depends(get_qa_service),
) -> CrossDocumentQAResponse:
    try:
        return qa_service.ask(user_id, data.question, data.document_ids)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
