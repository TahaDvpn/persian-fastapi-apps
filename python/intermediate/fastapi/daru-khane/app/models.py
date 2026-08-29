from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Daru(Base):
    """داروی قابل فروش."""

    __tablename__ = "daru"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), unique=True)
    generic_nam: Mapped[str] = mapped_column(String(120), default="")
    gheymat_rial: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    latha: Mapped[list["Lat"]] = relationship(back_populates="daru")


class Lat(Base):
    """لات موجودی با تاریخ انقضا."""

    __tablename__ = "lat"

    id: Mapped[int] = mapped_column(primary_key=True)
    daru_id: Mapped[int] = mapped_column(ForeignKey("daru.id"), index=True)
    shomare_batch: Mapped[str] = mapped_column(String(64))
    tedad: Mapped[int] = mapped_column(Integer)
    tarikh_engheza: Mapped[str] = mapped_column(String(16))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    daru: Mapped[Daru] = relationship(back_populates="latha")


class Forush(Base):
    """فروش دارو."""

    __tablename__ = "forush"

    id: Mapped[int] = mapped_column(primary_key=True)
    daru_id: Mapped[int] = mapped_column(ForeignKey("daru.id"), index=True)
    tedad: Mapped[int] = mapped_column(Integer)
    mablagh_rial: Mapped[int] = mapped_column(Integer)
    tarikh: Mapped[str] = mapped_column(String(16))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
