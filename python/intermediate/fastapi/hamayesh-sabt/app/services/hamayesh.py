from __future__ import annotations

import json
from datetime import date
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Hamayesh, SabtNam


def _key(hid: int) -> str:
    return f"hamayesh:mande:{hid}"


def _faal(db: Session, hid: int) -> list[SabtNam]:
    return list(db.scalars(select(SabtNam).where(SabtNam.hamayesh_id == hid, SabtNam.vaziat == "taeed")).all())


def create_hamayesh(db: Session, nam: str, tarikh: date, zarfiat: int, gheymat: float) -> Hamayesh:
    row = Hamayesh(nam=nam, tarikh=tarikh, zarfiat=zarfiat, gheymat=gheymat, vaziat="baz")
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def baste(db: Session, redis: Any, hid: int) -> Hamayesh:
    row = db.get(Hamayesh, hid)
    if not row:
        raise HTTPException(status_code=404, detail="همایش پیدا نشد")
    row.vaziat = "baste"
    db.commit()
    db.refresh(row)
    redis.delete(_key(hid))
    return row


def sabt(db: Session, redis: Any, hid: int, nam_sherkatkonande: str, shomare_melli: str, noe_bilit: str) -> SabtNam:
    hamayesh = db.get(Hamayesh, hid)
    if not hamayesh:
        raise HTTPException(status_code=404, detail="همایش پیدا نشد")
    if hamayesh.vaziat != "baz":
        raise HTTPException(status_code=422, detail="ثبت‌نام این همایش بسته است")
    faal = _faal(db, hid)
    if any(s.shomare_melli == shomare_melli for s in faal):
        raise HTTPException(status_code=409, detail="این کد ملی قبلاً ثبت شده است")
    if len(faal) >= hamayesh.zarfiat:
        raise HTTPException(status_code=422, detail="ظرفیت همایش تکمیل است")
    if noe_bilit == "vip":
        saghf_vip = max(1, hamayesh.zarfiat // 10)
        tedad_vip = sum(1 for s in faal if s.noe_bilit == "vip")
        if tedad_vip >= saghf_vip:
            raise HTTPException(status_code=422, detail="ظرفیت بلیت VIP تکمیل است")
        gheymat = float(hamayesh.gheymat) * 1.5
    else:
        gheymat = float(hamayesh.gheymat)
    row = SabtNam(
        hamayesh_id=hid,
        nam_sherkatkonande=nam_sherkatkonande,
        shomare_melli=shomare_melli,
        noe_bilit=noe_bilit,
        gheymat=gheymat,
        vaziat="taeed",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key(hid))
    return row


def mande(db: Session, redis: Any, settings, hid: int) -> dict:
    hamayesh = db.get(Hamayesh, hid)
    if not hamayesh:
        raise HTTPException(status_code=404, detail="همایش پیدا نشد")
    raw = redis.get(_key(hid))
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    mandeh = hamayesh.zarfiat - len(_faal(db, hid))
    payload = {"hamayesh_id": hid, "zarfiat": hamayesh.zarfiat, "mande": mandeh, "manba": "database"}
    redis.setex(_key(hid), settings.cache_ttl_seconds, json.dumps({k: v for k, v in payload.items() if k != "manba"}))
    return payload
