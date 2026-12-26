from app.dto.scan_dto import IssueDto, ScanDto


def run_scan(url: str) -> ScanDto:
    # Pretend data for now. The real scanner comes next.
    issue = IssueDto(
        rule_id="button-name",
        impact="critical",
        title="Buttons must have discernible text",
        html="<button></button>",
        criteria=["4.1.2"],
    )
    return ScanDto(url=url, page_title="Test page", score=85, issues=[issue])