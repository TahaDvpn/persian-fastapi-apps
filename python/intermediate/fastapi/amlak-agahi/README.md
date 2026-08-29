# آگهی املاک (amlak-agahi)

ثبت آگهی فروش یا اجاره با متراژ و قیمت مثبت. عنوان آگهی فعال نباید تکراری باشد. جستجو بر اساس محله با کش Redis. فروش آگهی فعال را به فروخته‌شده تبدیل می‌کند.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (آگهی املاک)
         └─ Redis (کش جستجوی محله)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8740 |
| Postgres | 5940 |
| Redis | 6840 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8740
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/agahi` | ثبت آگهی |
| GET | `/api/v1/agahi` | فهرست |
| GET | `/api/v1/agahi/mahalle/{nam}` | جستجوی محله (کش) |
| POST | `/api/v1/agahi/{id}/forush` | علامت فروخته‌شده |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
