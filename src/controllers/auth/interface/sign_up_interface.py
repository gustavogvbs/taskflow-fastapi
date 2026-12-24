from abc import ABC, abstractmethod


class ISignUpController(ABC):
    @abstractmethod
    async def execute(self, user_data: dict) -> dict:
        pass
