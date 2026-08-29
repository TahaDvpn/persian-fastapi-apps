from datetime import date
from typing import Any

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.nobat import NobatCreate, NobatOut, PezeshkCreate, PezeshkOut
from app.services import nobat as svc

router = APIRouter()


@router.post("/pezeshk", response_model=PezeshkOut, status_code=201)
def create_pezeshk(body: PezeshkCreate, db: Session = Depends(get_db)):
    return svc.create_pezeshk(db, body.nam, body.takhasos)


@router.get("/pezeshk", response_model=list[PezeshkOut])
def list_pezeshk(db: Session = Depends(get_db)):
    return svc.list_pezeshk(db)


@router.post("/nobat", response_model=NobatOut, status_code=201)
def create_nobat(body: NobatCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.create_nobat(db, redis, get_settings(), body.pezeshk_id, body.nam_bimar, body.starts_at, body.ends_at)


@router.delete("/nobat/{nobat_id}", status_code=204)
def cancel_nobat(nobat_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    svc.cancel_nobat(db, redis, nobat_id)
    return Response(status_code=204)


@router.get("/pezeshk/{pezeshk_id}/barname")
def barname(
    pezeshk_id: int,
    on_date: date = Query(...),
    db: Session = Depends(get_db),
    redis: Any = Depends(get_redis),
):
    return svc.barname(db, redis, get_settings(), pezeshk_id, on_date)
