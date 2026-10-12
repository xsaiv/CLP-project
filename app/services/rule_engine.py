SUSPICIOUS_TLDS = {
    "xin",
    "bond",
    "buzz",
    "sbs",
    "qpon",
    "cc",
    "mov",
    "rip",
    "zip",
    "beer"
}


def analyze_rules(features):
    """
    Analyze extracted URL features using rule-based detection.

    Returns:
        rule_score: integer from 0 to 100
        findings: list of triggered rule descriptions
    """

    rule_score = 0
    findings = []

    # 1. IP address used as domain
    if features["IsDomainIP"] == 1:
        rule_score += 20
        findings.append(
            "IP address is used instead of a domain name"
        )

    # 2. No HTTPS
    if features["IsHTTPS"] == 0:
        rule_score += 5
        findings.append(
            "URL does not use HTTPS"
        )

    # 3. Very long URL
    if features["URLLength"] >= 75:
        rule_score += 10
        findings.append(
            "URL is unusually long"
        )

    # 4. Excessive subdomains
    if features["NoOfSubDomain"] >= 3:
        rule_score += 10
        findings.append(
            "URL contains many subdomains"
        )

    # 5. Obfuscation
    if features["HasObfuscation"] == 1:
        rule_score += 15
        findings.append(
            "URL contains encoded or obfuscated characters"
        )

    # 6. Many digits
    if features["NoOfDegitsInURL"] >= 8:
        rule_score += 5
        findings.append(
            "URL contains many digits"
        )

    # 7. High digit ratio
    if features["DegitRatioInURL"] >= 0.20:
        rule_score += 5
        findings.append(
            "URL has a high digit ratio"
        )

    # 8. Many special characters
    if features["NoOfOtherSpecialCharsInURL"] >= 8:
        rule_score += 10
        findings.append(
            "URL contains many special characters"
        )

    # 9. High special-character ratio
    if features["SpacialCharRatioInURL"] >= 0.20:
        rule_score += 10
        findings.append(
            "URL has a high special-character ratio"
        )

    # 10. Multiple equals signs
    if features["NoOfEqualsInURL"] >= 3:
        rule_score += 5
        findings.append(
            "URL contains multiple '=' characters"
        )

    # 11. Multiple question marks
    if features["NoOfQMarkInURL"] >= 2:
        rule_score += 5
        findings.append(
            "URL contains multiple '?' characters"
        )

    # 12. Multiple ampersands
    if features["NoOfAmpersandInURL"] >= 3:
        rule_score += 5
        findings.append(
            "URL contains multiple '&' characters"
        )

    # 13. Suspicious TLD
    tld = features["TLD"].lower()

    if tld in SUSPICIOUS_TLDS:
        rule_score += 10
        findings.append(
            f"URL uses a suspicious TLD: .{tld}"
        )

    # Clamp maximum score to 100
    rule_score = min(
        rule_score,
        100
    )

    return rule_score, findings
