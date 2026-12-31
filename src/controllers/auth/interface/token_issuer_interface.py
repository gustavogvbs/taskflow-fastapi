import uuid
from abc import ABC, abstractmethod


class ITokenIssuer(ABC):
    @abstractmethod
    async def issue(self, user_id: uuid.UUID, family_id: uuid.UUID | None = None) -> dict:
        pass
