from typing import Any

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.tarjome import SefareshCreate, SefareshOut, VaziatBody
from app.services import tarjome as svc

router = APIRouter()


@router.get("/pishnahad-gheymat")
def pishnahad(
    tedad_kalame: int = Query(..., ge=1),
    zaban_mabda: str = Query(...),
    zaban_maghsad: str = Query(...),
    redis: Any = Depends(get_redis),
):
    return svc.pishnahad(redis, get_settings(), tedad_kalame, zaban_mabda, zaban_maghsad)


@router.post("/sefaresh", response_model=SefareshOut, status_code=201)
def create_sefaresh(body: SefareshCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.create_sefaresh(db, redis, get_settings(), body.nam_moshtari, body.zaban_mabda, body.zaban_maghsad, body.tedad_kalame)


@router.get("/sefaresh", response_model=list[SefareshOut])
def list_sefaresh(db: Session = Depends(get_db)):
    return svc.list_sefaresh(db)


@router.post("/sefaresh/{sefaresh_id}/vaziat", response_model=SefareshOut)
def pishraft(sefaresh_id: int, body: VaziatBody, db: Session = Depends(get_db)):
    return svc.pishraft(db, sefaresh_id, body.vaziat)
