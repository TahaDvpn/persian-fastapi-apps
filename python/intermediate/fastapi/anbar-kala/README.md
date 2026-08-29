# انبار کالا (anbar-kala)

کالا با SKU یکتا، ورود و خروج موجودی. خروج بیش از موجودی رد می‌شود. لیست کسری در کش است.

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
| API     | 8717 |
| Postgres| 5917 |
| Redis   | 6817 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8717
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/kalaha` | ثبت کالا |
| POST | `/api/v1/harekatha` | ورود/خروج |
| GET | `/api/v1/kalaha/kasri` | کالاهای زیر حداقل (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
