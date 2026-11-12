from typing import List

from pydantic import (
    BaseModel,
    Field
)


class URLAnalysisRequest(BaseModel):
    """
    Request sent by the user to analyse a URL.
    """

    url: str = Field(
        ...,
        description="URL to analyse for phishing risk"
    )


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

    phishtank_in_database: bool
    phishtank_target: str | None = None
    phishtank_phish_id: int | None = None
    phishtank_detail_page: str | None = None

    risk_score: float
    risk_level: str
    recommended_action: str
