from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Harekat, Kala


def _key() -> str:
    return "anbar:kasri"


def create_kala(db: Session, redis: Any, nam: str, shomare_sku: str, tedad: int, hadaghal: int, gheymat: float) -> Kala:
    if db.scalar(select(Kala).where(Kala.shomare_sku == shomare_sku)):
        raise HTTPException(status_code=409, detail="شماره SKU تکراری است")
    row = Kala(nam=nam, shomare_sku=shomare_sku, tedad=tedad, hadaghal=hadaghal, gheymat=gheymat)
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def harekat(db: Session, redis: Any, kala_id: int, noe: str, tedad: int) -> Harekat:
    kala = db.get(Kala, kala_id)
    if not kala:
        raise HTTPException(status_code=404, detail="کالا پیدا نشد")
    if noe == "khoruj" and tedad > kala.tedad:
        raise HTTPException(status_code=422, detail="موجودی برای خروج کافی نیست")
    if noe == "vorud":
        kala.tedad += tedad
    else:
        kala.tedad -= tedad
    row = Harekat(kala_id=kala_id, noe=noe, tedad=tedad)
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def kasri(db: Session, redis: Any, settings) -> dict:
    raw = redis.get(_key())
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    rows = db.scalars(select(Kala).order_by(Kala.id)).all()
    items = [{"id": k.id, "nam": k.nam, "shomare_sku": k.shomare_sku, "tedad": k.tedad} for k in rows if k.tedad <= k.hadaghal]
    payload = {"kalaha": items, "manba": "database"}
    redis.setex(_key(), settings.cache_ttl_seconds, json.dumps({"kalaha": items}))
    return payload
