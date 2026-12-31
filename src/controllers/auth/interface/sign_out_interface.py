from abc import ABC, abstractmethod


class ISignOutController(ABC):
    @abstractmethod
    async def execute(self, refresh_token: str | None) -> None: ...
