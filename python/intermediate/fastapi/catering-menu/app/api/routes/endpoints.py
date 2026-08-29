from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import SefareshPazi
from app.schemas.payloads import BasteCreate, BasteOut, SefareshCreate, SefareshOut
from app.services import logic

router = APIRouter()


@router.post("/baste", response_model=BasteOut, status_code=201)
def create_baste(body: BasteCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_baste(db, redis, body.nam, body.gheymat_nafar, body.min_nafar, body.max_nafar, body.faal)


@router.get("/baste")
def list_baste(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.list_baste(db, redis, get_settings())


@router.post("/sefaresh", response_model=SefareshOut, status_code=201)
def create_sefaresh(body: SefareshCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_sefaresh(db, redis, body.baste_id, body.nam_moshtari, body.tedad_nafar, body.tarikh)


@router.get("/sefaresh", response_model=list[SefareshOut])
def list_sefaresh(db: Session = Depends(get_db)):
    return db.scalars(select(SefareshPazi).order_by(SefareshPazi.id)).all()


@router.post("/sefaresh/{sefaresh_id}/laghv", response_model=SefareshOut)
def laghv(sefaresh_id: int, db: Session = Depends(get_db)):
    return logic.laghv_sefaresh(db, sefaresh_id)
