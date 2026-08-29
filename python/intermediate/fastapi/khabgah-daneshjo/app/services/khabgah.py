from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.entities import Otagh, Takhsis

JENSIAT = frozenset({"mard", "zan"})


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any, otagh_id: int) -> None:
    redis.delete(f"khabgah:eshghal:{otagh_id}")


def _tedad(db: Session, otagh_id: int) -> int:
    return int(db.scalar(select(func.count()).select_from(Takhsis).where(Takhsis.otagh_id == otagh_id)) or 0)


def create_otagh(db: Session, shomare: str, zarfiat: int, jensiat: str) -> Otagh:
    jensiat = jensiat.lower()
    if jensiat not in JENSIAT:
        raise HTTPException(status_code=422, detail="جنسیت باید mard یا zan باشد")
    if db.scalar(select(Otagh).where(Otagh.shomare == shomare)):
        raise HTTPException(status_code=409, detail="شماره اتاق تکراری است")
    row = Otagh(shomare=shomare, zarfiat=zarfiat, jensiat=jensiat)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_otagh(db: Session) -> list[Otagh]:
    return list(db.scalars(select(Otagh).order_by(Otagh.id)).all())


def assign(db: Session, redis: Any, otagh_id: int, nam_daneshjo: str, jensiat: str, shomare_daneshjoi: str) -> Takhsis:
    jensiat = jensiat.lower()
    if jensiat not in JENSIAT:
        raise HTTPException(status_code=422, detail="جنسیت باید mard یا zan باشد")
    otagh = db.get(Otagh, otagh_id)
    if not otagh:
        raise HTTPException(status_code=404, detail="اتاق پیدا نشد")
    if jensiat != otagh.jensiat:
        raise HTTPException(status_code=422, detail="جنسیت دانشجو با اتاق هم‌خوان نیست")
    if db.scalar(select(Takhsis).where(Takhsis.shomare_daneshjoi == shomare_daneshjoi)):
        raise HTTPException(status_code=409, detail="این شماره دانشجویی از قبل تخت دارد")
    if _tedad(db, otagh_id) >= otagh.zarfiat:
        raise HTTPException(status_code=409, detail="ظرفیت اتاق تکمیل است")
    row = Takhsis(
        otagh_id=otagh_id,
        nam_daneshjo=nam_daneshjo,
        jensiat=jensiat,
        shomare_daneshjoi=shomare_daneshjoi,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis, otagh_id)
    return row


def azad(db: Session, redis: Any, takhsis_id: int) -> None:
    row = db.get(Takhsis, takhsis_id)
    if not row:
        raise HTTPException(status_code=404, detail="تخصیص پیدا نشد")
    otagh_id = row.otagh_id
    db.delete(row)
    db.commit()
    _bust(redis, otagh_id)


def eshghal(db: Session, redis: Any, settings, otagh_id: int) -> dict:
    otagh = db.get(Otagh, otagh_id)
    if not otagh:
        raise HTTPException(status_code=404, detail="اتاق پیدا نشد")
    key = f"khabgah:eshghal:{otagh_id}"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    rows = list(db.scalars(select(Takhsis).where(Takhsis.otagh_id == otagh_id).order_by(Takhsis.id)).all())
    payload = {
        "otagh_id": otagh_id,
        "shomare": otagh.shomare,
        "zarfiat": otagh.zarfiat,
        "tedad_eshghal": len(rows),
        "mande": otagh.zarfiat - len(rows),
        "sakenin": [{"id": r.id, "nam_daneshjo": r.nam_daneshjo, "shomare_daneshjoi": r.shomare_daneshjoi} for r in rows],
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload
