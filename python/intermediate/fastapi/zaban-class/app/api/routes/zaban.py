from typing import Any

from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.zaban import KelasCreate, KelasOut, SabtenamCreate, SabtenamOut
from app.services import zaban as svc

router = APIRouter()


@router.post("/kelas", response_model=KelasOut, status_code=201)
def create_kelas(body: KelasCreate, db: Session = Depends(get_db)):
    return svc.create_kelas(db, body.nam, body.zaban, body.sath, body.zarfiat, body.gheymat)


@router.get("/kelas", response_model=list[KelasOut])
def list_kelas(db: Session = Depends(get_db)):
    return svc.list_kelas(db)


@router.post("/kelas/{kelas_id}/sabtenam", response_model=SabtenamOut, status_code=201)
def sabtenam(kelas_id: int, body: SabtenamCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.sabtenam(db, redis, kelas_id, body.nam_daneshjo, body.sath_daneshjo)


@router.get("/kelas/{kelas_id}/list")
def class_list(kelas_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.class_list(db, redis, get_settings(), kelas_id)


@router.delete("/sabtenam/{sabtenam_id}", status_code=204)
def cancel(sabtenam_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    svc.cancel(db, redis, sabtenam_id)
    return Response(status_code=204)
