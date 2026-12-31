from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Environments(BaseSettings):
    APP_HOST: str
    APP_PORT: int
    APP_ENV: Literal["development", "production", "testing"] = "development"

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_PORT: int

    DB_HOST: str = "localhost"

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


env = Environments()
