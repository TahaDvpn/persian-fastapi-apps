from datetime import date

from sqlalchemy import Date, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Melk(Base):
    """ملک قابل اجاره."""

    __tablename__ = "melkha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), nullable=False)
    address: Mapped[str] = mapped_column(String(240), nullable=False)
    gheymat_mahane: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="khali")  # khali | por

    gharardadha: Mapped[list["Gharardad"]] = relationship(back_populates="melk")


class Gharardad(Base):
    """قرارداد اجاره با بازه تاریخ."""

    __tablename__ = "gharardadha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    melk_id: Mapped[int] = mapped_column(ForeignKey("melkha.id"), index=True)
    nam_mostajer: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_melli: Mapped[str] = mapped_column(String(16), nullable=False)
    tarikh_shoro: Mapped[date] = mapped_column(Date, nullable=False)
    tarikh_payan: Mapped[date] = mapped_column(Date, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="faal")

    melk: Mapped[Melk] = relationship(back_populates="gharardadha")
