# بلیت سینما (ticket-cinema)

سانس فیلم با ظرفیت و قیمت، رزرو صندلی یکتا، لغو که صندلی را آزاد می‌کند.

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
| API     | 8719 |
| Postgres| 5919 |
| Redis   | 6819 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8719
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/sansha` | ثبت سانس |
| POST | `/api/v1/bilitha` | رزرو بلیت |
| POST | `/api/v1/bilitha/{id}/laghv` | لغو بلیت |
| GET | `/api/v1/sansha/{id}/mande` | صندلی باقی‌مانده (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
