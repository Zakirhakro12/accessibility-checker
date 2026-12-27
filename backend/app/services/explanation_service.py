from sqlalchemy.orm import Session

from app.dto.explanation_dto import ExplanationDto
from app.models.knowledge import KnowledgeChunk
from app.models.scan import Issue
from app.rag.retriever import find_guidance


def from_notes(chunks: list[KnowledgeChunk]) -> tuple[str, str]:
    """Split the stored notes into text and example code."""
    text, code = [], ""
    for chunk in chunks:
        parts = chunk.content.split("```")
        text.append(parts[0].replace("`", "").strip())
        if len(parts) > 1:
            code = parts[1].split("\n", 1)[1].strip()
    return "\n\n".join(text), code


def explain_issue(db: Session, issue: Issue) -> ExplanationDto | None:
    chunks = find_guidance(db, issue)
    if not chunks:
        return None

    explanation, fixed_code = from_notes(chunks)
    return ExplanationDto(
        explanation=explanation,
        fixed_code=fixed_code,
        source_title=f"WCAG {chunks[0].criterion} {chunks[0].title}",
        source_url=chunks[0].source_url,
        written_by_ai=False,
    )