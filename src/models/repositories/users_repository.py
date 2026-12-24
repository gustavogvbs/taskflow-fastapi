import uuid

from sqlalchemy import insert, select

from src.models.entities.user import User
from src.models.settings.connection_handler import DBConnectionHandler

from .interface.users_repository_interface import IUsersRepository


class UsersRepository(IUsersRepository):
    async def insert_user(self, user_info: dict) -> str:
        async with DBConnectionHandler() as db:
            query = insert(User).values(**user_info).returning(User.id)
            result = await db.session.execute(query)
            await db.session.commit()

            return result.scalar_one()

    async def get_user_by_email(self, email: str) -> User | None:
        async with DBConnectionHandler() as db:
            query = select(User).where(User.email == email)
            result = await db.session.execute(query)
            user = result.scalar_one_or_none()
            return user

    async def get_user_by_id(self, user_id: uuid.UUID) -> User | None:
        async with DBConnectionHandler() as db:
            query = select(User).where(User.id == user_id)
            result = await db.session.execute(query)
            user = result.scalar_one_or_none()
            return user
