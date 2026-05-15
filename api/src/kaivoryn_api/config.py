"""Application configuration loaded from environment variables.

We use `pydantic-settings` (companion to Pydantic) to read environment
variables into a typed, validated object. Benefits:

- Variables are documented in one place (this file).
- Missing required variables cause a clear error at startup, not later.
- Types are enforced (e.g., DEBUG=truthy_string becomes a real bool).
- Default values are explicit and consistent.

Settings are loaded once and exposed as a module-level `settings` object.
Anywhere else in the codebase: `from kaivoryn_api.config import settings`.
"""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed application settings, loaded from environment / .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- Database -----------------------------------------------------------
    database_url: str = Field(
        ...,
        description="SQLAlchemy connection URL, including driver prefix.",
        examples=["postgresql+asyncpg://user:pass@localhost:5432/dbname"],
    )

    # --- Application --------------------------------------------------------
    environment: Literal["dev", "staging", "prod"] = "dev"
    debug: bool = False


@lru_cache
def get_settings() -> Settings:
    """Return the singleton Settings instance.

    Wrapped in lru_cache so it's instantiated only once per process.
    Pydantic-settings reads env vars on construction; we want that to
    happen exactly once, at first access.
    """
    return Settings()  # pyright: ignore[reportCallIssue]


settings = get_settings()