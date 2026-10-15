import pandas as pd

from app.services.analyzer import analyze_url


test_cases = [
    (
        "Normal HTTPS URL",
        "https://google.com"
    ),
    (
        "Known legitimate domain",
        "https://instagram.com"
    ),
    (
        "IP-based URL",
        "http://192.168.1.50/login"
    ),
    (
        "Obfuscated URL",
        "https://example.com/%6Cogin"
    ),
    (
        "Suspicious TLD",
        "https://example.zip/login"
    )
]


for name, url in test_cases:

    print(
        "\n================================"
    )

    print(
        "Test:",
        name
    )

    print(
        "URL:",
        url
    )

    result = analyze_url(
        url
    )

    print(
        "ML Score:",
        result["ml_score_percent"]
    )

    print(
        "ML Classification:",
        result["ml_classification"]
    )

    print(
        "Rule Score:",
        result["rule_score"]
    )

    print(
        "Rule Findings:",
        result["rule_findings"]
    )

    print(
        "TI Status:",
        result["threat_intel_status"]
    )

    print(
        "Risk Score:",
        result["risk_score"]
    )

    print(
        "Risk Level:",
        result["risk_level"]
    )

    print(
        "Action:",
        result["recommended_action"]
    )


print(
    "\n================================"
)

print(
    "Known PhishTank Test"
)

df = pd.read_csv(
    "data/online-valid.csv"
)

known_phish = (
    df.iloc[0]["url"]
)

result = analyze_url(
    known_phish
)

print(
    "TI Status:",
    result["threat_intel_status"]
)

print(
    "TI Score:",
    result["ti_score"]
)

print(
    "Risk Score:",
    result["risk_score"]
)

print(
    "Risk Level:",
    result["risk_level"]
)

print(
    "Action:",
    result["recommended_action"]
)
