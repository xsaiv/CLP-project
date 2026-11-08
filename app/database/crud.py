import json

from sqlalchemy.orm import Session

from app.database.models import AnalysisResult


def save_analysis_result(
    db: Session,
    result: dict
) -> AnalysisResult:

    analysis_record = AnalysisResult(
        url=result["url"],

        ml_score=result["ml_score"],
        ml_score_percent=result["ml_score_percent"],
        ml_classification=result["ml_classification"],

        rule_score=result["rule_score"],
        rule_findings=json.dumps(
            result.get("rule_findings", [])
        ),

        threat_intel_status=result["threat_intel_status"],
        ti_score=result["ti_score"],

        phishtank_target=result.get(
            "phishtank_target"
        ),

        risk_score=result["risk_score"],
        risk_level=result["risk_level"],
        recommended_action=result["recommended_action"]
    )

    db.add(analysis_record)
    db.commit()
    db.refresh(analysis_record)

    return analysis_record


def get_analysis_history(
    db: Session,
    limit: int = 100
):
    records = (
        db.query(AnalysisResult)
        .order_by(
            AnalysisResult.timestamp.desc()
        )
        .limit(limit)
        .all()
    )

    return records
