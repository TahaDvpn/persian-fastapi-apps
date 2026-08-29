from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class DaneshAmuz(Base):
    """دانش‌آموز."""

    __tablename__ = "danesh_amuz"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(120))
    shomare_danesh_amuzi: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    paye: Mapped[str] = mapped_column(String(32))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    nomreha: Mapped[list["Nomre"]] = relationship(back_populates="danesh_amuz")


class Dars(Base):
    """درس با ضریب."""

    __tablename__ = "dars"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), unique=True)
    zarib: Mapped[int] = mapped_column(Integer, default=1)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    nomreha: Mapped[list["Nomre"]] = relationship(back_populates="dars")


class Nomre(Base):
    """نمرهٔ یک درس در یک ترم."""

    __tablename__ = "nomre"
    __table_args__ = (UniqueConstraint("danesh_amuz_id", "dars_id", "term", name="uq_nomre_term"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    danesh_amuz_id: Mapped[int] = mapped_column(ForeignKey("danesh_amuz.id"), index=True)
    dars_id: Mapped[int] = mapped_column(ForeignKey("dars.id"), index=True)
    nomre: Mapped[float] = mapped_column(Float)
    term: Mapped[str] = mapped_column(String(16))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    danesh_amuz: Mapped[DaneshAmuz] = relationship(back_populates="nomreha")
    dars: Mapped[Dars] = relationship(back_populates="nomreha")
