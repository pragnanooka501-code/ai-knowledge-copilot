from datetime import datetime

from pydantic import BaseModel


class ActivityItem(BaseModel):
    type: str
    title: str
    description: str | None = None
    timestamp: datetime | None


class DashboardStatsResponse(BaseModel):
    total_documents: int
    total_chats: int
    indexed_documents: int
    recent_activity: list[ActivityItem]
