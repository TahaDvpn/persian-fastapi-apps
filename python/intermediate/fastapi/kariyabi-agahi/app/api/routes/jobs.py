from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Agahi, Darkhast
from app.schemas.jobs import AgahiCreate, AgahiOut, DarkhastCreate, DarkhastOut
from app.services import jobs

router = APIRouter()


@router.post("/agahiha", response_model=AgahiOut, status_code=201)
def create_agahi(body: AgahiCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return jobs.create_agahi(db, redis, body.onvan, body.nam_sherkat, body.shahr, body.gheymat_hoghugh)


@router.get("/agahiha", response_model=list[AgahiOut])
def list_agahi(db: Session = Depends(get_db)):
    return db.scalars(select(Agahi).order_by(Agahi.id)).all()


@router.post("/agahiha/{agahi_id}/baste", response_model=AgahiOut)
def baste(agahi_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return jobs.baste_kardan(db, redis, agahi_id)


@router.post("/darkhastha", response_model=DarkhastOut, status_code=201)
def darkhast(body: DarkhastCreate, db: Session = Depends(get_db)):
    return jobs.ersal_darkhast(db, body.agahi_id, body.nam_motaghazi, body.shomare_tamas, body.matn)


@router.get("/darkhastha", response_model=list[DarkhastOut])
def list_darkhast(db: Session = Depends(get_db)):
    return db.scalars(select(Darkhast).order_by(Darkhast.id)).all()


@router.get("/amar/baz")
def amar(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return jobs.amar_baz(db, redis, get_settings())
