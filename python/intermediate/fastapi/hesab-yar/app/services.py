from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.models import Hesab, RadifSanad, Sanad
from app.schemas import HesabCreate, SanadCreate

NOE_HA = {"daraei", "bedehi", "hazine", "daramad"}


def _mande_rial(db: Session, hesab_id: int) -> int:
    # مانده = جمع بدهکار منهای جمع بستانکار
    radifha = list(db.scalars(select(RadifSanad).where(RadifSanad.hesab_id == hesab_id)).all())
    return sum(r.bedehkar_rial - r.bestankar_rial for r in radifha)


def hesab_be_out(db: Session, hesab: Hesab) -> dict:
    return {
        "id": hesab.id,
        "code": hesab.code,
        "nam": hesab.nam,
        "noe": hesab.noe,
        "mande_rial": _mande_rial(db, hesab.id),
    }


def sakhte_hesab(db: Session, payload: HesabCreate) -> Hesab:
    if payload.noe not in NOE_HA:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="نوع حساب نامعتبر است")
    hesab = Hesab(code=payload.code.strip(), nam=payload.nam.strip(), noe=payload.noe)
    db.add(hesab)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="کد حساب تکراری است") from None
    db.refresh(hesab)
    return hesab


def list_hesabha(db: Session) -> list[Hesab]:
    return list(db.scalars(select(Hesab).order_by(Hesab.id.asc())).all())


def gerfte_hesab(db: Session, hesab_id: int) -> Hesab:
    hesab = db.get(Hesab, hesab_id)
    if hesab is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="حساب پیدا نشد")
    return hesab


def sabt_sanad(db: Session, payload: SanadCreate) -> Sanad:
    if len(payload.radifha) < 2:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="سند باید حداقل دو ردیف داشته باشد")
    jam_bedehkar = 0
    jam_bestankar = 0
    for radif in payload.radifha:
        if (radif.bedehkar_rial > 0) == (radif.bestankar_rial > 0):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="هر ردیف باید فقط بدهکار یا فقط بستانکار باشد",
            )
        gerfte_hesab(db, radif.hesab_id)
        jam_bedehkar += radif.bedehkar_rial
        jam_bestankar += radif.bestankar_rial
    if jam_bedehkar != jam_bestankar:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="سند تراز نیست؛ جمع بدهکار و بستانکار باید برابر باشد",
        )
    sanad = Sanad(shomare=payload.shomare.strip(), sharh=payload.sharh.strip(), tarikh=payload.tarikh)
    db.add(sanad)
    db.flush()
    for radif in payload.radifha:
        db.add(
            RadifSanad(
                sanad_id=sanad.id,
                hesab_id=radif.hesab_id,
                bedehkar_rial=radif.bedehkar_rial,
                bestankar_rial=radif.bestankar_rial,
                sharh=radif.sharh,
            )
        )
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="شماره سند تکراری است") from None
    db.refresh(sanad)
    return gerfte_sanad(db, sanad.id)


def gerfte_sanad(db: Session, sanad_id: int) -> Sanad:
    sanad = db.scalar(select(Sanad).options(selectinload(Sanad.radifha)).where(Sanad.id == sanad_id))
    if sanad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="سند پیدا نشد")
    return sanad


def list_sanadha(db: Session) -> list[Sanad]:
    return list(db.scalars(select(Sanad).options(selectinload(Sanad.radifha)).order_by(Sanad.id.asc())).all())
