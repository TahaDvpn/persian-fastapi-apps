from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.graphic import BasteCreate, BasteOut, SefareshCreate, SefareshOut, VaziatBody
from app.services import graphic as svc

router = APIRouter()


@router.post("/baste", response_model=BasteOut, status_code=201)
def create_baste(body: BasteCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.create_baste(db, redis, body.nam, body.gheymat, body.tedad_rooz)


@router.get("/baste")
def list_baste(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.list_baste(db, redis, get_settings())


@router.post("/sefaresh", response_model=SefareshOut, status_code=201)
def create_sefaresh(body: SefareshCreate, db: Session = Depends(get_db)):
    return svc.create_sefaresh(db, body.baste_id, body.nam_moshtari, body.tozih, body.shoro)


@router.get("/sefaresh", response_model=list[SefareshOut])
def list_sefaresh(db: Session = Depends(get_db)):
    return svc.list_sefaresh(db)


@router.post("/sefaresh/{sefaresh_id}/vaziat", response_model=SefareshOut)
def pishraft(sefaresh_id: int, body: VaziatBody, db: Session = Depends(get_db)):
    return svc.pishraft(db, sefaresh_id, body.vaziat)
