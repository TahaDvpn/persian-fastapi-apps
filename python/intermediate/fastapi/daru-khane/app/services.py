from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Daru, Forush, Lat
from app.schemas import DaruCreate, ForushCreate, VorudIn


def sakhte_daru(db: Session, payload: DaruCreate) -> Daru:
    daru = Daru(nam=payload.nam.strip(), generic_nam=payload.generic_nam.strip(), gheymat_rial=payload.gheymat_rial)
    db.add(daru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="نام دارو تکراری است") from None
    db.refresh(daru)
    return daru


def list_daruha(db: Session) -> list[Daru]:
    return list(db.scalars(select(Daru).order_by(Daru.id)).all())


def gerfte_daru(db: Session, daru_id: int) -> Daru:
    daru = db.get(Daru, daru_id)
    if daru is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="دارو پیدا نشد")
    return daru


def vorud_lat(db: Session, daru_id: int, payload: VorudIn) -> Lat:
    gerfte_daru(db, daru_id)
    lat = Lat(
        daru_id=daru_id,
        shomare_batch=payload.shomare_batch.strip(),
        tedad=payload.tedad,
        tarikh_engheza=payload.tarikh_engheza,
    )
    db.add(lat)
    db.commit()
    db.refresh(lat)
    return lat


def _lat_motabar(lat: Lat, tarikh: str) -> bool:
    # مقایسهٔ رشته‌ای YYYY-MM-DD
    return lat.tedad > 0 and lat.tarikh_engheza >= tarikh


def mojudi_daru(db: Session, daru_id: int, tarikh: str | None = None) -> dict:
    daru = gerfte_daru(db, daru_id)
    latha = list(db.scalars(select(Lat).where(Lat.daru_id == daru_id).order_by(Lat.tarikh_engheza, Lat.id)).all())
    emruz = tarikh or "9999-12-31"
    motabar = [l for l in latha if _lat_motabar(l, emruz)]
    return {
        "daru_id": daru.id,
        "nam": daru.nam,
        "tedad_motabar": sum(l.tedad for l in motabar),
        "latha": [
            {
                "id": l.id,
                "shomare_batch": l.shomare_batch,
                "tedad": l.tedad,
                "tarikh_engheza": l.tarikh_engheza,
                "motabar": _lat_motabar(l, emruz),
            }
            for l in latha
        ],
    }


def sabt_forush(db: Session, payload: ForushCreate) -> Forush:
    daru = gerfte_daru(db, payload.daru_id)
    latha = list(
        db.scalars(select(Lat).where(Lat.daru_id == daru.id).order_by(Lat.tarikh_engheza, Lat.id)).all()
    )
    motabar = [l for l in latha if _lat_motabar(l, payload.tarikh)]
    baghimande = payload.tedad
    if sum(l.tedad for l in motabar) < baghimande:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="موجودی دارو کافی نیست")
    for lat in motabar:
        if baghimande <= 0:
            break
        kam = min(lat.tedad, baghimande)
        lat.tedad -= kam
        baghimande -= kam
    forush = Forush(
        daru_id=daru.id,
        tedad=payload.tedad,
        mablagh_rial=payload.tedad * daru.gheymat_rial,
        tarikh=payload.tarikh,
    )
    db.add(forush)
    db.commit()
    db.refresh(forush)
    return forush
