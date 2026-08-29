"""منطق چاپخانه: نرخ صفحه و گردش وضعیت."""
from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import KarChap

NERKH = {"siah_sefid": 500, "rangi": 2500}
SAF = {"sabt", "dar_chap"}


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any) -> None:
    redis.delete("chap:saf")


def create_kar(db: Session, redis: Any, onvan: str, nam_moshtari: str, tedad_safhe: int, rang: str) -> KarChap:
    if rang not in NERKH:
        raise HTTPException(status_code=422, detail="نوع رنگ نامعتبر است")
    row = KarChap(
        onvan=onvan,
        nam_moshtari=nam_moshtari,
        tedad_safhe=tedad_safhe,
        rang=rang,
        gheymat=NERKH[rang] * tedad_safhe,
        vaziat="sabt",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def shoro(db: Session, redis: Any, kar_id: int) -> KarChap:
    row = db.get(KarChap, kar_id)
    if not row:
        raise HTTPException(status_code=404, detail="کار چاپ پیدا نشد")
    if row.vaziat != "sabt":
        raise HTTPException(status_code=409, detail="فقط کار ثبت‌شده را می‌توان شروع کرد")
    row.vaziat = "dar_chap"
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def amade(db: Session, redis: Any, kar_id: int) -> KarChap:
    row = db.get(KarChap, kar_id)
    if not row:
        raise HTTPException(status_code=404, detail="کار چاپ پیدا نشد")
    if row.vaziat != "dar_chap":
        raise HTTPException(status_code=409, detail="چاپ هنوز شروع نشده است")
    row.vaziat = "amade"
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def saf_pages(db: Session, redis: Any, settings) -> dict:
    raw = redis.get("chap:saf")
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    rows = db.scalars(select(KarChap).where(KarChap.vaziat.in_(SAF))).all()
    tedad = sum(r.tedad_safhe for r in rows)
    payload = {"tedad_safhe_saf": tedad, "tedad_kar": len(rows), "manba": "database"}
    redis.setex("chap:saf", settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload
