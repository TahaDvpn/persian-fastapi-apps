from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Gol
from app.schemas.payloads import GolCreate, GolOut, SefareshCreate, SefareshOut
from app.services import logic

router = APIRouter()


@router.post("/gol", response_model=GolOut, status_code=201)
def create_gol(body: GolCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_gol(db, redis, body.nam, body.rang, body.gheymat, body.mojoodi)


@router.get("/gol", response_model=list[GolOut])
def list_gol(db: Session = Depends(get_db)):
    return db.scalars(select(Gol).order_by(Gol.id)).all()


@router.get("/gol/{gol_id}/mojoodi")
def mojoodi(gol_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.mojoodi(db, redis, get_settings(), gol_id)


@router.post("/sefaresh", response_model=SefareshOut, status_code=201)
def create_sefaresh(body: SefareshCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_sefaresh(db, redis, body.gol_id, body.nam_kharidar, body.tedad, body.matn_cart)


@router.post("/sefaresh/{sefaresh_id}/laghv", response_model=SefareshOut)
def laghv(sefaresh_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.laghv_sefaresh(db, redis, sefaresh_id)
