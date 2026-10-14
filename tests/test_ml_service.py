from app.services.ml_service import (
    analyze_ml,
    ML_THRESHOLD
)


test_urls = [
    "https://google.com",
    "https://instagram.com",
    "https://github.com",
    "https://apple.com",
    "http://192.168.1.50/login"
]


print(
    "ML decision threshold:",
    ML_THRESHOLD
)


for url in test_urls:

    result = analyze_ml(
        url
    )

    print(
        "\nURL:",
        url
    )

    print(
        "ML score:",
        round(
            result["phishing_score"] * 100,
            2
        ),
        "/ 100"
    )

    print(
        "Prediction:",
        result["prediction"]
    )

    print(
        "Classification:",
        result["classification"]
    )
