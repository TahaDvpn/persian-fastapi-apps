from __future__ import annotations

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import EkhtesasIn, PayanIn, RanandeCreate, RanandeOut, SafarCreate, SafarOut
from app.services import (
    ekhtesas_ranande,
    gerfte_safar,
    list_ranandeha,
    list_safarha,
    payan_safar,
    sabt_safar,
    sakhte_ranande,
)

router = APIRouter(prefix="/api/v1")


@router.post("/ranandeha", response_model=RanandeOut, status_code=status.HTTP_201_CREATED)
def post_ranande(payload: RanandeCreate, db: Session = Depends(get_db)):
    return sakhte_ranande(db, payload)


@router.get("/ranandeha", response_model=list[RanandeOut])
def get_ranandeha(db: Session = Depends(get_db)):
    return list_ranandeha(db)


@router.post("/safarha", response_model=SafarOut, status_code=status.HTTP_201_CREATED)
def post_safar(payload: SafarCreate, db: Session = Depends(get_db)):
    return sabt_safar(db, payload)


@router.get("/safarha", response_model=list[SafarOut])
def get_safarha(db: Session = Depends(get_db)):
    return list_safarha(db)


@router.get("/safarha/{safar_id}", response_model=SafarOut)
def get_safar(safar_id: int, db: Session = Depends(get_db)):
    return gerfte_safar(db, safar_id)


@router.post("/safarha/{safar_id}/ekhtesas", response_model=SafarOut)
def post_ekhtesas(safar_id: int, payload: EkhtesasIn, db: Session = Depends(get_db)):
    return ekhtesas_ranande(db, safar_id, payload)


@router.post("/safarha/{safar_id}/payan", response_model=SafarOut)
def post_payan(safar_id: int, payload: PayanIn, db: Session = Depends(get_db)):
    return payan_safar(db, safar_id, payload)
