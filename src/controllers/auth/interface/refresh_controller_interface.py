from abc import ABC, abstractmethod


class IRefreshController(ABC):
    @abstractmethod
    async def execute(self, refresh_token: str | None) -> dict:
        pass
