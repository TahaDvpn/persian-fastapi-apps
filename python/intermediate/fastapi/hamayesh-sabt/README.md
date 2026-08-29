# همایش ثبت (hamayesh-sabt)

همایش با ظرفیت و قیمت، ثبت‌نام با کد ملی یکتا، بلیت عادی یا VIP. VIP حداکثر ۱۰ درصد ظرفیت است.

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
| API     | 8720 |
| Postgres| 5920 |
| Redis   | 6820 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8720
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/hamayeshha` | ایجاد همایش |
| POST | `/api/v1/hamayeshha/{id}/baste` | بستن ثبت‌نام |
| POST | `/api/v1/sabtha` | ثبت‌نام |
| GET | `/api/v1/hamayeshha/{id}/mande` | ظرفیت باقی (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
