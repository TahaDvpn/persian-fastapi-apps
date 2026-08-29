from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Ranande, Safar
from app.schemas import EkhtesasIn, PayanIn, RanandeCreate, SafarCreate


def sakhte_ranande(db: Session, payload: RanandeCreate) -> Ranande:
    ranande = Ranande(nam=payload.nam.strip(), pelak=payload.pelak.strip(), vaziat="azad")
    db.add(ranande)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="پلاک تکراری است") from None
    db.refresh(ranande)
    return ranande


def list_ranandeha(db: Session) -> list[Ranande]:
    return list(db.scalars(select(Ranande).order_by(Ranande.id)).all())


def gerfte_ranande(db: Session, ranande_id: int) -> Ranande:
    ranande = db.get(Ranande, ranande_id)
    if ranande is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="راننده پیدا نشد")
    return ranande


def sabt_safar(db: Session, payload: SafarCreate) -> Safar:
    if payload.mabda.strip() == payload.maghsad.strip():
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="مبدأ و مقصد نباید یکسان باشند")
    safar = Safar(
        mosafar_nam=payload.mosafar_nam.strip(),
        mabda=payload.mabda.strip(),
        maghsad=payload.maghsad.strip(),
        vaziat="darkhast",
        mablagh_rial=0,
    )
    db.add(safar)
    db.commit()
    db.refresh(safar)
    return safar


def list_safarha(db: Session) -> list[Safar]:
    return list(db.scalars(select(Safar).order_by(Safar.id)).all())


def gerfte_safar(db: Session, safar_id: int) -> Safar:
    safar = db.get(Safar, safar_id)
    if safar is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="سفر پیدا نشد")
    return safar


def ekhtesas_ranande(db: Session, safar_id: int, payload: EkhtesasIn) -> Safar:
    safar = gerfte_safar(db, safar_id)
    if safar.vaziat != "darkhast":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="این سفر دیگر در وضعیت درخواست نیست")
    ranande = gerfte_ranande(db, payload.ranande_id)
    if ranande.vaziat != "azad":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="راننده در دسترس نیست")
    ranande.vaziat = "mashghul"
    safar.ranande_id = ranande.id
    safar.vaziat = "dar_rah"
    db.commit()
    db.refresh(safar)
    return safar


def payan_safar(db: Session, safar_id: int, payload: PayanIn) -> Safar:
    safar = gerfte_safar(db, safar_id)
    if safar.vaziat != "dar_rah":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="فقط سفر در راه را می‌توان پایان داد")
    safar.vaziat = "payan"
    safar.mablagh_rial = payload.mablagh_rial
    if safar.ranande_id:
        ranande = gerfte_ranande(db, safar.ranande_id)
        ranande.vaziat = "azad"
    db.commit()
    db.refresh(safar)
    return safar
