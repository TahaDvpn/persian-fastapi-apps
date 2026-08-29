from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Hesab(Base):
    """حساب دفتر کل."""

    __tablename__ = "hesab"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    nam: Mapped[str] = mapped_column(String(120))
    noe: Mapped[str] = mapped_column(String(32))  # daraei / bedehi / hazine / daramad
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    radifha: Mapped[list["RadifSanad"]] = relationship(back_populates="hesab")


class Sanad(Base):
    """سند حسابداری."""

    __tablename__ = "sanad"

    id: Mapped[int] = mapped_column(primary_key=True)
    shomare: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    sharh: Mapped[str] = mapped_column(String(300))
    tarikh: Mapped[str] = mapped_column(String(16))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    radifha: Mapped[list["RadifSanad"]] = relationship(back_populates="sanad")


class RadifSanad(Base):
    """یک ردیف بدهکار یا بستانکار."""

    __tablename__ = "radif_sanad"

    id: Mapped[int] = mapped_column(primary_key=True)
    sanad_id: Mapped[int] = mapped_column(ForeignKey("sanad.id"), index=True)
    hesab_id: Mapped[int] = mapped_column(ForeignKey("hesab.id"), index=True)
    bedehkar_rial: Mapped[int] = mapped_column(Integer, default=0)
    bestankar_rial: Mapped[int] = mapped_column(Integer, default=0)
    sharh: Mapped[str] = mapped_column(String(200), default="")

    sanad: Mapped[Sanad] = relationship(back_populates="radifha")
    hesab: Mapped[Hesab] = relationship(back_populates="radifha")
