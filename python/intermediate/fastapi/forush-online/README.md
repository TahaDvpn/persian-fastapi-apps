# فروش آنلاین (forush-online)

کاتالوگ محصول، سفارش با کسر موجودی، لغو که موجودی را برمی‌گرداند. محصول ناموجود سفارش نمی‌گیرد.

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
| API     | 8718 |
| Postgres| 5918 |
| Redis   | 6818 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8718
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/mahsulha` | ثبت محصول |
| POST | `/api/v1/sefarshha` | ثبت سفارش |
| POST | `/api/v1/sefarshha/{id}/laghv` | لغو سفارش |
| GET | `/api/v1/mahsulha/{id}/mojudi` | موجودی (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
