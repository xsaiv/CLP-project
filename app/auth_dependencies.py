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

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authenticated user no longer exists.",
                headers={
                    "WWW-Authenticate": "Bearer"
                }
            )


        if not user.is_active:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive."
            )


        return user


    finally:

        db.close()
