from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Darkhast

NOEHA = frozenset({"asfalt", "cheragh", "fazelab", "park"})
# ترتیب مجاز پیشبرد وضعیت
JAHESH = {
    "sabt": {"barresi"},
    "barresi": {"anjam", "rad"},
}


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _bust(redis: Any) -> None:
    redis.delete("shahrdari:amar")


def create_darkhast(db: Session, redis: Any, nam_shahrvand: str, noe: str, tozih: str) -> Darkhast:
    noe = noe.lower()
    if noe not in NOEHA:
        raise HTTPException(status_code=422, detail="نوع درخواست نامعتبر است")
    row = Darkhast(nam_shahrvand=nam_shahrvand, noe=noe, tozih=tozih, vaziat="sabt")
    db.add(row)
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def list_darkhast(db: Session) -> list[Darkhast]:
    return list(db.scalars(select(Darkhast).order_by(Darkhast.id)).all())


def pishraft(db: Session, redis: Any, darkhast_id: int, vaziat: str) -> Darkhast:
    row = db.get(Darkhast, darkhast_id)
    if not row:
        raise HTTPException(status_code=404, detail="درخواست پیدا نشد")
    vaziat = vaziat.lower()
    allowed = JAHESH.get(row.vaziat, set())
    if vaziat not in allowed:
        raise HTTPException(status_code=409, detail="این تغییر وضعیت مجاز نیست")
    row.vaziat = vaziat
    db.commit()
    db.refresh(row)
    _bust(redis)
    return row


def amar(db: Session, redis: Any, settings) -> dict:
    key = "shahrdari:amar"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    rows = list(db.scalars(select(Darkhast)).all())
    baz = [r for r in rows if r.vaziat in {"sabt", "barresi"}]
    by_noe = {n: 0 for n in sorted(NOEHA)}
    for r in baz:
        by_noe[r.noe] += 1
    payload = {"tedad_baz": len(baz), "bar_noe": by_noe, "source": "database"}
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload
