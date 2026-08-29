from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Gharardad, Melk
from app.schemas.ejare import GharardadCreate, GharardadOut, MelkCreate, MelkOut
from app.services import ejare

router = APIRouter()


@router.post("/melkha", response_model=MelkOut, status_code=201)
def create_melk(body: MelkCreate, db: Session = Depends(get_db)):
    return ejare.create_melk(db, body.nam, body.address, body.gheymat_mahane)


@router.get("/melkha", response_model=list[MelkOut])
def list_melk(db: Session = Depends(get_db)):
    return db.scalars(select(Melk).order_by(Melk.id)).all()


@router.post("/gharardadha", response_model=GharardadOut, status_code=201)
def create_g(body: GharardadCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return ejare.create_gharardad(
        db, redis, body.melk_id, body.nam_mostajer, body.shomare_melli, body.tarikh_shoro, body.tarikh_payan
    )


@router.get("/gharardadha", response_model=list[GharardadOut])
def list_g(db: Session = Depends(get_db)):
    return db.scalars(select(Gharardad).order_by(Gharardad.id)).all()


@router.post("/gharardadha/{gid}/payan", response_model=GharardadOut)
def payan(gid: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return ejare.payan(db, redis, gid)


@router.get("/amar/faal")
def amar(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return ejare.amar(db, redis, get_settings())
