from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Sakhteman(Base):
    """ساختمان تحت پوشش خدمات."""

    __tablename__ = "sakhtemanha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), nullable=False)
    address: Mapped[str] = mapped_column(String(240), nullable=False)

    ticketha: Mapped[list["Ticket"]] = relationship(back_populates="sakhteman")


class Ticket(Base):
    """تیکت خدمات با اولویت و وضعیت."""

    __tablename__ = "ticketha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    sakhteman_id: Mapped[int] = mapped_column(ForeignKey("sakhtemanha.id"), index=True)
    onvan: Mapped[str] = mapped_column(String(160), nullable=False)
    sharh: Mapped[str] = mapped_column(Text, nullable=False)
    olaviat: Mapped[str] = mapped_column(String(16), nullable=False)  # paiin | motavaset | bala
    vaziat: Mapped[str] = mapped_column(String(16), default="jadid")

    sakhteman: Mapped[Sakhteman] = relationship(back_populates="ticketha")
