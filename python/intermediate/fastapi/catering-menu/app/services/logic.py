"""منطق کترینگ: محدوده نفرات و مبلغ کل."""
from __future__ import annotations

import json
from datetime import date
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.entities import BastePazi, SefareshPazi


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def create_baste(db: Session, redis: Any, nam: str, gheymat_nafar: int, min_nafar: int, max_nafar: int, faal: bool) -> BastePazi:
    if max_nafar < min_nafar:
        raise HTTPException(status_code=422, detail="حداکثر نفر نباید از حداقل کمتر باشد")
    row = BastePazi(nam=nam, gheymat_nafar=gheymat_nafar, min_nafar=min_nafar, max_nafar=max_nafar, faal=faal)
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="نام این بسته تکراری است")
    db.refresh(row)
    redis.delete("baste:menu")
    return row


def list_baste(db: Session, redis: Any, settings) -> dict:
    raw = redis.get("baste:menu")
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    rows = db.scalars(select(BastePazi).order_by(BastePazi.id)).all()
    payload = {
        "baste_ha": [
            {
                "id": r.id,
                "nam": r.nam,
                "gheymat_nafar": r.gheymat_nafar,
                "min_nafar": r.min_nafar,
                "max_nafar": r.max_nafar,
                "faal": r.faal,
            }
            for r in rows
        ],
        "manba": "database",
    }
    redis.setex("baste:menu", settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload


def create_sefaresh(db: Session, redis: Any, baste_id: int, nam_moshtari: str, tedad_nafar: int, tarikh: date) -> SefareshPazi:
    baste = db.get(BastePazi, baste_id)
    if not baste:
        raise HTTPException(status_code=404, detail="بسته پیدا نشد")
    if not baste.faal:
        raise HTTPException(status_code=409, detail="این بسته غیرفعال است")
    if tedad_nafar < baste.min_nafar or tedad_nafar > baste.max_nafar:
        raise HTTPException(status_code=422, detail="تعداد نفر خارج از محدوده بسته است")
    mablagh = baste.gheymat_nafar * tedad_nafar
    row = SefareshPazi(
        baste_id=baste_id,
        nam_moshtari=nam_moshtari,
        tedad_nafar=tedad_nafar,
        tarikh=tarikh,
        vaziat="sabt_shode",
        mablagh_kol=mablagh,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def laghv_sefaresh(db: Session, sefaresh_id: int) -> SefareshPazi:
    row = db.get(SefareshPazi, sefaresh_id)
    if not row:
        raise HTTPException(status_code=404, detail="سفارش پیدا نشد")
    if row.vaziat != "sabt_shode":
        raise HTTPException(status_code=409, detail="فقط سفارش ثبت‌شده را می‌توان لغو کرد")
    row.vaziat = "laghv_shode"
    db.commit()
    db.refresh(row)
    return row
