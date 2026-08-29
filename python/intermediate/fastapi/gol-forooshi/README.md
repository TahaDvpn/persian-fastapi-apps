# گل‌فروشی (gol-forooshi)

ثبت گل با موجودی، سفارش با جلوگیری از فروش بیش از موجودی، و برگرداندن موجودی هنگام لغو. موجودی هر گل در Redis کش می‌شود.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (گل، سفارش)
         └─ Redis (کش موجودی)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8733 |
| Postgres | 5933 |
| Redis | 6833 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8733
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/gol` | ثبت گل |
| GET | `/api/v1/gol` | فهرست گل‌ها |
| GET | `/api/v1/gol/{id}/mojoodi` | موجودی (کش) |
| POST | `/api/v1/sefaresh` | سفارش گل |
| POST | `/api/v1/sefaresh/{id}/laghv` | لغو و برگشت موجودی |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
