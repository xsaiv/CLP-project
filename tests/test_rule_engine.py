from app.services.feature_extractor import (
    extract_url_features
)

from app.services.rule_engine import (
    analyze_rules
)


test_urls = [
    "https://www.google.com",
    "http://192.168.1.50/login",
    "https://example.com/%6Cogin",
    "https://example.zip/login"
]


for url in test_urls:

    features = extract_url_features(
        url
    )

    rule_score, findings = analyze_rules(
        features
    )

    print("\nURL:", url)
    print("Rule score:", rule_score)

    print("Findings:")

    for finding in findings:
        print("-", finding)
