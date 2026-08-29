# خدمات ساختمان (khadamat-sakhteman)

ثبت ساختمان و تیکت خدمات. وضعیت فقط به جلو می‌رود: جدید → در حال انجام → تمام.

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
| API     | 8714 |
| Postgres| 5914 |
| Redis   | 6814 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8714
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/sakhtemanha` | ثبت ساختمان |
| POST | `/api/v1/ticketha` | ثبت تیکت |
| POST | `/api/v1/ticketha/{id}/vaziat` | تغییر وضعیت |
| GET | `/api/v1/amar/baz` | تیکت‌های باز (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
