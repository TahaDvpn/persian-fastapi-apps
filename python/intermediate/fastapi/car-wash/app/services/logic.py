"""منطق کارواش: پلاک یکتا در صف باز و گردش وضعیت."""
from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import TicketShostesho

NERKH = {"sakhr": 150000, "kamel": 280000, "polish": 450000}
BAZ = {"sabt_shode", "dar_hal_shostesho"}


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def create_ticket(db: Session, redis: Any, pelak: str, nam_ranande: str, noe_khedmat: str) -> TicketShostesho:
    if noe_khedmat not in NERKH:
        raise HTTPException(status_code=422, detail="نوع خدمت نامعتبر است")
    baz = db.scalars(
        select(TicketShostesho).where(TicketShostesho.pelak == pelak, TicketShostesho.vaziat.in_(BAZ))
    ).first()
    if baz:
        raise HTTPException(status_code=409, detail="این پلاک همین حالا در صف کارواش است")
    row = TicketShostesho(
        pelak=pelak,
        nam_ranande=nam_ranande,
        noe_khedmat=noe_khedmat,
        gheymat=NERKH[noe_khedmat],
        vaziat="sabt_shode",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete("carwash:saf")
    return row


def shoro(db: Session, redis: Any, ticket_id: int) -> TicketShostesho:
    row = db.get(TicketShostesho, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="بلیت پیدا نشد")
    if row.vaziat != "sabt_shode":
        raise HTTPException(status_code=409, detail="فقط بلیت ثبت‌شده را می‌توان شروع کرد")
    row.vaziat = "dar_hal_shostesho"
    db.commit()
    db.refresh(row)
    redis.delete("carwash:saf")
    return row


def payan(db: Session, redis: Any, ticket_id: int) -> TicketShostesho:
    row = db.get(TicketShostesho, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="بلیت پیدا نشد")
    if row.vaziat != "dar_hal_shostesho":
        raise HTTPException(status_code=409, detail="شست‌وشو هنوز شروع نشده است")
    row.vaziat = "tamiz_shode"
    db.commit()
    db.refresh(row)
    redis.delete("carwash:saf")
    return row


def tool_saf(db: Session, redis: Any, settings) -> dict:
    raw = redis.get("carwash:saf")
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    tedad = len(db.scalars(select(TicketShostesho).where(TicketShostesho.vaziat.in_(BAZ))).all())
    payload = {"tedad_saf": tedad, "manba": "database"}
    redis.setex("carwash:saf", settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload
