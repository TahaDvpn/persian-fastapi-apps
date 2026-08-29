from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "دکتر نوبت"
    app_env: str = "development"
    database_url: str = "postgresql+psycopg://doctor_nobat:doctor_nobat@localhost:5924/doctor_nobat"
    redis_url: str = "redis://localhost:6824/0"
    cors_origins: str = "http://localhost:3000"
    cache_ttl_seconds: int = 30
    buffer_minutes: int = 10


    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
