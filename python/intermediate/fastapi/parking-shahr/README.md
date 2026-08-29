# پارکینگ شهر (parking-shahr)

تعریف منطقه پارک، صدور بلیت ساعتی برای پلاک، جلوگیری از همپوشانی بلیت فعال، پرداخت و جریمه بلیت منقضی.

## معماری

```
Client → FastAPI
         ├─ Postgres (منطقه و بلیت)
         └─ Redis (وضعیت پلاک)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8723 |
| Postgres| 5923 |
| Redis   | 6823 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8723
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/mantaghe` | ثبت منطقه پارک |
| POST | `/api/v1/bilit` | صدور بلیت |
| POST | `/api/v1/bilit/{id}/pardakht` | پرداخت بلیت |
| GET | `/api/v1/bilit/check` | بررسی پلاک (کش Redis) |
| POST | `/api/v1/bilit/expire-stale` | جریمه بلیت‌های منقضی |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
