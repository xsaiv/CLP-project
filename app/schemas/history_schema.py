from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class AnalysisHistoryItem(BaseModel):

    id: int
    url: str
    timestamp: datetime

    ml_score: float
    ml_score_percent: float
    ml_classification: str

    rule_score: float
    rule_findings: List[str]

    threat_intel_status: str
    ti_score: float
    phishtank_target: Optional[str]

    risk_score: float
    risk_level: str
    recommended_action: str
