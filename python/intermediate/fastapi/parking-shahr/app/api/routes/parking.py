from datetime import datetime
from typing import Any

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.parking import BilitCreate, BilitOut, MantagheCreate, MantagheOut
from app.services import parking as svc

router = APIRouter()


@router.post("/mantaghe", response_model=MantagheOut, status_code=201)
def create_mantaghe(body: MantagheCreate, db: Session = Depends(get_db)):
    return svc.create_mantaghe(db, body.kod, body.nam, body.gheymat_saati)


@router.post("/bilit", response_model=BilitOut, status_code=201)
def issue_bilit(body: BilitCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.issue_bilit(db, redis, body.pelak, body.mantaghe_id, body.saat_shoro, body.tedad_saat)


@router.post("/bilit/{bilit_id}/pardakht", response_model=BilitOut)
def pardakht(bilit_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.pardakht(db, redis, bilit_id)


@router.get("/bilit/check")
def check_pelak(
    pelak: str,
    now: datetime | None = Query(default=None),
    db: Session = Depends(get_db),
    redis: Any = Depends(get_redis),
):
    return svc.check_pelak(db, redis, get_settings(), pelak, now)


@router.post("/bilit/expire-stale")
def expire_stale(
    now: datetime | None = Query(default=None),
    db: Session = Depends(get_db),
    redis: Any = Depends(get_redis),
):
    return {"expired": svc.expire_stale(db, redis, now)}
