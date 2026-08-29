from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Mahsul, Sefarsh


def _key(mahsul_id: int) -> str:
    return f"forush:mojudi:{mahsul_id}"


def create_mahsul(db: Session, redis: Any, nam: str, gheymat: float, mojudi: int) -> Mahsul:
    vaziat = "mojud" if mojudi > 0 else "namojud"
    row = Mahsul(nam=nam, gheymat=gheymat, mojudi=mojudi, vaziat=vaziat)
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key(row.id))
    return row


def sefarsh(db: Session, redis: Any, mahsul_id: int, tedad: int, nam_kharidar: str, shomare_tamas: str) -> Sefarsh:
    mahsul = db.get(Mahsul, mahsul_id)
    if not mahsul:
        raise HTTPException(status_code=404, detail="محصول پیدا نشد")
    if mahsul.vaziat != "mojud":
        raise HTTPException(status_code=422, detail="این محصول ناموجود است")
    if tedad > mahsul.mojudi:
        raise HTTPException(status_code=422, detail="موجودی محصول کافی نیست")
    mahsul.mojudi -= tedad
    if mahsul.mojudi == 0:
        mahsul.vaziat = "namojud"
    row = Sefarsh(
        mahsul_id=mahsul_id,
        tedad=tedad,
        nam_kharidar=nam_kharidar,
        shomare_tamas=shomare_tamas,
        gheymat_kol=float(mahsul.gheymat) * tedad,
        vaziat="sabt",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key(mahsul_id))
    return row


def laghv(db: Session, redis: Any, sefarsh_id: int) -> Sefarsh:
    row = db.get(Sefarsh, sefarsh_id)
    if not row:
        raise HTTPException(status_code=404, detail="سفارش پیدا نشد")
    if row.vaziat != "sabt":
        raise HTTPException(status_code=409, detail="فقط سفارش ثبت‌شده قابل لغو است")
    row.vaziat = "laghv"
    mahsul = db.get(Mahsul, row.mahsul_id)
    if mahsul:
        mahsul.mojudi += row.tedad
        mahsul.vaziat = "mojud"
    db.commit()
    db.refresh(row)
    redis.delete(_key(row.mahsul_id))
    return row


def mojudi(db: Session, redis: Any, settings, mahsul_id: int) -> dict:
    mahsul = db.get(Mahsul, mahsul_id)
    if not mahsul:
        raise HTTPException(status_code=404, detail="محصول پیدا نشد")
    raw = redis.get(_key(mahsul_id))
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    payload = {"mahsul_id": mahsul_id, "mojudi": mahsul.mojudi, "vaziat": mahsul.vaziat, "manba": "database"}
    redis.setex(_key(mahsul_id), settings.cache_ttl_seconds, json.dumps({k: v for k, v in payload.items() if k != "manba"}))
    return payload
