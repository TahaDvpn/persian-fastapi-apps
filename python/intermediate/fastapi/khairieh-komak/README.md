# خیریه کمک (khairieh-komak)

ثبت کمپین نیکوکاری، دریافت کمک مالی با سقف هدف، و بستن کمپین وقتی جمع کمک‌ها به هدف برسد.

## معماری

```
Client → FastAPI
         ├─ Postgres (کمپین و کمک‌ها)
         └─ Redis (خلاصه جمع کمک هر کمپین)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8721 |
| Postgres| 5921 |
| Redis   | 6821 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8721
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/campaigns` | ثبت کمپین جدید |
| GET | `/api/v1/campaigns` | فهرست کمپین‌ها |
| POST | `/api/v1/campaigns/{id}/komak` | ثبت کمک مالی |
| GET | `/api/v1/campaigns/{id}/kholase` | خلاصه جمع کمک (کش Redis) |
| POST | `/api/v1/campaigns/{id}/bastan` | بستن دستی کمپین |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
