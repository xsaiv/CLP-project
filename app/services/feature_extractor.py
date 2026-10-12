from urllib.parse import urlparse
import ipaddress
import re
import tldextract


# Use the packaged Public Suffix List instead of downloading it
tld_extractor = tldextract.TLDExtract(
    suffix_list_urls=None
)


# Final 17 features used by the trained ML model
FEATURE_COLS = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "TLD",
    "TLDLength",
    "NoOfSubDomain",
    "HasObfuscation",
    "NoOfLettersInURL",
    "LetterRatioInURL",
    "NoOfDegitsInURL",
    "DegitRatioInURL",
    "NoOfEqualsInURL",
    "NoOfQMarkInURL",
    "NoOfAmpersandInURL",
    "NoOfOtherSpecialCharsInURL",
    "SpacialCharRatioInURL",
    "IsHTTPS"
]


def normalize_url(url):
    """
    Add a scheme when the submitted URL does not contain one.
    This allows urlparse() to correctly identify the hostname.
    """

    url = url.strip()

    if not re.match(
        r"^[a-zA-Z][a-zA-Z0-9+.-]*://",
        url
    ):
        url = "http://" + url

    return url


def is_ip_address(domain):
    """
    Return 1 when the hostname is an IPv4 or IPv6 address.
    Otherwise return 0.
    """

    try:
        ipaddress.ip_address(domain)
        return 1

    except ValueError:
        return 0


def extract_url_features(url):
    """
    Extract the final 17 URL features used by the phishing
    detection machine-learning pipeline.
    """

    original_url = url.strip()

    normalized_url = normalize_url(
        original_url
    )

    parsed = urlparse(
        normalized_url
    )

    domain = (
        parsed.hostname
        or ""
    )

    extracted = tld_extractor(
        domain
    )

    tld = (
        extracted.suffix
        or ""
    )

    # These calculations intentionally reproduce the
    # feature behavior validated against the PhiUSIIL dataset.
    url_length = max(
        len(original_url) - 1,
        0
    )

    domain_length = len(
        domain
    )

    tld_length = len(
        tld
    )

    # Dataset-compatible character-processing behavior
    url_for_features = (
        original_url[:-1]
        if len(original_url) > 0
        else original_url
    )

    url_body = re.sub(
        r"^https?://",
        "",
        url_for_features,
        flags=re.IGNORECASE
    )

    url_body = re.sub(
        r"^www\.",
        "",
        url_body,
        flags=re.IGNORECASE
    )

    # Domain/IP information
    is_domain_ip = is_ip_address(
        domain
    )

    # Subdomain count
    subdomain = (
        extracted.subdomain
        or ""
    )

    no_of_subdomain = (
        len(
            [
                part
                for part
                in subdomain.split(".")
                if part
            ]
        )
        if subdomain
        else 0
    )

    # HTTPS
    is_https = (
        1
        if parsed.scheme.lower() == "https"
        else 0
    )

    # Letter information
    no_of_letters = sum(
        char.isalpha()
        for char in url_body
    )

    letter_ratio = (
        round(
            no_of_letters / url_length,
            3
        )
        if url_length
        else 0
    )

    # Digit information
    no_of_digits = sum(
        char.isdigit()
        for char in url_body
    )

    digit_ratio = (
        round(
            no_of_digits / url_length,
            3
        )
        if url_length
        else 0
    )

    # Special characters
    no_of_equals = (
        original_url.count("=")
    )

    no_of_qmark = (
        original_url.count("?")
    )

    no_of_ampersand = (
        original_url.count("&")
    )

    no_of_other_special_chars = sum(
        not char.isalnum()
        for char in url_body
    )

    special_char_ratio = (
        round(
            no_of_other_special_chars
            / url_length,
            3
        )
        if url_length
        else 0
    )

    # URL obfuscation indicator
    obfuscated_sequences = re.findall(
        r"%[0-9A-Fa-f]{2}",
        original_url
    )

    has_obfuscation = (
        1
        if len(obfuscated_sequences) > 0
        else 0
    )

    features = {
        "URLLength":
            url_length,

        "DomainLength":
            domain_length,

        "IsDomainIP":
            is_domain_ip,

        "TLD":
            tld,

        "TLDLength":
            tld_length,

        "NoOfSubDomain":
            no_of_subdomain,

        "HasObfuscation":
            has_obfuscation,

        "NoOfLettersInURL":
            no_of_letters,

        "LetterRatioInURL":
            letter_ratio,

        "NoOfDegitsInURL":
            no_of_digits,

        "DegitRatioInURL":
            digit_ratio,

        "NoOfEqualsInURL":
            no_of_equals,

        "NoOfQMarkInURL":
            no_of_qmark,

        "NoOfAmpersandInURL":
            no_of_ampersand,

        "NoOfOtherSpecialCharsInURL":
            no_of_other_special_chars,

        "SpacialCharRatioInURL":
            special_char_ratio,

        "IsHTTPS":
            is_https
    }

    return features
