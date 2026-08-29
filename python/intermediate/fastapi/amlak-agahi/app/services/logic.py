"""منطق آگهی املاک: عنوان یکتا در آگهی فعال و جستجوی محله."""
from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import AgahiAmlak

NOE_MOJAZ = {"forush", "ejare"}


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any, mahalle: str) -> None:
    redis.delete(f"amlak:mahalle:{mahalle}")


def create_agahi(
    db: Session, redis: Any, onvan: str, noe: str, metraj: int, gheymat: int, mahalle: str, tozih: str
) -> AgahiAmlak:
    if noe not in NOE_MOJAZ:
        raise HTTPException(status_code=422, detail="نوع آگهی باید فروش یا اجاره باشد")
    dup = db.scalars(
        select(AgahiAmlak).where(AgahiAmlak.onvan == onvan, AgahiAmlak.vaziat == "faal")
    ).first()
    if dup:
        raise HTTPException(status_code=409, detail="عنوان این آگهی فعال تکراری است")
    row = AgahiAmlak(
        onvan=onvan,
        noe=noe,
        metraj=metraj,
        gheymat=gheymat,
        mahalle=mahalle,
        vaziat="faal",
        tozih=tozih,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis, mahalle)
    return row


def forush(db: Session, redis: Any, agahi_id: int) -> AgahiAmlak:
    row = db.get(AgahiAmlak, agahi_id)
    if not row:
        raise HTTPException(status_code=404, detail="آگهی پیدا نشد")
    if row.vaziat != "faal":
        raise HTTPException(status_code=409, detail="فقط آگهی فعال را می‌توان فروخته‌شده کرد")
    row.vaziat = "forukh_raft"
    db.commit()
    db.refresh(row)
    _bust(redis, row.mahalle)
    return row


def jostojo_mahalle(db: Session, redis: Any, settings, mahalle: str) -> dict:
    key = f"amlak:mahalle:{mahalle}"
    raw = redis.get(key)
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    rows = db.scalars(
        select(AgahiAmlak).where(AgahiAmlak.mahalle == mahalle, AgahiAmlak.vaziat == "faal").order_by(AgahiAmlak.id)
    ).all()
    payload = {
        "mahalle": mahalle,
        "tedad": len(rows),
        "agahi_ha": [
            {"id": r.id, "onvan": r.onvan, "noe": r.noe, "metraj": r.metraj, "gheymat": r.gheymat} for r in rows
        ],
        "manba": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload
