from __future__ import annotations

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import KhadamatCreate, KhadamatOut, NobatCreate, NobatOut, SalonCreate, SalonOut
from app.services import (
    ezafe_khadamat,
    gerfte_salon,
    laghv_nobat,
    list_khadamat,
    list_nobatha,
    list_salonha,
    sabt_nobat,
    sakhte_salon,
)

router = APIRouter(prefix="/api/v1")


@router.post("/salonha", response_model=SalonOut, status_code=status.HTTP_201_CREATED)
def post_salon(payload: SalonCreate, db: Session = Depends(get_db)):
    return sakhte_salon(db, payload)


@router.get("/salonha", response_model=list[SalonOut])
def get_salonha(db: Session = Depends(get_db)):
    return list_salonha(db)


@router.get("/salonha/{salon_id}", response_model=SalonOut)
def get_salon(salon_id: int, db: Session = Depends(get_db)):
    return gerfte_salon(db, salon_id)


@router.post("/salonha/{salon_id}/khadamat", response_model=KhadamatOut, status_code=status.HTTP_201_CREATED)
def post_khadamat(salon_id: int, payload: KhadamatCreate, db: Session = Depends(get_db)):
    return ezafe_khadamat(db, salon_id, payload)


@router.get("/salonha/{salon_id}/khadamat", response_model=list[KhadamatOut])
def get_khadamat(salon_id: int, db: Session = Depends(get_db)):
    return list_khadamat(db, salon_id)


@router.post("/nobatha", response_model=NobatOut, status_code=status.HTTP_201_CREATED)
def post_nobat(payload: NobatCreate, db: Session = Depends(get_db)):
    return sabt_nobat(db, payload)


@router.get("/nobatha", response_model=list[NobatOut])
def get_nobatha(db: Session = Depends(get_db)):
    return list_nobatha(db)


@router.delete("/nobatha/{nobat_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_nobat(nobat_id: int, db: Session = Depends(get_db)):
    laghv_nobat(db, nobat_id)
    return Response(status_code=204)
