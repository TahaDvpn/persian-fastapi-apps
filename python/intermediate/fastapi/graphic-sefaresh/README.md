# گرافیک سفارش (graphic-sefaresh)

بسته طراحی با قیمت و مهلت روز، ثبت سفارش روی بسته، و پیشبرد وضعیت: ثبت، در طراحی، تحویل.

## معماری

```
Client → FastAPI
         ├─ Postgres (بسته و سفارش)
         └─ Redis (فهرست بسته‌ها)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8728 |
| Postgres| 5928 |
| Redis   | 6828 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8728
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/baste` | ثبت بسته طراحی |
| GET | `/api/v1/baste` | فهرست بسته‌ها (کش Redis) |
| POST | `/api/v1/sefaresh` | ثبت سفارش |
| POST | `/api/v1/sefaresh/{id}/vaziat` | تغییر وضعیت |
| GET | `/api/v1/sefaresh` | فهرست سفارش‌ها |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
