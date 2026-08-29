from __future__ import annotations

from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Khadamat, Nobat, Salon
from app.schemas import KhadamatCreate, NobatCreate, SalonCreate


def _aware(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value


def tadakhol(shoru_a: datetime, payan_a: datetime, shoru_b: datetime, payan_b: datetime) -> bool:
    return shoru_a < payan_b and payan_a > shoru_b


def sakhte_salon(db: Session, payload: SalonCreate) -> Salon:
    salon = Salon(nam=payload.nam.strip(), shahr=payload.shahr.strip(), tedad_sandal=payload.tedad_sandal)
    db.add(salon)
    db.commit()
    db.refresh(salon)
    return salon


def list_salonha(db: Session) -> list[Salon]:
    return list(db.scalars(select(Salon).order_by(Salon.id.asc())).all())


def gerfte_salon(db: Session, salon_id: int) -> Salon:
    salon = db.get(Salon, salon_id)
    if salon is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="سالن پیدا نشد")
    return salon


def ezafe_khadamat(db: Session, salon_id: int, payload: KhadamatCreate) -> Khadamat:
    gerfte_salon(db, salon_id)
    khadamat = Khadamat(
        salon_id=salon_id,
        nam=payload.nam.strip(),
        modat_daghighe=payload.modat_daghighe,
        gheymat_rial=payload.gheymat_rial,
    )
    db.add(khadamat)
    db.commit()
    db.refresh(khadamat)
    return khadamat


def list_khadamat(db: Session, salon_id: int) -> list[Khadamat]:
    gerfte_salon(db, salon_id)
    return list(db.scalars(select(Khadamat).where(Khadamat.salon_id == salon_id).order_by(Khadamat.id)).all())


def sabt_nobat(db: Session, payload: NobatCreate) -> Nobat:
    salon = gerfte_salon(db, payload.salon_id)
    khadamat = db.get(Khadamat, payload.khadamat_id)
    if khadamat is None or khadamat.salon_id != salon.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="خدمت پیدا نشد")
    shoru = _aware(payload.saat_shoru)
    payan = _aware(payload.saat_payan)
    if payan <= shoru:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="پایان نوبت باید بعد از شروع باشد")
    mojood = [
        n
        for n in db.scalars(select(Nobat).where(Nobat.salon_id == salon.id, Nobat.vaziat != "laghv")).all()
        if tadakhol(shoru, payan, _aware(n.saat_shoru), _aware(n.saat_payan))
    ]
    if len(mojood) >= salon.tedad_sandal:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="این نوبت با نوبت دیگری تداخل دارد")
    nobat = Nobat(
        salon_id=payload.salon_id,
        khadamat_id=payload.khadamat_id,
        moshtari_nam=payload.moshtari_nam.strip(),
        saat_shoru=shoru,
        saat_payan=payan,
        vaziat="sabt",
    )
    db.add(nobat)
    db.commit()
    db.refresh(nobat)
    return nobat


def list_nobatha(db: Session) -> list[Nobat]:
    return list(db.scalars(select(Nobat).order_by(Nobat.id.asc())).all())


def laghv_nobat(db: Session, nobat_id: int) -> None:
    nobat = db.get(Nobat, nobat_id)
    if nobat is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="نوبت پیدا نشد")
    nobat.vaziat = "laghv"
    db.commit()
