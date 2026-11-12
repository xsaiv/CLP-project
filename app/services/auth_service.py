import bcrypt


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
