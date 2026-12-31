import uuid
from typing import Annotated

import jwt
from fastapi import Cookie, Depends

from src.drivers.jwt_handler import JwtHandler
from src.errors.types.http_unauthorized import HttpUnauthorizedError


def get_current_user_id(access_token: str | None = Cookie(default=None)) -> uuid.UUID:
    if not access_token:
        raise HttpUnauthorizedError("Not authenticated")

    try:
        payload = JwtHandler().decode(access_token)
    except jwt.InvalidTokenError as error:
        raise HttpUnauthorizedError("Invalid or expired token") from error

    return uuid.UUID(payload["user_id"])


CurrentUserId = Annotated[uuid.UUID, Depends(get_current_user_id)]
