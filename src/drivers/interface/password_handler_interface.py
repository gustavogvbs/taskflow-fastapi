from abc import ABC, abstractmethod


class IPasswordHandler(ABC):
    @abstractmethod
    def encrypt_password(self, password: str) -> str:
        pass

    @abstractmethod
    def check_password(self, password: str, hashed_password: str) -> bool:
        pass
