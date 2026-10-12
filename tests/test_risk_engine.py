from app.services.risk_engine import (
    calculate_final_risk_score,
    get_risk_level,
    get_recommended_action
)


test_cases = [
    (0.05, 0, 0),
    (0.50, 20, 0),
    (0.90, 30, 0),
    (0.90, 30, 100)
]


for ml_score, rule_score, ti_score in test_cases:

    risk_score = calculate_final_risk_score(
        ml_score,
        rule_score,
        ti_score
    )

    risk_level = get_risk_level(
        risk_score
    )

    action = get_recommended_action(
        risk_level
    )

    print(
        "\nML:",
        ml_score,
        "Rules:",
        rule_score,
        "TI:",
        ti_score
    )

    print(
        "Final risk:",
        risk_score
    )

    print(
        "Level:",
        risk_level
    )

    print(
        "Action:",
        action
    )
