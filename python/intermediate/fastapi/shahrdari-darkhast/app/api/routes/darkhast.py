from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.darkhast import DarkhastCreate, DarkhastOut, PishraftBody
from app.services import darkhast as svc

router = APIRouter()


@router.post("/darkhast", response_model=DarkhastOut, status_code=201)
def create_darkhast(body: DarkhastCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.create_darkhast(db, redis, body.nam_shahrvand, body.noe, body.tozih)


@router.get("/darkhast", response_model=list[DarkhastOut])
def list_darkhast(db: Session = Depends(get_db)):
    return svc.list_darkhast(db)


@router.post("/darkhast/{darkhast_id}/pishraft", response_model=DarkhastOut)
def pishraft(darkhast_id: int, body: PishraftBody, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.pishraft(db, redis, darkhast_id, body.vaziat)


@router.get("/amar")
def amar(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.amar(db, redis, get_settings())
