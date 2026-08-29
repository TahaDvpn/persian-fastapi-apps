# کارواش (car-wash)

بلیت شست‌وشو با پلاک یکتا در صف باز، قیمت بر اساس نوع خدمت، و گردش وضعیت اجباری: ثبت‌شده → در حال شست‌وشو → تمیز شده. طول صف در Redis کش می‌شود.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (بلیت کارواش)
         └─ Redis (کش طول صف)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8735 |
| Postgres | 5935 |
| Redis | 6835 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8735
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/ticket` | صدور بلیت |
| GET | `/api/v1/ticket` | فهرست بلیت‌ها |
| POST | `/api/v1/ticket/{id}/shoro` | شروع شست‌وشو |
| POST | `/api/v1/ticket/{id}/payan` | پایان شست‌وشو |
| GET | `/api/v1/saf` | طول صف (کش) |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
