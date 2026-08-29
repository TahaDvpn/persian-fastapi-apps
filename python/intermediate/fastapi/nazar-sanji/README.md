# نظرسنجی

ساخت پرسشنامه، افزودن سؤال و جمع‌آوری نظر. پرسشنامهٔ بسته‌شده پاسخ جدید نمی‌پذیرد.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها و پیام خطای API به فارسی است و شناسه‌های کد فینگلیش است (`porseshname`, `soal`, `vaziat`).
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- ساخت پرسشنامه با عنوان فارسی
- سؤال چندگزینه‌ای یا متنی
- ثبت پاسخ به نام کاربر
- بستن پرسشنامه و مشاهدهٔ نتیجه

## معماری

```
کلاینت → FastAPI (8703) → PostgreSQL (5853)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
nazar-sanji/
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
| `DATABASE_URL` | `postgresql+psycopg://nazar_sanji:nazar_sanji@localhost:5853/nazar_sanji` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8703
```

مستندات تعاملی: `http://127.0.0.1:8703/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8703` و Postgres روی `localhost:5853`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/porseshnameha` | ساخت پرسشنامه |
| GET | `/api/v1/porseshnameha` | فهرست |
| POST | `/api/v1/porseshnameha/{id}/soalha` | افزودن سؤال |
| GET | `/api/v1/porseshnameha/{id}/soalha` | سؤالات |
| POST | `/api/v1/porseshnameha/{id}/pasokhha` | ثبت پاسخ |
| GET | `/api/v1/porseshnameha/{id}/natije` | نتیجه |
| POST | `/api/v1/porseshnameha/{id}/payan` | بستن پرسشنامه |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
