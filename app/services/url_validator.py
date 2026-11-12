from urllib.parse import urlparse
import re


MAX_URL_LENGTH = 2048


def validate_url(url: str) -> str:
    """
    Validate a submitted URL before phishing analysis.

    Returns the cleaned URL when valid.
    Raises ValueError when invalid.
    """

    # ---------------------------------------------------------
    # BASIC TYPE / EMPTY CHECK
    # ---------------------------------------------------------

    if not isinstance(url, str):
        raise ValueError("URL must be provided as text.")

    url = url.strip()

    if not url:
        raise ValueError("URL cannot be empty.")


    # ---------------------------------------------------------
    # LENGTH CHECK
    # ---------------------------------------------------------

    if len(url) > MAX_URL_LENGTH:
        raise ValueError(
            "URL is too long. Maximum length is 2048 characters."
        )


    # ---------------------------------------------------------
    # CONTROL CHARACTER CHECK
    # ---------------------------------------------------------

    if re.search(r"[\x00-\x1F\x7F]", url):
        raise ValueError(
            "URL contains invalid control characters."
        )


    # ---------------------------------------------------------
    # PARSE URL
    # ---------------------------------------------------------

    try:
        parsed = urlparse(url)

    except Exception:
        raise ValueError("URL format is invalid.")


    # ---------------------------------------------------------
    # SCHEME CHECK
    # ---------------------------------------------------------

    if parsed.scheme.lower() not in {
        "http",
        "https"
    }:
        raise ValueError(
            "Only HTTP and HTTPS URLs are supported."
        )


    # ---------------------------------------------------------
    # HOSTNAME CHECK
    # ---------------------------------------------------------

    if not parsed.netloc:
        raise ValueError(
            "URL must include a valid domain or IP address."
        )

    if not parsed.hostname:
        raise ValueError(
            "URL hostname is invalid."
        )


    # ---------------------------------------------------------
    # USERINFO CHECK
    # ---------------------------------------------------------

    # URLs such as:
    # https://user:password@example.com
    # can be misleading and should not be analyzed.
    if parsed.username is not None or parsed.password is not None:
        raise ValueError(
            "URLs containing embedded usernames or passwords are not supported."
        )


    # ---------------------------------------------------------
    # WHITESPACE CHECK
    # ---------------------------------------------------------

    if any(
        character.isspace()
        for character in url
    ):
        raise ValueError(
            "URL cannot contain spaces."
        )


    return url
