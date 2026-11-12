from pydantic import BaseModel, ConfigDict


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
