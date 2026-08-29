"""منطق سرویس لپ‌تاپ: گارانتی یعنی هزینه صفر، سریال یکتا در تیکت باز."""
from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import TicketLap

BAZ = {"paziresh", "tashkhis", "tamir"}


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any) -> None:
    redis.delete("laptop:baz")


def create_ticket(
    db: Session, redis: Any, brand: str, model: str, shomare_serie: str, nam_moshtari: str, moshkel: str, zir_garanti: bool
) -> TicketLap:
    existing = db.scalars(
        select(TicketLap).where(TicketLap.shomare_serie == shomare_serie, TicketLap.vaziat.in_(BAZ))
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail="برای این سریال تیکت باز وجود دارد")
    row = TicketLap(
        brand=brand,
        model=model,
        shomare_serie=shomare_serie,
        nam_moshtari=nam_moshtari,
        moshkel=moshkel,
        zir_garanti=zir_garanti,
        vaziat="paziresh",
        gheymat=0,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def tashkhis(db: Session, redis: Any, ticket_id: int, gheymat: int) -> TicketLap:
    row = db.get(TicketLap, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="تیکت پیدا نشد")
    if row.vaziat != "paziresh":
        raise HTTPException(status_code=409, detail="فقط پذیرش را می‌توان تشخیص داد")
    if row.zir_garanti and gheymat != 0:
        raise HTTPException(status_code=422, detail="دستگاه زیر گارانتی است؛ هزینه باید صفر باشد")
    if not row.zir_garanti and gheymat < 1:
        raise HTTPException(status_code=422, detail="برای دستگاه بدون گارانتی باید هزینه ثبت شود")
    row.vaziat = "tashkhis"
    row.gheymat = gheymat
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def tamir(db: Session, redis: Any, ticket_id: int) -> TicketLap:
    row = db.get(TicketLap, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="تیکت پیدا نشد")
    if row.vaziat != "tashkhis":
        raise HTTPException(status_code=409, detail="ابتدا باید تشخیص ثبت شود")
    row.vaziat = "tamir"
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def amade(db: Session, redis: Any, ticket_id: int) -> TicketLap:
    row = db.get(TicketLap, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="تیکت پیدا نشد")
    if row.vaziat != "tamir":
        raise HTTPException(status_code=409, detail="تعمیر هنوز شروع نشده است")
    row.vaziat = "amade_tahvil"
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def tedad_baz(db: Session, redis: Any, settings) -> dict:
    raw = redis.get("laptop:baz")
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    tedad = len(db.scalars(select(TicketLap).where(TicketLap.vaziat.in_(BAZ))).all())
    payload = {"tedad_baz": tedad, "manba": "database"}
    redis.setex("laptop:baz", settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload
