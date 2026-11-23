from fastapi import (
    Depends,
    HTTPException,
    status
)

from fastapi.security import (
    HTTPAuthorizationCredentials,
    HTTPBearer
)

from app.database.crud import (
    get_user_by_username
)

from app.database.database import (
    SessionLocal
)

from app.services.auth_service import (
    decode_access_token
)

from app.logging_config import (
    logger
)


bearer_scheme = HTTPBearer(
    auto_error=False
)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(
        bearer_scheme
    )
):
    """
    Validate the Bearer JWT and return
    the authenticated PhishGuard user.
    """

    if credentials is None:

        logger.warning(
            "Protected endpoint accessed without authentication"
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required.",
            headers={
                "WWW-Authenticate": "Bearer"
            }
        )


    token = credentials.credentials

    username = decode_access_token(
        token
    )


    if not username:

        logger.warning(
            "Invalid or expired authentication token received"
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired authentication token.",
            headers={
                "WWW-Authenticate": "Bearer"
            }
        )


    db = SessionLocal()

    try:

        user = get_user_by_username(
            db=db,
            username=username
        )


        if not user:

            logger.warning(
                "Authenticated token refers to a user that no longer exists"
            )

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authenticated user no longer exists.",
                headers={
                    "WWW-Authenticate": "Bearer"
                }
            )


        if not user.is_active:

            logger.warning(
                "Inactive authenticated user attempted protected access: %s",
                user.username
            )

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive."
            )


        return user


    finally:

        db.close()

def get_optional_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(
        bearer_scheme
    )
):
    """
    Return the authenticated user when a valid Bearer token
    is supplied.

    Return None when no authentication token is supplied.

    Invalid or expired supplied tokens are still rejected.
    """

    if credentials is None:
        return None

    return get_current_user(credentials)
