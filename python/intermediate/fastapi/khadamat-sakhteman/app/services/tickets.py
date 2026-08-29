from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Sakhteman, Ticket

# ترتیب مجاز وضعیت
TARTIB = {"jadid": 0, "dar_hal": 1, "tamam": 2}


def _key() -> str:
    return "sakhteman:baz_count"


def create_sakhteman(db: Session, nam: str, address: str) -> Sakhteman:
    row = Sakhteman(nam=nam, address=address)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def create_ticket(db: Session, redis: Any, sakhteman_id: int, onvan: str, sharh: str, olaviat: str) -> Ticket:
    if not db.get(Sakhteman, sakhteman_id):
        raise HTTPException(status_code=404, detail="ساختمان پیدا نشد")
    row = Ticket(sakhteman_id=sakhteman_id, onvan=onvan, sharh=sharh, olaviat=olaviat, vaziat="jadid")
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def taghir_vaziat(db: Session, redis: Any, ticket_id: int, vaziat: str) -> Ticket:
    row = db.get(Ticket, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="تیکت پیدا نشد")
    if TARTIB[vaziat] <= TARTIB[row.vaziat]:
        raise HTTPException(status_code=422, detail="وضعیت فقط به جلو قابل تغییر است")
    if TARTIB[vaziat] - TARTIB[row.vaziat] != 1:
        raise HTTPException(status_code=422, detail="باید وضعیت‌ها را یکی‌یکی جلو برد")
    row.vaziat = vaziat
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def amar_baz(db: Session, redis: Any, settings) -> dict:
    raw = redis.get(_key())
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    tedad = len(db.scalars(select(Ticket).where(Ticket.vaziat != "tamam")).all())
    payload = {"tedad_baz": tedad, "manba": "database"}
    redis.setex(_key(), settings.cache_ttl_seconds, json.dumps({"tedad_baz": tedad}))
    return payload
