"""کلاینت Redis؛ در محیط تست از FakeRedis استفاده می‌شود."""
from functools import lru_cache
from typing import Any

import redis

from app.core.config import get_settings


@lru_cache
def get_redis() -> Any:
    settings = get_settings()
    if settings.app_env == "test":
        from app.core.fake_redis import FakeRedis

        return FakeRedis()
    return redis.Redis.from_url(settings.redis_url, decode_responses=True)
