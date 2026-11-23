import json

from sqlalchemy.orm import Session

from app.database.models import (AnalysisResult, User)


def save_analysis_result(
    db: Session,
    result: dict,
    user_id:int
) -> AnalysisResult:

    analysis_record = AnalysisResult(
        user_id=user_id,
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
    user_id: int,
    limit: int = 100
):
    records = (
        db.query(AnalysisResult)
        .filter(
            AnalysisResult.user_id == user_id
        )
        .order_by(
            AnalysisResult.timestamp.desc()
        )
        .limit(limit)
        .all()
    )

    return records

def get_dashboard_statistics(
    db: Session,
    user_id: int,
    recent_limit: int = 10
):
    user_query = (
        db.query(AnalysisResult)
        .filter(
            AnalysisResult.user_id == user_id
        )
    )

    total_analyses = user_query.count()

    low_count = (
        user_query
        .filter(
            AnalysisResult.risk_level == "Low"
        )
        .count()
    )

    medium_count = (
        user_query
        .filter(
            AnalysisResult.risk_level == "Medium"
        )
        .count()
    )

    high_count = (
        user_query
        .filter(
            AnalysisResult.risk_level == "High"
        )
        .count()
    )

    critical_count = (
        user_query
        .filter(
            AnalysisResult.risk_level == "Critical"
        )
        .count()
    )

    legitimate_count = (
        user_query
        .filter(
            AnalysisResult.ml_classification == "Legitimate"
        )
        .count()
    )

    phishing_count = (
        user_query
        .filter(
            AnalysisResult.ml_classification == "Phishing"
        )
        .count()
    )

    recent_analyses = (
        user_query
        .order_by(
            AnalysisResult.timestamp.desc()
        )
        .limit(recent_limit)
        .all()
    )

    all_analyses = (
        user_query
        .order_by(
            AnalysisResult.timestamp.asc()
        )
        .all()
    )

    activity_counts = {}

    for record in all_analyses:

        if not record.timestamp:
            continue

        analysis_date = (
            record.timestamp
            .date()
            .isoformat()
        )

        activity_counts[analysis_date] = (
            activity_counts.get(
                analysis_date,
                0
            )
            + 1
        )

    activity_by_date = [
        {
            "date": date,
            "count": count
        }
        for date, count
        in activity_counts.items()
    ]

    return {
        "total_analyses": total_analyses,

        "low_count": low_count,
        "medium_count": medium_count,
        "high_count": high_count,
        "critical_count": critical_count,

        "legitimate_count": legitimate_count,
        "phishing_count": phishing_count,

        "activity_by_date": activity_by_date,

        "recent_analyses": recent_analyses
    }

def get_user_by_username(
    db,
    username: str
):
    """
    Return a user matching the supplied username.
    """

    return (
        db.query(User)
        .filter(
            User.username == username
        )
        .first()
    )


def create_user(
    db,
    username: str,
    password_hash: str
):
    """
    Create and store a new PhishGuard user.
    """

    user = User(
        username=username,
        password_hash=password_hash,
        is_active=True
    )

    db.add(user)

    db.commit()

    db.refresh(user)

    return user
