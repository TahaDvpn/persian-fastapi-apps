# کلینیک حیوانات (pet-clinic)

ثبت حیوان خانگی و نوبت ویزیت. برای یک حیوان، نوبت‌ها نباید همپوشانی داشته باشند (پنجره ۳۰ دقیقه‌ای). ویزیت بعدی در Redis کش می‌شود.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (حیوان، ویزیت)
         └─ Redis (کش ویزیت بعدی)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8734 |
| Postgres | 5934 |
| Redis | 6834 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8734
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/heyvan` | ثبت حیوان |
| GET | `/api/v1/heyvan` | فهرست |
| POST | `/api/v1/vizite` | نوبت ویزیت |
| POST | `/api/v1/vizite/{id}/anjam` | اتمام ویزیت |
| GET | `/api/v1/heyvan/{id}/badi` | ویزیت بعدی (کش) |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
