# نمرهٔ مدرسه

ثبت دانش‌آموز، درس و نمره از ۰ تا ۲۰. کارنامه میانگین وزنی را برمی‌گرداند.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها و پیام خطای API به فارسی است، شناسه‌های کد فینگلیش است (`danesh_amuz`, `nomre`, `zarib`)، و نمره‌ها از ۰ تا ۲۰ هستند نه مبلغ.
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- دانش‌آموز با شماره دانش‌آموزی یکتا
- درس با ضریب
- نمره در مقیاس ایرانی ۰ تا ۲۰
- کارنامه و میانگین

## معماری

```
کلاینت → FastAPI (8708) → PostgreSQL (5858)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
madrese-nomre/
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
| `DATABASE_URL` | `postgresql+psycopg://madrese_nomre:madrese_nomre@localhost:5858/madrese_nomre` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8708
```

مستندات تعاملی: `http://127.0.0.1:8708/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8708` و Postgres روی `localhost:5858`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/danesh_amuzha` | ثبت دانش‌آموز |
| GET | `/api/v1/danesh_amuzha` | فهرست |
| POST | `/api/v1/dars_ha` | ثبت درس |
| GET | `/api/v1/dars_ha` | فهرست درس‌ها |
| POST | `/api/v1/nomreha` | ثبت نمره |
| GET | `/api/v1/danesh_amuzha/{id}/karnama` | کارنامه |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
