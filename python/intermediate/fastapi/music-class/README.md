# کلاس موسیقی (music-class)

تعریف کلاس ساز با ظرفیت، ثبت‌نام هنرجو؛ اگر ظرفیت پر باشد وارد لیست انتظار می‌شود و با لغو، نفر اول لیست ارتقا می‌یابد.

## معماری

```
Client → FastAPI
         ├─ Postgres (کلاس و ثبت‌نام)
         └─ Redis (شمارش ثبت‌نام کلاس)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8729 |
| Postgres| 5929 |
| Redis   | 6829 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8729
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/kelas` | ثبت کلاس |
| GET | `/api/v1/kelas` | فهرست کلاس‌ها |
| POST | `/api/v1/kelas/{id}/sabtenam` | ثبت‌نام یا لیست انتظار |
| DELETE | `/api/v1/sabtenam/{id}` | لغو ثبت‌نام و ارتقای لیست انتظار |
| GET | `/api/v1/kelas/{id}` | جزئیات کلاس (کش Redis) |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
