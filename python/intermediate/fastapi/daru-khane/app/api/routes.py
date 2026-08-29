from __future__ import annotations

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import DaruCreate, DaruOut, ForushCreate, ForushOut, LatOut, VorudIn
from app.services import gerfte_daru, list_daruha, mojudi_daru, sabt_forush, sakhte_daru, vorud_lat

router = APIRouter(prefix="/api/v1")


@router.post("/daruha", response_model=DaruOut, status_code=status.HTTP_201_CREATED)
def post_daru(payload: DaruCreate, db: Session = Depends(get_db)):
    return sakhte_daru(db, payload)


@router.get("/daruha", response_model=list[DaruOut])
def get_daruha(db: Session = Depends(get_db)):
    return list_daruha(db)


@router.get("/daruha/{daru_id}", response_model=DaruOut)
def get_daru(daru_id: int, db: Session = Depends(get_db)):
    return gerfte_daru(db, daru_id)


@router.post("/daruha/{daru_id}/vorud", response_model=LatOut, status_code=status.HTTP_201_CREATED)
def post_vorud(daru_id: int, payload: VorudIn, db: Session = Depends(get_db)):
    return vorud_lat(db, daru_id, payload)


@router.get("/daruha/{daru_id}/mojudi")
def get_mojudi(daru_id: int, tarikh: str | None = Query(default=None), db: Session = Depends(get_db)):
    return mojudi_daru(db, daru_id, tarikh)


@router.post("/forushha", response_model=ForushOut, status_code=status.HTTP_201_CREATED)
def post_forush(payload: ForushCreate, db: Session = Depends(get_db)):
    return sabt_forush(db, payload)
