from typing import Any

from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.khabgah import OtaghCreate, OtaghOut, TakhsisCreate, TakhsisOut
from app.services import khabgah as svc

router = APIRouter()


@router.post("/otagh", response_model=OtaghOut, status_code=201)
def create_otagh(body: OtaghCreate, db: Session = Depends(get_db)):
    return svc.create_otagh(db, body.shomare, body.zarfiat, body.jensiat)


@router.get("/otagh", response_model=list[OtaghOut])
def list_otagh(db: Session = Depends(get_db)):
    return svc.list_otagh(db)


@router.post("/takhsis", response_model=TakhsisOut, status_code=201)
def assign(body: TakhsisCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.assign(db, redis, body.otagh_id, body.nam_daneshjo, body.jensiat, body.shomare_daneshjoi)


@router.delete("/takhsis/{takhsis_id}", status_code=204)
def azad(takhsis_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    svc.azad(db, redis, takhsis_id)
    return Response(status_code=204)


@router.get("/otagh/{otagh_id}/eshghal")
def eshghal(otagh_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.eshghal(db, redis, get_settings(), otagh_id)
