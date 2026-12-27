from sqlalchemy.orm import Session

from app.models.knowledge import KnowledgeChunk
from app.models.scan import Issue
from app.rag.embedder import embed
from app.repositories.knowledge_repository import find_by_criterion, find_similar


def find_guidance(db: Session, issue: Issue) -> list[KnowledgeChunk]:
    # Best case: axe told us the WCAG number, so we look it up exactly.
    for criterion in issue.criteria:
        chunks = find_by_criterion(db, criterion)
        if chunks:
            return chunks

    # No number: search for the closest text, then take the whole note.
    closest = find_similar(db, embed(issue.title))
    return find_by_criterion(db, closest.criterion) if closest else []