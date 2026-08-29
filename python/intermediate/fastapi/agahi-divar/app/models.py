from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Daste(Base):
    """دستهٔ آگهی (مثل دیوار)."""

    __tablename__ = "daste"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    agahiha: Mapped[list["Agahi"]] = relationship(back_populates="daste")


class Agahi(Base):
    """آگهی فروش یا خدمات."""

    __tablename__ = "agahi"

    id: Mapped[int] = mapped_column(primary_key=True)
    daste_id: Mapped[int] = mapped_column(ForeignKey("daste.id"), index=True)
    onvan: Mapped[str] = mapped_column(String(200))
    sharh: Mapped[str] = mapped_column(Text, default="")
    gheymat_rial: Mapped[int] = mapped_column(Integer)
    shahr: Mapped[str] = mapped_column(String(80), index=True)
    telephone: Mapped[str] = mapped_column(String(20))
    vaziat: Mapped[str] = mapped_column(String(32), default="faal")  # faal / forush_rafte
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    daste: Mapped[Daste] = relationship(back_populates="agahiha")
