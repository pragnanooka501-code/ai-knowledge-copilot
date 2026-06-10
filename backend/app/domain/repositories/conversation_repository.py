from abc import ABC, abstractmethod

from app.domain.entities.conversation import Conversation


class ConversationRepository(ABC):
    @abstractmethod
    def get_by_id(self, conversation_id: int) -> Conversation | None:
        pass

    @abstractmethod
    def list_by_user(self, user_id: int) -> list[Conversation]:
        pass

    @abstractmethod
    def create(self, conversation: Conversation) -> Conversation:
        pass

    @abstractmethod
    def update_title(self, conversation_id: int, title: str) -> None:
        pass

    @abstractmethod
    def touch(self, conversation_id: int) -> None:
        pass

    @abstractmethod
    def delete(self, conversation_id: int) -> bool:
        pass
