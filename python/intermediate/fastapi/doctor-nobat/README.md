# دکتر نوبت (doctor-nobat)

ثبت پزشک، گرفتن نوبت بدون همپوشانی زمانی (با بافر)، لغو نوبت و مشاهده برنامه روز با کش Redis.

## معماری

```
Client → FastAPI
         ├─ Postgres (پزشک و نوبت)
         └─ Redis (برنامه روزانه پزشک)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8724 |
| Postgres| 5924 |
| Redis   | 6824 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8724
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/pezeshk` | ثبت پزشک |
| GET | `/api/v1/pezeshk` | فهرست پزشکان |
| POST | `/api/v1/nobat` | گرفتن نوبت |
| DELETE | `/api/v1/nobat/{id}` | لغو نوبت |
| GET | `/api/v1/pezeshk/{id}/barname` | برنامه روز (کش Redis) |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
