from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dto.explanation_dto import ExplanationDto
from app.repositories.scan_repository import get_issue
from app.services.explanation_service import explain_issue

router = APIRouter(prefix="/api/issues")


@router.post("/{issue_id}/explanation")
def create_explanation(issue_id: int, db: Session = Depends(get_db)) -> ExplanationDto:
    issue = get_issue(db, issue_id)
    if issue is None:
        raise HTTPException(404, "This issue does not exist.")
    explanation = explain_issue(db, issue)
    if explanation is None:
        raise HTTPException(503, "No notes found. Run: python -m app.setup_knowledge")
    return explanation