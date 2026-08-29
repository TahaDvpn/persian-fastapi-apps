from typing import Any

from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.schemas.moshavere import OstadCreate, OstadOut, RezervCreate, RezervOut, SlotCreate, SlotOut
from app.services import moshavere as svc

router = APIRouter()


@router.post("/ostad", response_model=OstadOut, status_code=201)
def create_ostad(body: OstadCreate, db: Session = Depends(get_db)):
    return svc.create_ostad(db, body.nam, body.grooh_amoozeshi)


@router.post("/slot", response_model=SlotOut, status_code=201)
def create_slot(body: SlotCreate, db: Session = Depends(get_db)):
    return svc.create_slot(db, body.ostad_id, body.starts_at, body.ends_at, body.zarfiat)


@router.post("/slot/{slot_id}/rezerv", response_model=RezervOut, status_code=201)
def rezerv(slot_id: int, body: RezervCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.rezerv(db, redis, slot_id, body.nam_daneshjo)


@router.get("/slot/{slot_id}")
def slot_detail(slot_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return svc.slot_detail(db, redis, get_settings(), slot_id)


@router.delete("/rezerv/{rezerv_id}", status_code=204)
def cancel_rezerv(rezerv_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    svc.cancel_rezerv(db, redis, rezerv_id)
    return Response(status_code=204)
