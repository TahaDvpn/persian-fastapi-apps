from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Sakhteman, Ticket
from app.schemas.tickets import SakhtemanCreate, SakhtemanOut, TicketCreate, TicketOut, VaziatPatch
from app.services import tickets

router = APIRouter()


@router.post("/sakhtemanha", response_model=SakhtemanOut, status_code=201)
def create_sakhteman(body: SakhtemanCreate, db: Session = Depends(get_db)):
    return tickets.create_sakhteman(db, body.nam, body.address)


@router.get("/sakhtemanha", response_model=list[SakhtemanOut])
def list_sakhteman(db: Session = Depends(get_db)):
    return db.scalars(select(Sakhteman).order_by(Sakhteman.id)).all()


@router.post("/ticketha", response_model=TicketOut, status_code=201)
def create_ticket(body: TicketCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return tickets.create_ticket(db, redis, body.sakhteman_id, body.onvan, body.sharh, body.olaviat)


@router.get("/ticketha", response_model=list[TicketOut])
def list_ticket(db: Session = Depends(get_db)):
    return db.scalars(select(Ticket).order_by(Ticket.id)).all()


@router.post("/ticketha/{ticket_id}/vaziat", response_model=TicketOut)
def vaziat(ticket_id: int, body: VaziatPatch, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return tickets.taghir_vaziat(db, redis, ticket_id, body.vaziat)


@router.get("/amar/baz")
def amar(db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return tickets.amar_baz(db, redis, get_settings())
