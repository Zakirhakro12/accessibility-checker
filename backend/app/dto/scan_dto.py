from pydantic import BaseModel, Field


class ScanRequest(BaseModel):
    url: str = Field(min_length=3, max_length=2000)


class IssueDto(BaseModel):
    id: int
    rule_id: str
    impact: str
    title: str
    html: str
    criteria: list[str]


class ScanSummaryDto(BaseModel):
    id: int
    url: str
    page_title: str


class ScanDto(ScanSummaryDto):
    issues: list[IssueDto]