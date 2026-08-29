from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "BimeDarkhast"
    app_env: str = "development"
    database_url: str = "postgresql+psycopg://bime_darkhast:bime_darkhast@localhost:5915/bime_darkhast"
    redis_url: str = "redis://localhost:6815/0"
    cors_origins: str = "http://localhost:3000"
    cache_ttl_seconds: int = 30

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
