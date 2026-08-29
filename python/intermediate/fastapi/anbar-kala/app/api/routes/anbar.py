from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Harekat, Kala
from app.schemas.anbar import HarekatCreate, HarekatOut, KalaCreate, KalaOut
from app.services import anbar

router = APIRouter()


@router.post("/kalaha", response_model=KalaOut, status_code=201)
def create_kala(body: KalaCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return anbar.create_kala(db, redis, body.nam, body.shomare_sku, body.tedad, body.hadaghal, body.gheymat)


@router.get("/kalaha", response_model=list[KalaOut])
def list_kala(db: Session = Depends(get_db)):
    return db.scalars(select(Kala).order_by(Kala.id)).all()


@router.post("/harekatha", response_model=HarekatOut, status_code=201)
def create_h(body: HarekatCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return anbar.harekat(db, redis, body.kala_id, body.noe, body.tedad)


@router.get("/harekatha", response_model=list[HarekatOut])
def list_h(db: Session = Depends(get_db)):
    return db.scalars(select(Harekat).order_by(Harekat.id)).all()


@router.get("/kalaha/kasri")
def kasri(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return anbar.kasri(db, redis, get_settings())
