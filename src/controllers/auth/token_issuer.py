import secrets
import uuid
from datetime import UTC, datetime, timedelta

from src.core.env import env
from src.drivers.interface.jwt_handler_interface import IJwtHandler
from src.drivers.token_hasher import hash_token
from src.models.repositories.interface.refresh_tokens_repository_interface import (
    IRefreshTokensRepository,
)

from .interface.token_issuer_interface import ITokenIssuer


class TokenIssuer(ITokenIssuer):
    def __init__(self, jwt_handler: IJwtHandler, repository: IRefreshTokensRepository):
        self.__jwt_handler = jwt_handler
        self.__repo = repository

    async def issue(self, user_id: uuid.UUID, family_id: uuid.UUID | None = None) -> dict:
        refresh_token = secrets.token_urlsafe(64)

        await self.__repo.insert_token(
            {
                "user_id": user_id,
                "token_hash": hash_token(refresh_token),
                "family_id": family_id or uuid.uuid4(),
                "expires_at": datetime.now(UTC) + timedelta(days=env.REFRESH_TOKEN_EXPIRE_DAYS),
            }
        )

        return {
            "access_token": self.__jwt_handler.generate({"user_id": str(user_id)}),
            "refresh_token": refresh_token,
        }
