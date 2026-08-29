# آگهی دیوار

ثبت آگهی طبقه‌بندی‌شده مثل دیوار. فیلتر شهر، و علامت‌زدن «فروش رفته».

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها به فارسی، مبالغ به **ریال**، و پیام خطای API به فارسی برمی‌گردد.
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- دستهٔ آگهی (کالا، املاک، شغل)
- آگهی با قیمت ریال و شهر
- فیلتر بر اساس شهر
- تغییر وضعیت به فروش‌رفته

## معماری

```
کلاینت → FastAPI (8706) → PostgreSQL (5856)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
agahi-divar/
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
| `DATABASE_URL` | `postgresql+psycopg://agahi_divar:agahi_divar@localhost:5856/agahi_divar` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8706
```

مستندات تعاملی: `http://127.0.0.1:8706/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8706` و Postgres روی `localhost:5856`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/dasteha` | ساخت دسته |
| GET | `/api/v1/dasteha` | فهرست دسته‌ها |
| POST | `/api/v1/agahiha` | ثبت آگهی |
| GET | `/api/v1/agahiha` | فهرست / فیلتر شهر |
| GET | `/api/v1/agahiha/{id}` | جزئیات |
| POST | `/api/v1/agahiha/{id}/forush` | فروش‌رفته |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
