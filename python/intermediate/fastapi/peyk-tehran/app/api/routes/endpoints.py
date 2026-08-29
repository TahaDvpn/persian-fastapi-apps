from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import KarPeyk
from app.schemas.payloads import KarCreate, KarOut
from app.services import logic

router = APIRouter()


@router.post("/kar", response_model=KarOut, status_code=201)
def create_kar(body: KarCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_kar(db, redis, body.mabda_mahalle, body.maghsad_mahalle, body.nam_ferestande, body.tozih)


@router.get("/kar", response_model=list[KarOut])
def list_kar(db: Session = Depends(get_db)):
    return db.scalars(select(KarPeyk).order_by(KarPeyk.id)).all()


@router.post("/kar/{kar_id}/shoro", response_model=KarOut)
def shoro(kar_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.shoro(db, redis, kar_id)


@router.post("/kar/{kar_id}/tahvil", response_model=KarOut)
def tahvil(kar_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.tahvil(db, redis, kar_id)


@router.get("/faal")
def faal(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.faal(db, redis, get_settings())
