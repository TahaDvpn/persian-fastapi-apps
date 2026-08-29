"""منطق کلینیک: پنجره ۳۰ دقیقه‌ای بدون همپوشانی برای هر حیوان."""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import HeyvanKhanegi, Vizite

PANJERE = timedelta(minutes=30)
NOE_MOJAZ = {"sag", "gorbe", "parande", "khargush", "hamster"}


def _aware(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value


def overlaps(start_a: datetime, end_a: datetime, start_b: datetime, end_b: datetime) -> bool:
    return start_a < end_b and end_a > start_b


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def create_heyvan(db: Session, nam: str, noe: str, nam_saheb: str, sen_sal: int) -> HeyvanKhanegi:
    if noe not in NOE_MOJAZ:
        raise HTTPException(status_code=422, detail="نوع حیوان مجاز نیست")
    row = HeyvanKhanegi(nam=nam, noe=noe, nam_saheb=nam_saheb, sen_sal=sen_sal)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def create_vizite(db: Session, redis: Any, heyvan_id: int, tarikh_saat: datetime, elat: str, hazine: int) -> Vizite:
    heyvan = db.get(HeyvanKhanegi, heyvan_id)
    if not heyvan:
        raise HTTPException(status_code=404, detail="حیوان پیدا نشد")
    start = _aware(tarikh_saat)
    end = start + PANJERE
    existing = db.scalars(select(Vizite).where(Vizite.heyvan_id == heyvan_id, Vizite.vaziat != "laghv_shode")).all()
    for other in existing:
        other_start = _aware(other.tarikh_saat)
        if overlaps(start, end, other_start, other_start + PANJERE):
            raise HTTPException(status_code=409, detail="این نوبت با ویزیت دیگری همپوشانی دارد")
    row = Vizite(heyvan_id=heyvan_id, tarikh_saat=start, elat=elat, vaziat="dar_entezar", hazine=hazine)
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(f"heyvan:badi:{heyvan_id}")
    return row


def anjam_vizite(db: Session, redis: Any, vizite_id: int) -> Vizite:
    row = db.get(Vizite, vizite_id)
    if not row:
        raise HTTPException(status_code=404, detail="ویزیت پیدا نشد")
    if row.vaziat != "dar_entezar":
        raise HTTPException(status_code=409, detail="فقط ویزیت در انتظار را می‌توان تمام کرد")
    row.vaziat = "anjam_shode"
    db.commit()
    db.refresh(row)
    redis.delete(f"heyvan:badi:{row.heyvan_id}")
    return row


def vizite_badi(db: Session, redis: Any, settings, heyvan_id: int) -> dict:
    heyvan = db.get(HeyvanKhanegi, heyvan_id)
    if not heyvan:
        raise HTTPException(status_code=404, detail="حیوان پیدا نشد")
    key = f"heyvan:badi:{heyvan_id}"
    raw = redis.get(key)
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    rows = [
        v
        for v in db.scalars(select(Vizite).where(Vizite.heyvan_id == heyvan_id, Vizite.vaziat == "dar_entezar")).all()
    ]
    rows.sort(key=lambda v: _aware(v.tarikh_saat))
    badi = None
    if rows:
        v = rows[0]
        badi = {"id": v.id, "tarikh_saat": _aware(v.tarikh_saat).isoformat(), "elat": v.elat}
    payload = {"heyvan_id": heyvan_id, "vizite_badi": badi, "manba": "database"}
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload
