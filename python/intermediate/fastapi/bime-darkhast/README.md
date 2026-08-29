# بیمه درخواست (bime-darkhast)

بیمه‌نامه با سقف پوشش، ثبت خسارت، تأیید یا رد. خسارت بالاتر از سقف یا روی بیمه‌نامه لغو رد می‌شود.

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
| API     | 8715 |
| Postgres| 5915 |
| Redis   | 6815 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8715
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/bimeha` | ثبت بیمه‌نامه |
| POST | `/api/v1/bimeha/{id}/laghv` | لغو بیمه‌نامه |
| POST | `/api/v1/darkhastha` | ثبت خسارت |
| POST | `/api/v1/darkhastha/{id}/tasvib` | تأیید |
| GET | `/api/v1/amar/montazer` | خسارت در انتظار (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
