"""منطق چک‌لیست: کارها فقط به ترتیب tartib تکمیل می‌شوند."""
from __future__ import annotations

import json
from datetime import date
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.entities import Aroosi, KarChecklist


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def create_aroosi(db: Session, nam_aroos: str, nam_damad: str, tarikh: date, shahr: str) -> Aroosi:
    row = Aroosi(nam_aroos=nam_aroos, nam_damad=nam_damad, tarikh=tarikh, shahr=shahr)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def add_kar(db: Session, redis: Any, aroosi_id: int, onvan: str, tartib: int, tozih: str) -> KarChecklist:
    aroosi = db.get(Aroosi, aroosi_id)
    if not aroosi:
        raise HTTPException(status_code=404, detail="عروسی پیدا نشد")
    if db.scalar(select(KarChecklist).where(KarChecklist.aroosi_id == aroosi_id, KarChecklist.tartib == tartib)):
        raise HTTPException(status_code=409, detail="این ترتیب قبلاً ثبت شده است")
    row = KarChecklist(aroosi_id=aroosi_id, onvan=onvan, tartib=tartib, vaziat="anjam_nashode", tozih=tozih)
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="عنوان این کار تکراری است")
    db.refresh(row)
    redis.delete(f"aroosi:mande:{aroosi_id}")
    return row


def anjam_kar(db: Session, redis: Any, kar_id: int) -> KarChecklist:
    row = db.get(KarChecklist, kar_id)
    if not row:
        raise HTTPException(status_code=404, detail="کار پیدا نشد")
    if row.vaziat == "anjam_shode":
        raise HTTPException(status_code=409, detail="این کار قبلاً انجام شده است")
    # باید همه کارهای با ترتیب کمتر تمام شده باشند
    ghabli = db.scalars(
        select(KarChecklist).where(KarChecklist.aroosi_id == row.aroosi_id, KarChecklist.tartib < row.tartib)
    ).all()
    if any(k.vaziat != "anjam_shode" for k in ghabli):
        raise HTTPException(status_code=409, detail="باید کار قبلی را اول تمام کنید")
    row.vaziat = "anjam_shode"
    db.commit()
    db.refresh(row)
    redis.delete(f"aroosi:mande:{row.aroosi_id}")
    return row


def mande(db: Session, redis: Any, settings, aroosi_id: int) -> dict:
    aroosi = db.get(Aroosi, aroosi_id)
    if not aroosi:
        raise HTTPException(status_code=404, detail="عروسی پیدا نشد")
    key = f"aroosi:mande:{aroosi_id}"
    raw = redis.get(key)
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    karha = db.scalars(select(KarChecklist).where(KarChecklist.aroosi_id == aroosi_id).order_by(KarChecklist.tartib)).all()
    mande_ha = [k.onvan for k in karha if k.vaziat != "anjam_shode"]
    payload = {
        "aroosi_id": aroosi_id,
        "tedad_mande": len(mande_ha),
        "onvan_ha": mande_ha,
        "manba": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload
