from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Sabtenam, Tour


def _key(tour_id: int) -> str:
    return f"tour:zarfiat:{tour_id}"


def _takhsis(db: Session, tour: Tour) -> int:
    return sum(s.tedad_nafar for s in db.scalars(select(Sabtenam).where(Sabtenam.tour_id == tour.id, Sabtenam.vaziat == "taeed")).all())


def create_tour(db: Session, nam: str, maghsad: str, zarfiat: int, gheymat: float) -> Tour:
    row = Tour(nam=nam, maghsad=maghsad, zarfiat=zarfiat, gheymat=gheymat, vaziat="baz")
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def baste_kardan(db: Session, redis: Any, tour_id: int) -> Tour:
    tour = db.get(Tour, tour_id)
    if not tour:
        raise HTTPException(status_code=404, detail="تور پیدا نشد")
    tour.vaziat = "baste"
    db.commit()
    db.refresh(tour)
    redis.delete(_key(tour_id))
    return tour


def sabt(db: Session, redis: Any, tour_id: int, nam_mosafer: str, shomare_melli: str, tedad_nafar: int) -> Sabtenam:
    tour = db.get(Tour, tour_id)
    if not tour:
        raise HTTPException(status_code=404, detail="تور پیدا نشد")
    if tour.vaziat != "baz":
        raise HTTPException(status_code=422, detail="ثبت‌نام این تور بسته است")
    dup = db.scalar(
        select(Sabtenam).where(Sabtenam.tour_id == tour_id, Sabtenam.shomare_melli == shomare_melli)
    )
    if dup:
        raise HTTPException(status_code=409, detail="این کد ملی قبلاً برای این تور ثبت شده است")
    mandeh = tour.zarfiat - _takhsis(db, tour)
    vaziat = "taeed" if tedad_nafar <= mandeh else "entezar"
    if vaziat == "entezar" and tedad_nafar > tour.zarfiat:
        raise HTTPException(status_code=422, detail="تعداد نفر از کل ظرفیت تور بیشتر است")
    row = Sabtenam(
        tour_id=tour_id,
        nam_mosafer=nam_mosafer,
        shomare_melli=shomare_melli,
        tedad_nafar=tedad_nafar,
        vaziat=vaziat,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    redis.delete(_key(tour_id))
    return row


def zarfiat(db: Session, redis: Any, settings, tour_id: int) -> dict:
    tour = db.get(Tour, tour_id)
    if not tour:
        raise HTTPException(status_code=404, detail="تور پیدا نشد")
    raw = redis.get(_key(tour_id))
    if raw:
        payload = json.loads(raw.decode() if isinstance(raw, bytes) else raw)
        payload["manba"] = "cache"
        return payload
    mandeh = tour.zarfiat - _takhsis(db, tour)
    payload = {"tour_id": tour_id, "zarfiat": tour.zarfiat, "mande": mandeh, "manba": "database"}
    redis.setex(_key(tour_id), settings.cache_ttl_seconds, json.dumps({k: v for k, v in payload.items() if k != "manba"}))
    return payload
