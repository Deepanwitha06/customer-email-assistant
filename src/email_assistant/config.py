from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    google_api_key: SecretStr

    model_name: str = "gemini-3.5-flash-lite"

    temperature: float = Field(
        default=0.2,
        ge=0,
        le=1.0
    )

    # Maximum input tokens allowed per Gemini call
    max_input_tokens: int = Field(
        default=30000,
        gt=512
    )

    # Maximum output tokens generated per Gemini call
    max_output_tokens: int = Field(
        default=2000,
        gt=0
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
