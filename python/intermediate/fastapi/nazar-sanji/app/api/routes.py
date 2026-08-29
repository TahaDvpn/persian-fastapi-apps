from __future__ import annotations

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import PasokhCreate, PasokhOut, PorseshnameCreate, PorseshnameOut, SoalCreate, SoalOut
from app.services import (
    ezafe_soal,
    gerfte_porseshname,
    list_porseshnameha,
    list_soalha,
    natije_porseshname,
    payan_porseshname,
    sabt_pasokh,
    sakhte_porseshname,
)

router = APIRouter(prefix="/api/v1")


@router.post("/porseshnameha", response_model=PorseshnameOut, status_code=status.HTTP_201_CREATED)
def post_porseshname(payload: PorseshnameCreate, db: Session = Depends(get_db)):
    return sakhte_porseshname(db, payload)


@router.get("/porseshnameha", response_model=list[PorseshnameOut])
def get_porseshnameha(db: Session = Depends(get_db)):
    return list_porseshnameha(db)


@router.get("/porseshnameha/{porseshname_id}", response_model=PorseshnameOut)
def get_porseshname(porseshname_id: int, db: Session = Depends(get_db)):
    return gerfte_porseshname(db, porseshname_id)


@router.post("/porseshnameha/{porseshname_id}/soalha", response_model=SoalOut, status_code=status.HTTP_201_CREATED)
def post_soal(porseshname_id: int, payload: SoalCreate, db: Session = Depends(get_db)):
    return ezafe_soal(db, porseshname_id, payload)


@router.get("/porseshnameha/{porseshname_id}/soalha", response_model=list[SoalOut])
def get_soalha(porseshname_id: int, db: Session = Depends(get_db)):
    return list_soalha(db, porseshname_id)


@router.post("/porseshnameha/{porseshname_id}/pasokhha", response_model=list[PasokhOut], status_code=status.HTTP_201_CREATED)
def post_pasokh(porseshname_id: int, payload: PasokhCreate, db: Session = Depends(get_db)):
    return sabt_pasokh(db, porseshname_id, payload)


@router.get("/porseshnameha/{porseshname_id}/natije")
def get_natije(porseshname_id: int, db: Session = Depends(get_db)):
    return natije_porseshname(db, porseshname_id)


@router.post("/porseshnameha/{porseshname_id}/payan", response_model=PorseshnameOut)
def post_payan(porseshname_id: int, db: Session = Depends(get_db)):
    return payan_porseshname(db, porseshname_id)
