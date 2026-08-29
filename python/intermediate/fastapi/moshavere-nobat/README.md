# نوبت مشاوره

ثبت مشاور و نوبت جلسه. دو نوبت هم‌زمان برای یک مشاور پذیرفته نمی‌شود.

## نمای کلی

این سرویس برای بازار ایران طراحی شده است: نام‌ها به فارسی، مبالغ به **ریال**، و پیام خطای API به فارسی برمی‌گردد.
تست‌ها با SQLite درون‌حافظه اجرا می‌شوند و به داکر نیاز ندارند. برای اجرای واقعی از PostgreSQL استفاده کنید.

## امکانات

- مشاور با رشته و حق‌جلسه به ریال
- نوبت با بازهٔ زمانی
- رد تداخل
- لغو نوبت

## معماری

```
کلاینت → FastAPI (8707) → PostgreSQL (5857)
```

## پشتهٔ فناوری

- پایتون ۳٫۱۱+، FastAPI، SQLAlchemy ۲
- PostgreSQL ۱۶
- pytest و Docker Compose

## ساختار پوشه

```
moshavere-nobat/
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
| `DATABASE_URL` | `postgresql+psycopg://moshavere_nobat:moshavere_nobat@localhost:5857/moshavere_nobat` | نشانی SQLAlchemy |

## اجرای محلی

```bash
docker compose up -d db
uvicorn app.main:app --reload --port 8707
```

مستندات تعاملی: `http://127.0.0.1:8707/docs`

## داکر

```bash
docker compose up --build
```

API روی `http://127.0.0.1:8707` و Postgres روی `localhost:5857`.

## API

| روش | مسیر | توضیح |
|-----|------|-------|
| GET | `/health` | سلامت سرویس |
| POST | `/api/v1/moshaverha` | ثبت مشاور |
| GET | `/api/v1/moshaverha` | فهرست |
| POST | `/api/v1/nobatha` | ثبت نوبت |
| GET | `/api/v1/nobatha` | فهرست نوبت‌ها |
| DELETE | `/api/v1/nobatha/{id}` | لغو |

## تست

```bash
pytest
```

تست‌ها SQLite را به کار می‌گیرند؛ داکر لازم نیست.

## بهبودهای بعدی

- احراز هویت پیامکی
- گزارش‌های حسابداری/عملیاتی گسترده‌تر
