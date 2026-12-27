
from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    google_api_key: SecretStr

    llm_model: str = "gemini-2.5-flash"

    llm_temperature: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0
    )

    llm_max_retries: int = Field(
        default=2,
        ge=0
    )

    llm_timeout: float = Field(
        default=60.0,
        gt=0
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    embedding_model: str = "gemini-embedding-2"

    embedding_dimension: int = Field(
        default=768,
        gt=0
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
