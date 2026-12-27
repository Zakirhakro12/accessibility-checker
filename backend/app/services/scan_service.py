import re

from sqlalchemy.orm import Session

from app.models.scan import Issue, Scan
from app.repositories.scan_repository import save_scan
from app.scanner.page_scanner import scan_page


def find_criteria(tags: list[str]) -> list[str]:
    """axe writes WCAG 1.4.3 as "wcag143"."""
    criteria = []
    for tag in tags:
        match = re.fullmatch(r"wcag(\d)(\d)(\d+)", tag)
        if match:
            criteria.append(".".join(match.groups()))
    return criteria


def run_scan(db: Session, url: str) -> Scan:
    if "://" not in url:
        url = "https://" + url

    result = scan_page(url)

    issues = []
    for violation in result["violations"]:
        issues.append(
            Issue(
                rule_id=violation["id"],
                impact=violation["impact"] or "moderate",
                title=violation["help"],
                html=violation["nodes"][0]["html"],
                criteria=find_criteria(violation["tags"]),
            )
        )

    scan = Scan(url=url, page_title=result["title"], issues=issues)
    return save_scan(db, scan)