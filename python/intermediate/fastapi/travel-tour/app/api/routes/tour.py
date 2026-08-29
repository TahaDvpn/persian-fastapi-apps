from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.redis_client import get_redis
from app.models.entities import Sabtenam, Tour
from app.schemas.tour import SabtenamCreate, SabtenamOut, TourCreate, TourOut
from app.services import tour

router = APIRouter()


@router.post("/tourha", response_model=TourOut, status_code=201)
def create_tour(body: TourCreate, db: Session = Depends(get_db)):
    return tour.create_tour(db, body.nam, body.maghsad, body.zarfiat, body.gheymat)


@router.get("/tourha", response_model=list[TourOut])
def list_tour(db: Session = Depends(get_db)):
    return db.scalars(select(Tour).order_by(Tour.id)).all()


@router.post("/tourha/{tour_id}/baste", response_model=TourOut)
def baste(tour_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return tour.baste_kardan(db, redis, tour_id)


@router.post("/sabtenamha", response_model=SabtenamOut, status_code=201)
def sabt(body: SabtenamCreate, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return tour.sabt(db, redis, body.tour_id, body.nam_mosafer, body.shomare_melli, body.tedad_nafar)


@router.get("/sabtenamha", response_model=list[SabtenamOut])
def list_sabt(db: Session = Depends(get_db)):
    return db.scalars(select(Sabtenam).order_by(Sabtenam.id)).all()


@router.get("/tourha/{tour_id}/zarfiat")
def zarfiat(tour_id: int, db: Session = Depends(get_db), redis: Any = Depends(get_redis)):
    return tour.zarfiat(db, redis, get_settings(), tour_id)
