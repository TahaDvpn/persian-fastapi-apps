# قرارداد اجاره (gharardad-ejare)

ثبت ملک و قرارداد اجاره. قراردادهای هم‌پوشان روی یک ملک رد می‌شوند. پایان قرارداد ملک را خالی می‌کند.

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
| API     | 8716 |
| Postgres| 5916 |
| Redis   | 6816 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8716
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/melkha` | ثبت ملک |
| POST | `/api/v1/gharardadha` | ثبت قرارداد |
| POST | `/api/v1/gharardadha/{id}/payan` | پایان قرارداد |
| GET | `/api/v1/amar/faal` | قرارداد فعال (کش) |
| GET | `/health` | سلامت سرویس |

شناسه‌ها فینگلیش هستند (`nam`, `shomare`, `vaziat`, `gheymat`). پیام‌های خطا فارسی‌اند.

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ داکر لازم نیست.
