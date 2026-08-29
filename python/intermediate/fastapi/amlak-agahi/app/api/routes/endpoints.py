from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import AgahiAmlak
from app.schemas.payloads import AgahiCreate, AgahiOut
from app.services import logic

router = APIRouter()


@router.post("/agahi", response_model=AgahiOut, status_code=201)
def create_agahi(body: AgahiCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_agahi(db, redis, body.onvan, body.noe, body.metraj, body.gheymat, body.mahalle, body.tozih)


@router.get("/agahi", response_model=list[AgahiOut])
def list_agahi(db: Session = Depends(get_db)):
    return db.scalars(select(AgahiAmlak).order_by(AgahiAmlak.id)).all()


@router.get("/agahi/mahalle/{nam}")
def by_mahalle(nam: str, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.jostojo_mahalle(db, redis, get_settings(), nam)


@router.post("/agahi/{agahi_id}/forush", response_model=AgahiOut)
def forush(agahi_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.forush(db, redis, agahi_id)
