# برنامه‌ریز عروسی (wedding-planner)

چک‌لیست کارهای عروسی: ثبت جشن، افزودن کار با **ترتیب**، و تکمیل فقط به همان ترتیب. تعداد کارهای مانده در Redis کش می‌شود.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (عروسی، کار چک‌لیست)
         └─ Redis (کش تعداد کارهای مانده)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8731 |
| Postgres | 5931 |
| Redis | 6831 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8731
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/aroosi` | ثبت عروسی |
| GET | `/api/v1/aroosi` | فهرست عروسی‌ها |
| POST | `/api/v1/aroosi/{id}/kar` | افزودن کار به چک‌لیست |
| GET | `/api/v1/aroosi/{id}/kar` | فهرست کارها |
| POST | `/api/v1/kar/{id}/anjam` | تکمیل کار (فقط به ترتیب) |
| GET | `/api/v1/aroosi/{id}/mande` | کارهای مانده (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها به فینگلیش‌اند (`nam_aroos`, `vaziat`, `tartib`). پیام خطا فارسی است.

## تست

```bash
pytest
```

از SQLite و FakeRedis استفاده می‌شود؛ برای تست به Docker نیاز نیست.
