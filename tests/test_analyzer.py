from app.services.analyzer import (
    analyze_url
)


test_urls = [
    "https://google.com",
    "https://instagram.com",
    "google.com",
    "http://192.168.1.50/login",
    "https://example.com/%6Cogin",
    "https://example.zip/login"
]


for url in test_urls:

    print(
        "\n--------------------------------"
    )

    print(
        "URL:",
        url
    )

    result = analyze_url(
        url
    )

    print(
        "ML score:",
        result[
            "ml_score_percent"
        ]
    )

    print(
        "ML classification:",
        result[
            "ml_classification"
        ]
    )

    print(
        "Rule score:",
        result[
            "rule_score"
        ]
    )

    print(
        "Rule findings:",
        result[
            "rule_findings"
        ]
    )

    print(
        "Risk score:",
        result[
            "risk_score"
        ]
    )

    print(
        "Risk level:",
        result[
            "risk_level"
        ]
    )

    print(
        "Action:",
        result[
            "recommended_action"
        ]
    )

    print(
        "TI status:",
        result[
            "threat_intel_status"
        ]
    )

    print(
        "TI score:",
        result[
            "ti_score"
        ]
    )

    print(
        "Target:",
        result[
            "phishtank_target"
        ]
    )
