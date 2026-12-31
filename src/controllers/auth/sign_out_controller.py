from src.drivers.token_hasher import hash_token
from src.models.repositories.interface.refresh_tokens_repository_interface import (
    IRefreshTokensRepository,
)

from .interface.sign_out_interface import ISignOutController


class SignOutController(ISignOutController):
    def __init__(self, repository: IRefreshTokensRepository):
        self.__repo = repository

    async def execute(self, refresh_token: str | None) -> None:
        if not refresh_token:
            return

        stored = await self.__repo.get_by_hash(hash_token(refresh_token))

        if stored:
            await self.__repo.revoke_family(stored.family_id)
