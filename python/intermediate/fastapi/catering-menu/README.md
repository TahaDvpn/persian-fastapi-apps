# منوی کترینگ (catering-menu)

بسته‌های پذیرایی با حداقل/حداکثر نفر و سفارش. مبلغ کل از قیمت هر نفر ضرب در تعداد محاسبه می‌شود. فهرست بسته‌های فعال در Redis کش می‌شود.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (بسته، سفارش)
         └─ Redis (کش منوی فعال)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8732 |
| Postgres | 5932 |
| Redis | 6832 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8732
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/baste` | ثبت بسته پذیرایی |
| GET | `/api/v1/baste` | فهرست بسته‌ها (کش) |
| POST | `/api/v1/sefaresh` | ثبت سفارش |
| GET | `/api/v1/sefaresh` | فهرست سفارش‌ها |
| POST | `/api/v1/sefaresh/{id}/laghv` | لغو سفارش ثبت‌شده |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
