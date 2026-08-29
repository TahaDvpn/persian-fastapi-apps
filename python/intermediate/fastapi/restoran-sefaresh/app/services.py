from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.models import Ghaza, RadifSefaresh, Sefaresh
from app.schemas import GhazaCreate, SefareshCreate, VaziatIn

JARYAN = ["sabt", "amade_sazi", "amade", "ersal"]


def sakhte_ghaza(db: Session, payload: GhazaCreate) -> Ghaza:
    ghaza = Ghaza(nam=payload.nam.strip(), gheymat_rial=payload.gheymat_rial, mojudi=payload.mojudi)
    db.add(ghaza)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="نام غذا تکراری است") from None
    db.refresh(ghaza)
    return ghaza


def list_ghazaha(db: Session) -> list[Ghaza]:
    return list(db.scalars(select(Ghaza).order_by(Ghaza.id)).all())


def gerfte_ghaza(db: Session, ghaza_id: int) -> Ghaza:
    ghaza = db.get(Ghaza, ghaza_id)
    if ghaza is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="غذا پیدا نشد")
    return ghaza


def sabt_sefaresh(db: Session, payload: SefareshCreate) -> Sefaresh:
    if not payload.radifha:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="سفارش باید حداقل یک ردیف داشته باشد")
    sefaresh = Sefaresh(miz_shomare=payload.miz_shomare, vaziat="sabt", jam_rial=0)
    db.add(sefaresh)
    db.flush()
    jam = 0
    for radif in payload.radifha:
        ghaza = gerfte_ghaza(db, radif.ghaza_id)
        if ghaza.mojudi < radif.tedad:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="موجودی غذا کافی نیست")
        ghaza.mojudi -= radif.tedad
        mablagh = ghaza.gheymat_rial * radif.tedad
        jam += mablagh
        db.add(RadifSefaresh(sefaresh_id=sefaresh.id, ghaza_id=ghaza.id, tedad=radif.tedad, mablagh_rial=mablagh))
    sefaresh.jam_rial = jam
    db.commit()
    return gerfte_sefaresh(db, sefaresh.id)


def gerfte_sefaresh(db: Session, sefaresh_id: int) -> Sefaresh:
    sefaresh = db.scalar(select(Sefaresh).options(selectinload(Sefaresh.radifha)).where(Sefaresh.id == sefaresh_id))
    if sefaresh is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="سفارش پیدا نشد")
    return sefaresh


def list_sefareshha(db: Session) -> list[Sefaresh]:
    return list(db.scalars(select(Sefaresh).options(selectinload(Sefaresh.radifha)).order_by(Sefaresh.id)).all())


def taghir_vaziat(db: Session, sefaresh_id: int, payload: VaziatIn) -> Sefaresh:
    sefaresh = gerfte_sefaresh(db, sefaresh_id)
    if payload.vaziat not in JARYAN:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="وضعیت نامعتبر است")
    alan = JARYAN.index(sefaresh.vaziat)
    badi = JARYAN.index(payload.vaziat)
    if badi != alan + 1:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="وضعیت سفارش فقط می‌تواند یک مرحله جلو برود")
    sefaresh.vaziat = payload.vaziat
    db.commit()
    db.refresh(sefaresh)
    return gerfte_sefaresh(db, sefaresh.id)
