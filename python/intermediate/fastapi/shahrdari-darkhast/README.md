# شهرداری درخواست (shahrdari-darkhast)

ثبت درخواست شهروندی (آسفالت، چراغ، فاضلاب، پارک) و پیشبرد وضعیت به ترتیب: ثبت، بررسی، انجام یا رد.

## معماری

```
Client → FastAPI
         ├─ Postgres (درخواست شهروند)
         └─ Redis (آمار باز به تفکیک نوع)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8722 |
| Postgres| 5922 |
| Redis   | 6822 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8722
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/darkhast` | ثبت درخواست جدید |
| GET | `/api/v1/darkhast` | فهرست درخواست‌ها |
| POST | `/api/v1/darkhast/{id}/pishraft` | پیشبرد وضعیت |
| GET | `/api/v1/amar` | آمار باز (کش Redis) |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
