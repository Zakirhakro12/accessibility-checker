import re

from app.dto.scan_dto import IssueDto, ScanDto
from app.scanner.page_scanner import scan_page

PENALTY = {"critical": 15, "serious": 8, "moderate": 4, "minor": 2}


def find_criteria(tags: list[str]) -> list[str]:
    """axe writes WCAG 1.4.3 as "wcag143"."""
    criteria = []
    for tag in tags:
        match = re.fullmatch(r"wcag(\d)(\d)(\d+)", tag)
        if match:
            criteria.append(".".join(match.groups()))
    return criteria


def run_scan(url: str) -> ScanDto:
    if "://" not in url:
        url = "https://" + url

    result = scan_page(url)

    score = 100
    issues = []
    for violation in result["violations"]:
        impact = violation["impact"] or "moderate"
        score = score - PENALTY[impact]
        issues.append(
            IssueDto(
                rule_id=violation["id"],
                impact=impact,
                title=violation["help"],
                html=violation["nodes"][0]["html"],
                criteria=find_criteria(violation["tags"]),
            )
        )

    return ScanDto(url=url, page_title=result["title"], score=max(0, score), issues=issues)