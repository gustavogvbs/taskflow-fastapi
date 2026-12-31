from datetime import UTC, datetime, timedelta

import jwt

from src.core.env import env

from .interface.jwt_handler_interface import IJwtHandler


class JwtHandler(IJwtHandler):
    def generate(self, body: dict) -> str:
        token = jwt.encode(
            payload={"exp": datetime.now(UTC) + timedelta(minutes=env.JWT_EXPIRE_MINUTES), **body},
            key=env.JWT_SECRET_KEY,
            algorithm=env.JWT_ALGORITHM,
        )

        return token

    def decode(self, token: str) -> dict:
        token_info = jwt.decode(
            token,
            key=env.JWT_SECRET_KEY,
            algorithms=[env.JWT_ALGORITHM],
        )
        return token_info
