"""Minimal Redis stand-in for unit tests (no network)."""
from __future__ import annotations

import time
from typing import Any


class FakeRedis:
    def __init__(self) -> None:
        self._kv: dict[str, Any] = {}
        self._expiry: dict[str, float] = {}
        self._lists: dict[str, list[str]] = {}

    def _alive(self, key: str) -> bool:
        exp = self._expiry.get(key)
        if exp is not None and time.time() > exp:
            self._kv.pop(key, None)
            self._expiry.pop(key, None)
            self._lists.pop(key, None)
            return False
        return True

    def get(self, key: str) -> bytes | None:
        if not self._alive(key):
            return None
        val = self._kv.get(key)
        if val is None:
            return None
        if isinstance(val, bytes):
            return val
        return str(val).encode()

    def set(self, key: str, value: Any, ex: int | None = None, nx: bool = False) -> bool | None:
        if nx and self.get(key) is not None:
            return None
        self._kv[key] = value if isinstance(value, (bytes, str, int)) else str(value)
        if ex is not None:
            self._expiry[key] = time.time() + ex
        elif key in self._expiry:
            del self._expiry[key]
        return True

    def setex(self, key: str, time_sec: int, value: Any) -> bool:
        return bool(self.set(key, value, ex=time_sec))

    def delete(self, *keys: str) -> int:
        n = 0
        for key in keys:
            if key in self._kv or key in self._lists:
                self._kv.pop(key, None)
                self._lists.pop(key, None)
                self._expiry.pop(key, None)
                n += 1
        return n

    def exists(self, key: str) -> int:
        return 1 if self.get(key) is not None or (self._alive(key) and key in self._lists) else 0

    def incr(self, key: str) -> int:
        raw = self.get(key)
        val = int(raw.decode() if raw else 0) + 1
        self._kv[key] = str(val)
        return val

    def expire(self, key: str, seconds: int) -> bool:
        if self.get(key) is None and key not in self._lists:
            return False
        self._expiry[key] = time.time() + seconds
        return True

    def ttl(self, key: str) -> int:
        if not self._alive(key):
            return -2
        exp = self._expiry.get(key)
        if exp is None:
            return -1
        return max(0, int(exp - time.time()))

    def lpush(self, key: str, *values: str) -> int:
        lst = self._lists.setdefault(key, [])
        for v in values:
            lst.insert(0, v if isinstance(v, str) else str(v))
        return len(lst)

    def rpush(self, key: str, *values: str) -> int:
        lst = self._lists.setdefault(key, [])
        for v in values:
            lst.append(v if isinstance(v, str) else str(v))
        return len(lst)

    def rpop(self, key: str) -> str | None:
        lst = self._lists.get(key)
        if not lst:
            return None
        return lst.pop()

    def lrange(self, key: str, start: int, end: int) -> list[str]:
        lst = self._lists.get(key, [])
        if end == -1:
            end = len(lst) - 1
        return lst[start : end + 1]

    def ltrim(self, key: str, start: int, end: int) -> bool:
        lst = self._lists.get(key, [])
        if end == -1:
            end = len(lst) - 1
        self._lists[key] = lst[start : end + 1]
        return True

    def llen(self, key: str) -> int:
        return len(self._lists.get(key, []))

    def ping(self) -> bool:
        return True

    def flushdb(self) -> bool:
        self._kv.clear()
        self._expiry.clear()
        self._lists.clear()
        return True
