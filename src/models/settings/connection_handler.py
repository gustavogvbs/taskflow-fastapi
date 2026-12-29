from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from src.core.env import env


class DBConnectionHandler:
    __host = env.DB_HOST
    __port = env.POSTGRES_PORT
    __database = env.POSTGRES_DB
    __user = env.POSTGRES_USER
    __password = env.POSTGRES_PASSWORD

    __connection_string = (
        f"postgresql+asyncpg://{__user}:{__password}@{__host}:{__port}/{__database}"
    )

    __engine = create_async_engine(
        __connection_string,
        echo=False,
        pool_size=5,
        max_overflow=10,
        pool_timeout=30,
        pool_pre_ping=True,
    )

    __session_factory = async_sessionmaker(
        bind=__engine,
        expire_on_commit=False,
    )

    def __init__(self):
        self.session: AsyncSession | None = None

    def get_engine(self):
        return self.__engine

    async def __aenter__(self):
        self.session = self.__session_factory()
        print(f"engine id: {id(self.__engine)}")
        print(self.__engine.pool.status())
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.session.close()
