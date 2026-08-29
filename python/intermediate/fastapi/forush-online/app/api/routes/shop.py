from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Mahsul, Sefarsh
from app.schemas.shop import MahsulCreate, MahsulOut, SefarshCreate, SefarshOut
from app.services import shop

router = APIRouter()


@router.post("/mahsulha", response_model=MahsulOut, status_code=201)
def create_m(body: MahsulCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return shop.create_mahsul(db, redis, body.nam, body.gheymat, body.mojudi)


@router.get("/mahsulha", response_model=list[MahsulOut])
def list_m(db: Session = Depends(get_db)):
    return db.scalars(select(Mahsul).order_by(Mahsul.id)).all()


@router.post("/sefarshha", response_model=SefarshOut, status_code=201)
def create_s(body: SefarshCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return shop.sefarsh(db, redis, body.mahsul_id, body.tedad, body.nam_kharidar, body.shomare_tamas)


@router.get("/sefarshha", response_model=list[SefarshOut])
def list_s(db: Session = Depends(get_db)):
    return db.scalars(select(Sefarsh).order_by(Sefarsh.id)).all()


@router.post("/sefarshha/{sid}/laghv", response_model=SefarshOut)
def laghv(sid: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return shop.laghv(db, redis, sid)


@router.get("/mahsulha/{mid}/mojudi")
def mojudi(mid: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return shop.mojudi(db, redis, get_settings(), mid)
