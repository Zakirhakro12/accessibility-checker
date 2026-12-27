from app.dto.scan_dto import IssueDto, ScanDto, ScanSummaryDto
from app.models.scan import Issue, Scan


def to_issue_dto(issue: Issue) -> IssueDto:
    return IssueDto(
        id=issue.id,
        rule_id=issue.rule_id,
        impact=issue.impact,
        title=issue.title,
        html=issue.html,
        criteria=issue.criteria,
    )


def to_scan_dto(scan: Scan) -> ScanDto:
    return ScanDto(
        id=scan.id,
        url=scan.url,
        page_title=scan.page_title,
        issues=[to_issue_dto(issue) for issue in scan.issues],
    )


def to_summary_dto(scan: Scan) -> ScanSummaryDto:
    return ScanSummaryDto(id=scan.id, url=scan.url, page_title=scan.page_title)