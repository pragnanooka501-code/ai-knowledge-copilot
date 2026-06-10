from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_chat_service, get_current_user_id
from app.application.schemas.chat import (
    ConversationCreate,
    ConversationResponse,
    MessageResponse,
    SendMessageRequest,
    SendMessageResponse,
)
from app.application.services.chat_service import ChatService

router = APIRouter(prefix="/conversations", tags=["chat"])


@router.get("", response_model=list[ConversationResponse])
def list_conversations(
    user_id: int = Depends(get_current_user_id),
    chat_service: ChatService = Depends(get_chat_service),
) -> list[ConversationResponse]:
    return chat_service.list_conversations(user_id)


@router.post("", response_model=ConversationResponse, status_code=status.HTTP_201_CREATED)
def create_conversation(
    data: ConversationCreate | None = None,
    user_id: int = Depends(get_current_user_id),
    chat_service: ChatService = Depends(get_chat_service),
) -> ConversationResponse:
    title = data.title if data else "New Chat"
    return chat_service.create_conversation(user_id, title)


@router.get("/{conversation_id}/messages", response_model=list[MessageResponse])
def get_messages(
    conversation_id: int,
    user_id: int = Depends(get_current_user_id),
    chat_service: ChatService = Depends(get_chat_service),
) -> list[MessageResponse]:
    try:
        return chat_service.get_messages(user_id, conversation_id)
    except ValueError as exc:
        status_code = (
            status.HTTP_403_FORBIDDEN
            if "Not authorized" in str(exc)
            else status.HTTP_404_NOT_FOUND
        )
        raise HTTPException(status_code=status_code, detail=str(exc)) from exc


@router.post("/{conversation_id}/messages", response_model=SendMessageResponse)
def send_message(
    conversation_id: int,
    data: SendMessageRequest,
    user_id: int = Depends(get_current_user_id),
    chat_service: ChatService = Depends(get_chat_service),
) -> SendMessageResponse:
    try:
        return chat_service.send_message(user_id, conversation_id, data.content)
    except ValueError as exc:
        status_code = (
            status.HTTP_403_FORBIDDEN
            if "Not authorized" in str(exc)
            else status.HTTP_404_NOT_FOUND
        )
        raise HTTPException(status_code=status_code, detail=str(exc)) from exc


@router.delete("/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_conversation(
    conversation_id: int,
    user_id: int = Depends(get_current_user_id),
    chat_service: ChatService = Depends(get_chat_service),
) -> None:
    try:
        chat_service.delete_conversation(user_id, conversation_id)
    except ValueError as exc:
        status_code = (
            status.HTTP_403_FORBIDDEN
            if "Not authorized" in str(exc)
            else status.HTTP_404_NOT_FOUND
        )
        raise HTTPException(status_code=status_code, detail=str(exc)) from exc
