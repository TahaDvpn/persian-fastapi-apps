# سفارش رستوران

منوی غذا با موجودی، ثبت سفارش میز و جلو بردن وضعیت. موجودی هنگام سفارش کم می‌شود.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها به فارسی، مبالغ به **ریال**، و پیام خطای API به فارسی برمی‌گردد.
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- غذا با قیمت ریال و موجودی
- سفارش چندردیفه برای یک میز
- کاهش موجودی هنگام ثبت
- تغییر وضعیت فقط به جلو

## معماری

```
کلاینت → FastAPI (8710) → PostgreSQL (5860)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
restoran-sefaresh/
├── app/
│   ├── api/routes.py
│   ├── core/
│   ├── models.py
│   ├── schemas.py
│   ├── services.py
│   └── main.py
├── tests/
├── docs/rahnama.md
├── compose.yaml
├── Dockerfile
└── pyproject.toml
```

## نصب

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
```

## پیکربندی

| متغیر | پیش‌فرض | کاربرد |
|-------|---------|--------|
| `DATABASE_URL` | `postgresql+psycopg://restoran_sefaresh:restoran_sefaresh@localhost:5860/restoran_sefaresh` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8710
```

مستندات تعاملی: `http://127.0.0.1:8710/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8710` و Postgres روی `localhost:5860`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/ghazaha` | ثبت غذا |
| GET | `/api/v1/ghazaha` | منو |
| POST | `/api/v1/sefareshha` | ثبت سفارش |
| GET | `/api/v1/sefareshha` | فهرست سفارش‌ها |
| PATCH | `/api/v1/sefareshha/{id}/vaziat` | تغییر وضعیت |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
