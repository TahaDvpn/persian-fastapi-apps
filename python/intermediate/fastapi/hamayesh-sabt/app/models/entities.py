from datetime import date

from sqlalchemy import Date, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Hamayesh(Base):
    """همایش با ظرفیت کل."""

    __tablename__ = "hamayeshha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(160), nullable=False)
    tarikh: Mapped[date] = mapped_column(Date, nullable=False)
    zarfiat: Mapped[int] = mapped_column(Integer, nullable=False)
    gheymat: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="baz")

    sabtha: Mapped[list["SabtNam"]] = relationship(back_populates="hamayesh")


class SabtNam(Base):
    """ثبت‌نام شرکت‌کننده."""

    __tablename__ = "sabtha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    hamayesh_id: Mapped[int] = mapped_column(ForeignKey("hamayeshha.id"), index=True)
    nam_sherkatkonande: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_melli: Mapped[str] = mapped_column(String(16), nullable=False)
    noe_bilit: Mapped[str] = mapped_column(String(16), nullable=False)  # adi | vip
    gheymat: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="taeed")

    hamayesh: Mapped[Hamayesh] = relationship(back_populates="sabtha")
