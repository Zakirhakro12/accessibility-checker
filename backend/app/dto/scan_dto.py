from pydantic import BaseModel, Field


class ScanRequest(BaseModel):
    url: str = Field(min_length=3, max_length=2000)


class IssueDto(BaseModel):
    rule_id: str
    impact: str
    title: str
    html: str
    criteria: list[str]


class ScanDto(BaseModel):
    url: str
    page_title: str
    score: int
    issues: list[IssueDto]


