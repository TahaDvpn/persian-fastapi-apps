from __future__ import annotations

import json
from datetime import date
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Gharardad, Melk


def _key() -> str:
    return "ejare:faal_count"


def _overlap(a1: date, a2: date, b1: date, b2: date) -> bool:
    return a1 < b2 and a2 > b1


def create_melk(db: Session, nam: str, address: str, gheymat_mahane: float) -> Melk:
    row = Melk(nam=nam, address=address, gheymat_mahane=gheymat_mahane, vaziat="khali")
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def create_gharardad(
    db: Session,
    redis: Any,
    melk_id: int,
    nam_mostajer: str,
    shomare_melli: str,
    tarikh_shoro: date,
    tarikh_payan: date,
) -> Gharardad:
    if tarikh_payan <= tarikh_shoro:
        raise HTTPException(status_code=422, detail="تاریخ پایان باید بعد از شروع باشد")
    melk = db.get(Melk, melk_id)
    if not melk:
        raise HTTPException(status_code=404, detail="ملک پیدا نشد")
    existing = db.scalars(select(Gharardad).where(Gharardad.melk_id == melk_id, Gharardad.vaziat == "faal")).all()
    for other in existing:
        if _overlap(tarikh_shoro, tarikh_payan, other.tarikh_shoro, other.tarikh_payan):
            raise HTTPException(status_code=409, detail="این بازه با قرارداد فعال دیگری هم‌پوشان است")
    row = Gharardad(
        melk_id=melk_id,
        nam_mostajer=nam_mostajer,
        shomare_melli=shomare_melli,
        tarikh_shoro=tarikh_shoro,
        tarikh_payan=tarikh_payan,
        vaziat="faal",
    )
    db.add(row)
    melk.vaziat = "por"
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def payan(db: Session, redis: Any, gharardad_id: int) -> Gharardad:
    row = db.get(Gharardad, gharardad_id)
    if not row:
        raise HTTPException(status_code=404, detail="قرارداد پیدا نشد")
    if row.vaziat != "faal":
        raise HTTPException(status_code=409, detail="این قرارداد قبلاً پایان یافته است")
    row.vaziat = "payan"
    melk = db.get(Melk, row.melk_id)
    baqi = [
        g
        for g in db.scalars(select(Gharardad).where(Gharardad.melk_id == row.melk_id, Gharardad.vaziat == "faal")).all()
        if g.id != row.id
    ]
    if melk and not baqi:
        melk.vaziat = "khali"
    db.commit()
    db.refresh(row)
    redis.delete(_key())
    return row


def amar(db: Session, redis: Any, settings) -> dict:
    raw = redis.get(_key())
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    tedad = len(db.scalars(select(Gharardad).where(Gharardad.vaziat == "faal")).all())
    payload = {"tedad_faal": tedad, "manba": "database"}
    redis.setex(_key(), settings.cache_ttl_seconds, json.dumps({"tedad_faal": tedad}))
    return payload
