from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class DashboardRecentAnalysis(BaseModel):

    id: int
    url: str
    timestamp: datetime

    ml_score_percent: float
    ml_classification: str

    threat_intel_status: str

    risk_score: float
    risk_level: str

    recommended_action: str


class DashboardStatisticsResponse(BaseModel):

    total_analyses: int

    low_count: int
    medium_count: int
    high_count: int
    critical_count: int

    recent_analyses: List[
        DashboardRecentAnalysis
    ]
