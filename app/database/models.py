from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    Integer,
    String,
    Text
)

from app.database.database import Base


class AnalysisResult(Base):

    __tablename__ = "analysis_results"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    url = Column(
        Text,
        nullable=False
    )


    timestamp = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )


    # Machine Learning
    ml_score = Column(
        Float,
        nullable=False
    )

    ml_score_percent = Column(
        Float,
        nullable=False
    )

    ml_classification = Column(
        String(50),
        nullable=False
    )


    # Rule-Based Analysis
    rule_score = Column(
        Float,
        nullable=False
    )

    rule_findings = Column(
        Text,
        nullable=False
    )


    # Threat Intelligence
    threat_intel_status = Column(
        String(100),
        nullable=False
    )

    ti_score = Column(
        Float,
        nullable=False
    )

    phishtank_target = Column(
        String(255),
        nullable=True
    )


    # Final Risk
    risk_score = Column(
        Float,
        nullable=False
    )

    risk_level = Column(
        String(20),
        nullable=False
    )

    recommended_action = Column(
        Text,
        nullable=False
    )
