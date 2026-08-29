from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.entities import Kelas, Sabtenam


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any, kelas_id: int) -> None:
    redis.delete(f"music:kelas:{kelas_id}")


def _tedad_ghabool(db: Session, kelas_id: int) -> int:
    return int(
        db.scalar(select(func.count()).select_from(Sabtenam).where(Sabtenam.kelas_id == kelas_id, Sabtenam.vaziat == "ghabool"))
        or 0
    )


def create_kelas(db: Session, nam: str, saz: str, zarfiat: int, gheymat: int) -> Kelas:
    if db.scalar(select(Kelas).where(Kelas.nam == nam)):
        raise HTTPException(status_code=409, detail="کلاس با این نام وجود دارد")
    row = Kelas(nam=nam, saz=saz, zarfiat=zarfiat, gheymat=gheymat)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_kelas(db: Session) -> list[Kelas]:
    return list(db.scalars(select(Kelas).order_by(Kelas.id)).all())


def sabtenam(db: Session, redis: Any, kelas_id: int, nam_honarjooz: str) -> Sabtenam:
    kelas = db.get(Kelas, kelas_id)
    if not kelas:
        raise HTTPException(status_code=404, detail="کلاس پیدا نشد")
    if db.scalar(select(Sabtenam).where(Sabtenam.kelas_id == kelas_id, Sabtenam.nam_honarjooz == nam_honarjooz)):
        raise HTTPException(status_code=409, detail="این هنرجو از قبل در این کلاس ثبت شده است")
    vaziat = "ghabool" if _tedad_ghabool(db, kelas_id) < kelas.zarfiat else "waitlist"
    row = Sabtenam(kelas_id=kelas_id, nam_honarjooz=nam_honarjooz, vaziat=vaziat)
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
    was_ghabool = row.vaziat == "ghabool"
    db.delete(row)
    db.commit()
    # با لغو پذیرفته‌شده، نفر اول لیست انتظار ارتقا می‌یابد
    if was_ghabool:
        nxt = db.scalar(
            select(Sabtenam).where(Sabtenam.kelas_id == kelas_id, Sabtenam.vaziat == "waitlist").order_by(Sabtenam.id)
        )
        if nxt:
            nxt.vaziat = "ghabool"
            db.commit()
    _bust(redis, kelas_id)


def detail(db: Session, redis: Any, settings, kelas_id: int) -> dict:
    kelas = db.get(Kelas, kelas_id)
    if not kelas:
        raise HTTPException(status_code=404, detail="کلاس پیدا نشد")
    key = f"music:kelas:{kelas_id}"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    rows = list(db.scalars(select(Sabtenam).where(Sabtenam.kelas_id == kelas_id).order_by(Sabtenam.id)).all())
    payload = {
        "kelas_id": kelas_id,
        "nam": kelas.nam,
        "saz": kelas.saz,
        "zarfiat": kelas.zarfiat,
        "tedad_ghabool": sum(1 for r in rows if r.vaziat == "ghabool"),
        "tedad_waitlist": sum(1 for r in rows if r.vaziat == "waitlist"),
        "honarjoozha": [{"id": r.id, "nam_honarjooz": r.nam_honarjooz, "vaziat": r.vaziat} for r in rows],
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload
