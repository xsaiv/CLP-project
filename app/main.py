from fastapi import (
    FastAPI,
    HTTPException,
    Query,
    Depends,
    Request
)

from fastapi.responses import JSONResponse

from fastapi.middleware.cors import CORSMiddleware

from app.schemas.url_schema import (
    URLAnalysisRequest,
    URLAnalysisResponse
)

from app.schemas.user_schema import (
    UserCreate,
    UserResponse,
    UserLogin,
    TokenResponse
)

from app.services.auth_service import (
    hash_password,
    create_access_token,
    verify_password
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
    create_user,
    get_analysis_history,
    get_dashboard_statistics,
    get_user_by_username,
    save_analysis_result
)

from app.schemas.history_schema import AnalysisHistoryItem

from app.schemas.dashboard_schema import (
    DashboardStatisticsResponse,
)

from app.services.url_validator import validate_url

from app.auth_dependencies import (
    get_current_user,
    get_optional_current_user
)

from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.logging_config import (
    logger
)

def get_http_request(
    request: Request
):
    return request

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

limiter = Limiter(
    key_func=get_remote_address
)

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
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
    allow_headers=["Content-Type", "Authorization"],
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
    limit: int = 100,
    current_user = Depends(
        get_current_user
    )
):
    db = SessionLocal()

    try:
        records = get_analysis_history(
            db=db,
            user_id=current_user.id,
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
def get_dashboard_stats(
    current_user = Depends(
        get_current_user
    )
):

    db = SessionLocal()

    try:

        statistics = get_dashboard_statistics(
            db=db,
            user_id=current_user.id,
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
@limiter.limit("20/minute")
def analyze_url_endpoint(
    analysis_request: URLAnalysisRequest,
    request=Depends(get_http_request),
    current_user=Depends(get_optional_current_user)
):
    """
    Analyse a submitted URL using machine learning,
    rule-based detection, threat intelligence,
    and final risk scoring.
    """
    try:

        validated_url = validate_url(analysis_request.url)

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    try:

        result = analyze_url(
            validated_url
        )

        if current_user is not None:

            db = SessionLocal()

            try:

                save_analysis_result(
                    db=db,
                    result=result,
                    user_id=current_user.id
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

# =========================================================
# USER REGISTRATION
# =========================================================


@app.post(
    "/auth/register",
    response_model=UserResponse,
    status_code=201
)
@limiter.limit("5/minute")
def register_user(
    user_data: UserCreate,
    request=Depends(get_http_request)
):
    """
    Register a new PhishGuard user account.
    """

    db = SessionLocal()

    try:

        username = user_data.username.strip()

        existing_user = get_user_by_username(
            db=db,
            username=username
        )

        if existing_user:

            logger.warning(
                "Duplicate registration attempt: %s",
                username
            )

            raise HTTPException(
                status_code=409,
                detail="Username already exists."
            )

        password_hash = hash_password(
            user_data.password
        )

        user = create_user(
            db=db,
            username=username,
            password_hash=password_hash
        )

        logger.info(
            "User registration successful: %s",
            username
        )

        return user

    finally:

        db.close()
# =========================================================
# USER LOGIN
# =========================================================


@app.post(
    "/auth/login",
    response_model=TokenResponse
)
@limiter.limit("5/minute")
def login_user(
    login_data: UserLogin,
    request=Depends(get_http_request)
):
    """
    Authenticate a PhishGuard user and return a JWT token.
    """

    db = SessionLocal()

    try:

        username = login_data.username.strip()

        user = get_user_by_username(
            db=db,
            username=username
        )

        if not user:

            logger.warning(
                "Failed login attempt for username: %s",
                username
            )

            raise HTTPException(
                status_code=401,
                detail="Invalid username or password."
            )

        if not verify_password(
            login_data.password,
            user.password_hash
        ):

            logger.warning(
                "Failed login attempt for username: %s",
                username
            )

            raise HTTPException(
                status_code=401,
                detail="Invalid username or password."
            )

        if not user.is_active:

            logger.warning(
                "Inactive account login attempt: %s",
                username
            )

            raise HTTPException(
                status_code=403,
                detail="User account is inactive."
            )

        access_token = create_access_token(
            user.username
        )

        logger.info(
            "Successful login: %s",
            user.username
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    finally:

        db.close()



@app.exception_handler(Exception)
async def generic_exception_handler(
    request: Request,
    exc: Exception
):
    logger.exception(
        "Unhandled server error during %s %s",
        request.method,
        request.url.path
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail":
                "An unexpected server error occurred."
        }
    )
