# حساب‌یار

دفتر کل ساده برای تعریف حساب و ثبت سند حسابداری دوطرفه. جمع بدهکار و بستانکار هر سند باید برابر باشد.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها به فارسی، مبالغ به **ریال**، و پیام خطای API به فارسی برمی‌گردد.
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- تعریف حساب با کد یکتا و نوع (دارایی، بدهی، هزینه، درآمد)
- ثبت سند چندردیفه با مبلغ به ریال
- رد سند نامتراز
- ماندهٔ هر حساب از روی ردیف سندها

## معماری

```
کلاینت → FastAPI (8701) → PostgreSQL (5851)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
hesab-yar/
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
| `DATABASE_URL` | `postgresql+psycopg://hesab_yar:hesab_yar@localhost:5851/hesab_yar` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8701
```

مستندات تعاملی: `http://127.0.0.1:8701/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8701` و Postgres روی `localhost:5851`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/hesabha` | ساخت حساب |
| GET | `/api/v1/hesabha` | فهرست حساب‌ها |
| GET | `/api/v1/hesabha/{hesab_id}` | جزئیات حساب و مانده |
| POST | `/api/v1/sanadha` | ثبت سند |
| GET | `/api/v1/sanadha` | فهرست سندها |
| GET | `/api/v1/sanadha/{sanad_id}` | جزئیات سند و ردیف‌ها |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
