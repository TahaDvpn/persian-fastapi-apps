# کاریابی آگهی (kariyabi-agahi)

ثبت آگهی شغلی، ارسال درخواست، و بستن آگهی. درخواست تکراری با همان شماره تماس رد می‌شود.

## معماری

```
کلاینت → FastAPI
         ├─ PostgreSQL (داده‌های اصلی)
         └─ Redis (کش شمارنده‌ها)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8713 |
| Postgres| 5913 |
| Redis   | 6813 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8713
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/agahiha` | ثبت آگهی |
| GET | `/api/v1/agahiha` | فهرست آگهی |
| POST | `/api/v1/agahiha/{id}/baste` | بستن آگهی |
| POST | `/api/v1/darkhastha` | ارسال درخواست |
| GET | `/api/v1/amar/baz` | تعداد آگهی باز (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
