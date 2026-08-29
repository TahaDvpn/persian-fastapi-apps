from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Eshterak, Ozv
from app.schemas.club import EshterakCreate, EshterakOut, HozurCreate, HozurOut, OzvCreate, OzvOut
from app.services import club

router = APIRouter()


@router.post("/ozvha", response_model=OzvOut, status_code=201)
def create_ozv(body: OzvCreate, db: Session = Depends(get_db)):
    return club.create_ozv(db, body.nam, body.shomare_ozv, body.telephone)


@router.get("/ozvha", response_model=list[OzvOut])
def list_ozv(db: Session = Depends(get_db)):
    return db.scalars(select(Ozv).order_by(Ozv.id)).all()


@router.post("/eshterakha", response_model=EshterakOut, status_code=201)
def create_eshterak(body: EshterakCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return club.create_eshterak(db, redis, body.ozv_id, body.noe, body.gheymat, body.tarikh_payan)


@router.get("/eshterakha", response_model=list[EshterakOut])
def list_eshterak(db: Session = Depends(get_db)):
    return db.scalars(select(Eshterak).order_by(Eshterak.id)).all()


@router.post("/hozurha", response_model=HozurOut, status_code=201)
def sabt_hozur(body: HozurCreate, db: Session = Depends(get_db)):
    return club.sabt_hozur(db, body.ozv_id)


@router.get("/amar/faal")
def amar_faal(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return club.amar_faal(db, redis, get_settings())
