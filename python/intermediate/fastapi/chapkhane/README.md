# چاپخانه (chapkhane)

سفارش چاپ با محاسبه قیمت از تعداد صفحه و نوع رنگ (رنگی / سیاه‌سفید). گردش وضعیت: ثبت → در چاپ → آماده. مجموع صفحات در صف در Redis کش می‌شود.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (کار چاپ)
         └─ Redis (کش صفحات در صف)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8738 |
| Postgres | 5938 |
| Redis | 6838 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8738
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/kar` | ثبت کار چاپ |
| GET | `/api/v1/kar` | فهرست |
| POST | `/api/v1/kar/{id}/shoro` | شروع چاپ |
| POST | `/api/v1/kar/{id}/amade` | آماده تحویل |
| GET | `/api/v1/saf` | صفحات در صف (کش) |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
