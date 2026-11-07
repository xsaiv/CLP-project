from fastapi import (
    FastAPI,
    HTTPException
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
from app.database.crud import save_analysis_result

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

        result = analyze_url(
            request.url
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
