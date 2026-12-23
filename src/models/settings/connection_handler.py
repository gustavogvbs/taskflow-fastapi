from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from src.core.env import env


class DBConnectionHandler:
    def __init__(self):
        host = env.DB_HOST
        port = env.POSTGRES_PORT
        database = env.POSTGRES_DB
        user = env.POSTGRES_USER
        password = env.POSTGRES_PASSWORD

        self.__conection_string = f"postgresql+asyncpg://{user}:{password}@{host}:{port}/{database}"
        self.__engine = self.__connect_to_database()
        self.__session_factory = async_sessionmaker(
            bind=self.__engine,
            expire_on_commit=False,
        )

        self.session: AsyncSession | None = None

    def __connect_to_database(self):
        engine = create_async_engine(
            self.__conection_string, echo=False, pool_size=False, max_overflow=0, pool_timeout=30
        )
        return engine

    def get_engine(self):
        return self.__engine

    async def __aenter__(self):
        self.session = self.__session_factory()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.session.close()
