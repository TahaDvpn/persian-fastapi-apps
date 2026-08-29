"""منطق تعمیر موبایل: سریال یکتا در تیکت باز و گردش وضعیت."""
from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import TicketTamirGooshi

BAZ = {"darkhast", "tashkhis", "dar_tamir"}


def _decode(raw: Any) -> str:
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any) -> None:
    redis.delete("mobile:baz")


def create_ticket(db: Session, redis: Any, model_gooshi: str, shomare_serie: str, nam_moshtari: str, moshkel: str) -> TicketTamirGooshi:
    existing = db.scalars(
        select(TicketTamirGooshi).where(
            TicketTamirGooshi.shomare_serie == shomare_serie, TicketTamirGooshi.vaziat.in_(BAZ)
        )
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail="برای این سریال تیکت باز وجود دارد")
    row = TicketTamirGooshi(
        model_gooshi=model_gooshi,
        shomare_serie=shomare_serie,
        nam_moshtari=nam_moshtari,
        moshkel=moshkel,
        vaziat="darkhast",
        gheymat_takhmim=0,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def tashkhis(db: Session, redis: Any, ticket_id: int, gheymat_takhmim: int) -> TicketTamirGooshi:
    row = db.get(TicketTamirGooshi, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="تیکت پیدا نشد")
    if row.vaziat != "darkhast":
        raise HTTPException(status_code=409, detail="فقط درخواست را می‌توان تشخیص داد")
    row.vaziat = "tashkhis"
    row.gheymat_takhmim = gheymat_takhmim
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def tamir(db: Session, redis: Any, ticket_id: int) -> TicketTamirGooshi:
    row = db.get(TicketTamirGooshi, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="تیکت پیدا نشد")
    if row.vaziat != "tashkhis":
        raise HTTPException(status_code=409, detail="ابتدا باید تشخیص ثبت شود")
    row.vaziat = "dar_tamir"
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def tahvil(db: Session, redis: Any, ticket_id: int) -> TicketTamirGooshi:
    row = db.get(TicketTamirGooshi, ticket_id)
    if not row:
        raise HTTPException(status_code=404, detail="تیکت پیدا نشد")
    if row.vaziat != "dar_tamir":
        raise HTTPException(status_code=409, detail="تعمیر هنوز تمام نشده است")
    row.vaziat = "tahvil_shode"
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def tedad_baz(db: Session, redis: Any, settings) -> dict:
    raw = redis.get("mobile:baz")
    if raw:
        payload = json.loads(_decode(raw))
        payload["manba"] = "cache"
        return payload
    tedad = len(db.scalars(select(TicketTamirGooshi).where(TicketTamirGooshi.vaziat.in_(BAZ))).all())
    payload = {"tedad_baz": tedad, "manba": "database"}
    redis.setex("mobile:baz", settings.cache_ttl_seconds, json.dumps({**payload, "manba": "database"}))
    return payload
