from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Insighta Web Portal"
    app_debug: bool = False
    backend_base_url: str = Field(default="https://stage-zero-task.vercel.app", alias="BACKEND_BASE_URL")

    session_secret_key: str = Field(default="change-me", alias="SESSION_SECRET_KEY")
    session_expiry_minutes: int = Field(default=15, alias="SESSION_EXPIRY_MINUTES")
    refresh_expiry_days: int = Field(default=7, alias="REFRESH_EXPIRY_DAYS")

    csrf_token_length: int = Field(default=32, alias="CSRF_TOKEN_LENGTH")

    secure_cookies: bool = True
    same_site: str = "strict"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
