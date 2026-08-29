"""مدل بسته پذیرایی و سفارش کترینگ."""
from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class BastePazi(Base):
    __tablename__ = "baste_pazi"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    gheymat_nafar: Mapped[int] = mapped_column(Integer, nullable=False)
    min_nafar: Mapped[int] = mapped_column(Integer, nullable=False)
    max_nafar: Mapped[int] = mapped_column(Integer, nullable=False)
    faal: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    sefaresh_ha: Mapped[list["SefareshPazi"]] = relationship(back_populates="baste")


class SefareshPazi(Base):
    __tablename__ = "sefaresh_pazi"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    baste_id: Mapped[int] = mapped_column(ForeignKey("baste_pazi.id"), index=True)
    nam_moshtari: Mapped[str] = mapped_column(String(80), nullable=False)
    tedad_nafar: Mapped[int] = mapped_column(Integer, nullable=False)
    tarikh: Mapped[date] = mapped_column(Date, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="sabt_shode")
    mablagh_kol: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    baste: Mapped[BastePazi] = relationship(back_populates="sefaresh_ha")
