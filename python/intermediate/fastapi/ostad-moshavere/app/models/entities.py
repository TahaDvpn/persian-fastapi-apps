from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Ostad(Base):
    """استاد برای ساعات مشاوره."""

    __tablename__ = "ostadha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), nullable=False)
    grooh_amoozeshi: Mapped[str] = mapped_column(String(80), nullable=False)

    slotha: Mapped[list["Slot"]] = relationship(back_populates="ostad")


class Slot(Base):
    """بازه زمانی مشاوره."""

    __tablename__ = "slotha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    ostad_id: Mapped[int] = mapped_column(ForeignKey("ostadha.id"), index=True)
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    ends_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    zarfiat: Mapped[int] = mapped_column(Integer, nullable=False)

    ostad: Mapped[Ostad] = relationship(back_populates="slotha")
    rezervha: Mapped[list["Rezerv"]] = relationship(back_populates="slot")


class Rezerv(Base):
    """رزرو دانشجو روی یک بازه."""

    __tablename__ = "rezervha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    slot_id: Mapped[int] = mapped_column(ForeignKey("slotha.id"), index=True)
    nam_daneshjo: Mapped[str] = mapped_column(String(120), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    slot: Mapped[Slot] = relationship(back_populates="rezervha")
