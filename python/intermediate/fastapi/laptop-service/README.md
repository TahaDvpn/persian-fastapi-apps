# تعمیر لپ‌تاپ (laptop-service)

تیکت سرویس لپ‌تاپ با سریال یکتا در تیکت باز. اگر دستگاه زیر گارانتی باشد هزینه باید صفر بماند. گردش وضعیت: پذیرش → تشخیص → تعمیر → آماده تحویل.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (تیکت لپ‌تاپ)
         └─ Redis (کش تیکت باز)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8737 |
| Postgres | 5937 |
| Redis | 6837 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8737
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/ticket` | پذیرش دستگاه |
| GET | `/api/v1/ticket` | فهرست |
| POST | `/api/v1/ticket/{id}/tashkhis` | تشخیص و قیمت |
| POST | `/api/v1/ticket/{id}/tamir` | شروع تعمیر |
| POST | `/api/v1/ticket/{id}/amade` | آماده تحویل |
| GET | `/api/v1/baz` | تعداد باز (کش) |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
