from __future__ import annotations

import json
from datetime import date, datetime, timedelta, timezone
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Nobat, Pezeshk


def _aware(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value


def overlaps(a0: datetime, a1: datetime, b0: datetime, b1: datetime) -> bool:
    return a0 < b1 and a1 > b0


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any, pezeshk_id: int, day: str) -> None:
    redis.delete(f"nobat:barname:{pezeshk_id}:{day}")


def create_pezeshk(db: Session, nam: str, takhasos: str) -> Pezeshk:
    row = Pezeshk(nam=nam, takhasos=takhasos)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_pezeshk(db: Session) -> list[Pezeshk]:
    return list(db.scalars(select(Pezeshk).order_by(Pezeshk.id)).all())


def create_nobat(db: Session, redis: Any, settings, pezeshk_id: int, nam_bimar: str, starts_at: datetime, ends_at: datetime) -> Nobat:
    starts_at = _aware(starts_at)
    ends_at = _aware(ends_at)
    if ends_at <= starts_at:
        raise HTTPException(status_code=422, detail="پایان نوبت باید بعد از شروع باشد")
    pezeshk = db.get(Pezeshk, pezeshk_id)
    if not pezeshk:
        raise HTTPException(status_code=404, detail="پزشک پیدا نشد")
    buffer = timedelta(minutes=settings.buffer_minutes)
    window0, window1 = starts_at - buffer, ends_at + buffer
    for other in db.scalars(select(Nobat).where(Nobat.pezeshk_id == pezeshk_id, Nobat.vaziat == "sabt")).all():
        if overlaps(window0, window1, _aware(other.starts_at), _aware(other.ends_at)):
            raise HTTPException(status_code=409, detail="این بازه با نوبت دیگری هم‌پوشانی دارد")
    row = Nobat(pezeshk_id=pezeshk_id, nam_bimar=nam_bimar, starts_at=starts_at, ends_at=ends_at, vaziat="sabt")
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis, pezeshk_id, starts_at.date().isoformat())
    return row


def cancel_nobat(db: Session, redis: Any, nobat_id: int) -> None:
    row = db.get(Nobat, nobat_id)
    if not row:
        raise HTTPException(status_code=404, detail="نوبت پیدا نشد")
    if row.vaziat != "sabt":
        raise HTTPException(status_code=409, detail="فقط نوبت ثبت‌شده قابل لغو است")
    day = _aware(row.starts_at).date().isoformat()
    pezeshk_id = row.pezeshk_id
    db.delete(row)
    db.commit()
    _bust(redis, pezeshk_id, day)


def barname(db: Session, redis: Any, settings, pezeshk_id: int, on_date: date) -> dict:
    pezeshk = db.get(Pezeshk, pezeshk_id)
    if not pezeshk:
        raise HTTPException(status_code=404, detail="پزشک پیدا نشد")
    key = f"nobat:barname:{pezeshk_id}:{on_date.isoformat()}"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    start = datetime.combine(on_date, datetime.min.time()).replace(tzinfo=timezone.utc)
    end = start + timedelta(days=1)
    rows = [
        n
        for n in db.scalars(select(Nobat).where(Nobat.pezeshk_id == pezeshk_id, Nobat.vaziat == "sabt")).all()
        if overlaps(_aware(n.starts_at), _aware(n.ends_at), start, end)
    ]
    payload = {
        "pezeshk_id": pezeshk_id,
        "tarikh": on_date.isoformat(),
        "nobatha": [
            {
                "id": n.id,
                "nam_bimar": n.nam_bimar,
                "starts_at": _aware(n.starts_at).isoformat(),
                "ends_at": _aware(n.ends_at).isoformat(),
            }
            for n in rows
        ],
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload
