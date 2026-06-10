from app.application.schemas.chat import (
    ConversationResponse,
    MessageResponse,
    MessageSource,
    SendMessageResponse,
)
from app.application.services.rag_service import RAGService
from app.domain.entities.conversation import Conversation
from app.domain.entities.message import Message
from app.domain.repositories.conversation_repository import ConversationRepository
from app.domain.repositories.message_repository import MessageRepository


class ChatService:
    def __init__(
        self,
        conversation_repository: ConversationRepository,
        message_repository: MessageRepository,
        rag_service: RAGService,
    ) -> None:
        self._conversation_repository = conversation_repository
        self._message_repository = message_repository
        self._rag_service = rag_service

    def list_conversations(self, user_id: int) -> list[ConversationResponse]:
        conversations = self._conversation_repository.list_by_user(user_id)
        return [self._conversation_to_response(c) for c in conversations]

    def create_conversation(self, user_id: int, title: str = "New Chat") -> ConversationResponse:
        conversation = Conversation(id=None, user_id=user_id, title=title)
        created = self._conversation_repository.create(conversation)
        return self._conversation_to_response(created)

    def get_messages(self, user_id: int, conversation_id: int) -> list[MessageResponse]:
        conversation = self._get_owned_conversation(user_id, conversation_id)
        messages = self._message_repository.list_by_conversation(conversation.id)
        return [self._message_to_response(m) for m in messages]

    def send_message(
        self, user_id: int, conversation_id: int, content: str
    ) -> SendMessageResponse:
        conversation = self._get_owned_conversation(user_id, conversation_id)

        if conversation.title == "New Chat":
            title = content[:60] + ("..." if len(content) > 60 else "")
            self._conversation_repository.update_title(conversation.id, title)

        user_message = self._message_repository.create(
            Message(
                id=None,
                conversation_id=conversation.id,
                role="user",
                content=content,
            )
        )

        history = self._message_repository.list_by_conversation(conversation.id)
        chat_history = [{"role": m.role, "content": m.content} for m in history[:-1]]

        answer, sources = self._rag_service.answer(content, user_id, chat_history)

        assistant_message = self._message_repository.create(
            Message(
                id=None,
                conversation_id=conversation.id,
                role="assistant",
                content=answer,
                sources=sources,
            )
        )

        self._conversation_repository.touch(conversation.id)

        return SendMessageResponse(
            user_message=self._message_to_response(user_message),
            assistant_message=self._message_to_response(assistant_message),
        )

    def delete_conversation(self, user_id: int, conversation_id: int) -> None:
        conversation = self._get_owned_conversation(user_id, conversation_id)
        self._conversation_repository.delete(conversation.id)

    def _get_owned_conversation(self, user_id: int, conversation_id: int) -> Conversation:
        conversation = self._conversation_repository.get_by_id(conversation_id)
        if not conversation:
            raise ValueError("Conversation not found")
        if conversation.user_id != user_id:
            raise ValueError("Not authorized to access this conversation")
        return conversation

    @staticmethod
    def _conversation_to_response(conversation: Conversation) -> ConversationResponse:
        return ConversationResponse(
            id=conversation.id,
            title=conversation.title,
            created_at=conversation.created_at,
            updated_at=conversation.updated_at,
        )

    @staticmethod
    def _message_to_response(message: Message) -> MessageResponse:
        sources = None
        if message.sources:
            sources = [MessageSource(**s) for s in message.sources]
        return MessageResponse(
            id=message.id,
            role=message.role,
            content=message.content,
            sources=sources,
            created_at=message.created_at,
        )
