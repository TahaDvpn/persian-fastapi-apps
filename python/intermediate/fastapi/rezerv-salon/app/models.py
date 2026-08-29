from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Salon(Base):
    """سالن آرایش یا زیبایی."""

    __tablename__ = "salon"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(120))
    shahr: Mapped[str] = mapped_column(String(80))
    tedad_sandal: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    khadamat: Mapped[list["Khadamat"]] = relationship(back_populates="salon")
    nobatha: Mapped[list["Nobat"]] = relationship(back_populates="salon")


class Khadamat(Base):
    """خدمت قابل رزرو."""

    __tablename__ = "khadamat"

    id: Mapped[int] = mapped_column(primary_key=True)
    salon_id: Mapped[int] = mapped_column(ForeignKey("salon.id"), index=True)
    nam: Mapped[str] = mapped_column(String(120))
    modat_daghighe: Mapped[int] = mapped_column(Integer)
    gheymat_rial: Mapped[int] = mapped_column(Integer)

    salon: Mapped[Salon] = relationship(back_populates="khadamat")


class Nobat(Base):
    """نوبت مشتری."""

    __tablename__ = "nobat"

    id: Mapped[int] = mapped_column(primary_key=True)
    salon_id: Mapped[int] = mapped_column(ForeignKey("salon.id"), index=True)
    khadamat_id: Mapped[int] = mapped_column(ForeignKey("khadamat.id"), index=True)
    moshtari_nam: Mapped[str] = mapped_column(String(120))
    saat_shoru: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    saat_payan: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    vaziat: Mapped[str] = mapped_column(String(32), default="sabt")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    salon: Mapped[Salon] = relationship(back_populates="nobatha")
