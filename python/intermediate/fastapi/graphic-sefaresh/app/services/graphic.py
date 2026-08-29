from __future__ import annotations

import json
from datetime import date, timedelta
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Baste, Sefaresh

JAHESH = {"sabt": {"dar_tarahi"}, "dar_tarahi": {"tahvil"}}


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any) -> None:
    redis.delete("graphic:basteha")


def create_baste(db: Session, redis: Any, nam: str, gheymat: int, tedad_rooz: int) -> Baste:
    if db.scalar(select(Baste).where(Baste.nam == nam)):
        raise HTTPException(status_code=409, detail="بسته با این نام وجود دارد")
    row = Baste(nam=nam, gheymat=gheymat, tedad_rooz=tedad_rooz)
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def list_baste(db: Session, redis: Any, settings) -> list[dict]:
    key = "graphic:basteha"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    rows = list(db.scalars(select(Baste).order_by(Baste.id)).all())
    payload = {
        "items": [{"id": r.id, "nam": r.nam, "gheymat": r.gheymat, "tedad_rooz": r.tedad_rooz} for r in rows],
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload


def create_sefaresh(db: Session, baste_id: int, nam_moshtari: str, tozih: str, shoro: date | None) -> Sefaresh:
    baste = db.get(Baste, baste_id)
    if not baste:
        raise HTTPException(status_code=404, detail="بسته پیدا نشد")
    shoro = shoro or date.today()
    moadl = shoro + timedelta(days=baste.tedad_rooz)
    row = Sefaresh(
        baste_id=baste_id,
        nam_moshtari=nam_moshtari,
        tozih=tozih,
        moadl=moadl,
        vaziat="sabt",
        gheymat=baste.gheymat,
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
