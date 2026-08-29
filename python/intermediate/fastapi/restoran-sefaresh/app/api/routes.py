from __future__ import annotations

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import GhazaCreate, GhazaOut, SefareshCreate, SefareshOut, VaziatIn
from app.services import gerfte_sefaresh, list_ghazaha, list_sefareshha, sabt_sefaresh, sakhte_ghaza, taghir_vaziat

router = APIRouter(prefix="/api/v1")


@router.post("/ghazaha", response_model=GhazaOut, status_code=status.HTTP_201_CREATED)
def post_ghaza(payload: GhazaCreate, db: Session = Depends(get_db)):
    return sakhte_ghaza(db, payload)


@router.get("/ghazaha", response_model=list[GhazaOut])
def get_ghazaha(db: Session = Depends(get_db)):
    return list_ghazaha(db)


@router.post("/sefareshha", response_model=SefareshOut, status_code=status.HTTP_201_CREATED)
def post_sefaresh(payload: SefareshCreate, db: Session = Depends(get_db)):
    return sabt_sefaresh(db, payload)


@router.get("/sefareshha", response_model=list[SefareshOut])
def get_sefareshha(db: Session = Depends(get_db)):
    return list_sefareshha(db)


@router.get("/sefareshha/{sefaresh_id}", response_model=SefareshOut)
def get_sefaresh(sefaresh_id: int, db: Session = Depends(get_db)):
    return gerfte_sefaresh(db, sefaresh_id)


@router.patch("/sefareshha/{sefaresh_id}/vaziat", response_model=SefareshOut)
def patch_vaziat(sefaresh_id: int, payload: VaziatIn, db: Session = Depends(get_db)):
    return taghir_vaziat(db, sefaresh_id, payload)
