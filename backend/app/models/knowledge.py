from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class KnowledgeChunk(Base):
    """One small piece of WCAG text and its embedding (768 numbers)."""

    __tablename__ = "knowledge_chunks"

    id: Mapped[int] = mapped_column(primary_key=True)
    criterion: Mapped[str]
    title: Mapped[str]
    section: Mapped[str]
    content: Mapped[str]
    source_url: Mapped[str]
    embedding: Mapped[list[float]] = mapped_column(Vector(768))