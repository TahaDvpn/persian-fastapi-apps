# داروخانه

ورود دارو در لات با تاریخ انقضا و فروش با کنترل موجودی. لات منقضی فروخته نمی‌شود.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها به فارسی، مبالغ به **ریال**، و پیام خطای API به فارسی برمی‌گردد.
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- ثبت دارو و قیمت ریال
- ورود موجودی با شماره بچ و انقضا
- فروش FIFO از لات‌های معتبر
- رد فروش بیش از موجودی

## معماری

```
کلاینت → FastAPI (8709) → PostgreSQL (5859)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
daru-khane/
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
| `DATABASE_URL` | `postgresql+psycopg://daru_khane:daru_khane@localhost:5859/daru_khane` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8709
```

مستندات تعاملی: `http://127.0.0.1:8709/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8709` و Postgres روی `localhost:5859`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/daruha` | ثبت دارو |
| GET | `/api/v1/daruha` | فهرست |
| POST | `/api/v1/daruha/{id}/vorud` | ورود موجودی |
| GET | `/api/v1/daruha/{id}/mojudi` | موجودی |
| POST | `/api/v1/forushha` | فروش |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
