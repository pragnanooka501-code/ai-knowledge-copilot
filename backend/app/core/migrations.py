from sqlalchemy import inspect, text

from app.core.database import engine


def run_migrations() -> None:
    """Apply lightweight schema updates for existing databases."""
    inspector = inspect(engine)
    if "documents" not in inspector.get_table_names():
        return

    columns = {col["name"] for col in inspector.get_columns("documents")}
    alters: list[str] = []

    if "processing_status" not in columns:
        alters.append(
            "ALTER TABLE documents ADD COLUMN processing_status VARCHAR(20) DEFAULT 'pending'"
        )
    if "chunk_count" not in columns:
        alters.append("ALTER TABLE documents ADD COLUMN chunk_count INTEGER")
    if "error_message" not in columns:
        alters.append("ALTER TABLE documents ADD COLUMN error_message VARCHAR(500)")

    if not alters:
        return

    with engine.begin() as conn:
        for stmt in alters:
            conn.execute(text(stmt))
