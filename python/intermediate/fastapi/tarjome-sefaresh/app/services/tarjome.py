from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Sefaresh

ZABANHA = frozenset({"fa", "en", "ar", "de", "fr"})
JAHESH = {"sabt": {"tarjome"}, "tarjome": {"tahvil"}}


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _norm(zaban: str) -> str:
    return zaban.lower().strip()


def pishnahad(redis: Any, settings, tedad_kalame: int, zaban_mabda: str, zaban_maghsad: str) -> dict:
    zaban_mabda, zaban_maghsad = _norm(zaban_mabda), _norm(zaban_maghsad)
    if zaban_mabda not in ZABANHA or zaban_maghsad not in ZABANHA:
        raise HTTPException(status_code=422, detail="زبان پشتیبانی نمی‌شود")
    if zaban_mabda == zaban_maghsad:
        raise HTTPException(status_code=422, detail="زبان مبدأ و مقصد نباید یکی باشد")
    if tedad_kalame < 1:
        raise HTTPException(status_code=422, detail="تعداد کلمه نامعتبر است")
    key = f"tarjome:quote:{zaban_mabda}:{zaban_maghsad}:{tedad_kalame}"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    gheymat = tedad_kalame * settings.nerkh_kalame
    payload = {
        "zaban_mabda": zaban_mabda,
        "zaban_maghsad": zaban_maghsad,
        "tedad_kalame": tedad_kalame,
        "nerkh_kalame": settings.nerkh_kalame,
        "gheymat": gheymat,
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload


def create_sefaresh(db: Session, redis: Any, settings, nam_moshtari: str, zaban_mabda: str, zaban_maghsad: str, tedad_kalame: int) -> Sefaresh:
    quote = pishnahad(redis, settings, tedad_kalame, zaban_mabda, zaban_maghsad)
    row = Sefaresh(
        nam_moshtari=nam_moshtari,
        zaban_mabda=quote["zaban_mabda"],
        zaban_maghsad=quote["zaban_maghsad"],
        tedad_kalame=tedad_kalame,
        gheymat=quote["gheymat"],
        vaziat="sabt",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_sefaresh(db: Session) -> list[Sefaresh]:
    return list(db.scalars(select(Sefaresh).order_by(Sefaresh.id)).all())


def pishraft(db: Session, sefaresh_id: int, vaziat: str) -> Sefaresh:
    row = db.get(Sefaresh, sefaresh_id)
    if not row:
        raise HTTPException(status_code=404, detail="سفارش پیدا نشد")
    vaziat = vaziat.lower()
    if vaziat not in JAHESH.get(row.vaziat, set()):
        raise HTTPException(status_code=409, detail="این تغییر وضعیت مجاز نیست")
    row.vaziat = vaziat
    db.commit()
    db.refresh(row)
    return row
