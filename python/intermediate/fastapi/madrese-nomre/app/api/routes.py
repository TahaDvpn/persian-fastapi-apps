from __future__ import annotations

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import DaneshAmuzCreate, DaneshAmuzOut, DarsCreate, DarsOut, NomreCreate, NomreOut
from app.services import (
    karnama,
    list_danesh_amuzha,
    list_dars_ha,
    sabt_nomre,
    sakhte_danesh_amuz,
    sakhte_dars,
)

router = APIRouter(prefix="/api/v1")


@router.post("/danesh_amuzha", response_model=DaneshAmuzOut, status_code=status.HTTP_201_CREATED)
def post_danesh_amuz(payload: DaneshAmuzCreate, db: Session = Depends(get_db)):
    return sakhte_danesh_amuz(db, payload)


@router.get("/danesh_amuzha", response_model=list[DaneshAmuzOut])
def get_danesh_amuzha(db: Session = Depends(get_db)):
    return list_danesh_amuzha(db)


@router.post("/dars_ha", response_model=DarsOut, status_code=status.HTTP_201_CREATED)
def post_dars(payload: DarsCreate, db: Session = Depends(get_db)):
    return sakhte_dars(db, payload)


@router.get("/dars_ha", response_model=list[DarsOut])
def get_dars_ha(db: Session = Depends(get_db)):
    return list_dars_ha(db)


@router.post("/nomreha", response_model=NomreOut, status_code=status.HTTP_201_CREATED)
def post_nomre(payload: NomreCreate, db: Session = Depends(get_db)):
    return sabt_nomre(db, payload)


@router.get("/danesh_amuzha/{danesh_amuz_id}/karnama")
def get_karnama(danesh_amuz_id: int, term: str | None = Query(default=None), db: Session = Depends(get_db)):
    return karnama(db, danesh_amuz_id, term)
