from fastapi import APIRouter, BackgroundTasks, Depends, File, HTTPException, UploadFile, status

from app.api.deps import get_current_user_id, get_document_service
from app.application.schemas.document import DocumentResponse
from app.application.services.document_service import DocumentService
from app.application.services.ingestion_tasks import process_document_task

router = APIRouter(prefix="/documents", tags=["documents"])


@router.get("", response_model=list[DocumentResponse])
def list_documents(
    user_id: int = Depends(get_current_user_id),
    document_service: DocumentService = Depends(get_document_service),
) -> list[DocumentResponse]:
    return document_service.list_documents(user_id)


@router.post("", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    user_id: int = Depends(get_current_user_id),
    document_service: DocumentService = Depends(get_document_service),
) -> DocumentResponse:
    try:
        document = await document_service.upload_document(user_id, file)
        background_tasks.add_task(process_document_task, document.id, user_id)
        return document
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(
    document_id: int,
    user_id: int = Depends(get_current_user_id),
    document_service: DocumentService = Depends(get_document_service),
) -> None:
    try:
        document_service.delete_document(user_id, document_id)
    except ValueError as exc:
        status_code = (
            status.HTTP_403_FORBIDDEN
            if "Not authorized" in str(exc)
            else status.HTTP_404_NOT_FOUND
        )
        raise HTTPException(status_code=status_code, detail=str(exc)) from exc
