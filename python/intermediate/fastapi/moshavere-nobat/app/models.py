from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Moshaver(Base):
    """مشاور."""

    __tablename__ = "moshaver"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(120))
    reshte: Mapped[str] = mapped_column(String(80))
    mablagh_jalase_rial: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    nobatha: Mapped[list["Nobat"]] = relationship(back_populates="moshaver")


class Nobat(Base):
    """نوبت جلسه مشاوره."""

    __tablename__ = "nobat"

    id: Mapped[int] = mapped_column(primary_key=True)
    moshaver_id: Mapped[int] = mapped_column(ForeignKey("moshaver.id"), index=True)
    moshtari_nam: Mapped[str] = mapped_column(String(120))
    saat_shoru: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    saat_payan: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    vaziat: Mapped[str] = mapped_column(String(32), default="sabt")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    moshaver: Mapped[Moshaver] = relationship(back_populates="nobatha")
