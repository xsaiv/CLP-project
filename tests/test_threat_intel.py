import pandas as pd

from app.services.threat_intel import (
    check_phishtank_local,
    get_threat_intel_status,
    calculate_ti_score
)


print(
    "\n--- Legitimate / Unknown Test ---"
)

result = check_phishtank_local(
    "https://google.com"
)

print(
    "Status:",
    get_threat_intel_status(
        result
    )
)

print(
    "TI score:",
    calculate_ti_score(
        result
    )
)


print(
    "\n--- Known Phish Test ---"
)

df = pd.read_csv(
    "data/online-valid.csv"
)

known_phish = (
    df.iloc[0]["url"]
)

result = check_phishtank_local(
    known_phish
)

print(
    "Status:",
    get_threat_intel_status(
        result
    )
)

print(
    "TI score:",
    calculate_ti_score(
        result
    )
)

print(
    "Target:",
    result[
        "target"
    ]
)
