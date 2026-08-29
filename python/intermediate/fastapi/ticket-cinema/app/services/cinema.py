from __future__ import annotations

import json
from datetime import datetime
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Bilit, Sans


def _key(sans_id: int) -> str:
    return f"cinema:mande:{sans_id}"


def _faal(db: Session, sans_id: int) -> list[Bilit]:
    return list(db.scalars(select(Bilit).where(Bilit.sans_id == sans_id, Bilit.vaziat == "rezerv")).all())


def create_sans(db: Session, nam_film: str, zaman: datetime, zarfiat: int, gheymat: float) -> Sans:
    row = Sans(nam_film=nam_film, zaman=zaman, zarfiat=zarfiat, gheymat=gheymat, vaziat="baz")
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def rezerv(db: Session, redis: Any, sans_id: int, nam_moshtari: str, shomare_sandali: str) -> Bilit:
    sans = db.get(Sans, sans_id)
    if not sans:
        raise HTTPException(status_code=404, detail="سانس پیدا نشد")
    if sans.vaziat != "baz":
        raise HTTPException(status_code=422, detail="رزرو این سانس بسته است")
    faal = _faal(db, sans_id)
    if any(b.shomare_sandali == shomare_sandali for b in faal):
        raise HTTPException(status_code=409, detail="این شماره صندلی قبلاً رزرو شده است")
    if len(faal) >= sans.zarfiat:
        raise HTTPException(status_code=422, detail="ظرفیت سانس تکمیل است")
    row = Bilit(sans_id=sans_id, nam_moshtari=nam_moshtari, shomare_sandali=shomare_sandali, vaziat="rezerv")
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key(sans_id))
    return row


def laghv(db: Session, redis: Any, bilit_id: int) -> Bilit:
    row = db.get(Bilit, bilit_id)
    if not row:
        raise HTTPException(status_code=404, detail="بلیت پیدا نشد")
    if row.vaziat != "rezerv":
        raise HTTPException(status_code=409, detail="این بلیت قبلاً لغو شده است")
    row.vaziat = "laghv"
    db.commit()
    db.refresh(row)
    redis.delete(_key(row.sans_id))
    return row


def mande(db: Session, redis: Any, settings, sans_id: int) -> dict:
    sans = db.get(Sans, sans_id)
    if not sans:
        raise HTTPException(status_code=404, detail="سانس پیدا نشد")
    raw = redis.get(_key(sans_id))
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    mandeh = sans.zarfiat - len(_faal(db, sans_id))
    payload = {"sans_id": sans_id, "zarfiat": sans.zarfiat, "mande": mandeh, "manba": "database"}
    redis.setex(_key(sans_id), settings.cache_ttl_seconds, json.dumps({k: v for k, v in payload.items() if k != "manba"}))
    return payload
