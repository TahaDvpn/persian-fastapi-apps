from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.komak import CampaignCreate, CampaignOut, KomakCreate, KomakOut
from app.services import komak as svc

router = APIRouter()


@router.post("/campaigns", response_model=CampaignOut, status_code=201)
def create_campaign(body: CampaignCreate, db: Session = Depends(get_db)):
    return svc.create_campaign(db, body.nam, body.hadaf_mablagh)


@router.get("/campaigns", response_model=list[CampaignOut])
def list_campaigns(db: Session = Depends(get_db)):
    return svc.list_campaigns(db)


@router.post("/campaigns/{campaign_id}/komak", response_model=KomakOut, status_code=201)
def add_komak(campaign_id: int, body: KomakCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.add_komak(db, redis, campaign_id, body.nam_komakkonande, body.mablagh)


@router.get("/campaigns/{campaign_id}/kholase")
def kholase(campaign_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.kholase(db, redis, get_settings(), campaign_id)


@router.post("/campaigns/{campaign_id}/bastan", response_model=CampaignOut)
def bastan(campaign_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.bastan(db, redis, campaign_id)
