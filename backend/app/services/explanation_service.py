from sqlalchemy.orm import Session

from app.config import settings
from app.dto.explanation_dto import ExplanationDto
from app.models.knowledge import KnowledgeChunk
from app.models.scan import Issue
from app.rag.ai_client import ask_ai
from app.rag.retriever import find_guidance
from app.services import cache_service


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
    key = cache_service.make_key("explanation", issue.rule_id, issue.html)
    saved = cache_service.get(key)
    if saved:
        return ExplanationDto.model_validate_json(saved)

    chunks = find_guidance(db, issue)
    if not chunks:
        return None

    explanation, fixed_code = from_notes(chunks)
    written_by_ai = False
    if settings.explabs_api_key:
        try:
            answer = ask_ai(issue, chunks)
            explanation, fixed_code = answer.explanation, answer.fixed_code
            written_by_ai = True
        except Exception as error:  # no internet or limit reached: keep the notes
            print("AI failed:", error)

    result = ExplanationDto(
        explanation=explanation,
        fixed_code=fixed_code,
        source_title=f"WCAG {chunks[0].criterion} {chunks[0].title}",
        source_url=chunks[0].source_url,
        written_by_ai=written_by_ai,
    )
    if written_by_ai:
        cache_service.save(key, result.model_dump_json(), seconds=7 * 24 * 3600)
    return result