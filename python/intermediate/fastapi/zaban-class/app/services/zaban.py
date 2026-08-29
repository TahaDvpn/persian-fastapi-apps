from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.entities import Kelas, Sabtenam

ZABANHA = frozenset({"en", "de", "fr", "ar", "fa"})
SATHHA = frozenset({"A1", "A2", "B1", "B2", "C1"})


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any, kelas_id: int) -> None:
    redis.delete(f"zaban:list:{kelas_id}")


def create_kelas(db: Session, nam: str, zaban: str, sath: str, zarfiat: int, gheymat: int) -> Kelas:
    zaban = zaban.lower()
    sath = sath.upper()
    if zaban not in ZABANHA:
        raise HTTPException(status_code=422, detail="زبان پشتیبانی نمی‌شود")
    if sath not in SATHHA:
        raise HTTPException(status_code=422, detail="سطح نامعتبر است")
    if db.scalar(select(Kelas).where(Kelas.nam == nam)):
        raise HTTPException(status_code=409, detail="کلاس با این نام وجود دارد")
    row = Kelas(nam=nam, zaban=zaban, sath=sath, zarfiat=zarfiat, gheymat=gheymat)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_kelas(db: Session) -> list[Kelas]:
    return list(db.scalars(select(Kelas).order_by(Kelas.id)).all())


def sabtenam(db: Session, redis: Any, kelas_id: int, nam_daneshjo: str, sath_daneshjo: str) -> Sabtenam:
    kelas = db.get(Kelas, kelas_id)
    if not kelas:
        raise HTTPException(status_code=404, detail="کلاس پیدا نشد")
    sath_daneshjo = sath_daneshjo.upper()
    if sath_daneshjo not in SATHHA:
        raise HTTPException(status_code=422, detail="سطح نامعتبر است")
    if sath_daneshjo != kelas.sath:
        raise HTTPException(status_code=422, detail="سطح دانشجو با کلاس یکی نیست")
    if db.scalar(select(Sabtenam).where(Sabtenam.kelas_id == kelas_id, Sabtenam.nam_daneshjo == nam_daneshjo)):
        raise HTTPException(status_code=409, detail="این دانشجو در این کلاس ثبت شده است")
    tedad = int(db.scalar(select(func.count()).select_from(Sabtenam).where(Sabtenam.kelas_id == kelas_id)) or 0)
    if tedad >= kelas.zarfiat:
        raise HTTPException(status_code=409, detail="ظرفیت کلاس تکمیل است")
    row = Sabtenam(kelas_id=kelas_id, nam_daneshjo=nam_daneshjo, sath_daneshjo=sath_daneshjo)
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis, kelas_id)
    return row


def cancel(db: Session, redis: Any, sabtenam_id: int) -> None:
    row = db.get(Sabtenam, sabtenam_id)
    if not row:
        raise HTTPException(status_code=404, detail="ثبت‌نام پیدا نشد")
    kelas_id = row.kelas_id
    db.delete(row)
    db.commit()
    _bust(redis, kelas_id)


def class_list(db: Session, redis: Any, settings, kelas_id: int) -> dict:
    kelas = db.get(Kelas, kelas_id)
    if not kelas:
        raise HTTPException(status_code=404, detail="کلاس پیدا نشد")
    key = f"zaban:list:{kelas_id}"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    rows = list(db.scalars(select(Sabtenam).where(Sabtenam.kelas_id == kelas_id).order_by(Sabtenam.id)).all())
    payload = {
        "kelas_id": kelas_id,
        "nam": kelas.nam,
        "zaban": kelas.zaban,
        "sath": kelas.sath,
        "zarfiat": kelas.zarfiat,
        "tedad": len(rows),
        "mande": kelas.zarfiat - len(rows),
        "daneshjoha": [{"id": r.id, "nam_daneshjo": r.nam_daneshjo, "sath_daneshjo": r.sath_daneshjo} for r in rows],
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload
