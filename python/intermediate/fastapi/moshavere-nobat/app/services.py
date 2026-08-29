from __future__ import annotations

from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Moshaver, Nobat
from app.schemas import MoshaverCreate, NobatCreate


def _aware(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value


def tadakhol(a0: datetime, a1: datetime, b0: datetime, b1: datetime) -> bool:
    return a0 < b1 and a1 > b0


def sakhte_moshaver(db: Session, payload: MoshaverCreate) -> Moshaver:
    row = Moshaver(
        nam=payload.nam.strip(),
        reshte=payload.reshte.strip(),
        mablagh_jalase_rial=payload.mablagh_jalase_rial,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_moshaverha(db: Session) -> list[Moshaver]:
    return list(db.scalars(select(Moshaver).order_by(Moshaver.id)).all())


def gerfte_moshaver(db: Session, moshaver_id: int) -> Moshaver:
    row = db.get(Moshaver, moshaver_id)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="مشاور پیدا نشد")
    return row


def sabt_nobat(db: Session, payload: NobatCreate) -> Nobat:
    gerfte_moshaver(db, payload.moshaver_id)
    shoru = _aware(payload.saat_shoru)
    payan = _aware(payload.saat_payan)
    if payan <= shoru:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="پایان جلسه باید بعد از شروع باشد")
    mojood = db.scalars(select(Nobat).where(Nobat.moshaver_id == payload.moshaver_id, Nobat.vaziat != "laghv")).all()
    for n in mojood:
        if tadakhol(shoru, payan, _aware(n.saat_shoru), _aware(n.saat_payan)):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="مشاور در این بازه نوبت دیگری دارد")
    nobat = Nobat(
        moshaver_id=payload.moshaver_id,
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
    return list(db.scalars(select(Nobat).order_by(Nobat.id)).all())


def laghv_nobat(db: Session, nobat_id: int) -> None:
    nobat = db.get(Nobat, nobat_id)
    if nobat is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="نوبت پیدا نشد")
    nobat.vaziat = "laghv"
    db.commit()
