from fastapi import (
    FastAPI,
    HTTPException
)

from app.schemas.url_schema import (
    URLAnalysisRequest,
    URLAnalysisResponse
)

from app.services.analyzer import (
    analyze_url
)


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
    rule-based detection, and risk scoring.

    Threat intelligence will be integrated separately.
    """

    try:

        result = analyze_url(
            request.url
        )

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=(
                "An error occurred while "
                "analysing the URL"
            )
        ) from error

