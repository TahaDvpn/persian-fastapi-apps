from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import BimeName, Darkhast
from app.schemas.bime import BimeCreate, BimeOut, DarkhastCreate, DarkhastOut
from app.services import bime

router = APIRouter()


@router.post("/bimeha", response_model=BimeOut, status_code=201)
def create_bime(body: BimeCreate, db: Session = Depends(get_db)):
    return bime.create_bime(db, body.shomare_bime, body.nam_bimegozar, body.saghf_pushesh)


@router.get("/bimeha", response_model=list[BimeOut])
def list_bime(db: Session = Depends(get_db)):
    return db.scalars(select(BimeName).order_by(BimeName.id)).all()


@router.post("/bimeha/{bime_id}/laghv", response_model=BimeOut)
def laghv(bime_id: int, db: Session = Depends(get_db)):
    return bime.laghv(db, bime_id)


@router.post("/darkhastha", response_model=DarkhastOut, status_code=201)
def sabt(body: DarkhastCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return bime.sabt_darkhast(db, redis, body.bime_id, body.mablagh, body.sharh)


@router.post("/darkhastha/{darkhast_id}/tasvib", response_model=DarkhastOut)
def tasvib(darkhast_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return bime.tasvib(db, redis, darkhast_id)


@router.post("/darkhastha/{darkhast_id}/rad", response_model=DarkhastOut)
def rad(darkhast_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return bime.rad(db, redis, darkhast_id)


@router.get("/darkhastha", response_model=list[DarkhastOut])
def list_d(db: Session = Depends(get_db)):
    return db.scalars(select(Darkhast).order_by(Darkhast.id)).all()


@router.get("/amar/montazer")
def amar(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return bime.amar(db, redis, get_settings())
