# ترجمه سفارش (tarjome-sefaresh)

ثبت سفارش ترجمه با زبان مبدأ/مقصد و تعداد کلمه، محاسبه قیمت، و پیشبرد وضعیت: ثبت، ترجمه، تحویل.

## معماری

```
Client → FastAPI
         ├─ Postgres (سفارش ترجمه)
         └─ Redis (پیشنهاد قیمت)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8727 |
| Postgres| 5927 |
| Redis   | 6827 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8727
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| GET | `/api/v1/pishnahad-gheymat` | پیشنهاد قیمت (کش Redis) |
| POST | `/api/v1/sefaresh` | ثبت سفارش |
| GET | `/api/v1/sefaresh` | فهرست سفارش‌ها |
| POST | `/api/v1/sefaresh/{id}/vaziat` | تغییر وضعیت |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
