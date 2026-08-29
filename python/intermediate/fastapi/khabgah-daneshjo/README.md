# خوابگاه دانشجو (khabgah-daneshjo)

تعریف اتاق با ظرفیت و جنسیت، تخصیص دانشجو با تطبیق جنسیت و سقف ظرفیت، آزادسازی تخت.

## معماری

```
Client → FastAPI
         ├─ Postgres (اتاق و تخصیص)
         └─ Redis (اشغال اتاق)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8725 |
| Postgres| 5925 |
| Redis   | 6825 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8725
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/otagh` | ثبت اتاق |
| GET | `/api/v1/otagh` | فهرست اتاق‌ها |
| POST | `/api/v1/takhsis` | تخصیص دانشجو |
| DELETE | `/api/v1/takhsis/{id}` | آزادسازی تخت |
| GET | `/api/v1/otagh/{id}/eshghal` | وضعیت اشغال (کش Redis) |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
