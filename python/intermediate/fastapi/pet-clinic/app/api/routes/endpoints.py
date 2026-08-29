from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import HeyvanKhanegi
from app.schemas.payloads import HeyvanCreate, HeyvanOut, ViziteCreate, ViziteOut
from app.services import logic

router = APIRouter()


@router.post("/heyvan", response_model=HeyvanOut, status_code=201)
def create_heyvan(body: HeyvanCreate, db: Session = Depends(get_db)):
    return logic.create_heyvan(db, body.nam, body.noe, body.nam_saheb, body.sen_sal)


@router.get("/heyvan", response_model=list[HeyvanOut])
def list_heyvan(db: Session = Depends(get_db)):
    return db.scalars(select(HeyvanKhanegi).order_by(HeyvanKhanegi.id)).all()


@router.post("/vizite", response_model=ViziteOut, status_code=201)
def create_vizite(body: ViziteCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_vizite(db, redis, body.heyvan_id, body.tarikh_saat, body.elat, body.hazine)


@router.post("/vizite/{vizite_id}/anjam", response_model=ViziteOut)
def anjam(vizite_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.anjam_vizite(db, redis, vizite_id)


@router.get("/heyvan/{heyvan_id}/badi")
def badi(heyvan_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.vizite_badi(db, redis, get_settings(), heyvan_id)
