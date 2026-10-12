def calculate_final_risk_score(
    phishing_probability,
    rule_score,
    ti_score
):
    """
    Calculate the final combined risk score.

    Current preliminary weights:
    ML = 60%
    Rules = 25%
    Threat Intelligence = 15%
    """

    final_score = (
        phishing_probability * 60
        + rule_score * 0.25
        + ti_score * 0.15
    )

    final_score = max(
        0,
        min(
            final_score,
            100
        )
    )

    return float(
        round(
            final_score,
            2
        )
    )


def get_risk_level(risk_score):
    """
    Convert numeric risk score into a risk level.
    """

    if risk_score < 30:
        return "Low"

    elif risk_score < 60:
        return "Medium"

    elif risk_score < 80:
        return "High"

    else:
        return "Critical"


def get_recommended_action(risk_level):
    """
    Map risk level to a recommended action.
    """

    actions = {
        "Low": "Allow",
        "Medium": "Warn",
        "High": "Strong Warning",
        "Critical": "Block"
    }

    return actions.get(
        risk_level,
        "Unknown"
    )
