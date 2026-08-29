"""منطق گل‌فروشی: کم کردن موجودی و جلوگیری از فروش بیش از حد."""
from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.entities import Gol, SefareshGol


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def create_gol(db: Session, redis: Any, nam: str, rang: str, gheymat: int, mojoodi: int) -> Gol:
    row = Gol(nam=nam, rang=rang, gheymat=gheymat, mojoodi=mojoodi)
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="نام این گل تکراری است")
    db.refresh(row)
    redis.delete(f"gol:mojoodi:{row.id}")
    return row


def mojoodi(db: Session, redis: Any, settings, gol_id: int) -> dict:
    gol = db.get(Gol, gol_id)
    if not gol:
        raise HTTPException(status_code=404, detail="گل پیدا نشد")
    key = f"gol:mojoodi:{gol_id}"
    raw = redis.get(key)
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    payload = {"gol_id": gol_id, "nam": gol.nam, "mojoodi": gol.mojoodi, "manba": "database"}
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload


def create_sefaresh(db: Session, redis: Any, gol_id: int, nam_kharidar: str, tedad: int, matn_cart: str) -> SefareshGol:
    gol = db.get(Gol, gol_id)
    if not gol:
        raise HTTPException(status_code=404, detail="گل پیدا نشد")
    if tedad > gol.mojoodi:
        raise HTTPException(status_code=409, detail="موجودی گل کافی نیست")
    gol.mojoodi -= tedad
    row = SefareshGol(
        gol_id=gol_id,
        nam_kharidar=nam_kharidar,
        tedad=tedad,
        mablagh=gol.gheymat * tedad,
        matn_cart=matn_cart,
        vaziat="sabt_shode",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(f"gol:mojoodi:{gol_id}")
    return row


def laghv_sefaresh(db: Session, redis: Any, sefaresh_id: int) -> SefareshGol:
    row = db.get(SefareshGol, sefaresh_id)
    if not row:
        raise HTTPException(status_code=404, detail="سفارش پیدا نشد")
    if row.vaziat != "sabt_shode":
        raise HTTPException(status_code=409, detail="این سفارش قابل لغو نیست")
    gol = db.get(Gol, row.gol_id)
    gol.mojoodi += row.tedad
    row.vaziat = "laghv_shode"
    db.commit()
    db.refresh(row)
    redis.delete(f"gol:mojoodi:{row.gol_id}")
    return row
