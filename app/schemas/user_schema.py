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
