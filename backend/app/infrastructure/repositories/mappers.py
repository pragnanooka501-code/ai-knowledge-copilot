from app.domain.entities.conversation import Conversation
from app.domain.entities.document import Document
from app.domain.entities.message import Message
from app.domain.entities.user import User
from app.infrastructure.models.conversation import ConversationModel
from app.infrastructure.models.document import DocumentModel
from app.infrastructure.models.message import MessageModel
from app.infrastructure.models.user import UserModel


def user_to_entity(model: UserModel) -> User:
    return User(
        id=model.id,
        email=model.email,
        hashed_password=model.hashed_password,
        full_name=model.full_name,
        created_at=model.created_at,
    )


def document_to_entity(model: DocumentModel) -> Document:
    return Document(
        id=model.id,
        user_id=model.user_id,
        filename=model.filename,
        original_filename=model.original_filename,
        file_type=model.file_type,
        file_size=model.file_size,
        storage_path=model.storage_path,
        processing_status=model.processing_status,
        chunk_count=model.chunk_count,
        error_message=model.error_message,
        created_at=model.created_at,
    )


def conversation_to_entity(model: ConversationModel) -> Conversation:
    return Conversation(
        id=model.id,
        user_id=model.user_id,
        title=model.title,
        created_at=model.created_at,
        updated_at=model.updated_at,
    )


def message_to_entity(model: MessageModel) -> Message:
    return Message(
        id=model.id,
        conversation_id=model.conversation_id,
        role=model.role,
        content=model.content,
        sources=model.sources,
        created_at=model.created_at,
    )
