from __future__ import annotations

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import AmanatCreate, AmanatOut, KetabCreate, KetabOut, OzvCreate, OzvOut
from app.services import (
    bazgasht_amanat,
    gerfte_ketab,
    ketab_be_out,
    list_amanatha,
    list_ketabha,
    list_ozvha,
    sabt_amanat,
    sakhte_ketab,
    sakhte_ozv,
)

router = APIRouter(prefix="/api/v1")


class BazgashtIn(BaseModel):
    tarikh_bazgasht: str = Field(min_length=8, max_length=16)


@router.post("/ketabha", response_model=KetabOut, status_code=status.HTTP_201_CREATED)
def post_ketab(payload: KetabCreate, db: Session = Depends(get_db)) -> dict:
    return ketab_be_out(db, sakhte_ketab(db, payload))


@router.get("/ketabha", response_model=list[KetabOut])
def get_ketabha(db: Session = Depends(get_db)) -> list[dict]:
    return [ketab_be_out(db, k) for k in list_ketabha(db)]


@router.get("/ketabha/{ketab_id}", response_model=KetabOut)
def get_ketab(ketab_id: int, db: Session = Depends(get_db)) -> dict:
    return ketab_be_out(db, gerfte_ketab(db, ketab_id))


@router.post("/ozvha", response_model=OzvOut, status_code=status.HTTP_201_CREATED)
def post_ozv(payload: OzvCreate, db: Session = Depends(get_db)):
    return sakhte_ozv(db, payload)


@router.get("/ozvha", response_model=list[OzvOut])
def get_ozvha(db: Session = Depends(get_db)):
    return list_ozvha(db)


@router.post("/amanatha", response_model=AmanatOut, status_code=status.HTTP_201_CREATED)
def post_amanat(payload: AmanatCreate, db: Session = Depends(get_db)):
    return sabt_amanat(db, payload)


@router.get("/amanatha", response_model=list[AmanatOut])
def get_amanatha(db: Session = Depends(get_db)):
    return list_amanatha(db)


@router.post("/amanatha/{amanat_id}/bazgasht", response_model=AmanatOut)
def post_bazgasht(amanat_id: int, payload: BazgashtIn, db: Session = Depends(get_db)):
    return bazgasht_amanat(db, amanat_id, payload.tarikh_bazgasht)
