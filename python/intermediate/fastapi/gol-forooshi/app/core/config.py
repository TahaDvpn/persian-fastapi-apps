"""تنظیمات برنامه از فایل .env و متغیرهای محیطی خوانده می‌شود."""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "GolForooshi"
    app_env: str = "development"
    database_url: str = "postgresql+psycopg://gol_forooshi:gol_forooshi@localhost:5933/gol_forooshi"
    redis_url: str = "redis://localhost:6833/0"
    cors_origins: str = "http://localhost:3000"
    cache_ttl_seconds: int = 60

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
