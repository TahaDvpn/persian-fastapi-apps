# رزرو سالن

رزرو نوبت آرایشگاه و سالن زیبایی. نوبت‌های هم‌زمان روی یک صندلی رد می‌شوند.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها به فارسی، مبالغ به **ریال**، و پیام خطای API به فارسی برمی‌گردد.
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- ثبت سالن با تعداد صندلی در یک شهر
- خدمات با مدت به دقیقه و قیمت به ریال
- ثبت نوبت بدون تداخل زمانی
- لغو نوبت

## معماری

```
کلاینت → FastAPI (8702) → PostgreSQL (5852)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
rezerv-salon/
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
| `DATABASE_URL` | `postgresql+psycopg://rezerv_salon:rezerv_salon@localhost:5852/rezerv_salon` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8702
```

مستندات تعاملی: `http://127.0.0.1:8702/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8702` و Postgres روی `localhost:5852`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/salonha` | ساخت سالن |
| GET | `/api/v1/salonha` | فهرست سالن‌ها |
| POST | `/api/v1/salonha/{salon_id}/khadamat` | افزودن خدمت |
| GET | `/api/v1/salonha/{salon_id}/khadamat` | خدمات سالن |
| POST | `/api/v1/nobatha` | ثبت نوبت |
| GET | `/api/v1/nobatha` | فهرست نوبت‌ها |
| DELETE | `/api/v1/nobatha/{nobat_id}` | لغو نوبت |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
