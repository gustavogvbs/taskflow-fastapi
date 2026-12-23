from abc import ABC, abstractmethod

from src.models.entities.user import User


class IUsersRepository(ABC):
    @abstractmethod
    async def insert_user(self, user_info: dict) -> None:
        pass

    @abstractmethod
    async def get_user_by_email(self, email: str) -> User:
        pass

    @abstractmethod
    async def get_user_by_id(self, user_id: str) -> None:
        pass
