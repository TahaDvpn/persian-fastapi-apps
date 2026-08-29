from __future__ import annotations

import json
from datetime import date
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Eshterak, Hozur, Ozv


def _cache_key() -> str:
    return "varzesh:faal_count"


def _invalidate(redis: Any) -> None:
    redis.delete(_cache_key())


def create_ozv(db: Session, nam: str, shomare_ozv: str, telephone: str) -> Ozv:
    if db.scalar(select(Ozv).where(Ozv.shomare_ozv == shomare_ozv)):
        raise HTTPException(status_code=409, detail="شماره عضو تکراری است")
    row = Ozv(nam=nam, shomare_ozv=shomare_ozv, telephone=telephone)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def create_eshterak(db: Session, redis: Any, ozv_id: int, noe: str, gheymat: float, tarikh_payan: date) -> Eshterak:
    ozv = db.get(Ozv, ozv_id)
    if not ozv:
        raise HTTPException(status_code=404, detail="عضو پیدا نشد")
    # فقط یک اشتراک فعال در هر لحظه
    faal = db.scalar(select(Eshterak).where(Eshterak.ozv_id == ozv_id, Eshterak.vaziat == "faal"))
    if faal:
        raise HTTPException(status_code=409, detail="این عضو همین حالا اشتراک فعال دارد")
    row = Eshterak(ozv_id=ozv_id, noe=noe, gheymat=gheymat, tarikh_payan=tarikh_payan, vaziat="faal")
    db.add(row)
    db.commit()
    db.refresh(row)
    _invalidate(redis)
    return row


def sabt_hozur(db: Session, ozv_id: int) -> Hozur:
    ozv = db.get(Ozv, ozv_id)
    if not ozv:
        raise HTTPException(status_code=404, detail="عضو پیدا نشد")
    eshterak = db.scalar(select(Eshterak).where(Eshterak.ozv_id == ozv_id, Eshterak.vaziat == "faal"))
    if not eshterak:
        raise HTTPException(status_code=422, detail="اشتراک فعال یافت نشد")
    if eshterak.tarikh_payan < date.today():
        eshterak.vaziat = "gheire_faal"
        db.commit()
        raise HTTPException(status_code=422, detail="اشتراک منقضی شده است")
    row = Hozur(ozv_id=ozv_id)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def amar_faal(db: Session, redis: Any, settings) -> dict:
    raw = redis.get(_cache_key())
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    tedad = len(db.scalars(select(Eshterak).where(Eshterak.vaziat == "faal")).all())
    payload = {"tedad_faal": tedad, "manba": "database"}
    redis.setex(_cache_key(), settings.cache_ttl_seconds, json.dumps({"tedad_faal": tedad}))
    return payload
