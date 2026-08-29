from sqlalchemy import ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class BimeName(Base):
    """بیمه‌نامه با سقف پوشش."""

    __tablename__ = "bimeha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    shomare_bime: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    nam_bimegozar: Mapped[str] = mapped_column(String(80), nullable=False)
    saghf_pushesh: Mapped[float] = mapped_column(Numeric(14, 2), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="faal")

    darkhastha: Mapped[list["Darkhast"]] = relationship(back_populates="bime")


class Darkhast(Base):
    """درخواست خسارت."""

    __tablename__ = "darkhastha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    bime_id: Mapped[int] = mapped_column(ForeignKey("bimeha.id"), index=True)
    mablagh: Mapped[float] = mapped_column(Numeric(14, 2), nullable=False)
    sharh: Mapped[str] = mapped_column(Text, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="sabt")  # sabt | tasvib | rad

    bime: Mapped[BimeName] = relationship(back_populates="darkhastha")
