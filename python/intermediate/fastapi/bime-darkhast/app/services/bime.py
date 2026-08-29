from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import BimeName, Darkhast


def _key() -> str:
    return "bime:montazer"


def create_bime(db: Session, shomare_bime: str, nam_bimegozar: str, saghf_pushesh: float) -> BimeName:
    if db.scalar(select(BimeName).where(BimeName.shomare_bime == shomare_bime)):
        raise HTTPException(status_code=409, detail="شماره بیمه‌نامه تکراری است")
    row = BimeName(shomare_bime=shomare_bime, nam_bimegozar=nam_bimegozar, saghf_pushesh=saghf_pushesh, vaziat="faal")
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def laghv(db: Session, bime_id: int) -> BimeName:
    row = db.get(BimeName, bime_id)
    if not row:
        raise HTTPException(status_code=404, detail="بیمه‌نامه پیدا نشد")
    if row.vaziat != "faal":
        raise HTTPException(status_code=409, detail="این بیمه‌نامه فعال نیست")
    row.vaziat = "laghv"
    db.commit()
    db.refresh(row)
    return row


def sabt_darkhast(db: Session, redis: Any, bime_id: int, mablagh: float, sharh: str) -> Darkhast:
    bime = db.get(BimeName, bime_id)
    if not bime:
        raise HTTPException(status_code=404, detail="بیمه‌نامه پیدا نشد")
    if bime.vaziat != "faal":
        raise HTTPException(status_code=422, detail="ثبت خسارت روی بیمه‌نامه لغو شده ممکن نیست")
    if mablagh > float(bime.saghf_pushesh):
        raise HTTPException(status_code=422, detail="مبلغ از سقف پوشش بیشتر است")
    row = Darkhast(bime_id=bime_id, mablagh=mablagh, sharh=sharh, vaziat="sabt")
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def _ghat(db: Session, redis: Any, darkhast_id: int, vaziat: str) -> Darkhast:
    row = db.get(Darkhast, darkhast_id)
    if not row:
        raise HTTPException(status_code=404, detail="درخواست پیدا نشد")
    if row.vaziat != "sabt":
        raise HTTPException(status_code=409, detail="این درخواست قبلاً تعیین تکلیف شده است")
    row.vaziat = vaziat
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def tasvib(db: Session, redis: Any, darkhast_id: int) -> Darkhast:
    return _ghat(db, redis, darkhast_id, "tasvib")


def rad(db: Session, redis: Any, darkhast_id: int) -> Darkhast:
    return _ghat(db, redis, darkhast_id, "rad")


def amar(db: Session, redis: Any, settings) -> dict:
    raw = redis.get(_key())
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    tedad = len(db.scalars(select(Darkhast).where(Darkhast.vaziat == "sabt")).all())
    payload = {"tedad_montazer": tedad, "manba": "database"}
    redis.setex(_key(), settings.cache_ttl_seconds, json.dumps({"tedad_montazer": tedad}))
    return payload
