from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Hamayesh, SabtNam
from app.schemas.hamayesh import HamayeshCreate, HamayeshOut, SabtCreate, SabtOut
from app.services import hamayesh

router = APIRouter()


@router.post("/hamayeshha", response_model=HamayeshOut, status_code=201)
def create_h(body: HamayeshCreate, db: Session = Depends(get_db)):
    return hamayesh.create_hamayesh(db, body.nam, body.tarikh, body.zarfiat, body.gheymat)


@router.get("/hamayeshha", response_model=list[HamayeshOut])
def list_h(db: Session = Depends(get_db)):
    return db.scalars(select(Hamayesh).order_by(Hamayesh.id)).all()


@router.post("/hamayeshha/{hid}/baste", response_model=HamayeshOut)
def baste(hid: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return hamayesh.baste(db, redis, hid)


@router.post("/sabtha", response_model=SabtOut, status_code=201)
def sabt(body: SabtCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return hamayesh.sabt(db, redis, body.hamayesh_id, body.nam_sherkatkonande, body.shomare_melli, body.noe_bilit)


@router.get("/sabtha", response_model=list[SabtOut])
def list_s(db: Session = Depends(get_db)):
    return db.scalars(select(SabtNam).order_by(SabtNam.id)).all()


@router.get("/hamayeshha/{hid}/mande")
def mande(hid: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return hamayesh.mande(db, redis, get_settings(), hid)
