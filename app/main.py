from fastapi import (
    FastAPI,
    HTTPException,
    Query
)
from fastapi.middleware.cors import CORSMiddleware

from app.schemas.url_schema import (
    URLAnalysisRequest,
    URLAnalysisResponse
)

from app.services.analyzer import (
    analyze_url
)

from app.database.database import (
    SessionLocal,
    create_database_tables,
)

import json
from app.database.crud import (
    get_analysis_history,
    save_analysis_result,
    get_dashboard_statistics,
)

from app.schemas.history_schema import AnalysisHistoryItem

from app.schemas.dashboard_schema import (
    DashboardStatisticsResponse,
)

from app.services.url_validator import validate_url

app = FastAPI(
    title=(
        "AI-Based Phishing and "
        "Scam Detection System"
    ),
    description=(
        "Backend API for URL phishing "
        "and scam detection"
    ),
    version="1.0.0"
)
allowed_origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

create_database_tables()

@app.get("/")
def root():
    return {
        "message":
            "Phishing Detection API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status":
            "healthy"
    }


@app.get(
    "/history",
    response_model=list[AnalysisHistoryItem]
)
def get_history(
    limit: int = Query(
        default=100,
        ge=1,
        le=500
    )
):
    db = SessionLocal()

    try:
        records = get_analysis_history(
            db=db,
            limit=limit
        )

        history = []

        for record in records:

            try:
                findings = json.loads(
                    record.rule_findings
                )
            except Exception:
                findings = []

            history.append(
                {
                    "id": record.id,
                    "url": record.url,
                    "timestamp": record.timestamp,

                    "ml_score": record.ml_score,
                    "ml_score_percent": record.ml_score_percent,
                    "ml_classification": record.ml_classification,

                    "rule_score": record.rule_score,
                    "rule_findings": findings,

                    "threat_intel_status": record.threat_intel_status,
                    "ti_score": record.ti_score,
                    "phishtank_target": record.phishtank_target,

                    "risk_score": record.risk_score,
                    "risk_level": record.risk_level,
                    "recommended_action": record.recommended_action
                }
            )

        return history

    finally:
        db.close()

@app.get(
    "/dashboard/stats",
    response_model=DashboardStatisticsResponse
)
def get_dashboard_stats():

    db = SessionLocal()

    try:

        statistics = get_dashboard_statistics(
            db=db,
            recent_limit=10
        )

        recent_analyses = []

        for record in statistics[
            "recent_analyses"
        ]:

            recent_analyses.append(
                {
                    "id": record.id,

                    "url": record.url,

                    "timestamp":
                        record.timestamp,

                    "ml_score_percent":
                        record.ml_score_percent,

                    "ml_classification":
                        record.ml_classification,

                    "threat_intel_status":
                        record.threat_intel_status,

                    "risk_score":
                        record.risk_score,

                    "risk_level":
                        record.risk_level,

                    "recommended_action":
                        record.recommended_action
                }
            )

        return {
            "total_analyses":
                statistics["total_analyses"],

            "low_count":
                statistics["low_count"],

            "medium_count":
                statistics["medium_count"],

            "high_count":
                statistics["high_count"],

            "critical_count":
                statistics["critical_count"],

            "legitimate_count":
                statistics["legitimate_count"],

            "phishing_count":
                statistics["phishing_count"],

            "activity_by_date":
                statistics["activity_by_date"],

            "recent_analyses":
                recent_analyses
        }

    finally:

        db.close()

@app.post(
    "/analyze/url",
    response_model=URLAnalysisResponse
)
def analyze_url_endpoint(
    request: URLAnalysisRequest
):
    """
    Analyse a submitted URL using machine learning,
    rule-based detection, threat intelligence,
    and final risk scoring.
    """
    try:

        validated_url = validate_url(request.url)

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    try:

        result = analyze_url(
            validated_url
        )

        db = SessionLocal()

        try:
            save_analysis_result(
                db=db,
                result=result
            )
        finally:
            db.close()

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=(
                "An error occurred while "
                "analysing the URL"
            )
        ) from error

