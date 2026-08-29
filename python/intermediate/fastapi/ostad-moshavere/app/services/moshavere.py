from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.entities import Ostad, Rezerv, Slot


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


def _bust(redis: Any, slot_id: int) -> None:
    redis.delete(f"ostad:slot:{slot_id}")


def create_ostad(db: Session, nam: str, grooh_amoozeshi: str) -> Ostad:
    row = Ostad(nam=nam, grooh_amoozeshi=grooh_amoozeshi)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def create_slot(db: Session, ostad_id: int, starts_at: datetime, ends_at: datetime, zarfiat: int) -> Slot:
    starts_at = _aware(starts_at)
    ends_at = _aware(ends_at)
    if ends_at <= starts_at:
        raise HTTPException(status_code=422, detail="پایان بازه باید بعد از شروع باشد")
    ostad = db.get(Ostad, ostad_id)
    if not ostad:
        raise HTTPException(status_code=404, detail="استاد پیدا نشد")
    for other in db.scalars(select(Slot).where(Slot.ostad_id == ostad_id)).all():
        if overlaps(starts_at, ends_at, _aware(other.starts_at), _aware(other.ends_at)):
            raise HTTPException(status_code=409, detail="این بازه با وقت دیگری از استاد هم‌پوشانی دارد")
    row = Slot(ostad_id=ostad_id, starts_at=starts_at, ends_at=ends_at, zarfiat=zarfiat)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def rezerv(db: Session, redis: Any, slot_id: int, nam_daneshjo: str) -> Rezerv:
    slot = db.get(Slot, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="بازه پیدا نشد")
    if db.scalar(select(Rezerv).where(Rezerv.slot_id == slot_id, Rezerv.nam_daneshjo == nam_daneshjo)):
        raise HTTPException(status_code=409, detail="این دانشجو قبلاً این بازه را رزرو کرده است")
    tedad = int(db.scalar(select(func.count()).select_from(Rezerv).where(Rezerv.slot_id == slot_id)) or 0)
    if tedad >= slot.zarfiat:
        raise HTTPException(status_code=409, detail="ظرفیت این بازه تکمیل است")
    row = Rezerv(slot_id=slot_id, nam_daneshjo=nam_daneshjo)
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis, slot_id)
    return row


def cancel_rezerv(db: Session, redis: Any, rezerv_id: int) -> None:
    row = db.get(Rezerv, rezerv_id)
    if not row:
        raise HTTPException(status_code=404, detail="رزرو پیدا نشد")
    slot_id = row.slot_id
    db.delete(row)
    db.commit()
    _bust(redis, slot_id)


def slot_detail(db: Session, redis: Any, settings, slot_id: int) -> dict:
    slot = db.get(Slot, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="بازه پیدا نشد")
    key = f"ostad:slot:{slot_id}"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    rows = list(db.scalars(select(Rezerv).where(Rezerv.slot_id == slot_id).order_by(Rezerv.id)).all())
    payload = {
        "slot_id": slot_id,
        "ostad_id": slot.ostad_id,
        "zarfiat": slot.zarfiat,
        "tedad_rezerv": len(rows),
        "mande": slot.zarfiat - len(rows),
        "daneshjoha": [r.nam_daneshjo for r in rows],
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload
