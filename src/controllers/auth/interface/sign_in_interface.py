from abc import ABC, abstractmethod


class ISignInController(ABC):
    @abstractmethod
    async def execute(self, email: str, password: str) -> dict:
        pass
