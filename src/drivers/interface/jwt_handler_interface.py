from abc import ABC, abstractmethod


class IJwtHandler(ABC):
    @abstractmethod
    def generate(self, body: dict) -> str:
        pass

    @abstractmethod
    def decode(self, token: str) -> dict:
        pass
