from __future__ import annotations

from collections import Counter

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Pasokh, Porseshname, Soal
from app.schemas import PasokhCreate, PorseshnameCreate, SoalCreate

NOE_HA = {"chandsorati", "matni"}


def sakhte_porseshname(db: Session, payload: PorseshnameCreate) -> Porseshname:
    row = Porseshname(onvan=payload.onvan.strip(), sharh=payload.sharh.strip(), vaziat="baz")
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_porseshnameha(db: Session) -> list[Porseshname]:
    return list(db.scalars(select(Porseshname).order_by(Porseshname.id)).all())


def gerfte_porseshname(db: Session, porseshname_id: int) -> Porseshname:
    row = db.get(Porseshname, porseshname_id)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="پرسشنامه پیدا نشد")
    return row


def ezafe_soal(db: Session, porseshname_id: int, payload: SoalCreate) -> Soal:
    porseshname = gerfte_porseshname(db, porseshname_id)
    if porseshname.vaziat != "baz":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="پرسشنامه بسته است")
    if payload.noe not in NOE_HA:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="نوع سؤال نامعتبر است")
    if payload.noe == "chandsorati" and len(payload.gozineha) < 2:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="سؤال چندگزینه‌ای باید حداقل دو گزینه داشته باشد")
    soal = Soal(
        porseshname_id=porseshname_id,
        matn=payload.matn.strip(),
        noe=payload.noe,
        gozineha="|".join(g.strip() for g in payload.gozineha),
    )
    db.add(soal)
    db.commit()
    db.refresh(soal)
    return soal


def list_soalha(db: Session, porseshname_id: int) -> list[Soal]:
    gerfte_porseshname(db, porseshname_id)
    return list(db.scalars(select(Soal).where(Soal.porseshname_id == porseshname_id).order_by(Soal.id)).all())


def sabt_pasokh(db: Session, porseshname_id: int, payload: PasokhCreate) -> list[Pasokh]:
    porseshname = gerfte_porseshname(db, porseshname_id)
    if porseshname.vaziat != "baz":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="پرسشنامه بسته است")
    soalha = {s.id: s for s in list_soalha(db, porseshname_id)}
    if not soalha:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="پرسشنامه هنوز سؤالی ندارد")
    rows: list[Pasokh] = []
    for javab in payload.javabha:
        soal = soalha.get(javab.soal_id)
        if soal is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="سؤال پیدا نشد")
        if soal.noe == "chandsorati":
            gozineha = [g for g in soal.gozineha.split("|") if g]
            if javab.meghdar not in gozineha:
                raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="گزینه نامعتبر است")
        row = Pasokh(soal_id=soal.id, karbar_nam=payload.karbar_nam.strip(), meghdar=javab.meghdar)
        db.add(row)
        rows.append(row)
    db.commit()
    for row in rows:
        db.refresh(row)
    return rows


def payan_porseshname(db: Session, porseshname_id: int) -> Porseshname:
    row = gerfte_porseshname(db, porseshname_id)
    row.vaziat = "baste"
    db.commit()
    db.refresh(row)
    return row


def natije_porseshname(db: Session, porseshname_id: int) -> dict:
    porseshname = gerfte_porseshname(db, porseshname_id)
    soalha = list_soalha(db, porseshname_id)
    khoruji = []
    for soal in soalha:
        pasokhha = list(db.scalars(select(Pasokh).where(Pasokh.soal_id == soal.id)).all())
        shomaresh = Counter(p.meghdar for p in pasokhha)
        khoruji.append(
            {
                "soal_id": soal.id,
                "matn": soal.matn,
                "tedad_pasokh": len(pasokhha),
                "shomaresh": dict(shomaresh),
            }
        )
    return {"porseshname_id": porseshname.id, "onvan": porseshname.onvan, "soalha": khoruji}
