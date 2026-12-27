from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.knowledge import KnowledgeChunk


def replace_all(db: Session, chunks: list[KnowledgeChunk]) -> None:
    db.execute(delete(KnowledgeChunk))
    db.add_all(chunks)
    db.commit()


def find_by_criterion(db: Session, criterion: str) -> list[KnowledgeChunk]:
    query = select(KnowledgeChunk).where(KnowledgeChunk.criterion == criterion)
    return list(db.scalars(query.order_by(KnowledgeChunk.id)))


def find_similar(db: Session, vector: list[float]) -> KnowledgeChunk | None:
    """Vector search: the smallest distance is the closest text."""
    distance = KnowledgeChunk.embedding.cosine_distance(vector)
    return db.scalar(select(KnowledgeChunk).order_by(distance).limit(1))