from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Bilit, Mantaghe


def _aware(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value


def _norm_pelak(pelak: str) -> str:
    return pelak.replace(" ", "").upper()


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any, pelak: str) -> None:
    redis.delete(f"parking:pelak:{pelak}")


def _payan(bilit: Bilit) -> datetime:
    return _aware(bilit.saat_shoro) + timedelta(hours=bilit.tedad_saat)


def create_mantaghe(db: Session, kod: str, nam: str, gheymat_saati: int) -> Mantaghe:
    kod = kod.upper()
    if db.scalar(select(Mantaghe).where(Mantaghe.kod == kod)):
        raise HTTPException(status_code=409, detail="کد منطقه تکراری است")
    row = Mantaghe(kod=kod, nam=nam, gheymat_saati=gheymat_saati)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def issue_bilit(db: Session, redis: Any, pelak: str, mantaghe_id: int, saat_shoro: datetime, tedad_saat: int) -> Bilit:
    pelak = _norm_pelak(pelak)
    saat_shoro = _aware(saat_shoro)
    mantaghe = db.get(Mantaghe, mantaghe_id)
    if not mantaghe:
        raise HTTPException(status_code=404, detail="منطقه پیدا نشد")
    payan = saat_shoro + timedelta(hours=tedad_saat)
    # همپوشانی بلیت فعال همان پلاک رد می‌شود
    for other in db.scalars(select(Bilit).where(Bilit.pelak == pelak, Bilit.vaziat == "faal")).all():
        other_start = _aware(other.saat_shoro)
        other_end = _payan(other)
        if saat_shoro < other_end and payan > other_start:
            raise HTTPException(status_code=409, detail="این پلاک بلیت فعال هم‌پوشان دارد")
    mablagh = mantaghe.gheymat_saati * tedad_saat
    row = Bilit(
        pelak=pelak,
        mantaghe_id=mantaghe_id,
        saat_shoro=saat_shoro,
        tedad_saat=tedad_saat,
        mablagh=mablagh,
        vaziat="faal",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis, pelak)
    return row


def pardakht(db: Session, redis: Any, bilit_id: int) -> Bilit:
    row = db.get(Bilit, bilit_id)
    if not row:
        raise HTTPException(status_code=404, detail="بلیت پیدا نشد")
    if row.vaziat != "faal":
        raise HTTPException(status_code=409, detail="فقط بلیت فعال قابل پرداخت است")
    row.vaziat = "pardakht"
    db.commit()
    db.refresh(row)
    _bust(redis, row.pelak)
    return row


def expire_stale(db: Session, redis: Any, now: datetime | None = None) -> int:
    now = _aware(now or datetime.now(timezone.utc))
    n = 0
    for row in db.scalars(select(Bilit).where(Bilit.vaziat == "faal")).all():
        if _payan(row) < now:
            row.vaziat = "jarime"
            _bust(redis, row.pelak)
            n += 1
    db.commit()
    return n


def check_pelak(db: Session, redis: Any, settings, pelak: str, now: datetime | None = None) -> dict:
    pelak = _norm_pelak(pelak)
    now = _aware(now or datetime.now(timezone.utc))
    key = f"parking:pelak:{pelak}"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    active = None
    for row in db.scalars(select(Bilit).where(Bilit.pelak == pelak, Bilit.vaziat == "faal")).all():
        if _aware(row.saat_shoro) <= now < _payan(row):
            active = row
            break
    payload = {
        "pelak": pelak,
        "mojaz": active is not None,
        "bilit_id": active.id if active else None,
        "vaziat": active.vaziat if active else "nadasht",
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload
