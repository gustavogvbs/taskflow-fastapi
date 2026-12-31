from datetime import UTC, datetime

from src.drivers.token_hasher import hash_token
from src.errors.types.http_unauthorized import HttpUnauthorizedError
from src.models.repositories.interface.refresh_tokens_repository_interface import (
    IRefreshTokensRepository,
)

from .interface.refresh_controller_interface import IRefreshController
from .interface.token_issuer_interface import ITokenIssuer


class RefreshController(IRefreshController):
    def __init__(self, repository: IRefreshTokensRepository, token_issuer: ITokenIssuer):
        self.__repo = repository
        self.__token_issuer = token_issuer

    async def execute(self, refresh_token: str) -> dict:
        if not refresh_token:
            raise HttpUnauthorizedError("Invalid refrash token")

        stored = await self.__repo.get_by_hash(hash_token(refresh_token))

        if not stored or stored.expires_at <= datetime.now(UTC):
            raise HttpUnauthorizedError("Invalid refrash token")

        if not await self.__repo.revoke(stored.id):
            await self.__repo.revoke_family(stored.family_id)
            raise HttpUnauthorizedError("Invalid refrash token")

        return await self.__token_issuer.issue(stored.user_id, family_id=stored.family_id)
