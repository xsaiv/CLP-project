import bcrypt

import os
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv
from jwt.exceptions import InvalidTokenError

load_dotenv()

SECRET_KEY = os.getenv(
    "PHISHGUARD_SECRET_KEY"
)

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30

if not SECRET_KEY:
    raise RuntimeError(
        "PHISHGUARD_SECRET_KEY is not configured."
    )

def hash_password(password: str) -> str:
    """
    Securely hash a plaintext password using bcrypt.
    """

    password_bytes = password.encode(
        "utf-8"
    )

    hashed_password = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    )

    return hashed_password.decode(
        "utf-8"
    )


def verify_password(
    plain_password: str,
    password_hash: str
) -> bool:
    """
    Compare a plaintext password with a stored bcrypt hash.
    """

    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        password_hash.encode("utf-8")
    )

def create_access_token(
    username: str
) -> str:
    """
    Create a signed JWT access token for an authenticated user.
    """

    expires_at = (
        datetime.now(timezone.utc)
        + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )
    )

    payload = {
        "sub": username,
        "exp": expires_at
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

def decode_access_token(
    token: str
) -> str | None:
    """
    Validate a JWT token and return its username.
    """

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get(
            "sub"
        )

        if not username:
            return None

        return username

    except InvalidTokenError:
        return None
