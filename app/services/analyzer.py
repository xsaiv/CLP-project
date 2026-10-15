from app.services.threat_intel import (
    check_phishtank_local,
    get_threat_intel_status,
    calculate_ti_score
)
from app.services.feature_extractor import (
    extract_url_features
)

from app.services.ml_service import (
    analyze_ml_from_features,
    ML_THRESHOLD
)

from app.services.rule_engine import (
    analyze_rules
)

from app.services.risk_engine import (
    calculate_final_risk_score,
    get_risk_level,
    get_recommended_action
)


def analyze_url(url):
    """
    Perform the current complete URL analysis.

    Week 4 Day 5 components:
    - Feature extraction
    - Machine learning
    - Rule-based analysis
    - Preliminary risk scoring

    Threat intelligence will be integrated on Day 6.
    """

    # -----------------------------------
    # 1. Extract URL features once
    # -----------------------------------

    features = extract_url_features(
        url
    )


    # -----------------------------------
    # 2. Machine-learning analysis
    # -----------------------------------

    ml_result = analyze_ml_from_features(
        features
    )

    phishing_score = ml_result[
        "phishing_score"
    ]

    ml_classification = ml_result[
        "classification"
    ]


    # -----------------------------------
    # 3. Rule-based analysis
    # -----------------------------------

    rule_score, rule_findings = (
        analyze_rules(
            features
        )
    )


    # -----------------------------------
    # 4. Threat intelligence analysis
    # -----------------------------------

    phishtank_result = (
      check_phishtank_local(
        url
      )
    )

    threat_intel_status = (
      get_threat_intel_status(
         phishtank_result
      )
    )

    ti_score = (
      calculate_ti_score(
         phishtank_result
      )
     )


    # -----------------------------------
    # 5. Calculate preliminary risk
    # -----------------------------------

    risk_score = (
        calculate_final_risk_score(
            phishing_score,
            rule_score,
            ti_score
        )
    )


    # -----------------------------------
    # 6. Risk level
    # -----------------------------------

    risk_level = get_risk_level(
        risk_score
    )


    # -----------------------------------
    # 7. Recommended action
    # -----------------------------------

    recommended_action = (
        get_recommended_action(
            risk_level
        )
    )


    # -----------------------------------
    # 8. Final structured result
    # -----------------------------------

    result = {
        "url":
            url,

        "ml_score":
            phishing_score,

        "ml_score_percent":
            round(
                phishing_score * 100,
                2
            ),

        "ml_threshold":
            ML_THRESHOLD,

        "ml_classification":
            ml_classification,

        "rule_score":
            rule_score,

        "rule_findings":
            rule_findings,

        "threat_intel_status":
            threat_intel_status,

        "ti_score":
            ti_score,

        "risk_score":
            risk_score,

        "risk_level":
            risk_level,

        "recommended_action":
            recommended_action,

        "phishtank_in_database":
            phishtank_result[
              "in_database"
            ],

        "phishtank_target":
           phishtank_result[
             "target"
           ],

        "phishtank_phish_id":
           phishtank_result[
            "phish_id"
           ],

        "phishtank_detail_page":
           phishtank_result[
            "detail_page"
           ],
    }

    return result
