from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Amanat, Ketab, Ozv
from app.schemas import AmanatCreate, KetabCreate, OzvCreate


def tedad_azad(db: Session, ketab: Ketab) -> int:
    # شمارش همه امانت‌های باز
    bazha = list(db.scalars(select(Amanat).where(Amanat.ketab_id == ketab.id, Amanat.vaziat == "amanat")).all())
    return ketab.tedad_naskh - len(bazha)


def ketab_be_out(db: Session, ketab: Ketab) -> dict:
    return {
        "id": ketab.id,
        "onvan": ketab.onvan,
        "nevisande": ketab.nevisande,
        "shabak": ketab.shabak,
        "tedad_naskh": ketab.tedad_naskh,
        "tedad_azad": tedad_azad(db, ketab),
    }


def sakhte_ketab(db: Session, payload: KetabCreate) -> Ketab:
    ketab = Ketab(
        onvan=payload.onvan.strip(),
        nevisande=payload.nevisande.strip(),
        shabak=payload.shabak.strip(),
        tedad_naskh=payload.tedad_naskh,
    )
    db.add(ketab)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="شابک تکراری است") from None
    db.refresh(ketab)
    return ketab


def list_ketabha(db: Session) -> list[Ketab]:
    return list(db.scalars(select(Ketab).order_by(Ketab.id)).all())


def gerfte_ketab(db: Session, ketab_id: int) -> Ketab:
    ketab = db.get(Ketab, ketab_id)
    if ketab is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="کتاب پیدا نشد")
    return ketab


def sakhte_ozv(db: Session, payload: OzvCreate) -> Ozv:
    ozv = Ozv(nam=payload.nam.strip(), shomare_ozviat=payload.shomare_ozviat.strip())
    db.add(ozv)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="شماره عضویت تکراری است") from None
    db.refresh(ozv)
    return ozv


def list_ozvha(db: Session) -> list[Ozv]:
    return list(db.scalars(select(Ozv).order_by(Ozv.id)).all())


def gerfte_ozv(db: Session, ozv_id: int) -> Ozv:
    ozv = db.get(Ozv, ozv_id)
    if ozv is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="عضو پیدا نشد")
    return ozv


def sabt_amanat(db: Session, payload: AmanatCreate) -> Amanat:
    ketab = gerfte_ketab(db, payload.ketab_id)
    gerfte_ozv(db, payload.ozv_id)
    if tedad_azad(db, ketab) <= 0:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="نسخهٔ کافی از این کتاب موجود نیست")
    amanat = Amanat(
        ketab_id=payload.ketab_id,
        ozv_id=payload.ozv_id,
        vaziat="amanat",
        tarikh_amanat=payload.tarikh_amanat,
        tarikh_bazgasht=None,
    )
    db.add(amanat)
    db.commit()
    db.refresh(amanat)
    return amanat


def bazgasht_amanat(db: Session, amanat_id: int, tarikh_bazgasht: str) -> Amanat:
    amanat = db.get(Amanat, amanat_id)
    if amanat is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="امانت پیدا نشد")
    if amanat.vaziat != "amanat":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="این امانت قبلاً برگشت داده شده")
    amanat.vaziat = "bargasht"
    amanat.tarikh_bazgasht = tarikh_bazgasht
    db.commit()
    db.refresh(amanat)
    return amanat


def list_amanatha(db: Session) -> list[Amanat]:
    return list(db.scalars(select(Amanat).order_by(Amanat.id)).all())
