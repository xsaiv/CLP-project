from app.services.feature_extractor import (
    extract_url_features,
    FEATURE_COLS
)


test_urls = [
    "https://www.google.com",
    "http://example.com",
    "http://192.168.1.50/login",
    "https://example.com/%6Cogin"
]


for url in test_urls:

    print(
        "\nURL:",
        url
    )

    features = extract_url_features(
        url
    )

    print(
        "Feature count:",
        len(features)
    )

    print(
        "Correct features:",
        list(features.keys())
        == FEATURE_COLS
    )

    print(features)
