from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Ranande(Base):
    """راننده تاکسی."""

    __tablename__ = "ranande"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(120))
    pelak: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    vaziat: Mapped[str] = mapped_column(String(32), default="azad")  # azad / mashghul
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    safarha: Mapped[list["Safar"]] = relationship(back_populates="ranande")


class Safar(Base):
    """سفر مسافر."""

    __tablename__ = "safar"

    id: Mapped[int] = mapped_column(primary_key=True)
    mosafar_nam: Mapped[str] = mapped_column(String(120))
    mabda: Mapped[str] = mapped_column(String(200))
    maghsad: Mapped[str] = mapped_column(String(200))
    ranande_id: Mapped[int | None] = mapped_column(ForeignKey("ranande.id"), nullable=True, index=True)
    mablagh_rial: Mapped[int] = mapped_column(Integer, default=0)
    vaziat: Mapped[str] = mapped_column(String(32), default="darkhast")  # darkhast / dar_rah / payan
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    ranande: Mapped[Ranande | None] = relationship(back_populates="safarha")
