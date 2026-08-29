"""منطق پیک تهران: فقط محله‌های مجاز و ظرفیت ماموریت باز."""
from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import KarPeyk

MAHALLE_TEHRAN = {
    "vanak",
    "tajrish",
    "enghelab",
    "azadi",
    "narmak",
    "shahrak_gharb",
    "pasdaran",
    "jordan",
    "saadat_abad",
    "tehranpars",
}
FAAL = {"sabt", "dar_rah"}
SAQF_FAAL = 20
GHEYMAT_JODA = 80000


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any) -> None:
    redis.delete("peyk:faal")


def create_kar(
    db: Session, redis: Any, mabda_mahalle: str, maghsad_mahalle: str, nam_ferestande: str, tozih: str
) -> KarPeyk:
    if mabda_mahalle not in MAHALLE_TEHRAN or maghsad_mahalle not in MAHALLE_TEHRAN:
        raise HTTPException(status_code=422, detail="مبدأ یا مقصد خارج از محدوده تهران است")
    if mabda_mahalle == maghsad_mahalle:
        raise HTTPException(status_code=422, detail="مبدأ و مقصد نباید یکی باشند")
    tedad_faal = len(db.scalars(select(KarPeyk).where(KarPeyk.vaziat.in_(FAAL))).all())
    if tedad_faal >= SAQF_FAAL:
        raise HTTPException(status_code=409, detail="ظرفیت پیک‌های فعال پر است")
    row = KarPeyk(
        mabda_mahalle=mabda_mahalle,
        maghsad_mahalle=maghsad_mahalle,
        nam_ferestande=nam_ferestande,
        tozih=tozih,
        gheymat=GHEYMAT_JODA,
        vaziat="sabt",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def shoro(db: Session, redis: Any, kar_id: int) -> KarPeyk:
    row = db.get(KarPeyk, kar_id)
    if not row:
        raise HTTPException(status_code=404, detail="ماموریت پیدا نشد")
    if row.vaziat != "sabt":
        raise HTTPException(status_code=409, detail="فقط ماموریت ثبت‌شده را می‌توان شروع کرد")
    row.vaziat = "dar_rah"
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def tahvil(db: Session, redis: Any, kar_id: int) -> KarPeyk:
    row = db.get(KarPeyk, kar_id)
    if not row:
        raise HTTPException(status_code=404, detail="ماموریت پیدا نشد")
    if row.vaziat != "dar_rah":
        raise HTTPException(status_code=409, detail="پیک هنوز در راه نیست")
    row.vaziat = "tahvil_shode"
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def faal(db: Session, redis: Any, settings) -> dict:
    raw = redis.get("peyk:faal")
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    rows = db.scalars(select(KarPeyk).where(KarPeyk.vaziat.in_(FAAL)).order_by(KarPeyk.id)).all()
    payload = {
        "tedad_faal": len(rows),
        "kar_ha": [{"id": r.id, "mabda_mahalle": r.mabda_mahalle, "maghsad_mahalle": r.maghsad_mahalle} for r in rows],
        "manba": "database",
    }
    redis.setex("peyk:faal", settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload
