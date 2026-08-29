from __future__ import annotations

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import MoshaverCreate, MoshaverOut, NobatCreate, NobatOut
from app.services import laghv_nobat, list_moshaverha, list_nobatha, sabt_nobat, sakhte_moshaver

router = APIRouter(prefix="/api/v1")


@router.post("/moshaverha", response_model=MoshaverOut, status_code=status.HTTP_201_CREATED)
def post_moshaver(payload: MoshaverCreate, db: Session = Depends(get_db)):
    return sakhte_moshaver(db, payload)


@router.get("/moshaverha", response_model=list[MoshaverOut])
def get_moshaverha(db: Session = Depends(get_db)):
    return list_moshaverha(db)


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
