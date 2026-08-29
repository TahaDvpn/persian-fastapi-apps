from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import DaneshAmuz, Dars, Nomre
from app.schemas import DaneshAmuzCreate, DarsCreate, NomreCreate


def sakhte_danesh_amuz(db: Session, payload: DaneshAmuzCreate) -> DaneshAmuz:
    row = DaneshAmuz(
        nam=payload.nam.strip(),
        shomare_danesh_amuzi=payload.shomare_danesh_amuzi.strip(),
        paye=payload.paye.strip(),
    )
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="شماره دانش‌آموزی تکراری است") from None
    db.refresh(row)
    return row


def list_danesh_amuzha(db: Session) -> list[DaneshAmuz]:
    return list(db.scalars(select(DaneshAmuz).order_by(DaneshAmuz.id)).all())


def gerfte_danesh_amuz(db: Session, danesh_amuz_id: int) -> DaneshAmuz:
    row = db.get(DaneshAmuz, danesh_amuz_id)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="دانش‌آموز پیدا نشد")
    return row


def sakhte_dars(db: Session, payload: DarsCreate) -> Dars:
    row = Dars(nam=payload.nam.strip(), zarib=payload.zarib)
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="نام درس تکراری است") from None
    db.refresh(row)
    return row


def list_dars_ha(db: Session) -> list[Dars]:
    return list(db.scalars(select(Dars).order_by(Dars.id)).all())


def gerfte_dars(db: Session, dars_id: int) -> Dars:
    row = db.get(Dars, dars_id)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="درس پیدا نشد")
    return row


def sabt_nomre(db: Session, payload: NomreCreate) -> Nomre:
    gerfte_danesh_amuz(db, payload.danesh_amuz_id)
    gerfte_dars(db, payload.dars_id)
    row = Nomre(
        danesh_amuz_id=payload.danesh_amuz_id,
        dars_id=payload.dars_id,
        nomre=payload.nomre,
        term=payload.term.strip(),
    )
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="نمره این درس در این ترم قبلاً ثبت شده") from None
    db.refresh(row)
    return row


def karnama(db: Session, danesh_amuz_id: int, term: str | None = None) -> dict:
    danesh_amuz = gerfte_danesh_amuz(db, danesh_amuz_id)
    stmt = select(Nomre).where(Nomre.danesh_amuz_id == danesh_amuz_id)
    if term:
        stmt = stmt.where(Nomre.term == term)
    rows = list(db.scalars(stmt).all())
    jam = 0.0
    zarib_kol = 0
    items = []
    for n in rows:
        dars = gerfte_dars(db, n.dars_id)
        jam += n.nomre * dars.zarib
        zarib_kol += dars.zarib
        items.append({"dars": dars.nam, "zarib": dars.zarib, "nomre": n.nomre, "term": n.term})
    miyangin = round(jam / zarib_kol, 2) if zarib_kol else None
    return {
        "danesh_amuz_id": danesh_amuz.id,
        "nam": danesh_amuz.nam,
        "paye": danesh_amuz.paye,
        "nomreha": items,
        "miyangin": miyangin,
    }
