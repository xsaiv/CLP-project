from pydantic import BaseModel, ConfigDict, Field

from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
    """
    Registration data submitted by a new user.
    """

    username: str = Field(
        ...,
        min_length=3,
        max_length=50
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=128
    )


class UserLogin(BaseModel):
    """
    Login credentials submitted by a user.
    """

    username: str
    password: str


class UserResponse(BaseModel):
    """
    Public user information returned by the API.
    """

    id: int
    username: str
    is_active: bool

    model_config = ConfigDict(
        from_attributes=True
    )


class TokenResponse(BaseModel):
    """
    JWT access token returned after successful login.
    """

    access_token: str
    token_type: str
