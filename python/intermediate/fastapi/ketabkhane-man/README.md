# کتابخانهٔ من

ثبت کتاب و عضو، امانت دادن نسخه و بازگشت. اگر نسخه‌ای آزاد نباشد امانت رد می‌شود.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها و پیام خطای API به فارسی است و شناسه‌های کد فینگلیش است (`ketab`, `ozv`, `shabak`, `amanat`).
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- ثبت کتاب با شابک و تعداد نسخه
- عضویت با شماره عضویت یکتا
- امانت فقط در صورت موجودی
- بازگشت کتاب و آزاد شدن نسخه

## معماری

```
کلاینت → FastAPI (8704) → PostgreSQL (5854)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
ketabkhane-man/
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
| `DATABASE_URL` | `postgresql+psycopg://ketabkhane_man:ketabkhane_man@localhost:5854/ketabkhane_man` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8704
```

مستندات تعاملی: `http://127.0.0.1:8704/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8704` و Postgres روی `localhost:5854`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/ketabha` | ثبت کتاب |
| GET | `/api/v1/ketabha` | فهرست کتاب‌ها |
| POST | `/api/v1/ozvha` | ثبت عضو |
| GET | `/api/v1/ozvha` | فهرست اعضا |
| POST | `/api/v1/amanatha` | امانت |
| POST | `/api/v1/amanatha/{id}/bazgasht` | بازگشت |
| GET | `/api/v1/amanatha` | فهرست امانت‌ها |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
