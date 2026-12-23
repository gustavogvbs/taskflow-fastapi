import os
from datetime import UTC, datetime, timedelta

import jwt
from dotenv import load_dotenv

from .interface.jwt_handler_interface import IJwtHandler

load_dotenv()


class JwtHandler(IJwtHandler):
    def generate(self, body: dict) -> str:
        token = jwt.encode(
            payload={"exp": datetime.now(UTC) + timedelta(minutes=10), **body},
            key=os.getenv("JWT_SECRET_KEY"),
            algorithm="HS256",
        )

        return token

    def decode(self, token: str) -> dict:
        token_info = jwt.decode(
            token,
            key=os.getenv("JWT_SECRET_KEY"),
            algorithm="HS256",
        )
        return token_info
