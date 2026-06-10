from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.domain.entities.conversation import Conversation
from app.domain.repositories.conversation_repository import ConversationRepository
from app.infrastructure.models.conversation import ConversationModel
from app.infrastructure.repositories.mappers import conversation_to_entity


class SQLAlchemyConversationRepository(ConversationRepository):
    def __init__(self, db: Session) -> None:
        self._db = db

    def get_by_id(self, conversation_id: int) -> Conversation | None:
        model = (
            self._db.query(ConversationModel)
            .filter(ConversationModel.id == conversation_id)
            .first()
        )
        return conversation_to_entity(model) if model else None

    def list_by_user(self, user_id: int) -> list[Conversation]:
        models = (
            self._db.query(ConversationModel)
            .filter(ConversationModel.user_id == user_id)
            .order_by(ConversationModel.updated_at.desc())
            .all()
        )
        return [conversation_to_entity(model) for model in models]

    def create(self, conversation: Conversation) -> Conversation:
        model = ConversationModel(user_id=conversation.user_id, title=conversation.title)
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return conversation_to_entity(model)

    def update_title(self, conversation_id: int, title: str) -> None:
        model = (
            self._db.query(ConversationModel)
            .filter(ConversationModel.id == conversation_id)
            .first()
        )
        if model:
            model.title = title[:255]
            self._db.commit()

    def touch(self, conversation_id: int) -> None:
        model = (
            self._db.query(ConversationModel)
            .filter(ConversationModel.id == conversation_id)
            .first()
        )
        if model:
            model.updated_at = datetime.now(UTC)
            self._db.commit()

    def delete(self, conversation_id: int) -> bool:
        model = (
            self._db.query(ConversationModel)
            .filter(ConversationModel.id == conversation_id)
            .first()
        )
        if not model:
            return False
        self._db.delete(model)
        self._db.commit()
        return True
