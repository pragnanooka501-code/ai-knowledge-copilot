import json
from datetime import UTC, datetime
from typing import Any

from sqlalchemy import DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class DocumentSummaryModel(Base):
    __tablename__ = "document_summaries"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    document_id: Mapped[int] = mapped_column(
        ForeignKey("documents.id", ondelete="CASCADE"), unique=True, index=True
    )
    short_summary: Mapped[str] = mapped_column(Text, nullable=False)
    detailed_summary: Mapped[str] = mapped_column(Text, nullable=False)
    key_takeaways_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )

    document = relationship("DocumentModel", back_populates="summary")

    @property
    def key_takeaways(self) -> list[str]:
        return json.loads(self.key_takeaways_json)

    @key_takeaways.setter
    def key_takeaways(self, value: list[str]) -> None:
        self.key_takeaways_json = json.dumps(value)
