from datetime import datetime
from typing import List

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


class DashboardActivityItem(BaseModel):

    date: str
    count: int


class DashboardStatisticsResponse(BaseModel):

    total_analyses: int

    low_count: int
    medium_count: int
    high_count: int
    critical_count: int

    legitimate_count: int
    phishing_count: int

    activity_by_date: List[
        DashboardActivityItem
    ]

    recent_analyses: List[
        DashboardRecentAnalysis
    ]
