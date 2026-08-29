from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Agahi, Darkhast


def _key() -> str:
    return "kariyabi:baz_count"


def create_agahi(db: Session, redis: Any, onvan: str, nam_sherkat: str, shahr: str, gheymat_hoghugh: float) -> Agahi:
    row = Agahi(onvan=onvan, nam_sherkat=nam_sherkat, shahr=shahr, gheymat_hoghugh=gheymat_hoghugh, vaziat="baz")
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def baste_kardan(db: Session, redis: Any, agahi_id: int) -> Agahi:
    row = db.get(Agahi, agahi_id)
    if not row:
        raise HTTPException(status_code=404, detail="آگهی پیدا نشد")
    if row.vaziat == "baste":
        raise HTTPException(status_code=409, detail="این آگهی از قبل بسته است")
    row.vaziat = "baste"
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def ersal_darkhast(db: Session, agahi_id: int, nam_motaghazi: str, shomare_tamas: str, matn: str) -> Darkhast:
    agahi = db.get(Agahi, agahi_id)
    if not agahi:
        raise HTTPException(status_code=404, detail="آگهی پیدا نشد")
    if agahi.vaziat != "baz":
        raise HTTPException(status_code=422, detail="ارسال درخواست برای آگهی بسته ممکن نیست")
    dup = db.scalar(
        select(Darkhast).where(Darkhast.agahi_id == agahi_id, Darkhast.shomare_tamas == shomare_tamas)
    )
    if dup:
        raise HTTPException(status_code=409, detail="با این شماره تماس قبلاً درخواست ثبت شده است")
    row = Darkhast(
        agahi_id=agahi_id,
        nam_motaghazi=nam_motaghazi,
        shomare_tamas=shomare_tamas,
        matn=matn,
        vaziat="sabt",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def amar_baz(db: Session, redis: Any, settings) -> dict:
    raw = redis.get(_key())
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    tedad = len(db.scalars(select(Agahi).where(Agahi.vaziat == "baz")).all())
    payload = {"tedad_baz": tedad, "manba": "database"}
    redis.setex(_key(), settings.cache_ttl_seconds, json.dumps({"tedad_baz": tedad}))
    return payload
