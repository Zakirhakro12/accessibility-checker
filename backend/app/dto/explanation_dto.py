from pydantic import BaseModel


class ExplanationDto(BaseModel):
    explanation: str
    fixed_code: str
    source_title: str
    source_url: str
    written_by_ai: bool