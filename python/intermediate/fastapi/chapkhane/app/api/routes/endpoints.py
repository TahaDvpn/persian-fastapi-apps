from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import KarChap
from app.schemas.payloads import KarCreate, KarOut
from app.services import logic

router = APIRouter()


@router.post("/kar", response_model=KarOut, status_code=201)
def create_kar(body: KarCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_kar(db, redis, body.onvan, body.nam_moshtari, body.tedad_safhe, body.rang)


@router.get("/kar", response_model=list[KarOut])
def list_kar(db: Session = Depends(get_db)):
    return db.scalars(select(KarChap).order_by(KarChap.id)).all()


@router.post("/kar/{kar_id}/shoro", response_model=KarOut)
def shoro(kar_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.shoro(db, redis, kar_id)


@router.post("/kar/{kar_id}/amade", response_model=KarOut)
def amade(kar_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.amade(db, redis, kar_id)


@router.get("/saf")
def saf(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.saf_pages(db, redis, get_settings())
