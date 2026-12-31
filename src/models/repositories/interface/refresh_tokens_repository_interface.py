import uuid
from abc import ABC, abstractmethod

from src.models.entities.refresh_token import RefreshToken


class IRefreshTokensRepository(ABC):
    @abstractmethod
    async def insert_token(self, token_info: dict) -> None: ...

    @abstractmethod
    async def get_by_hash(self, token_hash: str) -> RefreshToken | None: ...

    @abstractmethod
    async def revoke(self, token_id: uuid.UUID) -> bool: ...

    @abstractmethod
    async def revoke_family(self, family_id: uuid.UUID) -> None: ...
