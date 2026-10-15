from typing import List

from pydantic import (
    BaseModel,
    Field,
    field_validator
)


class URLAnalysisRequest(BaseModel):
    """
    Request sent by the user to analyse a URL.
    """

    url: str = Field(
        ...,
        min_length=1,
        max_length=2048,
        description="URL to analyse for phishing risk"
    )

    @field_validator("url")
    @classmethod
    def validate_url(cls, value):
        value = value.strip()

        if not value:
            raise ValueError(
                "URL cannot be empty"
            )

        return value


class URLAnalysisResponse(BaseModel):
    """
    Structured result returned by the phishing
    detection API.
    """

    url: str

    ml_score: float
    ml_score_percent: float
    ml_threshold: float
    ml_classification: str

    rule_score: int
    rule_findings: List[str]

    threat_intel_status: str
    ti_score: int

    risk_score: float
    risk_level: str
    recommended_action: str
