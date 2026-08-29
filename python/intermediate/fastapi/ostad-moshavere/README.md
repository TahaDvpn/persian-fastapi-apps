# استاد مشاوره (ostad-moshavere)

تعریف استاد و بازه مشاوره، رزرو دانشجو تا سقف ظرفیت، جلوگیری از همپوشانی بازه برای یک استاد.

## معماری

```
Client → FastAPI
         ├─ Postgres (استاد، بازه و رزرو)
         └─ Redis (صندلی باقی‌مانده بازه)
```

## پشته

- FastAPI، SQLAlchemy 2، PostgreSQL 16، Redis 7، Docker Compose، pytest

## پورت‌ها (Compose)

| سرویس | پورت میزبان |
|---------|-----------|
| API     | 8726 |
| Postgres| 5926 |
| Redis   | 6826 |

## راه‌اندازی

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp .env.example .env
docker compose up -d db redis
uvicorn app.main:app --reload --port 8726
```

## API

| متد | مسیر | توضیح |
|--------|------|-------------|
| POST | `/api/v1/ostad` | ثبت استاد |
| POST | `/api/v1/slot` | ثبت بازه مشاوره |
| POST | `/api/v1/slot/{id}/rezerv` | رزرو دانشجو |
| GET | `/api/v1/slot/{id}` | جزئیات بازه (کش Redis) |
| DELETE | `/api/v1/rezerv/{id}` | لغو رزرو |
| GET | `/health` | زنده بودن سرویس |

## تست

```bash
pytest
```

تست‌ها از SQLite و FakeRedis درون‌حافظه استفاده می‌کنند؛ برای اجرای تست به Docker نیاز نیست.
