from typing import Self

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    DATABASE_URL: str = "sqlite:///./irregular_verbs.db"
    OPENAI_API_KEY: str | None = None
    OPENAI_MODEL_NAME: str = "gpt-3.5-turbo"
    USE_STUB_SERVICE: bool = True
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:8080,http://localhost:3000"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # add model validator - if use stub service is false, openai_api_key must be set
    @model_validator(mode="after")
    def check_openai_key(self) -> Self:
        if not self.USE_STUB_SERVICE and not self.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY must be set if USE_STUB_SERVICE is false")
        return self


settings = Settings()
