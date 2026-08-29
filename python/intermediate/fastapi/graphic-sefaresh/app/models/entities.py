from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Baste(Base):
    """بسته خدمات طراحی."""

    __tablename__ = "basteha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)
    tedad_rooz: Mapped[int] = mapped_column(Integer, nullable=False)

    sefareshha: Mapped[list["Sefaresh"]] = relationship(back_populates="baste")


class Sefaresh(Base):
    """سفارش طراحی روی یک بسته."""

    __tablename__ = "sefareshha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    baste_id: Mapped[int] = mapped_column(ForeignKey("basteha.id"), index=True)
    nam_moshtari: Mapped[str] = mapped_column(String(120), nullable=False)
    tozih: Mapped[str] = mapped_column(Text, default="")
    moadl: Mapped[date] = mapped_column(Date, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="sabt", index=True)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    baste: Mapped[Baste] = relationship(back_populates="sefareshha")
