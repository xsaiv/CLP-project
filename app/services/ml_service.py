from pathlib import Path

import joblib
import pandas as pd

from app.services.feature_extractor import (
    extract_url_features,
    FEATURE_COLS
)


# Final ML classification threshold selected during Week 3
ML_THRESHOLD = 0.70


# Locate the trained model
MODEL_PATH = (
    Path(__file__)
    .resolve()
    .parent
    .parent
    / "models"
    / "phishing_pipeline_17_features.pkl"
)


# Load the model once when this module is imported
pipeline = joblib.load(
    MODEL_PATH
)


def analyze_ml_from_features(features):
    """
    Analyse already-extracted URL features using the trained
    17-feature Logistic Regression pipeline.

    Returns:
        phishing_score: float between 0 and 1
        prediction: 0 for legitimate, 1 for phishing
        classification: human-readable classification
    """

    features_df = pd.DataFrame(
        [features]
    )

    # Ensure exact feature order expected by the model
    features_df = features_df[
        FEATURE_COLS
    ]

    phishing_score = float(
        pipeline.predict_proba(
            features_df
        )[0][1]
    )

    prediction = (
        1
        if phishing_score >= ML_THRESHOLD
        else 0
    )

    classification = (
        "Phishing"
        if prediction == 1
        else "Legitimate"
    )

    return {
        "phishing_score": phishing_score,
        "prediction": prediction,
        "classification": classification,
        "threshold": ML_THRESHOLD
    }


def analyze_ml(url):
    """
    Extract URL features and analyse them using the trained
    machine-learning pipeline.
    """

    features = extract_url_features(
        url
    )

    return analyze_ml_from_features(
        features
    )
