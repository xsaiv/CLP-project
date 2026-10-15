from pathlib import Path

import pandas as pd


PHISHTANK_PATH = (
    Path(__file__)
    .resolve()
    .parent
    .parent
    .parent
    / "data"
    / "online-valid.csv"
)


phishtank_df = None


def load_phishtank_feed():
    """
    Load the local PhishTank verified-online phishing feed.
    """

    global phishtank_df

    try:

        phishtank_df = pd.read_csv(
            PHISHTANK_PATH
        )

        if "url" not in phishtank_df.columns:
            raise ValueError(
                "PhishTank feed does not contain a URL column"
            )

        phishtank_df["url"] = (
            phishtank_df["url"]
            .astype(str)
            .str.strip()
        )

        print(
            "PhishTank feed loaded:",
            len(phishtank_df),
            "rows"
        )

    except Exception as error:

        phishtank_df = None

        print(
            "Warning: Could not load PhishTank feed:",
            error
        )


def check_phishtank_local(url):
    """
    Check whether a URL exists in the local PhishTank feed.
    """

    if phishtank_df is None:

        return {
            "status": "unavailable",
            "in_database": False,
            "verified": False,
            "valid": False,
            "phish_id": None,
            "detail_page": None,
            "target": None
        }


    submitted_url = url.strip()

    matches = phishtank_df[
        phishtank_df["url"]
        == submitted_url
    ]


    if matches.empty:

        return {
            "status": "success",
            "in_database": False,
            "verified": False,
            "valid": False,
            "phish_id": None,
            "detail_page": None,
            "target": None
        }


    row = matches.iloc[0]


    return {
        "status": "success",
        "in_database": True,
        "verified": True,
        "valid": True,
        "phish_id": (
            int(row["phish_id"])
            if pd.notna(row.get("phish_id"))
            else None
        ),
        "detail_page": (
            str(row["phish_detail_url"])
            if pd.notna(
                row.get(
                    "phish_detail_url"
                )
            )
            else None
        ),
        "target": (
            str(row["target"])
            if pd.notna(row.get("target"))
            else None
        )
    }


def get_threat_intel_status(result):
    """
    Convert a PhishTank lookup result into a readable status.
    """

    if result["status"] != "success":
        return "Unavailable"

    if (
        result["in_database"]
        and result["verified"]
        and result["valid"]
    ):
        return "Verified Phishing"

    return "Not Found"


def calculate_ti_score(result):
    """
    Verified PhishTank URLs receive TI score 100.
    Unknown or unavailable URLs receive score 0.
    """

    if (
        result["status"] == "success"
        and result["in_database"]
        and result["verified"]
        and result["valid"]
    ):
        return 100

    return 0


# Load the feed when this module is imported
load_phishtank_feed()
