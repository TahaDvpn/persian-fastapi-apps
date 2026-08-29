from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import TicketLap
from app.schemas.payloads import TashkhisBody, TicketCreate, TicketOut
from app.services import logic

router = APIRouter()


@router.post("/ticket", response_model=TicketOut, status_code=201)
def create_ticket(body: TicketCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_ticket(
        db, redis, body.brand, body.model, body.shomare_serie, body.nam_moshtari, body.moshkel, body.zir_garanti
    )


@router.get("/ticket", response_model=list[TicketOut])
def list_ticket(db: Session = Depends(get_db)):
    return db.scalars(select(TicketLap).order_by(TicketLap.id)).all()


@router.post("/ticket/{ticket_id}/tashkhis", response_model=TicketOut)
def tashkhis(ticket_id: int, body: TashkhisBody, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.tashkhis(db, redis, ticket_id, body.gheymat)


@router.post("/ticket/{ticket_id}/tamir", response_model=TicketOut)
def tamir(ticket_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.tamir(db, redis, ticket_id)


@router.post("/ticket/{ticket_id}/amade", response_model=TicketOut)
def amade(ticket_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.amade(db, redis, ticket_id)


@router.get("/baz")
def baz(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.tedad_baz(db, redis, get_settings())
