# تور مسافرتی (travel-tour)

تعریف تور با ظرفیت و قیمت، ثبت‌نام مسافر، و لیست انتظار وقتی ظرفیت پر است.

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
| API     | 8712 |
| Postgres| 5912 |
| Redis   | 6812 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8712
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/tourha` | ایجاد تور |
| GET | `/api/v1/tourha` | فهرست تورها |
| POST | `/api/v1/sabtenamha` | ثبت‌نام |
| GET | `/api/v1/tourha/{id}/zarfiat` | ظرفیت باقی‌مانده (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
