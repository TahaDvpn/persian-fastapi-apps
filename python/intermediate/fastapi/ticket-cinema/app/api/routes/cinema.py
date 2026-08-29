from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Bilit, Sans
from app.schemas.cinema import BilitCreate, BilitOut, SansCreate, SansOut
from app.services import cinema

router = APIRouter()


@router.post("/sansha", response_model=SansOut, status_code=201)
def create_sans(body: SansCreate, db: Session = Depends(get_db)):
    return cinema.create_sans(db, body.nam_film, body.zaman, body.zarfiat, body.gheymat)


@router.get("/sansha", response_model=list[SansOut])
def list_sans(db: Session = Depends(get_db)):
    return db.scalars(select(Sans).order_by(Sans.id)).all()


@router.post("/bilitha", response_model=BilitOut, status_code=201)
def rezerv(body: BilitCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return cinema.rezerv(db, redis, body.sans_id, body.nam_moshtari, body.shomare_sandali)


@router.get("/bilitha", response_model=list[BilitOut])
def list_b(db: Session = Depends(get_db)):
    return db.scalars(select(Bilit).order_by(Bilit.id)).all()


@router.post("/bilitha/{bid}/laghv", response_model=BilitOut)
def laghv(bid: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return cinema.laghv(db, redis, bid)


@router.get("/sansha/{sid}/mande")
def mande(sid: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return cinema.mande(db, redis, get_settings(), sid)
