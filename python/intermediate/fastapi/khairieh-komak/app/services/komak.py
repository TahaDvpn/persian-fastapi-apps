from __future__ import annotations

import json
import secrets
from typing import Any

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.entities import Campaign, Komak


def _loads(raw: Any) -> str | None:
    if raw is None:
        return None
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def _jam(db: Session, campaign_id: int) -> int:
    return int(db.scalar(select(func.coalesce(func.sum(Komak.mablagh), 0)).where(Komak.campaign_id == campaign_id)) or 0)


def _bust(redis: Any, campaign_id: int) -> None:
    redis.delete(f"khairieh:kholase:{campaign_id}")


def create_campaign(db: Session, nam: str, hadaf_mablagh: int) -> Campaign:
    if db.scalar(select(Campaign).where(Campaign.nam == nam)):
        raise HTTPException(status_code=409, detail="کمپین با این نام از قبل وجود دارد")
    row = Campaign(nam=nam, hadaf_mablagh=hadaf_mablagh, vaziat="baz")
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_campaigns(db: Session) -> list[Campaign]:
    return list(db.scalars(select(Campaign).order_by(Campaign.id)).all())


def add_komak(db: Session, redis: Any, campaign_id: int, nam_komakkonande: str, mablagh: int) -> Komak:
    campaign = db.get(Campaign, campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="کمپین پیدا نشد")
    if campaign.vaziat != "baz":
        raise HTTPException(status_code=409, detail="کمپین بسته است و کمک جدید پذیرفته نمی‌شود")
    jam = _jam(db, campaign_id)
    # کمک نباید از باقی‌مانده هدف بیشتر باشد
    if jam + mablagh > campaign.hadaf_mablagh:
        raise HTTPException(status_code=422, detail="مبلغ کمک از باقی‌مانده هدف بیشتر است")
    row = Komak(
        campaign_id=campaign_id,
        nam_komakkonande=nam_komakkonande,
        mablagh=mablagh,
        shomare_peygiri=secrets.token_hex(8),
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    if jam + mablagh >= campaign.hadaf_mablagh:
        campaign.vaziat = "baste"
        db.commit()
    _bust(redis, campaign_id)
    return row


def bastan(db: Session, redis: Any, campaign_id: int) -> Campaign:
    campaign = db.get(Campaign, campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="کمپین پیدا نشد")
    if campaign.vaziat != "baz":
        raise HTTPException(status_code=409, detail="کمپین از قبل بسته است")
    campaign.vaziat = "baste"
    db.commit()
    db.refresh(campaign)
    _bust(redis, campaign_id)
    return campaign


def kholase(db: Session, redis: Any, settings, campaign_id: int) -> dict:
    campaign = db.get(Campaign, campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="کمپین پیدا نشد")
    key = f"khairieh:kholase:{campaign_id}"
    cached = _loads(redis.get(key))
    if cached:
        payload = json.loads(cached)
        payload["source"] = "cache"
        return payload
    jam = _jam(db, campaign_id)
    payload = {
        "campaign_id": campaign_id,
        "nam": campaign.nam,
        "hadaf_mablagh": campaign.hadaf_mablagh,
        "jam_komak": jam,
        "mande": campaign.hadaf_mablagh - jam,
        "vaziat": campaign.vaziat,
        "source": "database",
    }
    redis.setex(key, settings.cache_ttl_seconds, json.dumps({**payload, "source": "database"}))
    return payload
