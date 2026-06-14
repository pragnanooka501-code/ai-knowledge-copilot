from datetime import UTC, datetime

from app.application.schemas.dashboard import ActivityItem, DashboardStatsResponse
from app.domain.repositories.conversation_repository import ConversationRepository
from app.domain.repositories.document_repository import DocumentRepository


class DashboardService:
    def __init__(
        self,
        document_repository: DocumentRepository,
        conversation_repository: ConversationRepository,
    ) -> None:
        self._document_repository = document_repository
        self._conversation_repository = conversation_repository

    def get_stats(self, user_id: int) -> DashboardStatsResponse:
        documents = self._document_repository.list_by_user(user_id)
        conversations = self._conversation_repository.list_by_user(user_id)

        indexed = sum(1 for d in documents if d.processing_status == "indexed")

        activity: list[ActivityItem] = []

        for doc in documents[:5]:
            activity.append(
                ActivityItem(
                    type="document",
                    title=doc.original_filename,
                    description=f"Uploaded ({doc.processing_status})",
                    timestamp=doc.created_at,
                )
            )

        for conv in conversations[:5]:
            activity.append(
                ActivityItem(
                    type="chat",
                    title=conv.title,
                    description="Conversation",
                    timestamp=conv.updated_at or conv.created_at,
                )
            )

        activity.sort(
            key=lambda a: a.timestamp or datetime.min.replace(tzinfo=UTC),
            reverse=True,
        )

        return DashboardStatsResponse(
            total_documents=len(documents),
            total_chats=len(conversations),
            indexed_documents=indexed,
            recent_activity=activity[:10],
        )
