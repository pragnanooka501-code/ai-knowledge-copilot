from sqlalchemy.orm import Session

from app.domain.entities.message import Message
from app.domain.repositories.message_repository import MessageRepository
from app.infrastructure.models.message import MessageModel
from app.infrastructure.repositories.mappers import message_to_entity


class SQLAlchemyMessageRepository(MessageRepository):
    def __init__(self, db: Session) -> None:
        self._db = db

    def list_by_conversation(self, conversation_id: int) -> list[Message]:
        models = (
            self._db.query(MessageModel)
            .filter(MessageModel.conversation_id == conversation_id)
            .order_by(MessageModel.created_at.asc())
            .all()
        )
        return [message_to_entity(model) for model in models]

    def create(self, message: Message) -> Message:
        model = MessageModel(
            conversation_id=message.conversation_id,
            role=message.role,
            content=message.content,
        )
        model.sources = message.sources
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return message_to_entity(model)

    def delete_by_conversation(self, conversation_id: int) -> None:
        self._db.query(MessageModel).filter(
            MessageModel.conversation_id == conversation_id
        ).delete()
        self._db.commit()
