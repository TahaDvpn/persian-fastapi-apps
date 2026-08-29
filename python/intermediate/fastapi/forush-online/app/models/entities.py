from sqlalchemy import ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Mahsul(Base):
    """محصول فروشگاه."""

    __tablename__ = "mahsulha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), nullable=False)
    gheymat: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    mojudi: Mapped[int] = mapped_column(Integer, default=0)
    vaziat: Mapped[str] = mapped_column(String(16), default="mojud")  # mojud | namojud

    sefarshha: Mapped[list["Sefarsh"]] = relationship(back_populates="mahsul")


class Sefarsh(Base):
    """سفارش مشتری."""

    __tablename__ = "sefarshha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    mahsul_id: Mapped[int] = mapped_column(ForeignKey("mahsulha.id"), index=True)
    tedad: Mapped[int] = mapped_column(Integer, nullable=False)
    nam_kharidar: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_tamas: Mapped[str] = mapped_column(String(20), nullable=False)
    gheymat_kol: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="sabt")  # sabt | ersal | laghv

    mahsul: Mapped[Mahsul] = relationship(back_populates="sefarshha")
