from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Ghaza(Base):
    """آیتم منو."""

    __tablename__ = "ghaza"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), unique=True)
    gheymat_rial: Mapped[int] = mapped_column(Integer)
    mojudi: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    radifha: Mapped[list["RadifSefaresh"]] = relationship(back_populates="ghaza")


class Sefaresh(Base):
    """سفارش یک میز."""

    __tablename__ = "sefaresh"

    id: Mapped[int] = mapped_column(primary_key=True)
    miz_shomare: Mapped[int] = mapped_column(Integer)
    vaziat: Mapped[str] = mapped_column(String(32), default="sabt")
    jam_rial: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    radifha: Mapped[list["RadifSefaresh"]] = relationship(back_populates="sefaresh")


class RadifSefaresh(Base):
    """یک ردیف سفارش."""

    __tablename__ = "radif_sefaresh"

    id: Mapped[int] = mapped_column(primary_key=True)
    sefaresh_id: Mapped[int] = mapped_column(ForeignKey("sefaresh.id"), index=True)
    ghaza_id: Mapped[int] = mapped_column(ForeignKey("ghaza.id"), index=True)
    tedad: Mapped[int] = mapped_column(Integer)
    mablagh_rial: Mapped[int] = mapped_column(Integer)

    sefaresh: Mapped[Sefaresh] = relationship(back_populates="radifha")
    ghaza: Mapped[Ghaza] = relationship(back_populates="radifha")
