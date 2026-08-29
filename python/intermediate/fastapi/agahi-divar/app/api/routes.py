from __future__ import annotations

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import AgahiCreate, AgahiOut, DasteCreate, DasteOut
from app.services import (
    forush_agahi,
    gerfte_agahi,
    list_agahiha,
    list_dasteha,
    sabt_agahi,
    sakhte_daste,
)

router = APIRouter(prefix="/api/v1")


@router.post("/dasteha", response_model=DasteOut, status_code=status.HTTP_201_CREATED)
def post_daste(payload: DasteCreate, db: Session = Depends(get_db)):
    return sakhte_daste(db, payload)


@router.get("/dasteha", response_model=list[DasteOut])
def get_dasteha(db: Session = Depends(get_db)):
    return list_dasteha(db)


@router.post("/agahiha", response_model=AgahiOut, status_code=status.HTTP_201_CREATED)
def post_agahi(payload: AgahiCreate, db: Session = Depends(get_db)):
    return sabt_agahi(db, payload)


@router.get("/agahiha", response_model=list[AgahiOut])
def get_agahiha(shahr: str | None = Query(default=None), vaziat: str | None = Query(default=None), db: Session = Depends(get_db)):
    return list_agahiha(db, shahr=shahr, vaziat=vaziat)


@router.get("/agahiha/{agahi_id}", response_model=AgahiOut)
def get_agahi(agahi_id: int, db: Session = Depends(get_db)):
    return gerfte_agahi(db, agahi_id)


@router.post("/agahiha/{agahi_id}/forush", response_model=AgahiOut)
def post_forush(agahi_id: int, db: Session = Depends(get_db)):
    return forush_agahi(db, agahi_id)
