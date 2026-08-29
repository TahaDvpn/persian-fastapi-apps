from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Agahi, Daste
from app.schemas import AgahiCreate, DasteCreate


def sakhte_daste(db: Session, payload: DasteCreate) -> Daste:
    daste = Daste(nam=payload.nam.strip())
    db.add(daste)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="نام دسته تکراری است") from None
    db.refresh(daste)
    return daste


def list_dasteha(db: Session) -> list[Daste]:
    return list(db.scalars(select(Daste).order_by(Daste.id)).all())


def gerfte_daste(db: Session, daste_id: int) -> Daste:
    daste = db.get(Daste, daste_id)
    if daste is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="دسته پیدا نشد")
    return daste


def sabt_agahi(db: Session, payload: AgahiCreate) -> Agahi:
    gerfte_daste(db, payload.daste_id)
    agahi = Agahi(
        daste_id=payload.daste_id,
        onvan=payload.onvan.strip(),
        sharh=payload.sharh.strip(),
        gheymat_rial=payload.gheymat_rial,
        shahr=payload.shahr.strip(),
        telephone=payload.telephone.strip(),
        vaziat="faal",
    )
    db.add(agahi)
    db.commit()
    db.refresh(agahi)
    return agahi


def list_agahiha(db: Session, shahr: str | None = None, vaziat: str | None = None) -> list[Agahi]:
    stmt = select(Agahi).order_by(Agahi.id)
    if shahr:
        stmt = stmt.where(Agahi.shahr == shahr)
    if vaziat:
        stmt = stmt.where(Agahi.vaziat == vaziat)
    return list(db.scalars(stmt).all())


def gerfte_agahi(db: Session, agahi_id: int) -> Agahi:
    agahi = db.get(Agahi, agahi_id)
    if agahi is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="آگهی پیدا نشد")
    return agahi


def forush_agahi(db: Session, agahi_id: int) -> Agahi:
    agahi = gerfte_agahi(db, agahi_id)
    if agahi.vaziat != "faal":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="این آگهی دیگر فعال نیست")
    agahi.vaziat = "forush_rafte"
    db.commit()
    db.refresh(agahi)
    return agahi
