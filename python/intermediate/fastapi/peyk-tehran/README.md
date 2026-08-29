# پیک تهران (peyk-tehran)

ماموریت پیک فقط بین محله‌های مجاز تهران. مبدأ و مقصد نباید یکی باشند. ظرفیت ماموریت‌های باز محدود است. گردش وضعیت: ثبت → در راه → تحویل‌شده.

## معماری

```
کلاینت → FastAPI
         ├─ Postgres (ماموریت پیک)
         └─ Redis (کش ماموریت‌های فعال)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|--------|-------------|
| API | 8739 |
| Postgres | 5939 |
| Redis | 6839 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8739
```

## رابط برنامه‌نویسی

| متد | مسیر | توضیح |
|------|------|--------|
| POST | `/api/v1/kar` | ثبت ماموریت |
| GET | `/api/v1/kar` | فهرست |
| POST | `/api/v1/kar/{id}/shoro` | پیک حرکت کرد |
| POST | `/api/v1/kar/{id}/tahvil` | تحویل |
| GET | `/api/v1/faal` | ماموریت‌های فعال (کش) |
| GET | `/health` | سلامت سرویس |

## تست

```bash
pytest
```
