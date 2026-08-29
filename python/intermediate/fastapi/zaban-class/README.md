# کلاس زبان (zaban-class)

کلاس زبان با سطح CEFR، ثبت‌نام فقط اگر سطح دانشجو با کلاس یکی باشد و ظرفیت خالی باشد.

## معماری

```
Client → FastAPI
         ├─ Postgres (کلاس و ثبت‌نام)
         └─ Redis (فهرست کلاس)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8730 |
| Postgres| 5930 |
| Redis   | 6830 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8730
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/kelas` | ثبت کلاس |
| GET | `/api/v1/kelas` | فهرست کلاس‌ها |
| POST | `/api/v1/kelas/{id}/sabtenam` | ثبت‌نام با تطبیق سطح |
| GET | `/api/v1/kelas/{id}/list` | لیست دانشجو (کش Redis) |
| DELETE | `/api/v1/sabtenam/{id}` | لغو ثبت‌نام |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
