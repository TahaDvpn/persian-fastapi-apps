# باشگاه ورزشی (varzesh-club)

ثبت عضو باشگاه، اشتراک ماهانه/سالانه، و ثبت حضور. ورود فقط با اشتراک فعال و تاریخ‌دار مجاز است.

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
| API     | 8711 |
| Postgres| 5911 |
| Redis   | 6811 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8711
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/ozvha` | ثبت عضو |
| GET | `/api/v1/ozvha` | فهرست اعضا |
| POST | `/api/v1/eshterakha` | خرید اشتراک |
| POST | `/api/v1/hozurha` | ثبت حضور |
| GET | `/api/v1/amar/faal` | تعداد اشتراک فعال (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
