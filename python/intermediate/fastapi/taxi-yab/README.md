# تاکسی‌یاب

مسافر سفر می‌سازد، رانندهٔ آزاد تخصیص می‌گیرد و در پایان کرایه به ریال ثبت می‌شود.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها به فارسی، مبالغ به **ریال**، و پیام خطای API به فارسی برمی‌گردد.
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- ثبت راننده با پلاک ایرانی
- درخواست سفر از مبدأ به مقصد
- تخصیص فقط رانندهٔ آزاد
- پایان سفر و آزاد شدن راننده

## معماری

```
کلاینت → FastAPI (8705) → PostgreSQL (5855)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
taxi-yab/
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
| `DATABASE_URL` | `postgresql+psycopg://taxi_yab:taxi_yab@localhost:5855/taxi_yab` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8705
```

مستندات تعاملی: `http://127.0.0.1:8705/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8705` و Postgres روی `localhost:5855`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/ranandeha` | ثبت راننده |
| GET | `/api/v1/ranandeha` | فهرست راننده‌ها |
| POST | `/api/v1/safarha` | درخواست سفر |
| GET | `/api/v1/safarha` | فهرست سفرها |
| POST | `/api/v1/safarha/{id}/ekhtesas` | تخصیص راننده |
| POST | `/api/v1/safarha/{id}/payan` | پایان سفر |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
