from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed application configuration, sourced from environment variables / .env."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="development")
    log_level: str = Field(default="INFO")

    openai_api_key: str = Field(default="")

    database_url: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/communicate_ai"
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance so env vars are parsed once per process."""
    return Settings()
