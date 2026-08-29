from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import TicketShostesho
from app.schemas.payloads import TicketCreate, TicketOut
from app.services import logic

router = APIRouter()


@router.post("/ticket", response_model=TicketOut, status_code=201)
def create_ticket(body: TicketCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.create_ticket(db, redis, body.pelak, body.nam_ranande, body.noe_khedmat)


@router.get("/ticket", response_model=list[TicketOut])
def list_ticket(db: Session = Depends(get_db)):
    return db.scalars(select(TicketShostesho).order_by(TicketShostesho.id)).all()


@router.post("/ticket/{ticket_id}/shoro", response_model=TicketOut)
def shoro(ticket_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.shoro(db, redis, ticket_id)


@router.post("/ticket/{ticket_id}/payan", response_model=TicketOut)
def payan(ticket_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.payan(db, redis, ticket_id)


@router.get("/saf")
def saf(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return logic.tool_saf(db, redis, get_settings())
