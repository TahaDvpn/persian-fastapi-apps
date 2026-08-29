from __future__ import annotations

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import HesabCreate, HesabOut, SanadCreate, SanadOut
from app.services import (
    gerfte_hesab,
    gerfte_sanad,
    hesab_be_out,
    list_hesabha,
    list_sanadha,
    sabt_sanad,
    sakhte_hesab,
)

router = APIRouter(prefix="/api/v1")


@router.post("/hesabha", response_model=HesabOut, status_code=status.HTTP_201_CREATED)
def post_hesab(payload: HesabCreate, db: Session = Depends(get_db)) -> dict:
    return hesab_be_out(db, sakhte_hesab(db, payload))


@router.get("/hesabha", response_model=list[HesabOut])
def get_hesabha(db: Session = Depends(get_db)) -> list[dict]:
    return [hesab_be_out(db, h) for h in list_hesabha(db)]


@router.get("/hesabha/{hesab_id}", response_model=HesabOut)
def get_hesab(hesab_id: int, db: Session = Depends(get_db)) -> dict:
    return hesab_be_out(db, gerfte_hesab(db, hesab_id))


@router.post("/sanadha", response_model=SanadOut, status_code=status.HTTP_201_CREATED)
def post_sanad(payload: SanadCreate, db: Session = Depends(get_db)) -> Sanad:
    return sabt_sanad(db, payload)


@router.get("/sanadha", response_model=list[SanadOut])
def get_sanadha(db: Session = Depends(get_db)) -> list:
    return list_sanadha(db)


@router.get("/sanadha/{sanad_id}", response_model=SanadOut)
def get_sanad(sanad_id: int, db: Session = Depends(get_db)) -> Sanad:
    return gerfte_sanad(db, sanad_id)
