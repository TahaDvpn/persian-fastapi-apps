# تعمیر موبایل (mobile-repair)

تیکت تعمیر گوشی با سریال یکتا در تیکت باز و گردش وضعیت: درخواست → تشخیص → در تعمیر → تحویل. قیمت تخمینی هنگام تشخیص ثبت می‌شود. تعداد تیکت باز در Redis کش می‌شود.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (تیکت تعمیر)
         └─ Redis (کش تیکت‌های باز)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8736 |
| Postgres | 5936 |
| Redis | 6836 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8736
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/ticket` | ثبت درخواست |
| GET | `/api/v1/ticket` | فهرست |
| POST | `/api/v1/ticket/{id}/tashkhis` | تشخیص و قیمت |
| POST | `/api/v1/ticket/{id}/tamir` | شروع تعمیر |
| POST | `/api/v1/ticket/{id}/tahvil` | تحویل |
| GET | `/api/v1/baz` | تعداد باز (کش) |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
