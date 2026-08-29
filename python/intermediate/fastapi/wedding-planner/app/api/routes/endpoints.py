"""مسیرهای HTTP برنامه‌ریز عروسی."""
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends
from typing import Any

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Aroosi, KarChecklist
from app.schemas.payloads import AroosiCreate, AroosiOut, KarCreate, KarOut
from app.services import logic

router = APIRouter()


@router.post("/aroosi", response_model=AroosiOut, status_code=201)
def create_aroosi(body: AroosiCreate, db: Session = Depends(get_db)):
    return logic.create_aroosi(db, body.nam_aroos, body.nam_damad, body.tarikh, body.shahr)


@router.get("/aroosi", response_model=list[AroosiOut])
def list_aroosi(db: Session = Depends(get_db)):
    return db.scalars(select(Aroosi).order_by(Aroosi.id)).all()


@router.post("/aroosi/{aroosi_id}/kar", response_model=KarOut, status_code=201)
def add_kar(aroosi_id: int, body: KarCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.add_kar(db, redis, aroosi_id, body.onvan, body.tartib, body.tozih)


@router.get("/aroosi/{aroosi_id}/kar", response_model=list[KarOut])
def list_kar(aroosi_id: int, db: Session = Depends(get_db)):
    return db.scalars(select(KarChecklist).where(KarChecklist.aroosi_id == aroosi_id).order_by(KarChecklist.tartib)).all()


@router.post("/kar/{kar_id}/anjam", response_model=KarOut)
def anjam_kar(kar_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.anjam_kar(db, redis, kar_id)


@router.get("/aroosi/{aroosi_id}/mande")
def mande(aroosi_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.mande(db, redis, get_settings(), aroosi_id)
