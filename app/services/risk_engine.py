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

    recommendations = {

        "Low": (
            "The URL currently shows a low level of phishing risk. "
            "You may continue, but remain cautious and avoid entering "
            "sensitive information if anything appears unusual."
        ),

        "Medium": (
            "This URL contains some suspicious indicators. "
            "Proceed with caution, verify the website and sender, "
            "and avoid entering passwords, payment details, or other "
            "sensitive information."
        ),

        "High": (
            "This URL shows several indicators commonly associated "
            "with phishing. It is strongly recommended that you do not "
            "open the link or provide any personal, login, or financial "
            "information."
        ),

        "Critical": (
            "This URL presents a critical phishing risk or matches "
            "known malicious information. Do not visit the website, "
            "do not enter any information, and close or report the "
            "link immediately."
        )
    }

    return recommendations.get(
        risk_level,
        "Unable to determine a recommended action."
    )
