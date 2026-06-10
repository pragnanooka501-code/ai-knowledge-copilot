from abc import ABC, abstractmethod

from app.domain.entities.message import Message


class MessageRepository(ABC):
    @abstractmethod
    def list_by_conversation(self, conversation_id: int) -> list[Message]:
        pass

    @abstractmethod
    def create(self, message: Message) -> Message:
        pass

    @abstractmethod
    def delete_by_conversation(self, conversation_id: int) -> None:
        pass
